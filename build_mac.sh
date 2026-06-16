#!/bin/bash
# Build script for macOS
# Creates a standalone .app bundle

echo "🎬 Building Media Validator for macOS..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if FFmpeg is installed
if ! command -v ffmpeg &> /dev/null; then
    echo "⚠️  Warning: FFmpeg is not installed."
    echo "   The app will require FFmpeg to be installed on the target system."
    echo "   Install with: brew install ffmpeg"
    echo ""
fi

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

# Clean previous builds
echo "🧹 Cleaning previous builds..."
rm -rf build dist

# Build the app
echo "🔨 Building application..."
pyinstaller media_validator.spec

# Check if build was successful
if [ -d "dist/MediaValidator.app" ]; then
    echo ""
    echo "✅ Build successful!"
    echo "📱 Application created at: dist/MediaValidator.app"
    echo ""
    echo "To run the app:"
    echo "  open dist/MediaValidator.app"
    echo ""
    echo "To distribute:"
    echo "  1. Compress: cd dist && zip -r MediaValidator.zip MediaValidator.app"
    echo "  2. Share the MediaValidator.zip file"
    echo ""
    echo "⚠️  Note: Users will need FFmpeg installed to use the app."
    echo "   They can install it with: brew install ffmpeg"
else
    echo ""
    echo "❌ Build failed. Check the output above for errors."
    exit 1
fi

# Made with Bob
