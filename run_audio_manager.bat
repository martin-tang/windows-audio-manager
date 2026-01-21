@echo off
REM Windows Audio Manager Launcher
REM This batch file runs the audio manager widget

echo Starting Audio Manager Widget...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

REM Check if dependencies are installed
python -c "import customtkinter" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Run the application
python audio_widget.py

REM If the script exits with an error, pause to show the error
if errorlevel 1 (
    echo.
    echo Application exited with an error
    pause
)
