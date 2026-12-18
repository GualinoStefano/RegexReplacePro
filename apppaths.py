# -*- coding: utf-8 -*-
"""Cartelle del programma, uguali per tutti i moduli.

RES_DIR   immagini e lingue (accanto al programma; nel bundle .app del Mac in Contents/Resources)
DATA_DIR  settings.dat: accanto al programma quando si avvia sr.py e nella versione zip per Windows
          (portatile); nella cartella dell'utente se il programma e' installato (Programmi, o
          settings.dat non scrivibile li') e nelle versioni per Linux e Mac
"""
import os
import shutil
import sys

NAME = 'RegexReplacePro'
OLD_NAME = 'RegexDiscoverReplace'    # nome delle versioni precedenti: le loro impostazioni vengono spostate


def resource_dir(exe_dir):
    for d in (exe_dir, os.path.join(os.path.dirname(exe_dir), 'Resources')):
        if os.path.isdir(os.path.join(d, 'lang')):
            return d
    return exe_dir


INSTALLED_MARK = 'installed.txt'     # messo dal programma di installazione (installer/*.iss)


def installed_windows(exe_dir, environ):
    """Installato con un programma di installazione: le impostazioni vanno nei dati dell'utente
    (in Programmi non si puo' scrivere, e disinstallando la cartella deve sparire)."""
    if os.path.isfile(os.path.join(exe_dir, INSTALLED_MARK)):
        return True
    exe = os.path.normcase(os.path.abspath(exe_dir))
    for var in ('ProgramFiles', 'ProgramFiles(x86)', 'ProgramW6432'):
        base = environ.get(var)
        if base and exe.startswith(os.path.normcase(os.path.abspath(base)) + os.sep):
            return True
    return False


def data_dir(exe_dir, platform, environ, home):
    if platform == 'win32':
        if installed_windows(exe_dir, environ):
            return os.path.join(environ.get('APPDATA') or os.path.join(home, 'AppData', 'Roaming'), NAME)
        return exe_dir
    if platform == 'darwin':
        return os.path.join(home, 'Library', 'Application Support', NAME)
    return os.path.join(environ.get('XDG_CONFIG_HOME') or os.path.join(home, '.config'), NAME)


def history_dir(exe_dir, platform, environ, home):
    """Originali dei file sostituiti (SrObjects/replacelog.py): accanto a settings.dat, ma per il programma
    installato in una cartella che non segue l'utente su altri PC (puo' pesare centinaia di MB)."""
    if platform == 'win32' and installed_windows(exe_dir, environ):
        base = os.path.join(environ.get('LOCALAPPDATA') or os.path.join(home, 'AppData', 'Local'), NAME)
    elif platform not in ('win32', 'darwin'):
        base = os.path.join(environ.get('XDG_DATA_HOME') or os.path.join(home, '.local', 'share'), NAME)
    else:
        base = data_dir(exe_dir, platform, environ, home)
    return os.path.join(base, 'replace_history')


def migrate_old_data(new_dir):
    """Prima del cambio di nome le impostazioni stavano in una cartella "RegexDiscoverReplace" accanto a
    quella nuova: al primo avvio vengono spostate (o copiate, se non si puo' spostare). Mai sovrascritte."""
    if os.path.basename(os.path.normpath(new_dir)) != NAME:
        return False                              # versione portatile: settings.dat sta accanto al programma
    old_dir = os.path.join(os.path.dirname(os.path.normpath(new_dir)), OLD_NAME)
    if not os.path.isdir(old_dir) or os.path.exists(os.path.join(new_dir, 'settings.dat')):
        return False
    try:
        if not os.path.exists(new_dir):
            os.rename(old_dir, new_dir)
        else:
            shutil.copytree(old_dir, new_dir, dirs_exist_ok=True)
        return True
    except OSError:
        return False


if getattr(sys, 'frozen', False):
    _exe_dir = os.path.dirname(os.path.abspath(sys.executable))
    RES_DIR = resource_dir(_exe_dir)
    DATA_DIR = data_dir(_exe_dir, sys.platform, os.environ, os.path.expanduser('~'))
    HISTORY_DIR = history_dir(_exe_dir, sys.platform, os.environ, os.path.expanduser('~'))
    migrate_old_data(DATA_DIR)
    os.makedirs(DATA_DIR, exist_ok=True)
else:
    RES_DIR = DATA_DIR = os.path.dirname(os.path.abspath(__file__))
    HISTORY_DIR = os.path.join(DATA_DIR, 'replace_history')
