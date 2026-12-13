# -*- coding: utf-8 -*-
"""Test automatici del motore di ricerca/sostituzione.

Uso:   python tests\\test_engine.py
Lavora su una cartella temporanea: non tocca i tuoi file ne' settings.dat.
"""
import io
import os
import shutil
import sys
import tarfile
import tempfile
import time
import zipfile

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
for _s in (sys.stdout, sys.stderr):
    if _s is not None and hasattr(_s, 'reconfigure'):
        _s.reconfigure(encoding='utf-8', errors='replace')

from PySide6 import QtCore  # noqa: E402

import textcodec  # noqa: E402
from SrObjects import grabber, mpworker, srcore  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import docsamples  # noqa: E402

FILES = {
    'utf8.txt': 'città perché\r\nriga due città\n'.encode('utf-8'),
    'bom.txt': '﻿città con BOM\n'.encode('utf-8'),
    'cp1252.txt': 'città in cp1252 – €\n'.encode('cp1252'),
    'utf16.txt': 'città in utf16\n'.encode('utf-16'),
    'sub/deep.txt': 'no match here\nancora città\n'.encode('utf-8'),
    'bin.txt': b'citt\xc3\xa0\x00\x01\x02',
    'other.log': 'città'.encode('utf-8'),
}


class _Parent(QtCore.QObject):
    srworking = True


