# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Media Validator
Builds standalone executable for Mac and Windows
"""

import sys
from PyInstaller.utils.hooks import collect_data_files

block_cipher = None

# Collect data files for tkinterdnd2
datas = collect_data_files('tkinterdnd2')

a = Analysis(
    ['src/gui.py'],
    pathex=['src'],  # Add src to path so audio_validator can be found
    binaries=[],
    datas=datas,
    hiddenimports=[
        'tkinterdnd2',
        'src.audio_validator',  # Use full module path
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='MediaValidator',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # No console window
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Add icon file path here if you have one
)

# For macOS, create an app bundle
if sys.platform == 'darwin':
    app = BUNDLE(
        exe,
        name='MediaValidator.app',
        icon=None,  # Add icon file path here if you have one
        bundle_identifier='com.mediavalidator.app',
        info_plist={
            'NSPrincipalClass': 'NSApplication',
            'NSHighResolutionCapable': 'True',
            'CFBundleName': 'Media Validator',
            'CFBundleDisplayName': 'Media Validator',
            'CFBundleShortVersionString': '2.0.0',
            'CFBundleVersion': '2.0.0',
            'NSHumanReadableCopyright': 'Copyright © 2026',
        },
    )