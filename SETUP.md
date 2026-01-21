# Setup Guide for Windows Audio Manager

This guide will help you get the Audio Manager widget up and running on your Windows system.

## Step-by-Step Installation

### 1. Install Python

If you don't have Python installed:

1. Download Python 3.8 or newer from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. **Important**: Check the box "Add Python to PATH" during installation
4. Complete the installation

To verify Python is installed:
```bash
python --version
```

### 2. Download the Audio Manager

Download or clone this repository to your computer.

### 3. Install Dependencies

Open Command Prompt or PowerShell in the project folder and run:

```bash
pip install -r requirements.txt
```

This will install:
- `pycaw` - Python Core Audio Windows Library
- `comtypes` - COM interface support
- `customtkinter` - Modern UI framework
- `pystray` - System tray integration
- `Pillow` - Image processing

### 4. Run the Application

#### Option 1: Using the Batch File (Easiest)
Double-click `run_audio_manager.bat`

#### Option 2: Using Command Line
```bash
python audio_widget.py
```

#### Option 3: Create a Desktop Shortcut
1. Right-click `run_audio_manager.bat`
2. Select "Create shortcut"
3. Move the shortcut to your desktop
4. (Optional) Right-click the shortcut, select "Properties", and click "Change Icon" to customize

## First Run

When you first run the application:

1. You may see a Windows Firewall prompt - this is normal (the app doesn't actually need network access)
2. The widget window will appear showing your audio devices
3. The current default device will be highlighted in green
4. Try clicking a different device to switch to it

## Making it Start with Windows

To have the Audio Manager start automatically when Windows boots:

### Method 1: Startup Folder
1. Press `Win + R` to open Run dialog
2. Type `shell:startup` and press Enter
3. Create a shortcut to `run_audio_manager.bat` in this folder

### Method 2: Task Scheduler (More Control)
1. Open Task Scheduler
2. Create a new Basic Task
3. Set trigger to "When I log on"
4. Set action to start a program: `pythonw.exe` (note the 'w')
5. Add argument: full path to `audio_widget.py`
6. Set "Start in" to the project folder

## Troubleshooting

### "Python is not recognized"
- Python is not installed or not in your PATH
- Reinstall Python and make sure to check "Add Python to PATH"

### "No module named 'customtkinter'"
- Dependencies not installed
- Run: `pip install -r requirements.txt`

### "Failed to switch to device"
- Try running as Administrator:
  - Right-click `run_audio_manager.bat`
  - Select "Run as administrator"

### Application window is too small/large
- Edit `audio_widget.py` line 33:
  ```python
  self.window.geometry("320x400")  # Change dimensions here
  ```

### Want to use a different theme?
- Edit `audio_widget.py` line 29:
  ```python
  ctk.set_appearance_mode("dark")  # Options: "dark", "light", "system"
  ```

## Performance Tips

- The app uses minimal resources (typically <50MB RAM)
- Keep it minimized to system tray when not in use
- The refresh button updates the device list if you connect new devices

## Uninstallation

To remove the Audio Manager:

1. Close the application (right-click tray icon → Exit)
2. Remove any startup shortcuts you created
3. Delete the project folder
4. (Optional) Uninstall Python packages:
   ```bash
   pip uninstall pycaw comtypes pystray customtkinter Pillow
   ```

## Advanced Configuration

### Running Without Console Window

To run without a console window appearing:

```bash
pythonw audio_widget.py
```

Or modify the batch file to use `pythonw` instead of `python`.

### Custom Icon

To use a custom icon for the system tray:
1. Place your icon image (PNG, 64x64) in the project folder
2. Edit `audio_widget.py` in the `create_tray_icon` method
3. Replace the image generation code with:
   ```python
   image = Image.open("your_icon.png")
   ```

## Need Help?

If you encounter issues:
1. Check the console output for error messages
2. Ensure you're running Windows 10 or 11
3. Try running as administrator
4. Check Windows Sound settings to verify devices are working

---

Enjoy quick and easy audio device switching! 🎧
