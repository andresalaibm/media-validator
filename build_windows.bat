@echo off
REM Build script for Windows
REM Creates a standalone .exe application

echo 🎬 Building Media Validator for Windows...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Check if FFmpeg is installed
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Warning: FFmpeg is not installed.
    echo    The app will require FFmpeg to be installed on the target system.
    echo    Download from: https://ffmpeg.org/download.html
    echo.
)

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt

REM Clean previous builds
echo 🧹 Cleaning previous builds...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

REM Build the executable
echo 🔨 Building application...
pyinstaller media_validator.spec

REM Check if build was successful
if exist "dist\MediaValidator.exe" (
    echo.
    echo ✅ Build successful!
    echo 📱 Application created at: dist\MediaValidator.exe
    echo.
    echo To run the app:
    echo   dist\MediaValidator.exe
    echo.
    echo To distribute:
    echo   Share the entire dist folder or just the MediaValidator.exe file
    echo.
    echo ⚠️  Note: Users will need FFmpeg installed to use the app.
    echo    Download from: https://ffmpeg.org/download.html
) else (
    echo.
    echo ❌ Build failed. Check the output above for errors.
    pause
    exit /b 1
)

pause

@REM Made with Bob
