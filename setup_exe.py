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
import os
import re
import shutil
import sys

from cx_Freeze import Executable, setup
from cx_Freeze.command.build_exe import build_exe as _build_exe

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

# Parti di Qt che il programma non usa (usa solo QtCore, QtGui e QtWidgets). Con alcune versioni di
# Python cx_Freeze le copia lo stesso: solo il browser integrato (WebEngine) pesa oltre 200 MB.
# Nomi di Windows (Qt6X.dll), Linux (libQt6X.so.6) e Mac (QtX.framework).
UNUSED_QT = ('3D', 'Bluetooth', 'CanvasPainter', 'Charts', 'Concurrent', 'DataVisualization', 'Graphs',
             'HttpServer', 'Location', 'Multimedia', 'NetworkAuth', 'Nfc', 'OpenGLWidgets', 'Positioning',
             'Quick3D', 'QuickShapes', 'QuickTimeline', 'QuickWidgets', 'RemoteObjects', 'Scxml', 'Sensors',
             'SerialBus', 'SerialPort', 'ShaderTools', 'SpatialAudio', 'StateMachine', 'TextToSpeech',
             'VirtualKeyboardQml', 'VirtualKeyboardSettings', 'WebChannel', 'WebEngine', 'WebSockets', 'WebView')
_UNUSED_RE = re.compile(r'^(lib)?Qt6?(%s)' % '|'.join(UNUSED_QT))
_FFMPEG_RE = re.compile(r'^(lib)?(avcodec|avformat|avutil|avdevice|avfilter|swresample|swscale)[-.]')
UNUSED_DIRS = {'qml', 'assetimporters', 'canbus', 'geometryloaders', 'geoservices', 'multimedia', 'position',
               'renderers', 'renderplugins', 'sceneparsers', 'scxmldatamodel', 'sensors', 'texttospeech',
               'webview'}


def prune_qt(root):
    """Toglie dalla cartella compilata le parti di Qt non usate. Ritorna i byte liberati."""
    freed = 0
    for top, dirs, files in os.walk(root, topdown=True):
        if 'PySide6' not in top.replace('\\', '/').split('/'):
            continue
        for d in list(dirs):
            if d in UNUSED_DIRS or _UNUSED_RE.match(d) or d.startswith(('QtWebEngine', 'Qt3D')):
                full = os.path.join(top, d)
                freed += sum(os.path.getsize(os.path.join(a, f)) for a, _, fs in os.walk(full) for f in fs)
                shutil.rmtree(full)
                dirs.remove(d)
        for f in files:
            if _UNUSED_RE.match(f) or _FFMPEG_RE.match(f) or f.startswith('QtWebEngineProcess'):
                full = os.path.join(top, f)
                freed += os.path.getsize(full)
                os.remove(full)
    return freed


class build_exe(_build_exe):
    """build_exe di cx_Freeze, poi toglie le parti di Qt non usate (vale anche per bdist_mac,
    bdist_dmg e bdist_appimage, che lo eseguono prima di creare il pacchetto)."""
    def run(self):
        super().run()
        freed = prune_qt(self.build_exe)
        print('prune_qt: tolti %.1f MB di Qt non usato' % (freed / 1e6))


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
    cmdclass={'build_exe': build_exe},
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
