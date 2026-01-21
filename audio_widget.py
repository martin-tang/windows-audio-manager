"""
Audio Manager Widget - Main UI Application
A compact desktop widget for switching audio devices
"""

import customtkinter as ctk
from tkinter import messagebox
import threading
import time
from audio_manager import AudioDeviceManager
from device_switcher import set_default_audio_device
from PIL import Image, ImageDraw
import pystray
import sys


class AudioWidget:
    """Main application window for audio device management"""
    
    def __init__(self):
        """Initialize the audio widget"""
        # Set theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Create main window
        self.window = ctk.CTk()
        self.window.title("Audio Manager")
        self.window.geometry("320x400")
        
        # Make it always on top and remove window decorations for widget feel
        self.window.attributes('-topmost', True)
        
        # Initialize audio manager
        self.audio_manager = AudioDeviceManager()
        
        # Store devices
        self.devices = []
        
        # Create UI
        self.create_ui()
        
        # System tray icon
        self.tray_icon = None
        
        # Bind window close event
        self.window.protocol("WM_DELETE_WINDOW", self.minimize_to_tray)
        
        # Initial device load
        self.refresh_devices()
        
    def create_ui(self):
        """Create the user interface"""
        # Header
        header_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        header_frame.pack(fill="x", padx=10, pady=10)
        
        title_label = ctk.CTkLabel(
            header_frame, 
            text="🔊 Audio Manager",
            font=("Segoe UI", 18, "bold")
        )
        title_label.pack(side="left")
        
        # Refresh button
        refresh_btn = ctk.CTkButton(
            header_frame,
            text="↻",
            width=30,
            height=30,
            font=("Segoe UI", 16),
            command=self.refresh_devices
        )
        refresh_btn.pack(side="right", padx=5)
        
        # Minimize button
        minimize_btn = ctk.CTkButton(
            header_frame,
            text="−",
            width=30,
            height=30,
            font=("Segoe UI", 16),
            command=self.minimize_to_tray
        )
        minimize_btn.pack(side="right")
        
        # Separator
        separator = ctk.CTkFrame(self.window, height=2, fg_color="gray30")
        separator.pack(fill="x", padx=10, pady=5)
        
        # Scrollable frame for devices
        self.device_frame = ctk.CTkScrollableFrame(
            self.window,
            label_text="Output Devices",
            label_font=("Segoe UI", 14, "bold")
        )
        self.device_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Footer with info
        footer = ctk.CTkLabel(
            self.window,
            text="Click a device to set as default",
            font=("Segoe UI", 10),
            text_color="gray50"
        )
        footer.pack(pady=5)
        
    def refresh_devices(self):
        """Refresh the list of audio devices"""
        # Clear existing device buttons
        for widget in self.device_frame.winfo_children():
            widget.destroy()
        
        # Get devices
        self.devices = self.audio_manager.get_audio_devices()
        
        if not self.devices:
            no_device_label = ctk.CTkLabel(
                self.device_frame,
                text="No audio devices found",
                text_color="gray50"
            )
            no_device_label.pack(pady=20)
            return
        
        # Create button for each device
        for device in self.devices:
            self.create_device_button(device)
    
    def create_device_button(self, device):
        """Create a button for an audio device"""
        is_default = device['is_default']
        
        # Container frame for the device
        device_container = ctk.CTkFrame(
            self.device_frame,
            fg_color="gray20" if not is_default else "green",
            corner_radius=10
        )
        device_container.pack(fill="x", pady=5, padx=5)
        
        # Device button
        btn_text = f"{'✓ ' if is_default else '○ '}{device['name']}"
        
        device_btn = ctk.CTkButton(
            device_container,
            text=btn_text,
            font=("Segoe UI", 12, "bold" if is_default else "normal"),
            fg_color="transparent",
            hover_color="gray30" if not is_default else "darkgreen",
            anchor="w",
            command=lambda d=device: self.switch_device(d)
        )
        device_btn.pack(fill="x", padx=5, pady=5)
        
        # Status label
        if is_default:
            status_label = ctk.CTkLabel(
                device_container,
                text="Current Default",
                font=("Segoe UI", 9),
                text_color="lightgreen"
            )
            status_label.pack(anchor="w", padx=10, pady=(0, 5))
    
    def switch_device(self, device):
        """Switch to the selected audio device"""
        device_id = device['id']
        device_name = device['name']
        
        # Show loading state
        self.window.config(cursor="wait")
        
        # Attempt to switch device
        success = set_default_audio_device(device_id)
        
        # Reset cursor
        self.window.config(cursor="")
        
        if success:
            # Show success message
            self.show_notification(f"Switched to: {device_name}")
            
            # Refresh device list after a short delay
            self.window.after(500, self.refresh_devices)
        else:
            messagebox.showerror(
                "Error",
                f"Failed to switch to {device_name}"
            )
    
    def show_notification(self, message):
        """Show a temporary notification"""
        notification = ctk.CTkLabel(
            self.window,
            text=message,
            font=("Segoe UI", 11),
            fg_color="green",
            corner_radius=5,
            padx=10,
            pady=5
        )
        notification.place(relx=0.5, rely=0.95, anchor="center")
        
        # Auto-hide after 2 seconds
        self.window.after(2000, notification.destroy)
    
    def minimize_to_tray(self):
        """Minimize application to system tray"""
        self.window.withdraw()
        
        if self.tray_icon is None:
            # Create tray icon
            self.create_tray_icon()
    
    def create_tray_icon(self):
        """Create system tray icon"""
        # Create a simple icon image
        image = Image.new('RGB', (64, 64), color='black')
        draw = ImageDraw.Draw(image)
        draw.ellipse([8, 8, 56, 56], fill='blue', outline='white', width=2)
        draw.text((20, 20), "🔊", fill='white')
        
        # Create menu
        menu = pystray.Menu(
            pystray.MenuItem("Show", self.show_window),
            pystray.MenuItem("Refresh Devices", self.refresh_devices),
            pystray.MenuItem("Exit", self.quit_app)
        )
        
        # Create tray icon
        self.tray_icon = pystray.Icon(
            "audio_manager",
            image,
            "Audio Manager",
            menu
        )
        
        # Run in separate thread
        threading.Thread(target=self.tray_icon.run, daemon=True).start()
    
    def show_window(self, icon=None, item=None):
        """Show the main window"""
        self.window.deiconify()
        self.window.lift()
        self.refresh_devices()
    
    def quit_app(self, icon=None, item=None):
        """Quit the application"""
        if self.tray_icon:
            self.tray_icon.stop()
        self.window.quit()
        sys.exit(0)
    
    def run(self):
        """Start the application"""
        self.window.mainloop()


def main():
    """Main entry point"""
    try:
        app = AudioWidget()
        app.run()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to start application:\n{e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
