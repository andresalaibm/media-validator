# Installation Guide - WAV Audio Validator

Complete step-by-step installation instructions for Windows.

## Quick Start (For End Users)

If you received a pre-built executable:

1. **Install FFmpeg** (see FFmpeg Installation section below)
2. **Run the application**: Double-click `WAV_Audio_Validator.exe`
3. **Start validating**: Drag and drop WAV files or click "Select Audio File(s)"

## Developer Installation (From Source)

### Step 1: Install Python

1. Download Python 3.8 or higher from: https://www.python.org/downloads/
2. During installation, **check "Add Python to PATH"**
3. Verify installation:
   ```bash
   python --version
   ```

### Step 2: Install FFmpeg

FFmpeg is required for audio analysis.

#### Windows Installation:

**Option A: Using Chocolatey (Recommended)**
```bash
choco install ffmpeg
```

**Option B: Manual Installation**
1. Download FFmpeg from: https://ffmpeg.org/download.html
   - Choose "Windows builds from gyan.dev"
   - Download "ffmpeg-release-essentials.zip"

2. Extract the archive to `C:\ffmpeg`

3. Add to PATH:
   - Press `Win + X` and select "System"
   - Click "Advanced system settings"
   - Click "Environment Variables"
   - Under "System variables", find and select "Path"
   - Click "Edit"
   - Click "New"
   - Add: `C:\ffmpeg\bin`
   - Click "OK" on all dialogs

4. **Restart your terminal/command prompt**

5. Verify installation:
   ```bash
   ffmpeg -version
   ffprobe -version
   ```

### Step 3: Install Python Dependencies

1. Open Command Prompt or PowerShell

2. Navigate to the project directory:
   ```bash
   cd path\to\wav_validator
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Step 4: Run the Application

```bash
cd src
python gui.py
```

## Building Windows Executable

### Prerequisites
- Python installed
- FFmpeg installed
- All dependencies installed (`pip install -r requirements.txt`)

### Build Steps

1. **Navigate to project directory:**
   ```bash
   cd path\to\wav_validator
   ```

2. **Build the executable:**
   ```bash
   pyinstaller wav_validator.spec
   ```

3. **Find the executable:**
   - Directory mode: `dist\WAV_Audio_Validator\WAV_Audio_Validator.exe`
   - The entire `dist\WAV_Audio_Validator` folder contains all necessary files

4. **Test the executable:**
   ```bash
   cd dist\WAV_Audio_Validator
   WAV_Audio_Validator.exe
   ```

### Building Single-File Executable

For a single `.exe` file (slower startup but easier distribution):

1. Edit `wav_validator.spec`:
   - Comment out the `COLLECT` section
   - Uncomment the single-file `EXE` section at the bottom

2. Build:
   ```bash
   pyinstaller wav_validator.spec
   ```

3. Find executable:
   - `dist\WAV_Audio_Validator.exe`

## Distribution

### What to Include

**For Directory Build:**
- Entire `dist\WAV_Audio_Validator` folder
- `README.md` (optional, for user reference)
- Installation instructions for FFmpeg

**For Single-File Build:**
- `WAV_Audio_Validator.exe`
- `README.md` (optional)
- Installation instructions for FFmpeg

### Important Notes

⚠️ **FFmpeg is NOT included in the executable**
- Users must install FFmpeg separately
- Include FFmpeg installation instructions with your distribution
- Consider creating an installer that includes FFmpeg

## Troubleshooting Installation

### Python Not Found
```
'python' is not recognized as an internal or external command
```
**Solution:** Reinstall Python and check "Add Python to PATH" during installation

### FFmpeg Not Found
```
RuntimeError: FFmpeg not found. Please install FFmpeg and add it to PATH.
```
**Solution:** 
1. Install FFmpeg (see Step 2)
2. Add FFmpeg to PATH
3. Restart terminal/application

### tkinterdnd2 Installation Failed
```
ERROR: Could not find a version that satisfies the requirement tkinterdnd2
```
**Solution:**
```bash
pip install --upgrade pip
pip install tkinterdnd2
```

### PyInstaller Build Errors
```
ModuleNotFoundError: No module named 'tkinterdnd2'
```
**Solution:**
```bash
pip install pyinstaller
pip install tkinterdnd2
pyinstaller --clean wav_validator.spec
```

### Application Won't Start
1. Check if FFmpeg is installed: `ffmpeg -version`
2. Check if Python dependencies are installed: `pip list`
3. Try running from source first: `python src/gui.py`
4. Check for error messages in console

### Antivirus Blocking Executable
Some antivirus software may flag PyInstaller executables as suspicious.

**Solutions:**
1. Add exception in antivirus software
2. Submit executable to antivirus vendor for analysis
3. Code sign the executable (requires certificate)

## System Requirements

### Minimum Requirements
- **OS:** Windows 7 or higher (64-bit recommended)
- **RAM:** 2 GB
- **Disk Space:** 100 MB (plus space for FFmpeg)
- **Python:** 3.8 or higher (for running from source)

### Recommended Requirements
- **OS:** Windows 10/11 (64-bit)
- **RAM:** 4 GB or more
- **Disk Space:** 500 MB
- **CPU:** Multi-core processor (for faster loudness analysis)

## Uninstallation

### From Source
Simply delete the `wav_validator` folder.

### Executable
1. Delete the `WAV_Audio_Validator` folder or `.exe` file
2. Optionally uninstall FFmpeg:
   - Remove FFmpeg folder (e.g., `C:\ffmpeg`)
   - Remove FFmpeg from PATH environment variable

## Getting Help

If you encounter issues:

1. Check the Troubleshooting section above
2. Verify FFmpeg installation: `ffmpeg -version`
3. Verify Python installation: `python --version`
4. Check that all dependencies are installed: `pip list`
5. Try running from source to see detailed error messages

## Additional Resources

- **FFmpeg Documentation:** https://ffmpeg.org/documentation.html
- **Python Documentation:** https://docs.python.org/3/
- **PyInstaller Documentation:** https://pyinstaller.org/en/stable/
- **tkinterdnd2 GitHub:** https://github.com/pmgagne/tkinterdnd2