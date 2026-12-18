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


def position():
    """A fine ricerca l'elenco sta in cima, a meno che l'utente abbia gia' scelto una riga."""
    from SrWidgets import treewidget
    print('Posizione a fine ricerca:')

    def res(name, n=4):
        return {'path': os.path.join('C:', name), 'sub': '', 'count': n, 'more': 0, 'error': '', 'encoding': 'utf-8',
                'matches': [(i + 1, 'x', 0, 1, i, i * 10) for i in range(n)]}

    def tree(names):
        t = treewidget.SrTreeWidget(None)
        t.resize(400, 300)
        t.show()
        for n in names:
            t.addResults([res(n)])
            t.layoutNow()
        return t
    names = ['f%03d.txt' % i for i in range(60)]
    mixed = names[40:] + names[:40]               # i processi li restituiscono in ordine sparso
    where = lambda t: (os.path.basename(t.node(t.currentIndex())[1]['path']), t.currentIndex().row())
    bar = lambda t: t.verticalScrollBar().value()

    t = tree(mixed)
    check('durante: il primo arrivato', where(t) == ('f040.txt', 0), where(t))
    t.sortResults()
    t.layoutNow()
    check('alla fine: primo risultato, in cima', where(t) == ('f000.txt', 0) and bar(t) == 0, (where(t), bar(t)))
    t.deleteLater()

    t = tree(mixed)
    t.nextMatch(1)
    t.sortResults()
    t.layoutNow()
    check('riga scelta dall\'utente: si resta li\'', where(t) == ('f040.txt', 1) and bar(t) > 0, (where(t), bar(t)))
    t.deleteLater()

    t = tree(mixed)
    t.sortResults(True)
    t.layoutNow()
    check('file in modifica: si resta li\'', where(t) == ('f040.txt', 0), where(t))
    t.deleteLater()

    old, treewidget.STREAM_EXPAND_ROWS = treewidget.STREAM_EXPAND_ROWS, 20
    t = tree(names)
    treewidget.STREAM_EXPAND_ROWS = old
    t.finishResults()
    t.layoutNow()
    check('un solo processo: in cima', where(t) == ('f000.txt', 0) and bar(t) == 0, (where(t), bar(t)))
    t.deleteLater()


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
        position()
    finally:
        if c is not None and c.undo_dir:
            shutil.rmtree(c.undo_dir, ignore_errors=True)
        shutil.rmtree(d, ignore_errors=True)
    print('\nTUTTO OK' if OK else '\nCI SONO ERRORI')
    return 0 if OK else 1


if __name__ == '__main__':
    sys.exit(main())
