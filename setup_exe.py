# -*- coding: utf-8 -*-
"""Crea il programma compilato con cx_Freeze. Ogni sistema compila solo per se stesso.

    Windows   python setup_exe.py build        build/exe.win-amd64-3.x/RegexReplacePro.exe
    Windows   python setup_exe.py bdist_msi    programma di installazione .msi (vedi build_installer.bat)
    Linux     python setup_exe.py build        build/exe.linux-x86_64-3.x/RegexReplacePro
    Mac       python setup_exe.py bdist_mac    build/RegexReplace Pro.app
    Mac       python setup_exe.py bdist_dmg    immagine disco .dmg (trascina l'app in Applicazioni)
    Linux     python setup_exe.py bdist_appimage   un solo file .AppImage, si avvia su quasi ogni distribuzione

Si distribuisce la cartella intera (su Mac il .app). Vedi build_exe.bat, build_linux.sh,
build_mac.sh e .github/workflows/build.yml (tutti e tre i sistemi su GitHub).
"""
import importlib.util
import sys

from cx_Freeze import Executable, setup

import version

WIN, MAC = sys.platform == 'win32', sys.platform == 'darwin'

# caricati dinamicamente (Modules.py usa importlib)
includes = ['modules.settings', 'modules.module_interface']
# faust-cchardet e' facoltativo (non esiste ancora per Python 3.15): incluso solo se installato
if importlib.util.find_spec('cchardet') is not None:
    includes.append('cchardet')

build_exe_options = {
    'packages': ['SrObjects', 'SrWidgets', 'gui', 'modules', 'multiprocessing', 'concurrent.futures',
                 'charset_normalizer', 'pypdf', 'xml.etree'],
    'includes': includes,
    'include_files': [('images', 'images'), ('lang', 'lang')],
    'excludes': ['tkinter', 'unittest', 'pydoc_data', 'test', 'legacy', 'tests',
                 'PySide6.QtWebEngineCore', 'PySide6.QtWebEngineWidgets', 'PySide6.QtWebEngineQuick',
                 'PySide6.QtQuick', 'PySide6.QtQml', 'PySide6.Qt3DCore', 'PySide6.QtMultimedia',
                 'PySide6.QtPdf', 'PySide6.QtCharts', 'PySide6.QtDataVisualization'],
    'optimize': 1,
}
if WIN:
    build_exe_options['include_msvcr'] = True

options = {'build_exe': build_exe_options}
if WIN:
    TITLE = 'RegexReplace Pro'
    EXPLORER = [r'Software\Classes\%s\RegexReplacePro' % p
                for p in (r'Directory\shell', r'Directory\Background\shell', r'Drive\shell')]
    options['bdist_msi'] = {
        # sempre lo stesso: una versione nuova sostituisce quella installata
        'upgrade_code': '{2ED2DCFF-00BB-4D5D-84D0-3CAE54D34671}',
        'initial_target_dir': r'[ProgramFiles64Folder]%s' % TITLE,
        'all_users': True,
        'install_icon': 'images/app.ico',
        'output_name': 'RegexReplacePro-%s-windows-x64.msi' % version.version,
        'summary_data': {'author': 'Gualino', 'comments': 'Regex search and replace in files'},
        'launch_on_finish': True,
        'data': {
            'Shortcut': [('DesktopShortcut', 'DesktopFolder', TITLE, 'TARGETDIR',
                          '[TARGETDIR]RegexReplacePro.exe', None, None, None, None, None, None, 'TARGETDIR')],
            # disinstallando si toglie anche la voce del tasto destro di Esplora file (se attivata)
            'Registry': [('ExplorerMenu%d' % i, 1, key, '-', None, 'TARGETDIR') for i, key in enumerate(EXPLORER)],
        },
    }
if MAC:
    options['bdist_mac'] = {
        'bundle_name': 'RegexReplace Pro',
        'iconfile': 'images/app.icns',
        'plist_items': [('CFBundleIdentifier', 'com.gualino.regexreplacepro'),
                        ('CFBundleName', 'RegexReplace Pro'),
                        ('CFBundleShortVersionString', version.version),
                        ('CFBundleVersion', version.version),
                        ('NSHighResolutionCapable', True)],
    }
    options['bdist_dmg'] = {'volume_label': 'RegexReplace Pro', 'applications_shortcut': True}

setup(
    name='RegexReplace Pro',
    version=version.version,
    description='Regex search and replace in files',
    author='Gualino',                   # 'Azienda' nelle proprieta' del file .exe
    options=options,
    # sr.py per primo: su Mac il .app avvia il primo
    executables=[Executable(
        'sr.py',
        base='gui',          # su Linux e Mac la base e' la stessa, ma l'AppImage non apre un terminale
        target_name='RegexReplacePro',
        copyright='Copyright (C) Gualino',
        icon='images/app.ico' if WIN else 'images/app.icns' if MAC else 'images/app.png',
        shortcut_name='RegexReplace Pro' if WIN else None,    # menu Start (installer .msi)
        shortcut_dir='ProgramMenuFolder' if WIN else None,
    ), Executable(
        'rdr.py',                   # da riga di comando, con la sua console
        base=None,
        target_name='rdr',
        copyright='Copyright (C) Gualino',
        icon='images/app.ico' if WIN else None,
    )],
)
