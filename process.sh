#!/bin/bash
# Batch processor for WAV files
# Processes all WAV files from 'input' folder and saves logs to 'output' folder

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

# Check if FFmpeg is installed
if ! command -v ffmpeg &> /dev/null; then
    echo "WARNING: FFmpeg is not installed or not in PATH"
    echo "The application requires FFmpeg to function."
    echo "Install with: brew install ffmpeg"
    echo ""
    read -p "Press Enter to continue anyway..."
fi

# Get the directory where the script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Run the batch processor
cd "$SCRIPT_DIR/src"
python3 batch_validator.py

# Return to original directory
cd "$SCRIPT_DIR"

# Made with Bob
