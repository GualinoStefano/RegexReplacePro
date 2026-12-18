# -*- coding: utf-8 -*-
"""Test della cronologia delle sostituzioni (SrObjects/replacelog.py, gui/replacelogGui.py).

Uso:   python tests\\test_replacelog.py [--shot cartella]     --shot salva una schermata della finestra
Lavora su una cartella temporanea: ne' settings.dat ne' la cronologia vera vengono toccati.
"""
import os
import shutil
import stat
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
S.settings.update({'backup_dir': '', 'processes': 1, 'filter_days': 0, 'filter_min_mb': 0, 'filter_max_mb': 0,
                   'filter_gitignore': False, 'replace_review': False, 'undo_keep': 20, 'undo_max_mb': 1024,
                   'exclude': []})

import apppaths  # noqa: E402
import sr  # noqa: E402
from gui import replacelogGui, settingsGui  # noqa: E402
from SrObjects import replacelog  # noqa: E402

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


def make(base, paths, text, **info):
    """Una sostituzione finta: copia i file, poi ci scrive text."""
    r = replacelog.create(dict({'find': 'x', 'replace': 'y'}, **info), base)
    for p in paths:
        r.add(p)
        put(p, text)
    r.finish()
    return r


def storage(d):
    print('Archivio:')
    base = os.path.join(d, 'log')
    a, b = os.path.join(d, 'a.txt'), os.path.join(d, 'perché.txt')
    put(a, 'a0'), put(b, 'b0')
    r = make(base, [a, b], 'new 1')
    got = replacelog.load(base)
    check('riletta dal disco', len(got) == 1 and got[0].count == 2 and got[0].size == 4 and not got[0].changed(), got)
    check('non e\' temporanea', not r.temporary)
    make(base, [a], 'new 22')
    got = replacelog.load(base)
    check('la piu\' recente prima', [x.count for x in got] == [1, 2])
    check('sostituito di nuovo = modificato dopo', got[1].changed() == [a], got[1].changed())
    done, errors = got[0].restore()
    check('ripristinata l\'ultima', (done, errors) == (1, []) and get(a) == 'new 1' and not got[0].exists())
    old = replacelog.load(base)[0]
    check('... e la precedente torna pulita', old.changed() == [], old.changed())

    put(a, 'a mano dopo')
    check('modifica successiva vista', old.changed() == [a])
    done, errors = old.restore(skip=old.changed())
    check('solo i file non modificati', done == 1 and get(b) == 'b0' and get(a) == 'a mano dopo')
    left = replacelog.load(base)
    check('il file saltato resta in cronologia', len(left) == 1 and left[0].count == 1)
    os.remove(a)
    check('file cancellato visto', left[0].changed() == [a])
    left[0].restore()
    check('file cancellato ricreato, voce sparita', get(a) == 'a0' and replacelog.load(base) == [])
    check('nessun residuo su disco', os.listdir(base) == [], os.listdir(base))

    print('Casi difficili:')
    gone = os.path.join(d, 'gone')
    os.makedirs(gone)
    c = os.path.join(gone, 'c.txt')
    put(c, 'c0')
    r = make(base, [a, c], 'new')
    shutil.rmtree(gone)
    done, errors = replacelog.load(base)[0].restore()
    left = replacelog.load(base)
    check('cartella sparita: errore, copia conservata', done == 1 and len(errors) == 1 and get(a) == 'a0'
          and len(left) == 1 and get(left[0].copy(left[0].files()[0])) == 'c0', errors)
    left[0].delete()

    r = replacelog.create({'find': 'x'}, base)      # programma interrotto a meta': finish() mai chiamato
    r.add(a)
    put(a, 'half')
    r._journal.write('{"p": "troncata')
    r._journal.close()
    r._journal = None
    crashed = replacelog.load(base)
    check('interrotta a meta\': c\'e\' lo stesso', len(crashed) == 1 and crashed[0].count == 1)
    replacelog.prune(0, base=base)
    check('... e non viene cancellata subito', len(replacelog.load(base)) == 1)
    crashed[0].restore()
    check('... e si ripristina', get(a) == 'a0')

    r = replacelog.create({}, base)
    r.add(a)
    r.finish()                                       # copia fatta, ma scrittura non riuscita
    check('file mai modificato: non in elenco', r.count == 0 and replacelog.load(base) == [])
    r.delete()

    os.chmod(a, stat.S_IREAD)
    r = replacelog.create({}, base)
    r.add(a)
    os.chmod(a, stat.S_IWRITE | stat.S_IREAD)
    r.delete()
    check('copia in sola lettura cancellata', os.listdir(base) == [], os.listdir(base))

    blocked = os.path.join(d, 'file')
    put(blocked, '')
    r = replacelog.create({}, os.path.join(blocked, 'x'))
    check('cartella non scrivibile: temporanea', r.temporary and os.path.isdir(r.dir))
    r.delete()
    check('... cancellata', not os.path.exists(r.dir))

    print('Limiti:')
    for i in range(5):
        put(a, 'x' * 100)
        make(base, [a], 'z%d' % i, find=str(i))
        time.sleep(0.02)
    replacelog.prune(3, base=base)
    check('restano le ultime 3', [x.info['find'] for x in replacelog.load(base)] == ['4', '3', '2'])
    replacelog.prune(3, 250, base)
    check('limite di spazio', [x.info['find'] for x in replacelog.load(base)] == ['4', '3'])
    replacelog.prune(3, 10, base)
    check('l\'ultima resta comunque', [x.info['find'] for x in replacelog.load(base)] == ['4'])
    replacelog.prune(0, base=base)
    check('0 = nessuna', replacelog.load(base) == [])


