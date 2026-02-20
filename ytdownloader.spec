# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.utils.hooks import collect_all

yt_dlp_datas, yt_dlp_binaries, yt_dlp_hiddenimports = collect_all("yt_dlp")

a = Analysis(
    ["src/ytdownloader/cli.py"],
    pathex=[],
    binaries=yt_dlp_binaries,
    datas=yt_dlp_datas,
    hiddenimports=[
        "ytdownloader",
        "ytdownloader.cli",
        "ytdownloader.validator",
        "ytdownloader.info",
        "ytdownloader.downloader",
        *yt_dlp_hiddenimports,
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="ytdownloader",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    argv_emulation=False,
)
