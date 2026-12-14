# -*- coding: utf-8 -*-
"""Prove di: sostituzione dei soli match spuntati, piu' sostituzioni insieme, .gitignore.

    python tests/test_features.py
"""
import atexit
import os
import pickle
import random
import shutil
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PySide6 import QtCore  # noqa: E402

import globals as G  # noqa: E402
from SrObjects import gitignore, grabber, mpworker, multireplace, srcore  # noqa: E402

OK = True


def check(name, cond, extra=''):
    global OK
    OK &= bool(cond)
    print(('  OK   ' if cond else '  FAIL ') + name + (('  ' + ascii(extra)) if extra and not cond else ''))


class _Parent(QtCore.QObject):
    srworking = True


def core(parent, files, search='', replace='', do=False, regex=False, icase=False, multi=None, sel=None, workers=1):
    c = srcore.SrCore(parent, search, replace, '*', do, icase, False, regex, False, False, False, True)
    c.backup_dir, c.multi, c.selection, c.workers = '', multi, sel, workers
    errors = []
    c.error.connect(lambda t: errors.append(t[0]))
    c.setFiles(files)
    c.run()
    if c.undo_dir:
        atexit.register(shutil.rmtree, c.undo_dir, True)
    return c, {(r['path'], r['sub']): r for r in c.takeResults()}, errors


def picked(parent, d):
    print('Solo i match spuntati:')
    p = os.path.join(d, 'a.txt')

    def put(data):
        with open(p, 'wb') as f:
            f.write(data)

    def get():
        with open(p, 'rb') as f:
            return f.read()
    src = 'uno à uno\r\nuno due uno\r\n'
    put(src.encode('cp1252'))
    _, found, _ = core(parent, [p], 'uno')
    old = found[(p, '')]
    c, res, _ = core(parent, [p], 'uno', 'X', True, sel={(p, ''): (frozenset({1, 2}), old)})
    check('1° e 4° si\', 2° e 3° no', get() == 'X à uno\r\nuno due X\r\n'.encode('cp1252'), get())
    check('conteggio dei soli sostituiti', c.match_total == 2 and len(res[(p, '')]['matches']) == 2)
    srcore.restore_undo(c.undo)
    check('Annulla', get() == src.encode('cp1252'))
    put(('zero\r\n' + src).encode('cp1252'))
    before = get()
    c, res, _ = core(parent, [p], 'uno', 'X', True, sel={(p, ''): (frozenset({1}), old)})
    check('file cambiato dopo la ricerca: non toccato', get() == before and not c.undo
          and any(r['error'] for r in res.values()))
    put(b'a1 b2 c3')
    _, found, _ = core(parent, [p], r'(\w)(\d)', regex=True)
    core(parent, [p], r'(\w)(\d)', r'\3\2', True, True, sel={(p, ''): (frozenset({1}), found[(p, '')])})
    check('gruppi della regex', get() == b'1a b2 3c', get())
    put(b'n ' * 7000)
    _, found, _ = core(parent, [p], 'n')
    r = found[(p, '')]
    shown = len(r['matches'])
    core(parent, [p], 'n', 'Y', True, sel={(p, ''): (frozenset({0, -1}), r)})
    check('match oltre la lista (%d) esclusi' % shown, r['more'] and get() ==
          b'n ' + b'Y ' * (shown - 1) + b'n ' * (7000 - shown))
    put(b'n ' * 7000)
    core(parent, [p], 'n', 'Y', True, sel={(p, ''): (frozenset({0}), r)})
    check('... o inclusi', get() == b'n ' + b'Y ' * 6999)

    z = os.path.join(d, 'arc.zip')
    with zipfile.ZipFile(z, 'w') as f:
        for n in ('1.txt', '2.txt', '3.txt'):
            f.writestr(n, 'uno uno')
    _, found, _ = core(parent, [z], 'uno')
    core(parent, [z], 'uno', 'X', True, sel={(z, '1.txt'): (frozenset(), found[(z, '1.txt')]),
                                             (z, '2.txt'): (frozenset({0}), found[(z, '2.txt')])})
    with zipfile.ZipFile(z) as f:
        got = [f.read(n) for n in ('1.txt', '2.txt', '3.txt')]
    check('zip: un file intero, uno a meta\', uno escluso', got == [b'X X', b'uno X', b'uno uno'], got)
    put(b'uno')
    _, _, err = core(parent, [p], 'uno', r'\9', True, True)
    check('gruppo inesistente: errore, file intatto', err and get() == b'uno')