def paths():
    print('Cartelle:')
    env = {'ProgramFiles': r'C:\Program Files', 'APPDATA': r'C:\U\Roaming', 'LOCALAPPDATA': r'C:\U\Local'}
    if sys.platform == 'win32':
        check('installato: dati locali', apppaths.history_dir(r'C:\Program Files\X', 'win32', env, r'C:\U')
              == r'C:\U\Local\RegexReplacePro\replace_history')
        check('portatile: accanto al programma', apppaths.history_dir(r'D:\rrp', 'win32', env, r'C:\U')
              == r'D:\rrp\replace_history')
    check('Linux', apppaths.history_dir('/opt/x', 'linux', {}, '/home/u')
          == os.path.join('/home/u', '.local', 'share', 'RegexReplacePro', 'replace_history'))


def wait(app, cond, timeout=30):
    end = time.time() + timeout
    while not cond() and time.time() < end:
        app.processEvents()
        time.sleep(0.01)
    return cond()


def answer(app, button, texts):
    """Risponde alla prossima QMessageBox: 'yes' o il testo di un pulsante."""
    def tick():
        box = next((w for w in app.topLevelWidgets() if isinstance(w, QtWidgets.QMessageBox) and w.isVisible()), None)
        if box is None:
            QtCore.QTimer.singleShot(20, tick)
            return
        texts.append(box.text() + '\n' + box.informativeText())
        btn = box.button(QtWidgets.QMessageBox.Yes) if button == 'yes' else \
            next(b for b in box.buttons() if b.text() == button)
        btn.click()
    QtCore.QTimer.singleShot(20, tick)


def replace_all(app, w, find, rep):
    w.searchInput.setEditText(find)
    w.replaceInput.setEditText(rep)
    w._done = None
    w.search(do_replace=True)
    return wait(app, lambda: w._done is not None and not w.srworking)


