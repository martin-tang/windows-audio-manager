# 🔊 Windows Audio Manager Widget

A lightweight desktop widget for Windows that allows you to quickly switch between audio output devices with a single click.

![Audio Manager Widget](https://img.shields.io/badge/Platform-Windows-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)

## ✨ Features

- **Quick Device Switching**: Click any device to set it as the default audio output
- **Real-time Device List**: See all available audio devices with current default highlighted
- **Always on Top**: Widget stays visible above other windows for quick access
- **System Tray Integration**: Minimize to system tray when not needed
- **Modern UI**: Clean, dark-themed interface using CustomTkinter
- **Lightweight**: Minimal resource usage, runs in the background

## 📋 Requirements

- **Windows 10/11** (uses Windows Core Audio APIs)
- **Python 3.8+**

## 🚀 Installation

1. **Clone or download this repository**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Usage

### Running the Application

Simply run the main application:

```bash
python audio_widget.py
```

### First Time Setup

When you run the application for the first time:
1. The widget window will appear showing all your audio output devices
2. The current default device will be highlighted in green with a checkmark ✓
3. Click any device to switch to it as the default

### Controls

- **Device Buttons**: Click any device button to switch to that device
- **Refresh Button (↻)**: Refresh the device list
- **Minimize Button (−)**: Minimize to system tray
- **System Tray**: Right-click the tray icon for options:
  - Show: Restore the widget window
  - Refresh Devices: Update the device list
  - Exit: Close the application

## 🎨 Features in Detail

### Always on Top
The widget stays on top of other windows, making it easy to switch audio devices while gaming, watching videos, or working.

### System Tray Integration
When minimized, the app runs quietly in the system tray. Access it anytime by clicking the tray icon.

### Auto-Refresh
After switching devices, the list automatically refreshes to show the new default device.

### Visual Feedback
- ✓ Green highlight for current default device
- ○ Circle for non-default devices
- Toast notifications when switching devices

## 🛠️ Technical Details

### Architecture

The application consists of three main components:

1. **audio_manager.py**: Handles audio device enumeration using pycaw
2. **device_switcher.py**: Manages device switching using Windows PolicyConfig COM interface
3. **audio_widget.py**: Provides the GUI using CustomTkinter

### Windows Core Audio APIs

The app uses:
- **IMMDeviceEnumerator**: To enumerate audio devices
- **IPolicyConfig**: To change the default audio device (undocumented Windows API)
- **IAudioEndpointVolume**: For future volume control features

## 🔧 Troubleshooting

### Application won't start
- Ensure you have Python 3.8+ installed
- Install all dependencies: `pip install -r requirements.txt`
- Run as administrator if you encounter permission issues

### Devices not switching
- Make sure you're running Windows 10 or 11
- Try running the application as administrator
- Check that the device is properly connected and enabled in Windows Sound settings

### "No audio devices found"
- Check Windows Sound settings to ensure devices are enabled
- Try refreshing the device list
- Disconnect and reconnect audio devices

## 📝 Notes

- This application only works on Windows (uses Windows-specific APIs)
- The app requires COM initialization and uses undocumented Windows APIs for device switching
- Some antivirus software may flag the app due to system-level audio control

## 🔮 Future Enhancements

Potential features for future versions:
- Volume control sliders for each device
- Hotkey support for quick switching
- Device profiles/favorites
- Audio meter visualization
- Recording device management
- Auto-switch based on device connection

## 📄 License

This project is open source and available for personal and commercial use.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## ⚠️ Disclaimer

This software is provided "as is" without warranty of any kind. Use at your own risk.

---

Made with ❤️ for Windows power users who frequently switch audio devices.
