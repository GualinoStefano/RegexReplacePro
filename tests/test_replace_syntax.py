# -*- coding: utf-8 -*-
"""Test di maiuscole, minuscole e contatori nella sostituzione (globals.Template) e delle condizioni
sul contenuto dei file (SrObjects/condition.py).

Uso:   python tests\\test_replace_syntax.py [--shot cartella]
Lavora su una cartella temporanea; non scrive settings.dat.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
for _s in (sys.stdout, sys.stderr):
    if _s is not None and hasattr(_s, 'reconfigure'):
        _s.reconfigure(encoding='utf-8', errors='replace')

OK = True


def check(name, cond, extra=''):
    global OK
    OK &= bool(cond)
    print(('  OK   ' if cond else '  FAIL ') + name + (('  ' + ascii(extra)) if extra and not cond else ''))


def put(path, text):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def get(path):
    with open(path, encoding='utf-8', newline='') as f:
        return f.read()


def syntax():
    import globals
    from SrObjects import multireplace

    def run(find, rep, text, regex=True):
        g = globals.Regex(False, False, False, regex, False, find, rep)
        return globals.templateError(g.getRegex(), g.getReplace()) or g.getRegex().sub(g.getReplace(), text)
    print('Sintassi:')
    for name, args, want in (
            ('maiuscolo fino a \\E', (r'(\w+)_(\w+)', r'\U\2\E_\3', 'foo_bar'), 'FOO_bar'),
            ('minuscolo', (r'\w+', r'\L\1', 'ÀBC'), 'àbc'),
            ('iniziale maiuscola', (r'\w+', r'\u\L\1', 'anna ROSSI'), 'Anna Rossi'),
            ('... nell\'altro ordine', (r'\w+', r'\L\u\1', 'anna ROSSI'), 'Anna Rossi'),
            ('iniziale minuscola', (r'\w+', r'\l\1', 'GetName'), 'getName'),
            ('\\u salta un gruppo vuoto', (r'(x?)(\w+)', r'\u\2\3', 'abc'), 'Abc'),
            ('testo fisso', (r'a', r'\Ubc\Ed', 'a'), 'BCd'),
            ('contatore', (r'x', r'\i', 'x x x'), '1 2 3'),
            ('con gli zeri', (r'x', r'\i{009}', 'x x'), '009 010'),
            ('inizio e passo', (r'x', r'\i{10,5}', 'x x x'), '10 15 20'),
            ('all\'indietro', (r'x', r'\i{1,-1}', 'x x x'), '1 0 -1'),
            ('due contatori', (r'x', r'\i/\i{5}', 'x x'), '1/5 2/6'),
            ('barra doppia = testo', (r'x', r'\\U\1', 'x'), '\\Ux'),
            ('gruppi con nome e \\n', (r'(?P<n>x)', r'\U\g<n>\E\n', 'x'), 'X\n'),
            ('sostituzione normale come prima', (r'(\w)(\w)', r'\3\2', 'ab'), 'ba')):
        got = run(*args)
        check(name, got == want, got)
    check('senza regex resta testo', run('x', r'\U\i', 'x', False) == r'\U\i')
    check('contatore sbagliato: errore', 'bad counter' in run('x', r'\i{a}', 'x'))
    check('gruppo che non esiste: errore', 'invalid group' in run('x', r'\U\9', 'y'))
    m = multireplace.MultiRegex([{'find': 'a', 'replace': r'\i', 'regex': True},
                                 {'find': 'b', 'replace': r'\i{10}\U\1', 'regex': True},
                                 {'find': 'c', 'replace': r'\i'}])
    check('piu\' sostituzioni: un contatore per riga', m.subn(m.replacement, 'a b a b c')[0] == r'1 10B 2 11B \i')
    check('... che riparte', m.subn(m.replacement, 'a')[0] == '1')


def conditions(d):
    print('Condizioni:')
    from SrObjects import condition
    vals = dict(filter_has='', filter_lacks='', filter_text_icase=False, filter_text_regex=False)
    check('nessuna', condition.build(vals) is None)
    ok = lambda text, **k: condition.build(dict(vals, **k)).ok(text)
    check('contiene', ok('a.b', filter_has='a.b') and not ok('axb', filter_has='a.b'))
    check('non contiene', ok('x', filter_lacks='y') and not ok('xy', filter_lacks='y'))
    check('tutt\'e due', ok('y', filter_has='y', filter_lacks='z') and not ok('yz', filter_has='y', filter_lacks='z'))
    check('maiuscole e regex', ok('AxB', filter_has='a.b', filter_text_icase=True, filter_text_regex=True))
    try:
        condition.build(dict(vals, filter_has='(', filter_text_regex=True))
        check('regex sbagliata: errore', False)
    except condition.ConditionError:
        check('regex sbagliata: errore', True)

    print('Riga di comando:')
    sub = os.path.join(d, 'cli')
    os.makedirs(sub)
    put(os.path.join(sub, 'a.txt'), 'foo use x\nfoo')
    put(os.path.join(sub, 'b.txt'), 'foo')

    def rdr(*args):
        p = subprocess.run([sys.executable, os.path.join(APP, 'rdr.py'), *args], capture_output=True, text=True,
                           encoding='utf-8')
        return p.returncode, p.stdout, p.stderr
    code, out, _ = rdr('foo', sub, '--contains', 'use x', '-l')
    check('--contains', code == 0 and 'a.txt' in out and 'b.txt' not in out, out)
    code, out, _ = rdr('foo', sub, '--not-contains', 'use x', '-l')
    check('--not-contains', code == 0 and 'b.txt' in out and 'a.txt' not in out, out)
    code, out, err = rdr('-E', 'foo', sub, '--contains', '(', '-l')
    check('condizione sbagliata', code == 2 and 'invalid condition' in err, err)
    code, out, err = rdr('-E', 'foo', sub, '--contains', 'use', '-r', r'\U\1\E\i', '--apply', '--no-backup', '-q')
    check('sostituzione solo dove vale', get(os.path.join(sub, 'a.txt')) == 'FOO1 use x\nFOO2'
          and get(os.path.join(sub, 'b.txt')) == 'foo', (code, err))


def window(d, shot):
    from PySide6 import QtCore, QtWidgets
    import Modules
    S = Modules.Settings
    S.save = lambda: None
    S.settings.update({'backup_dir': '', 'processes': 1, 'filter_days': 0, 'filter_min_mb': 0, 'filter_max_mb': 0,
                       'filter_gitignore': False, 'replace_review': False, 'exclude': [], 'filter_has': '',
                       'filter_lacks': '', 'filter_text_icase': False, 'filter_text_regex': False})
    import i18n
    import sr
    from gui import preview, regexGui, reviewGui
    from SrObjects import mpworker, replacelog, srcore
    from SrWidgets import filefilter
    i18n.load('en')
    replacelog.BASE = os.path.join(d, 'history')
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    if shot:
        import theme
        theme.apply(app, 'cobalt')
    work = os.path.join(d, 'work')
    os.makedirs(work)
    files = {'a.txt': 'foo 1\nfoo 2\nkey\n', 'b.txt': 'foo b\n', 'c.txt': 'foo c\nKEY\n'}

    def reset():
        for n, t in files.items():
            put(os.path.join(work, n), t)
        with zipfile.ZipFile(os.path.join(work, 'z.zip'), 'w') as z:
            z.writestr('in1.txt', 'foo key foo')
            z.writestr('in2.txt', 'foo')

    def wait(cond):
        end = time.time() + 40
        while not cond() and time.time() < end:
            app.processEvents()
            time.sleep(0.01)
        return cond()

    def go(**k):
        w._done = None
        w.search(**k)
        wait(lambda: w._done is not None and not w.srworking)
        return sorted(os.path.basename(r['path']) + r['sub'] for r in w.treeWidget.source.files)
    w = sr.MainWindow()
    w.pathInput.setText(work)
    w.maskInput.setEditText('*.txt')
    w.searchInput.setEditText('foo')
    w.opt['regularExpression'].setChecked(True)
    w.opt['zipfiles'].setChecked(True)

    print('Finestra, un processo e piu\' processi:')
    reset()
    for processes in (1, 2):
        S.settings['processes'] = processes
        old, srcore.POOL_MIN_FILES = srcore.POOL_MIN_FILES, 1
        S.settings.update({'filter_has': 'key', 'filter_lacks': ''})
        check('%d: contiene (anche in archivio)' % processes, go() == ['a.txt', 'z.zipin1.txt'], go())
        S.settings.update({'filter_has': '', 'filter_lacks': 'key', 'filter_text_icase': True})
        check('%d: non contiene' % processes, go() == ['b.txt', 'z.zipin2.txt'], go())
        S.settings.update({'filter_lacks': '', 'filter_text_icase': False})
        check('%d: senza condizioni' % processes, len(go()) == 5)
        srcore.POOL_MIN_FILES = old
    mpworker.shutdown_pool()
    S.settings['processes'] = 1

    print('Sostituzione:')
    S.settings['filter_has'] = 'key'
    w.replaceInput.setEditText(r'\U\1\E-\i')
    go()
    r = next(r for r in w.treeWidget.source.files if r['path'].endswith('a.txt'))
    raw = preview.read_text(r['path'], '')
    rep = w._preview_replace()
    mo = list(w._regex.finditer(raw))[1]
    check('anteprima: numero giusto anche sul secondo', preview._nth_text(w._regex, rep, raw, mo) == 'FOO-2')
    dlg = reviewGui.ReplaceReview(w, [(r, frozenset())], w._regex, rep, '')
    text = dlg.view.toPlainText()
    check('anteprima file per file', 'FOO-1' in text and 'FOO-2' in text, text)
    dlg2 = reviewGui.ReplaceReview(w, [(r, frozenset([0]))], w._regex, rep, '')
    text = dlg2.view.toPlainText()
    check('... conta solo i match scelti', 'FOO-1' in text and 'FOO-2' not in text, text)
    w._replace_approved([(r, frozenset([0]))])
    wait(lambda: w._done is not None and w._done['replace'] and not w.srworking)
    check('sostituito come in anteprima', get(r['path']) == 'foo 1\nFOO-1 2\nkey\n', get(r['path']))
    reset()
    go(do_replace=True)
    check('Replace all solo dove vale', get(os.path.join(work, 'a.txt')) == 'FOO-1 1\nFOO-2 2\nkey\n'
          and get(os.path.join(work, 'b.txt')) == 'foo b\n')
    with zipfile.ZipFile(os.path.join(work, 'z.zip')) as z:
        check('... anche dentro gli archivi', (z.read('in1.txt'), z.read('in2.txt')) == (b'FOO-1 key FOO-2', b'foo'))

    print('Riquadro dei filtri:')
    S.settings['filter_has'] = ''
    check('spenti', not filefilter.active())
    p = filefilter.FilterPopup(w)
    p.openUnder(w.filterBtn)
    p.has.setText('(')
    p.regex.setChecked(True)
    check('espressione sbagliata segnalata', 'Invalid' in p.has.toolTip())
    p.has.setText('key')
    p.lacks.setText('zzz')
    app.processEvents()
    if shot:
        p.grab().save(os.path.join(shot, 'filters.png'))
    p.close()
    check('salvati chiudendo', filefilter.values()['filter_has'] == 'key' and filefilter.values()['filter_lacks'] == 'zzz'
          and filefilter.values()['filter_text_regex'] and filefilter.active(), filefilter.values())
    app.processEvents()
    p = filefilter.FilterPopup(w)
    p.openUnder(w.filterBtn)
    p._reset()
    check('azzerati', not filefilter.active() and not filefilter.values()['filter_text_regex'])

    print('Regex helper:')
    g = regexGui.RegexGui(w, r'\w+', '')
    menu = next(b for b in g.findChildren(QtWidgets.QPushButton) if b.menu()).menu()
    for k in (2, 0):
        menu.actions()[k].trigger()
    g.text.setPlainText('ab cd')
    g._update()
    check('Inserisci', g.replace.text() == r'\U\1' and g.result.toPlainText() == 'AB CD', g.replace.text())
    if shot:
        g.show()
        app.processEvents()
        g.grab().save(os.path.join(shot, 'helper.png'))
        menu.popup(QtCore.QPoint(0, 0))
        app.processEvents()
        menu.grab().save(os.path.join(shot, 'menu.png'))
        menu.close()
    for x in (g, dlg, dlg2, w):
        x.deleteLater()
    app.sendPostedEvents(None, QtCore.QEvent.DeferredDelete)


def main():
    shot = sys.argv[sys.argv.index('--shot') + 1] if '--shot' in sys.argv else None
    d = tempfile.mkdtemp(prefix='pysr_syntax_')
    try:
        syntax()
        conditions(d)
        window(d, shot)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    print('\nTUTTO OK' if OK else '\nCI SONO ERRORI')
    return 0 if OK else 1


if __name__ == '__main__':
    rc = main()
    sys.stdout.flush()
    os._exit(rc)
