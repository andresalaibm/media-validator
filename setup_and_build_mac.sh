#!/bin/bash
# Complete setup and build script for macOS
# Handles virtual environment, dependencies, and building

echo "🎬 Media Validator - Complete Setup & Build for macOS"
echo "======================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Found Python $PYTHON_VERSION"

# Check if FFmpeg is installed
if ! command -v ffmpeg &> /dev/null; then
    echo "⚠️  Warning: FFmpeg is not installed."
    echo "   Install with: brew install ffmpeg"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "❌ Failed to create virtual environment"
        exit 1
    fi
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    deactivate
    exit 1
fi
echo "✓ Dependencies installed"

# Check if tkinter is available
echo "🔍 Checking tkinter availability..."
python3 -c "import tkinter" 2>/dev/null
if [ $? -ne 0 ]; then
    echo ""
    echo "⚠️  WARNING: tkinter is not available in your Python installation"
    echo ""
    echo "Solutions:"
    echo "1. Install Python with tkinter support:"
    echo "   brew install python-tk@3.14"
    echo ""
    echo "2. Or use the system Python (if available):"
    echo "   /usr/bin/python3 -m venv venv"
    echo ""
    echo "3. Or install Python from python.org (includes tkinter)"
    echo "   https://www.python.org/downloads/"
    echo ""
    read -p "Continue with build anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        deactivate
        exit 1
    fi
fi

# Clean previous builds
echo "🧹 Cleaning previous builds..."
rm -rf build dist

# Build the app
echo "🔨 Building application..."
pyinstaller media_validator.spec

# Check if build was successful
if [ -d "dist/MediaValidator.app" ]; then
    echo ""
    echo "============================================================"
    echo "✅ Build successful!"
    echo "============================================================"
    echo ""
    echo "📱 Application created at: dist/MediaValidator.app"
    echo ""
    echo "To run the app:"
    echo "  open dist/MediaValidator.app"
    echo ""
    echo "To test without building:"
    echo "  source venv/bin/activate"
    echo "  cd src && python gui.py"
    echo ""
    echo "To distribute:"
    echo "  cd dist && zip -r MediaValidator.zip MediaValidator.app"
    echo ""
    echo "⚠️  Note: Users will need FFmpeg installed to use the app."
    echo "   They can install it with: brew install ffmpeg"
    echo ""
else
    echo ""
    echo "============================================================"
    echo "❌ Build failed. Check the output above for errors."
    echo "============================================================"
    echo ""
    echo "Common issues:"
    echo "1. tkinter not available - install python-tk"
    echo "2. Missing dependencies - check requirements.txt"
    echo "3. PyInstaller errors - try: pip install --upgrade pyinstaller"
    echo ""
    deactivate
    exit 1
fi

# Deactivate virtual environment
deactivate

echo "Virtual environment deactivated. Build complete!"

# Made with Bob
