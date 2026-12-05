# -*- mode: python ; coding: utf-8 -*-
# Сборка одним файлом для Windows и Linux:  pyinstaller GameBox.spec
#
# Главное меню подключает игры через importlib.import_module("games.<имя>"),
# поэтому PyInstaller не видит эти импорты сам - собираем пакет games целиком.
import sys
from PyInstaller.utils.hooks import collect_submodules

# collect_submodules импортирует пакет, поэтому папка проекта должна быть в sys.path
sys.path.insert(0, SPECPATH)

a = Analysis(
    ['main.py'],
    pathex=[SPECPATH],
    binaries=[],
    datas=[('assets', 'assets')],            # words.txt для виселицы
    hiddenimports=collect_submodules('games'),
    hookspath=[],
    runtime_hooks=[],
    excludes=["pkg_resources"],            # pygame can read bundled resources directly
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='GameBox',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,                           # без чёрного окна консоли
)
