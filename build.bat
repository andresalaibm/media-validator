@echo off
REM Build script for WAV Audio Validator Windows executable
REM This script builds the application using PyInstaller

echo ========================================
echo WAV Audio Validator - Build Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Checking Python installation...
python --version
echo.

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip is not installed
    pause
    exit /b 1
)

echo [2/4] Installing/Updating dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo [3/4] Cleaning previous build...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
echo.

echo [4/4] Building executable with PyInstaller...
pyinstaller wav_validator.spec
if errorlevel 1 (
    echo ERROR: Build failed
    pause
    exit /b 1
)
echo.

echo ========================================
echo Build completed successfully!
echo ========================================
echo.
echo Executable location:
echo   dist\WAV_Audio_Validator\WAV_Audio_Validator.exe
echo.
echo To run the application:
echo   cd dist\WAV_Audio_Validator
echo   WAV_Audio_Validator.exe
echo.
echo NOTE: Users must have FFmpeg installed separately.
echo ========================================
pause

@REM Made with Bob
