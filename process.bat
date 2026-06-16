@echo off
REM Batch processor for WAV files
REM Processes all WAV files from 'input' folder and saves logs to 'output' folder

echo.
echo ======================================================================
echo WAV AUDIO VALIDATOR - BATCH PROCESSOR
echo ======================================================================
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

REM Run the batch processor
cd /d "%~dp0src"
python batch_validator.py

REM Return to original directory
cd /d "%~dp0"

@REM Made with Bob