def window(app, d, shot):
    print('Finestra:')
    work = os.path.join(d, 'work')
    os.makedirs(work)
    replacelog.BASE = os.path.join(work, 'replace_history')    # dentro la cartella in cui si cerca
    a, b = os.path.join(work, 'a.txt'), os.path.join(work, 'b.txt')
    put(a, 'foo a'), put(b, 'foo b')

    def new_window():
        w = sr.MainWindow()
        w.pathInput.setText(work)
        w.maskInput.setEditText('*')
        w.opt['regularExpression'].setChecked(False)
        w.opt['subFolders'].setChecked(True)
        return w
    w = new_window()
    check('niente da annullare', w._undo is None and not w.undoAct.isEnabled())
    replace_all(app, w, 'foo', 'bar')
    replace_all(app, w, 'bar a', 'third a')
    check('due sostituzioni in cronologia', [r.count for r in replacelog.load()] == [1, 2])
    check('la cronologia non viene cercata ne\' modificata', w._done['inspected'] == 2, w._done)
    w.close()
    app.processEvents()

    w = new_window()                     # come riaprire il programma
    check('dopo la chiusura si puo\' annullare', w.undoAct.isEnabled() and w._undo.count == 1)
    dlg = w.open_replace_log()
    check('elenco', dlg.list.count() == 2 and '“bar a”  →  “third a”' in dlg.list.item(0).text(), dlg.list.item(0).text())
    dlg.list.setCurrentRow(1)
    check('file modificati dopo segnalati', [dlg.fileList.item(i).text().endswith('changed afterwards')
                                             for i in range(2)].count(True) == 1)
    if shot:
        app.processEvents()
        dlg.grab().save(os.path.join(shot, 'replacelog.png'))
    texts = []
    answer(app, 'Only the unchanged files', texts)
    dlg._restore()
    check('avviso e ripristino parziale', '1 of these files' in texts[0] and (get(a), get(b)) == ('third a', 'foo b'), texts)
    dlg.list.setCurrentRow(0)
    answer(app, 'yes', texts)
    dlg._restore()
    check('ripristino dal pulsante', get(a) == 'bar a' and dlg.list.count() == 1)
    check('... il programma passa alla precedente', w._undo is not None and w._undo.exists())
    dlg.close()
    app.processEvents()
    answer(app, 'yes', texts)
    w.undo_last_replace()
    check('Ctrl+Z', get(a) == 'foo a' and w._undo is None and not w.undoAct.isEnabled())
    check('cronologia vuota', replacelog.load() == [])

    print('Cancellazione:')
    replace_all(app, w, 'foo', 'bar')
    dlg = w.open_replace_log()
    answer(app, 'yes', texts)
    dlg._clear()
    check('cronologia cancellata, file intatti', dlg.list.count() == 0 and get(a) == 'bar a'
          and not w.undoAct.isEnabled() and not dlg.restoreBtn.isEnabled())
    dlg.close()

    print('Spenta (0):')
    S.settings['undo_keep'] = 0
    replace_all(app, w, 'bar', 'foo')
    temp = w._undo
    check('solo temporanea', temp is not None and temp.temporary and replacelog.load() == [])
    w.close()
    check('cancellata alla chiusura', not os.path.exists(temp.dir))
    S.settings['undo_keep'] = 20

    s = settingsGui.SettingsGui(None)
    s.undoSpin.setValue(7)
    s._commit_forms()
    check('impostazione', s.data['undo_keep'] == 7)
    if shot:
        s.show()
        app.processEvents()
        s.grab().save(os.path.join(shot, 'settings.png'))
    s._stop_previews()
    for x in (s, w):                     # finestre distrutte prima di os._exit: altrimenti Qt si blocca in uscita
        x.deleteLater()
    app.sendPostedEvents(None, QtCore.QEvent.DeferredDelete)


def main():
    shot = sys.argv[sys.argv.index('--shot') + 1] if '--shot' in sys.argv else None
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    app.setQuitOnLastWindowClosed(False)
    if shot:
        import theme
        theme.apply(app, 'cobalt')
    d = tempfile.mkdtemp(prefix='pysr_log_')
    real = replacelog.BASE
    try:
        storage(d)
        paths()
        window(app, d, shot)
    finally:
        replacelog.BASE = real
        shutil.rmtree(d, ignore_errors=True)
    print('\nTUTTO OK' if OK else '\nCI SONO ERRORI')
    return 0 if OK else 1


if __name__ == '__main__':
    rc = main()
    sys.stdout.flush()
    os._exit(rc)
