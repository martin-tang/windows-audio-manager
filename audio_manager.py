"""
Windows Audio Manager - Desktop Widget
Allows quick switching between audio output devices
"""

from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER
import pythoncom
from typing import List, Dict, Optional


class AudioDeviceManager:
    """Manages Windows audio devices using Core Audio APIs"""
    
    def __init__(self):
        """Initialize the audio device manager"""
        pythoncom.CoInitialize()
        
    def get_audio_devices(self) -> List[Dict[str, any]]:
        """
        Get all available audio output devices
        
        Returns:
            List of dictionaries containing device information
        """
        devices = []
        
        try:
            from pycaw.pycaw import IMMDeviceEnumerator, EDataFlow, DEVICE_STATE
            
            # Get device enumerator
            deviceEnumerator = AudioUtilities.GetDeviceEnumerator()
            if deviceEnumerator is None:
                return devices
            
            # Get all active audio render (output) devices
            collection = deviceEnumerator.EnumAudioEndpoints(
                EDataFlow.eRender.value, 
                DEVICE_STATE.ACTIVE.value
            )
            
            count = collection.GetCount()
            
            for i in range(count):
                device = collection.Item(i)
                
                # Get device properties
                props = device.OpenPropertyStore(0)
                
                # Get friendly name
                from pycaw.pycaw import PKEY_Device_FriendlyName
                name_prop = props.GetValue(PKEY_Device_FriendlyName)
                device_name = name_prop.GetValue() if name_prop else f"Device {i}"
                
                # Get device ID
                device_id = device.GetId()
                
                # Check if this is the default device
                default_device = AudioUtilities.GetSpeakers()
                is_default = False
                if default_device:
                    default_id = default_device.GetId()
                    is_default = (device_id == default_id)
                
                devices.append({
                    'id': device_id,
                    'name': device_name,
                    'is_default': is_default,
                    'device_object': device
                })
                
        except Exception as e:
            print(f"Error getting audio devices: {e}")
            
        return devices
    
    def set_default_device(self, device_id: str) -> bool:
        """
        Set the default audio output device
        
        Args:
            device_id: The device ID to set as default
            
        Returns:
            True if successful, False otherwise
        """
        try:
            from pycaw.pycaw import IMMDeviceEnumerator, EDataFlow, DEVICE_STATE, ERole, IPolicyConfig
            from comtypes import CoCreateInstance
            
            # Use IPolicyConfig to set default device
            # This is an undocumented Windows API
            policy_config_class = type('PolicyConfigClient', (object,), {
                '_iid_': '{870AF99C-171D-4F9E-AF0D-E63DF40C2BC9}',
                '_clsid_': '{870AF99C-171D-4F9E-AF0D-E63DF40C2BC9}'
            })
            
            # Try different CLSIDs for different Windows versions
            clsids = [
                "{870AF99C-171D-4F9E-AF0D-E63DF40C2BC9}",  # Windows 10
                "{294935CE-F637-4E7C-A41B-AB255460B862}",  # Windows 7
            ]
            
            success = False
            for clsid in clsids:
                try:
                    import win32com.client
                    policy_config = win32com.client.Dispatch(clsid)
                    policy_config.SetDefaultEndpoint(device_id, ERole.eConsole.value)
                    policy_config.SetDefaultEndpoint(device_id, ERole.eMultimedia.value)
                    policy_config.SetDefaultEndpoint(device_id, ERole.eCommunications.value)
                    success = True
                    break
                except:
                    continue
            
            if success:
                return True
            
            # Alternative method using registry (Windows 10+)
            import subprocess
            # Use nircmd as a fallback if available
            # Note: This would require nircmd.exe to be installed
            
            return success
            
        except Exception as e:
            print(f"Error setting default device: {e}")
            return False
    
    def get_device_volume(self, device) -> float:
        """
        Get the volume level of a device
        
        Args:
            device: The device object
            
        Returns:
            Volume level (0.0 to 1.0)
        """
        try:
            interface = device.Activate(
                IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            return volume.GetMasterVolumeLevelScalar()
        except Exception as e:
            print(f"Error getting device volume: {e}")
            return 0.0
