# -*- coding: utf-8 -*-
"""Test dell'anteprima della sostituzione file per file (gui/reviewGui.py) nella finestra vera.

Uso:   python tests\\test_review.py
Lavora su una cartella temporanea e non scrive settings.dat (le impostazioni restano in memoria).
"""
import os
import shutil
import sys
import tempfile
import time

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
for _s in (sys.stdout, sys.stderr):
    if _s is not None and hasattr(_s, 'reconfigure'):
        _s.reconfigure(encoding='utf-8', errors='replace')

from PySide6 import QtCore, QtWidgets  # noqa: E402

import Modules  # noqa: E402

S = Modules.Settings
S.save = lambda: None                    # niente scritture su settings.dat
S.settings.update({'backup_dir': '', 'processes': 1, 'filter_days': 0, 'filter_min_mb': 0,
                   'filter_max_mb': 0, 'filter_gitignore': False, 'replace_review': True})

import sr  # noqa: E402
from SrObjects import replacelog  # noqa: E402
from gui import reviewGui  # noqa: E402

OK = True
FILES = {'a.txt': 'foo 1\nfoo 2\n', 'b.txt': 'foo b\n', 'c.txt': 'foo c\n', 'd.txt': 'nothing\n'}


def check(name, cond, extra=''):
    global OK
    OK &= bool(cond)
    print(('  OK   ' if cond else '  FAIL ') + name + (('  ' + ascii(extra)) if extra and not cond else ''))


def write_files(d):
    for name, text in FILES.items():
        with open(os.path.join(d, name), 'w', encoding='utf-8', newline='') as f:
            f.write(text)


def content(d):
    return {n: open(os.path.join(d, n), encoding='utf-8', newline='').read() for n in FILES}


def wait(app, cond, timeout=30):
    end = time.time() + timeout
    while not cond() and time.time() < end:
        app.processEvents()
        time.sleep(0.01)
    return cond()


def drive(w, decide, seen):
    """Risponde all'anteprima appena compare: decide(nome del file, dialogo) sceglie il pulsante."""
    def tick():
        dlg = getattr(w, '_review_dialog', None)
        if dlg is None or not dlg.isVisible():
            QtCore.QTimer.singleShot(20, tick)
            return
        r, _skip = dlg.entries[dlg.pos]
        name = os.path.basename(r['path'])
        seen.append((name, dlg.view.toPlainText()))
        decide(name, dlg)
        if dlg.isVisible():
            QtCore.QTimer.singleShot(20, tick)
        else:
            seen.append(('closed', dlg.result() == QtWidgets.QDialog.Accepted))
    QtCore.QTimer.singleShot(20, tick)


def run_replace(app, w, decide):
    seen = []
    w._done = None
    drive(w, decide, seen)
    w.search_replace()
    finish(app, w, seen)
    return [s for s in seen if s[0] != 'closed']


def finish(app, w, seen):
    """Prima la ricerca, poi l'anteprima, poi (se confermata) la sostituzione."""
    wait(app, lambda: seen and seen[-1][0] == 'closed')
    if seen[-1][1]:
        wait(app, lambda: w._done is not None and w._done['replace'] and not w.srworking)
    app.processEvents()


def main():
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    d = tempfile.mkdtemp(prefix='pysr_review_')
    w = None
    try:
        replacelog.BASE = os.path.join(d, 'history')
        write_files(d)
        w = sr.MainWindow()
        w.pathInput.setText(d)
        w.maskInput.setEditText('*.txt')
        w.searchInput.setEditText('foo')
        w.replaceInput.setEditText('bar')
        w.opt['regularExpression'].setChecked(False)

        print('Questo file / salta:')
        seen = run_replace(app, w, lambda name, dlg: dlg.skip_this() if name == 'b.txt' else dlg.replace_this())
        names = [n for n, _ in seen]
        check('anteprima di ogni file con risultati', sorted(names) == ['a.txt', 'b.txt', 'c.txt'], names)
        text_a = next((t for n, t in seen if n == 'a.txt'), '')
        check('mostra prima e dopo', 'foo 1' in text_a and 'bar 1' in text_a and 'bar 2' in text_a, text_a)
        got = content(d)
        check('sostituito nei file confermati', got['a.txt'] == 'bar 1\nbar 2\n' and got['c.txt'] == 'bar c\n', got)
        check('file saltato intatto', got['b.txt'] == 'foo b\n', got)
        check('Ctrl+Z possibile', w._undo is not None and w._undo.count == 2)

        print('Tutti i file rimanenti:')
        write_files(d)
        run_replace(app, w, lambda name, dlg: dlg.replace_rest())
        got = content(d)
        check('sostituito ovunque', all(got[n] == FILES[n].replace('foo', 'bar') for n in FILES), got)

        print('Annulla:')
        write_files(d)
        run_replace(app, w, lambda name, dlg: dlg.reject())
        check('nessun file modificato', content(d) == FILES, content(d))

        print('Replace in checked:')
        write_files(d)
        w.search()
        wait(app, lambda: not w.srworking and w._done is not None)
        tree = w.treeWidget
        for i, r in enumerate(tree.source.files):
            if os.path.basename(r['path']) == 'c.txt':
                tree.source.checked[i] = False
        seen = []
        drive(w, lambda name, dlg: dlg.replace_rest(), seen)
        w._done = None
        w.replace_checked()
        finish(app, w, seen)
        seen = [s for s in seen if s[0] != 'closed']
        got = content(d)
        check('anteprima solo dei file spuntati', [n for n, _ in seen] in (['a.txt'], ['b.txt']), seen)
        check('file non spuntato intatto', got['c.txt'] == 'foo c\n' and got['b.txt'] == 'bar b\n', got)

        print('Anteprima disattivata:')
        check('impostazione letta', reviewGui.enabled())
        S.settings['replace_review'] = False
        check('si puo\' spegnere', not reviewGui.enabled())
    finally:
        if w is not None:
            w._drop_undo()
            w.deleteLater()
        shutil.rmtree(d, ignore_errors=True)
    print('\nTUTTO OK' if OK else '\nCI SONO ERRORI')
    return 0 if OK else 1


if __name__ == '__main__':
    rc = main()
    sys.stdout.flush()
    os._exit(rc)
