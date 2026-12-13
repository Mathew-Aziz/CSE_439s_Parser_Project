# -*- mode: python ; coding: utf-8 -*-
"""
File: build/TinyParser.spec
Owner: Member 6 (Canvas Renderer, QA Test Suite & Release Packaging)

Purpose:
    PyInstaller specification for building the standalone Windows desktop
    executable (`dist/TinyParser.exe`) required by Section VI & Section VIII.

Build Command (run from `tiny-parser/` root):
    pyinstaller --clean build/TinyParser.spec

TODO (Member 6):
    1. Run the build command on Day 1 to verify `dist/TinyParser.exe` launches cleanly.
    2. Re-run on Day 4 after full integration and test `dist/TinyParser.exe` on a
       second Windows machine that does NOT have Python installed.
"""

block_cipher = None
import os

project_root = os.path.abspath(os.path.join(SPECPATH, ".."))
main_entry = os.path.join(project_root, "main.py")
samples_dir = os.path.join(project_root, "samples")

a = Analysis(
    [main_entry],
    pathex=[project_root],
    binaries=[],
    datas=[(samples_dir, "samples")],
    hiddenimports=[],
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
    name="TinyParser",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Windowed GUI mode (no black terminal window behind app)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)