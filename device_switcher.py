"""
Device Switcher - Handles switching default audio devices on Windows
Uses PolicyConfig COM interface for Windows 10/11
"""

import comtypes
from comtypes import GUID, COMMETHOD, HRESULT
from comtypes.hresult import S_OK
from ctypes import POINTER
from ctypes.wintypes import DWORD, LPCWSTR


# Define ERole enum
class ERole:
    eConsole = 0
    eMultimedia = 1
    eCommunications = 2


# Define IPolicyConfig interface for Windows 10/11
class IPolicyConfig(comtypes.IUnknown):
    _iid_ = GUID('{F8679F50-850A-41CF-9C72-430F290290C8}')
    
    _methods_ = [
        # We only need SetDefaultEndpoint for our purposes
        COMMETHOD([], HRESULT, 'GetMixFormat'),
        COMMETHOD([], HRESULT, 'GetDeviceFormat'),
        COMMETHOD([], HRESULT, 'ResetDeviceFormat'),
        COMMETHOD([], HRESULT, 'SetDeviceFormat'),
        COMMETHOD([], HRESULT, 'GetProcessingPeriod'),
        COMMETHOD([], HRESULT, 'SetProcessingPeriod'),
        COMMETHOD([], HRESULT, 'GetShareMode'),
        COMMETHOD([], HRESULT, 'SetShareMode'),
        COMMETHOD([], HRESULT, 'GetPropertyValue'),
        COMMETHOD([], HRESULT, 'SetPropertyValue'),
        COMMETHOD([], HRESULT, 'SetDefaultEndpoint',
                 (['in'], LPCWSTR, 'wszDeviceId'),
                 (['in'], DWORD, 'eRole')),
        COMMETHOD([], HRESULT, 'SetEndpointVisibility'),
    ]


# CLSID for PolicyConfig (Windows 10/11)
CLSID_PolicyConfig = GUID('{870AF99C-171D-4F9E-AF0D-E63DF40C2BC9}')


def set_default_audio_device(device_id: str) -> bool:
    """
    Set the default audio device using PolicyConfig
    
    Args:
        device_id: The device ID string
        
    Returns:
        True if successful, False otherwise
    """
    try:
        # Initialize COM if not already done
        try:
            comtypes.CoInitialize()
        except:
            pass
        
        # Create PolicyConfig instance
        policy_config = comtypes.CoCreateInstance(
            CLSID_PolicyConfig,
            IPolicyConfig,
            comtypes.CLSCTX_ALL
        )
        
        # Set as default for all roles
        roles = [ERole.eConsole, ERole.eMultimedia, ERole.eCommunications]
        
        for role in roles:
            hr = policy_config.SetDefaultEndpoint(device_id, role)
            if hr != S_OK:
                print(f"Warning: Failed to set device for role {role}")
        
        return True
        
    except Exception as e:
        print(f"Error setting default device: {e}")
        return False
