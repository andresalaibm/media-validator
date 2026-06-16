@echo off
REM Quick run script for WAV Audio Validator (from source)

echo Starting WAV Audio Validator...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

REM Check if FFmpeg is installed
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo WARNING: FFmpeg is not installed or not in PATH
    echo The application requires FFmpeg to function.
    echo Please install FFmpeg from https://ffmpeg.org/
    echo.
    pause
)

REM Run the application
cd src
python gui.py

if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    echo.
    echo Common issues:
    echo   1. Missing dependencies - run: pip install -r requirements.txt
    echo   2. FFmpeg not installed
    echo   3. Python version too old (need 3.8+)
    echo.
    pause
)

@REM Made with Bob
