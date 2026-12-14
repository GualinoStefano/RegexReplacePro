# -*- coding: utf-8 -*-
"""Test dell'anteprima: dopo una sostituzione evidenzia il testo nuovo, dopo l'Annulla quello vecchio.

Uso:   python tests\\test_preview.py
Lavora su una cartella temporanea: non tocca i tuoi file ne' settings.dat.
"""
import os
import shutil
import sys
import tempfile

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
for _s in (sys.stdout, sys.stderr):
    if _s is not None and hasattr(_s, 'reconfigure'):
        _s.reconfigure(encoding='utf-8', errors='replace')

from PySide6 import QtCore, QtWidgets  # noqa: E402

from SrObjects import srcore  # noqa: E402
from gui import preview  # noqa: E402

OK = True


def check(name, cond, extra=''):
    global OK
    OK &= bool(cond)
    print(('  OK   ' if cond else '  FAIL ') + name + (('  ' + ascii(extra)) if extra and not cond else ''))


class _Parent(QtCore.QObject):
    srworking = True


def run(parent, files, search, replace='', do=False):
    c = srcore.SrCore(parent, search, replace, '*', do, False, False, True, False, False, False, True)
    c.backup_dir = ''
    c.setFiles(files)
    c.run()
    return c, c.takeResults()


def marked(pane):
    """(testo evidenziato di ogni match, testo del match corrente)"""
    sels = pane.view.extraSelections()
    texts = [s.cursor.selectedText() for s in sels if s.cursor.hasSelection()]
    return texts[:-1], texts[-1]


def main():
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    parent = _Parent()
    d = tempfile.mkdtemp(prefix='pysr_prev_')
    c = None
    try:
        p = os.path.join(d, 'users.js')
        with open(p, 'w', encoding='utf-8', newline='') as f:
            f.write('import { getUserName } from "x";\r\nconst città = getUserEmail(id) + getUserName(1);\r\n')
        pane = preview.PreviewPane()
        print('Anteprima dopo la sostituzione:')
        c, res = run(parent, [p], r'getUser(\w+)', r'fetchUser\2', True)
        r = res[0]
        pane.showMatch(r, r['matches'][1])
        others, cur = marked(pane)
        check('tutti i match: testo nuovo', others == ['fetchUserName', 'fetchUserEmail', 'fetchUserName'], others)
        check('match corrente: testo nuovo', cur == 'fetchUserEmail', cur)
        check('niente anteprima prima/dopo', not pane.replaceBox.isVisibleTo(pane))
        print('Anteprima dopo l\'Annulla:')
        srcore.restore_undo(c.undo)
        pane._key = None
        pane.showMatch(r, r['matches'][2])
        others, cur = marked(pane)
        check('di nuovo il testo vecchio', cur == 'getUserName' and others[1] == 'getUserEmail', (others, cur))
        app.processEvents()
    finally:
        if c is not None and c.undo_dir:
            shutil.rmtree(c.undo_dir, ignore_errors=True)
        shutil.rmtree(d, ignore_errors=True)
    print('\nTUTTO OK' if OK else '\nCI SONO ERRORI')
    return 0 if OK else 1


if __name__ == '__main__':
    sys.exit(main())