def make_data(d):
    os.makedirs(os.path.join(d, 'sub'), exist_ok=True)
    for n, b in FILES.items():
        with open(os.path.join(d, n), 'wb') as f:
            f.write(b)
    with zipfile.ZipFile(os.path.join(d, 'arc.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('in/zipped.txt', 'zip città\n'.encode('utf-8'))
        z.writestr('in/keep.bin', b'\x00\x01')
        z.writestr('empty.txt', b'')
    with tarfile.open(os.path.join(d, 'arc.tar.gz'), 'w:gz') as t:
        data = 'tar città\n'.encode('utf-8')
        ti = tarfile.TarInfo('t/tarred.txt')
        ti.size = len(data)
        t.addfile(ti, io.BytesIO(data))


def run(parent, d, search, replace='', do_replace=False, regex=False, icase=False):
    g = grabber.Grabber(parent, d, '*.txt', True, True)
    g.run()
    c = srcore.SrCore(parent, search, replace, '*.txt', do_replace, icase, False, regex,
                      False, False, False, True)
    c.backup_dir = ''  # mai copiare i file di test nella tua cartella di backup
    errs = []
    c.error.connect(lambda t: errs.append(t))
    c.setFiles(g.getFileList())
    c.run()
    return c, c.takeResults(), errs


def check(name, cond):
    print(('  OK   ' if cond else '  FAIL ') + name)
    return bool(cond)


def main():
    QtCore.QCoreApplication.instance() or QtCore.QCoreApplication([])
    parent = _Parent()
    d = tempfile.mkdtemp(prefix='pysr_test_')
    ok = True
    try:
        make_data(d)
        rd = lambda n, enc: open(os.path.join(d, n), 'rb').read().decode(enc)
        raw = lambda n: open(os.path.join(d, n), 'rb').read()

        print('Ricerca:')
        c, res, errs = run(parent, d, 'città')
        ok &= check('nessun errore', not errs)
        ok &= check('trovati 7 file (binario e .log esclusi)', len(res) == 7)
        u = [r for r in res if r['path'].endswith('utf8.txt')][0]
        ok &= check('numeri di riga corretti', [m[0] for m in u['matches']] == [1, 2])
        ok &= check('colonna corretta', u['matches'][1][1] == 10)
        ok &= check('snippet (prima/match/dopo)', u['matches'][1][2:5] == ('riga due ', 'città', ''))
        ok &= check('codifica riportata', u['encoding'] == 'utf-8')

        print('Sostituzione:')
        c, res, errs = run(parent, d, 'città', 'CITTÀ_ñ', do_replace=True)
        ok &= check('7 file modificati', c.replaced_files == 7)
        ok &= check('UTF-8 + CRLF preservati', rd('utf8.txt', 'utf-8') == 'CITTÀ_ñ perché\r\nriga due CITTÀ_ñ\n')
        ok &= check('BOM preservato', raw('bom.txt').startswith(b'\xef\xbb\xbf'))
        ok &= check('UTF-16 preservato', rd('utf16.txt', 'utf-16') == 'CITTÀ_ñ in utf16\n')
        ok &= check('cp1252 preservato', rd('cp1252.txt', 'cp1252') == 'CITTÀ_ñ in cp1252 – €\n')
        ok &= check('binario intatto', raw('bin.txt') == FILES['bin.txt'])
        ok &= check('file fuori maschera intatto', raw('other.log') == FILES['other.log'])
        with zipfile.ZipFile(os.path.join(d, 'arc.zip')) as z:
            ok &= check('zip: membro sostituito', z.read('in/zipped.txt').decode() == 'zip CITTÀ_ñ\n')
            ok &= check('zip: altri membri conservati',
                        z.read('in/keep.bin') == b'\x00\x01' and 'empty.txt' in z.namelist())
        with tarfile.open(os.path.join(d, 'arc.tar.gz')) as t:
            ok &= check('tar.gz: membro sostituito',
                        t.extractfile('t/tarred.txt').read().decode() == 'tar CITTÀ_ñ\n')
        ok &= check('copie per Annulla create', len(c.undo) == 7)
        done, errs2 = srcore.restore_undo(c.undo)
        ok &= check('Annulla ripristina i file', done == 7 and not errs2
                    and rd('utf8.txt', 'utf-8') == FILES['utf8.txt'].decode('utf-8'))
        c, res, errs = run(parent, d, 'città', 'CITTÀ_ñ', do_replace=True)
        ok &= check('nessun file temporaneo rimasto',
                    not [f for f in os.listdir(d) if f.endswith('.regexsrtmp')])

        print('Regex:')
        run(parent, d, r'CITT(À)', r'x\1', do_replace=True, regex=True)
        ok &= check('\\1 = intero match', rd('utf16.txt', 'utf-16').startswith('xCITTÀ_ñ'))
        run(parent, d, 'xcittà', r'a\b-c', do_replace=True, icase=True)
        ok &= check('replace letterale + ignore case', rd('utf16.txt', 'utf-16').startswith(r'a\b-c_ñ'))
        ok &= check('regex non valida -> errore', run(parent, d, '(', '', regex=True)[2])

        print('Esclusione cartelle:')
        g = grabber.Grabber(parent, d, '*.txt', True, False, 'sub;.git')
        g.run()
        ok &= check('sottocartella esclusa', not [f for f in g.getFileList() if 'deep.txt' in f])

        print('Filtri per data e dimensione:')
        df = os.path.join(d, 'filtri')
        os.makedirs(df)
        now = time.time()
        for name, days, size in (('a.txt', 1, 10), ('b.txt', 1, 5000), ('c.txt', 60, 10), ('d.txt', 60, 5000)):
            with open(os.path.join(df, name), 'wb') as f:
                f.write(b'x' * size)
            os.utime(os.path.join(df, name), (now - days * 86400,) * 2)
        week = int((now - 7 * 86400) * 1e9)
        for limits, want in (((None, None, None), 'abcd'), ((week, None, None), 'ab'), ((None, 1000, None), 'bd'),
                             ((None, None, 1000), 'ac'), ((week, 1000, 9000), 'b')):
            g = grabber.Grabber(parent, df, '*.txt', True, False, limits=limits)
            g.run()
            ok &= check('filtro -> %s' % want, ''.join(sorted(os.path.basename(p)[0] for p in g.getFileList())) == want)

        print('Documenti Office/PDF:')
        dd = os.path.join(d, 'documenti')
        docsamples.make_all(dd)
        before = {f: open(os.path.join(dd, f), 'rb').read() for f in os.listdir(dd)}

        def run_docs(do_replace=False, office=True, pdf=True):
            g = grabber.Grabber(parent, dd, '*.txt', True, False, '', office, pdf)
            g.run()
            c = srcore.SrCore(parent, 'città', 'X', '*.txt', do_replace, False, False, False,
                              False, False, pdf, False)
            c.office, c.backup_dir, c.workers = office, '', 1
            c.setFiles(g.getFileList(), g.stats)
            c.run()
            return c, {os.path.basename(r['path']): r for r in c.takeResults()}

        c, res = run_docs()
        ok &= check('trovati tutti e 6 i formati', sorted(res) ==
                    ['foglio.ods', 'lettera.docx', 'manuale.pdf', 'slide.pptx', 'tabella.xlsx', 'testo.odt'])
        ok &= check('docx: corpo + intestazione', res.get('lettera.docx', {}).get('count') == 2)
        ok &= check('xlsx: foglio e cella indicati', any('Clienti!B1' in m[2] for m in res['tabella.xlsx']['matches']))
        ok &= check('pptx: numero di slide', res['slide.pptx']['matches'][0][2].startswith('Slide 2'))
        ok &= check('pdf: numero di pagina e accenti', res['manuale.pdf']['matches'][0][2] == 'p.2: Nel PDF: ')
        ok &= check('etichetta formato', res['tabella.xlsx']['encoding'] == 'XLSX')
        c, res = run_docs(office=False, pdf=False)
        ok &= check('opzioni spente -> documenti ignorati', not res)
        c, res = run_docs(do_replace=True)
        after = {f: open(os.path.join(dd, f), 'rb').read() for f in os.listdir(dd)}
        ok &= check('sostituzione: documenti MAI modificati', before == after and c.skipped_docs == 6)
        bad = os.path.join(dd, 'rotto.docx')
        open(bad, 'wb').write(b'non e uno zip')
        c, res = run_docs()
        ok &= check('documento rovinato -> errore, non crash', bool(res.get('rotto.docx', {}).get('error')))
        os.remove(bad)
        mpworker.get_pool(2).wait_ready(30)
        g = grabber.Grabber(parent, dd, '*.txt', True, False, '', True, True)
        g.run()
        c = srcore.SrCore(parent, 'città', '', '*.txt', False, False, False, False, False, False, True, False)
        c.office, c.workers = True, 2
        old_min, srcore.POOL_MIN_FILES = srcore.POOL_MIN_FILES, 1
        c.setFiles(g.getFileList(), g.stats)
        c.run()
        srcore.POOL_MIN_FILES = old_min
        ok &= check('documenti anche su piu\' processi', c.used_pool and c.found_in == 6)
        mpworker.shutdown_pool()

        print('Tetto ai risultati:')
        dm = os.path.join(d, 'molti')
        os.makedirs(dm)
        for i in range(30):
            with open(os.path.join(dm, 'f%02d.txt' % i), 'w', encoding='utf-8') as f:
                f.write('una città\n' * 500)          # 30 x 500 = 15.000 match
        g = grabber.Grabber(parent, dm, '*.txt', True, False)
        g.run()
        for procs in (1, 2):
            c = srcore.SrCore(parent, 'città', '', '*.txt', False, False, False, False,
                              False, False, False, False)
            c.max_total, c.workers = 1000, procs
            old_min, srcore.POOL_MIN_FILES = srcore.POOL_MIN_FILES, 1
            c.setFiles(g.getFileList(), g.stats)
            c.run()
            srcore.POOL_MIN_FILES = old_min
            res = c.takeResults()
            shown = sum(len(r['matches']) for r in res)
            label = 'piu\' processi' if procs > 1 else 'un processo'
            ok &= check('%s: totale esatto (15.000) anche oltre il tetto' % label,
                        c.match_total == 15000 and sum(r['count'] for r in res) == 15000)
            ok &= check('%s: righe conservate limitate (%d)' % (label, shown),
                        shown <= c.max_total + 300 * procs * 2 and c.truncated)
            ok &= check('%s: "more" coerente' % label,
                        all(r['count'] == len(r['matches']) + r['more'] for r in res))
        mpworker.shutdown_pool()

        print('Regex accelerate (scanner):')
        import globals as G
        from SrObjects import scanner
        sample = ('<?php\r\nfunction  pippo($a) { return $a@b; }\r\n\tclass Foo {}\n'
                  'x@y z@@w\nnew Bar(Bar) select SELECT todo\n' * 50) + 'fine@'
        same = True
        for pat, ic, dot in ((r'\bfunction\s+\w+', False, False), (r'\w+@\w+', False, False),
                             (r'\bclass\b', False, False), (r'\bselect\b', True, False),
                             (r'.{2}@.{2}', False, True), (r'(?<=\$)\w+', False, False),
                             (r'\bnew\s+(\w+)\(\2', False, False), (r'\w+$', False, False)):
            rx = G.Regex(ic, False, dot, True, False, pat, '').getRegex()
            same &= [m.span() for m in scanner.build(rx)(sample)] == [m.span() for m in rx.finditer(sample)]
        ok &= check('stessi match della ricerca normale (8 espressioni)', same)
        r = G.Regex(False, False, False, True, False, r'(?i)select', '')
        ok &= check('opzione (?i) all\'inizio accettata', not r.getErrorMessage()
                    and len(r.getRegex().findall('select SELECT')) == 2)

        for pat in (r'a)|(b', ')(', '(?a)x', '(', 'a{99999999999}'):
            ok &= check('espressione %s: errore, non un blocco' % pat,
                        G.Regex(False, False, False, True, False, pat, '').getErrorMessage())

        print('Codifiche:')
        cands = ['UTF-8', 'WINDOWS-1252', 'Big5', 'x-mac-cyrillic']
        for txt, enc in (('Questa è una frase, perché la città è bella. ' * 3, 'cp1252'),
                         ('Привет, как дела? Это тест кириллицы. ' * 3, 'cp1251'),
                         ('日本語のテキストです。' * 5, 'shift_jis'),
                         ('繁體中文測試文字' * 5, 'big5')):
            got, det = textcodec.decode_bytes(txt.encode(enc), True, cands)
            ok &= check('%s riconosciuto (%s)' % (enc, det), got == txt)

        print('Performance:')
        big = os.path.join(d, 'big.txt')
        with open(big, 'w', encoding='utf-8') as f:
            f.write('lorem ipsum città dolor\n' * 200000)
        c = srcore.SrCore(parent, 'città', '', '*.txt', False, False, False, False,
                          False, False, False, False)
        c.setFiles([big])
        t0 = time.perf_counter()
        c.run()
        dt = time.perf_counter() - t0
        ok &= check('200.000 match in %.2fs (< 3s)' % dt, dt < 3)
    finally:
        shutil.rmtree(d, ignore_errors=True)

    print('\nTUTTO OK' if ok else '\nCI SONO ERRORI')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
