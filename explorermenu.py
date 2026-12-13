# -*- coding: utf-8 -*-
"""Voce "Cerca qui" nel menu del tasto destro di Esplora file, sulle cartelle (solo Windows).

Si scrive solo nella parte dell'utente del registro (HKEY_CURRENT_USER): niente diritti di
amministratore, e disattivandola non resta nulla.
"""
import os
import re
import sys

from apppaths import RES_DIR

AVAILABLE = sys.platform == 'win32'
ROOT = r'Software\Classes'
PLACES = (r'Directory\shell', r'Directory\Background\shell', r'Drive\shell')   # cartella, sfondo, disco
NAME = 'RegexReplacePro'
OLD_NAME = 'RegexDiscoverReplace'      # voce creata dalle versioni precedenti: viene sostituita


def command():
    if getattr(sys, 'frozen', False):
        return '"%s" "%%V"' % sys.executable
    pythonw = os.path.join(os.path.dirname(sys.executable), 'pythonw.exe')
    return '"%s" "%s" "%%V"' % (pythonw if os.path.isfile(pythonw) else sys.executable,
                                os.path.join(RES_DIR, 'sr.py'))


def _read(path):
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, path) as k:
            return winreg.QueryValueEx(k, None)[0]
    except OSError:
        return None


def _paths(name=NAME):
    return ['%s\\%s\\%s' % (ROOT, p, name) for p in PLACES]


def installed():
    return AVAILABLE and _read(_paths()[0] + r'\command') is not None


def install(label):
    import winreg
    for path in _paths():
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, path) as k:
            winreg.SetValueEx(k, None, 0, winreg.REG_SZ, label)
            winreg.SetValueEx(k, 'Icon', 0, winreg.REG_SZ, os.path.join(RES_DIR, 'images', 'app.ico'))
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, path + r'\command') as k:
            winreg.SetValueEx(k, None, 0, winreg.REG_SZ, command())


def uninstall(name=NAME):
    import winreg
    for path in _paths(name):
        for p in (path + r'\command', path):
            try:
                winreg.DeleteKey(winreg.HKEY_CURRENT_USER, p)
            except FileNotFoundError:
                pass


def refresh(label):
    """Se la voce c'e': testo nella lingua corrente, e percorso giusto se il programma e' stato spostato."""
    if not AVAILABLE:
        return
    try:
        if _read(_paths(OLD_NAME)[0] + r'\command') is not None:     # voce col vecchio nome
            uninstall(OLD_NAME)
            install(label)
            return
        current = _read(_paths()[0] + r'\command')
        if current is None:
            return
        exe = re.match(r'"([^"]+)"', current)
        ours = current == command()
        if (ours and _read(_paths()[0]) != label) or (not ours and not (exe and os.path.isfile(exe.group(1)))):
            install(label)
    except OSError:
        pass


def folder_from_args(args):
    """Cartella passata all'avvio (da Esplora file o da riga di comando), o None."""
    for a in args:
        a = a.strip().rstrip('"')             # per "C:\" Windows passa C:" (la barra protegge le virgolette)
        if re.match(r'^[A-Za-z]:$', a):
            a += '\\'
        if os.path.isdir(a):
            return os.path.normpath(os.path.abspath(a))
        if os.path.isfile(a):
            return os.path.dirname(os.path.abspath(a))
    return None