def rule(find, replace='', **k):
    return dict({'find': find, 'replace': replace}, **k)


def many(parent, d):
    print('Piu\' sostituzioni insieme:')
    M = multireplace.MultiRegex

    def sub(rules, text):
        m = M(rules)
        return m.subn(m.replacement, text)[0]
    check('scambio A<->B', sub([rule('cane', 'gatto'), rule('gatto', 'cane')], 'cane gatto cane') == 'gatto cane gatto')
    check('vince la piu\' lunga', sub([rule('cat', '1'), rule('category', '2')], 'cat category') == '1 2')
    check('opzioni riga per riga', sub([rule('A', 'x', icase=True), rule('b', 'y'), rule('c', 'z', word=True),
                                       rule(r'(\d)(\d)', r'\3\2', regex=True)], 'aA bB c cc 12') == 'xx yB z cc 21')
    check('sostituzione letterale', sub([rule('a', r'\1\n')], 'a') == r'\1\n')
    check('\\b guarda il testo prima', sub([rule('ab', '-'), rule(r'\bc', '!', regex=True)], 'abc c') == '-c !')
    for rules, idx, rep in (([rule('a'), rule('(', regex=True)], 1, False), ([rule('a', r'\7', regex=True)], 0, True)):
        try:
            M(rules)
            check('riga non valida', False)
        except multireplace.RuleError as e:
            check('riga non valida segnalata', (e.args[0], e.args[2]) == (idx, rep))
    # confronto con un calcolo semplice, posizione per posizione
    rnd, same = random.Random(5), True
    for _ in range(400):
        words = [''.join(rnd.choice('ab') for _ in range(rnd.randint(1, 3))) for _ in range(rnd.randint(1, 4))]
        text = ''.join(rnd.choice('abc') for _ in range(30))
        want, i = [], 0
        while i < len(text):
            hit = max((w for w in words if text.startswith(w, i)), key=len, default=None)
            if hit:
                want.append((i, i + len(hit)))
            i += len(hit) if hit else 1
        m = M([rule(w) for w in words])
        same &= [x.span() for x in m.finditer(text)] == want
    check('400 casi a sorte uguali al calcolo semplice', same)
    m = pickle.loads(pickle.dumps(M([rule('uno', '1'), rule('due', '2')])))
    check('passa ai processi', [x.group() for x in m.finditer('due uno')] == ['due', 'uno'])
    files = []
    for i in range(40):
        files.append(os.path.join(d, 'm%02d.txt' % i))
        with open(files[-1], 'w') as f:
            f.write('uno due\ntre\n')
    old, srcore.POOL_MIN_FILES = srcore.POOL_MIN_FILES, 1
    c, res, _ = core(parent, files, multi=M([rule('due', '2'), rule('uno', '1')]), workers=2)
    srcore.POOL_MIN_FILES = old
    mpworker.shutdown_pool()
    check('ricerca su piu\' processi', c.used_pool and c.match_total == 80)
    core(parent, files[:1], multi=M([rule('due', '2'), rule('uno', '1')]), do=True,
         sel={(files[0], ''): (frozenset({0}), res[(files[0], '')])})
    with open(files[0]) as f:
        check('anche con match esclusi', f.read() == 'uno 2\ntre\n')


TREE = ('a.txt', 'b.log', 'keep.log', 'build/x.txt', 'build/keep.txt', 'src/build/y.txt', 'src/b.log', 'src/keep.log',
        'src/a.c', 'src/deep/er/z.tmp', 'src/deep/er/z.txt', 'doc/a.txt', 'doc/sub/a.txt', 'doc/sub/b.pdf', 'logs/1/a.x',
        'logs/1/debug.x', 'a b.txt', 'sp .txt', '#hash', '!bang', 'f1.q', 'f2.q', 'fa.q', 'x/y/z/w.txt', 'x/w.txt',
        'Upper.TXT', 'nested/only/in.txt', 'nested/only/out.txt', 'foo/bar/1', 'foo/bar/2', 'foo/baz/1', 'v/file', 'v/w/file')
IGNORES = {
    '': '# commento\n*.log\n!keep.log\nbuild/\n/doc/*.txt\n\\#hash\n\\!bang\nf[0-9].q\nx/**/w.txt\na\\ b.txt   \n'
        'upper.txt\nfoo/bar/**\n/v/file\nlogs/**/debug.x\n[\n',
    'src': '!b.log\n*.tmp\n/a.c\n',
    'nested/only': '*\n!in.txt\n!.gitignore\n',
}


