@echo off
REM Quick validation script for WAV files
REM Usage: validate.bat <audio_file.wav>

if "%~1"=="" (
    echo Usage: validate.bat ^<audio_file.wav^>
    echo.
    echo Examples:
    echo   validate.bat audio.wav
    echo   validate.bat "C:\path\to\audio.wav"
    exit /b 1
)

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    exit /b 1
)

REM Check if FFmpeg is installed
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo WARNING: FFmpeg is not installed or not in PATH
    echo The application requires FFmpeg to function.
    pause
)

REM Run the CLI validator
cd /d "%~dp0src"
python cli.py "%~1"

REM Return to original directory
cd /d "%~dp0"

@REM Made with Bob