def ignore(parent, d):
    print('.gitignore:')
    root = os.path.join(d, 'repo')
    for rel in TREE:
        p = os.path.join(root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w').close()
    for rel, text in IGNORES.items():
        with open(os.path.join(root, rel, '.gitignore'), 'w', newline='\n') as f:
            f.write(text)

    def scan(path, on=True):
        g = grabber.Grabber(parent, path, '*', True, False, gitignore=on)
        g.run()
        return {os.path.relpath(p, path).replace(os.sep, '/') for p in g.getFileList()}

    def git(path, *args):
        return subprocess.run(['git', '-c', 'core.excludesFile=', '-c', 'core.quotepath=off', '-C', path] + list(args),
                              capture_output=True, text=True, check=True).stdout
    check('spento: tutti i file', len(scan(root, False)) == len(TREE) + 3)
    if shutil.which('git') is None:
        print('  (git non installato: confronto saltato)')
        return
    git(root, 'init', '-q')
    with open(os.path.join(root, '.git', 'info', 'exclude'), 'w') as f:
        f.write('fa.q\n')

    def truth(path):
        return set(git(path, 'ls-files', '--others', '--exclude-standard').splitlines())
    for sub in ('', 'src', 'src/deep', 'nested', 'x'):
        path = os.path.join(root, sub) if sub else root
        want, got = truth(path), scan(path)
        check('come git da /%s (%d file)' % (sub, len(want)), got == want, sorted(got ^ want))
    # righe a sorte, confrontate con git check-ignore
    rnd, bad, n = random.Random(3), [], 0
    bits = ['a', 'b', 'src', 'doc', '*', '**', '?', 'x', '*.txt', 'w.txt', '[a-d]', '[!a]', 'sub', 'er', 'deep', '.', 'build']
    for _ in range(60):
        lines = []
        for _ in range(rnd.randint(1, 4)):
            line = '/'.join(rnd.choice(bits) + (rnd.choice(bits) if rnd.random() < .2 else '') for _ in range(rnd.randint(1, 3)))
            lines.append(('!' if rnd.random() < .2 else '') + ('/' if rnd.random() < .2 else '') + line
                         + ('/' if rnd.random() < .25 else ''))
        with open(os.path.join(root, '.gitignore'), 'w', newline='\n') as f:
            f.write('\n'.join(lines) + '\n')
        n += 1
        if scan(root) != truth(root):
            bad.append((lines, sorted(scan(root) ^ truth(root))[:6]))
    check('%d .gitignore a sorte come git' % n, not bad, bad[:4])


def region(parent, d):
    """Tratto di righe modificato nell'editor della lista: il resto del testo non cambia mai."""
    from SrObjects import textregion as tr
    rnd, bad = random.Random(7), []
    for _ in range(4000):
        text = ''.join(rnd.choice(['a', 'b', 'a b', '']) + rnd.choice(['\n', '\r\n', '\r', '\u2029'])
                       for _ in range(rnd.randrange(12))) + rnd.choice(['', 'fine'])
        pos, count = rnd.randrange(len(text) + 1), rnd.randrange(4)
        a, b, first, row = tr.around(text, pos, count=count)
        part = text[a:b]
        lines = tr.show(part).split('\n')
        allines = tr.show(text).split('\n')
        if not (tr.rebuild(part, tr.show(part)) == part and len(lines) <= 2 * count + 1
                and lines == allines[first - 1:first - 1 + len(lines)] and 0 <= row < len(lines)
                and len(tr.show(text[:a]).split('\n')) == first):
            bad.append((text, pos, count, part))
        # una riga cambiata, aggiunta o tolta: le altre tengono il loro fine riga
        k, new = rnd.randrange(len(lines)), list(lines)
        kind = rnd.randrange(3)
        if kind == 0:
            new[k] = 'NUOVA'
        elif kind == 1:
            new.insert(k, 'NUOVA')
        elif len(new) > 1:
            del new[k]
        out = tr.rebuild(part, '\n'.join(new))
        if tr.show(out) != '\n'.join(new) or (kind == 0 and tr.EOL.findall(out) != tr.EOL.findall(part)):
            bad.append((part, new, out))
    check('4000 tratti modificati', not bad, bad[:2])


def paths(parent, d):
    """Dove vanno le impostazioni: portatile accanto al programma, installato nei dati dell'utente."""
    import apppaths
    env = {'ProgramFiles': r'C:\Program Files', 'ProgramFiles(x86)': r'C:\Program Files (x86)',
           'APPDATA': r'C:\Users\u\AppData\Roaming'}
    dd = lambda exe: apppaths.data_dir(exe, 'win32', env, r'C:\Users\u')
    check('Windows installato', dd(r'C:\Program Files\Regex Discover And Replace') == r'C:\Users\u\AppData\Roaming\RegexReplacePro')
    check('Windows installato (x86)', dd(r'C:\Program Files (x86)\RDR').endswith('RegexReplacePro'))
    check('Windows portatile', dd(r'C:\HG\PYSR_V3\build\exe') == r'C:\HG\PYSR_V3\build\exe')
    check('nome simile non e\' Programmi', dd(r'C:\Program Files Old\x') == r'C:\Program Files Old\x')
    mark = os.path.join(d, 'inst')
    os.makedirs(mark)
    check('installato per un solo utente', dd(mark) == mark)
    open(os.path.join(mark, apppaths.INSTALLED_MARK), 'w').close()
    check('... con il segnaposto dell\'installer', dd(mark).endswith('RegexReplacePro') and dd(mark) != mark)
    check('Linux', apppaths.data_dir('/opt/x', 'linux', {}, '/home/u') == os.path.join('/home/u', '.config', 'RegexReplacePro'))
    # impostazioni della versione col vecchio nome: spostate nella cartella nuova, mai sovrascritte
    old = os.path.join(d, apppaths.OLD_NAME); new = os.path.join(d, apppaths.NAME)
    os.makedirs(old)
    open(os.path.join(old, 'settings.dat'), 'w').write('vecchie')
    check('vecchie impostazioni spostate', apppaths.migrate_old_data(new) and not os.path.exists(old)
          and open(os.path.join(new, 'settings.dat')).read() == 'vecchie')
    os.makedirs(old)
    open(os.path.join(old, 'settings.dat'), 'w').write('altre')
    check('... ma non sopra quelle nuove', not apppaths.migrate_old_data(new)
          and open(os.path.join(new, 'settings.dat')).read() == 'vecchie')
    check('... e mai nella versione portatile', not apppaths.migrate_old_data(os.path.join(d, 'build')))


def after(parent, d):
    print('Dopo la sostituzione (posizioni del testo nuovo):')
    import textcodec
    p = os.path.join(d, 'u.js')
    src = 'import { getUserName } from "x";\r\nà = getUserEmail(id) + getUserName(1);\r\n'
    with open(p, 'wb') as f:
        f.write(src.encode('cp1252'))

    def text():
        with open(p, 'rb') as f:
            return textcodec.decode_bytes(f.read(), False, ['cp1252'])[0]

    def spans_ok(r, want):
        new, a = text(), r.get('after')
        got = [new[a[2 * i]:a[2 * i + 1]] for i in range(len(a) // 2)] if a else []
        return got == want and r.get('after_sig') == textcodec.text_signature(new), got

    c, res, _ = core(parent, [p], r'getUser(\w+)', r'fetchUser\2', True, True)
    ok, got = spans_ok(res[(p, '')], ['fetchUserName', 'fetchUserEmail', 'fetchUserName'])
    check('regex: testo nuovo nelle posizioni registrate', ok, got)
    srcore.restore_undo(c.undo)
    c, res, _ = core(parent, [p], 'getUser', 'u', True)
    ok, got = spans_ok(res[(p, '')], ['u', 'u', 'u'])
    check('sostituzione piu\' corta', ok, got)
    srcore.restore_undo(c.undo)
    _, found, _ = core(parent, [p], 'getUser')
    c, res, _ = core(parent, [p], 'getUser', 'loadTheUser', True, sel={(p, ''): (frozenset({1}), found[(p, '')])})
    ok, got = spans_ok(res[(p, '')], ['loadTheUser', 'loadTheUser'])
    check('solo spuntati: posizioni dei soli sostituiti', ok and 'getUserEmail' in text(), got)
    srcore.restore_undo(c.undo)
    _, res, _ = core(parent, [p], 'getUser')
    check('sola ricerca: niente posizioni "dopo"', 'after' not in res[(p, '')])


def main():
    QtCore.QCoreApplication.instance() or QtCore.QCoreApplication([])
    parent = _Parent()
    for part in (picked, after, many, ignore, region, paths):
        d = tempfile.mkdtemp(prefix='pysr_feat_')
        try:
            part(parent, d)
        finally:
            shutil.rmtree(d, ignore_errors=True)
    print('\nTUTTO OK' if OK else '\nCI SONO ERRORI')
    return 0 if OK else 1


if __name__ == '__main__':
    sys.exit(main())
