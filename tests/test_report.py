# -*- coding: utf-8 -*-
"""Report (xlsx, html, csv, json, txt) e riga di comando (rdr.py).   py tests/test_report.py"""
import csv
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import i18n  # noqa: E402
from SrObjects import mpworker, report  # noqa: E402

i18n.load('en')
bad = 0
RDR = os.environ.get('RDR')          # per provare l'eseguibile: RDR=...\rdr.exe
CMD = [RDR] if RDR else [sys.executable, os.path.join(ROOT, 'rdr.py')]


def check(name, ok, extra=''):
    global bad
    if not ok:
        bad += 1
    print('%s  %s %s' % ('ok ' if ok else 'NO ', name, '' if ok else extra))


def rdr(*args, cwd=None):
    p = subprocess.run(CMD + list(args), cwd=cwd, capture_output=True, timeout=120)
    return p.returncode, p.stdout.decode('utf-8').replace('\r\n', '\n'), p.stderr.decode('utf-8').replace('\r\n', '\n')


def put(folder, name, text, enc='utf-8'):
    path = os.path.join(folder, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(text.encode(enc))
    return path


def get(path):
    with open(path, 'rb') as f:
        return f.read()


NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


def sheet(path, n):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        for name in z.namelist():
            ET.fromstring(z.read(name))
        root = ET.fromstring(z.read('xl/worksheets/sheet%d.xml' % n))
    rows = []
    for row in root.iterfind('.//m:row', NS):
        cells = []
        for c in row:
            v = c.find('m:v', NS)
            cells.append(int(v.text) if v is not None else ''.join(t.text or '' for t in c.iterfind('.//m:t', NS)))
        rows.append(cells)
    return rows


class Page(HTMLParser):
    VOID = ('meta', 'br')

    def __init__(self, text):
        super().__init__()
        self.stack, self.marks, self.tags, self.ok = [], [], [], True
        self.feed(text)
        self.ok = self.ok and not self.stack

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        if tag not in self.VOID:
            self.stack.append(tag)
            if tag == 'mark':
                self.marks.append('')

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            self.ok = False

    def handle_data(self, data):
        if self.stack and self.stack[-1] == 'mark':
            self.marks[-1] += data


_dat = os.path.join(os.path.dirname(RDR) if RDR else ROOT, 'settings.dat')
dat_before = get(_dat) if os.path.exists(_dat) else None
tmp = tempfile.mkdtemp(prefix='rdr_test_')
try:
    # ------------------------------------------------------------ report
    nasty = [(1, 1, '', '=1+1', ' <b>&"x"'), (2, 5, 'a  ', '<script>', ' _x0041_ \x01\ud800'), (3, 1, '', '', 'vuoto'),
             (4, 1, 'è 😀 ', '日本', ' ;,"q"')]
    results = [mpworker.make_result('C:\\x & y\\a<1>.txt', '', 4, 'utf-8', nasty),
               mpworker.make_result('C:\\z.zip', 'in/b.txt', 9, 'cp1252', [(7, 2, 'p', 'Q', 'r')]),
               mpworker.error_result('C:\\no.txt', 'Permission denied')]
    info = {'search': ['=cerca'], 'folder': 'C:\\x & y'}
    out = {}
    for ext, _ in report.FORMATS:
        out[ext] = os.path.join(tmp, 'r.' + ext)
        report.write(out[ext], results, info, ';')
    rows = sheet(out['xlsx'], 1)
    check('xlsx: righe', len(rows) == 7 and all(len(r) == 7 for r in rows), rows)
    check('xlsx: il testo che inizia con = resta testo', rows[1][4] == '=1+1' and rows[1][2] == 1, rows[1])
    check('xlsx: caratteri vietati e _x0041_', rows[2][5] == 'a  <script> _x005F_x0041_ \ufffd\ufffd', rows[2])
    check('xlsx: emoji e giapponese', rows[4][5] == 'è 😀 日本 ;,"q"', rows[4])
    check('xlsx: match non elencati', '8' in rows[6][5], rows[6])
    check('xlsx: foglio dei file', sheet(out['xlsx'], 2)[2] == ['C:\\z.zip', 'in/b.txt', 9, 'cp1252'])
    check('xlsx: foglio errori', sheet(out['xlsx'], 4)[1][2] == 'Permission denied')
    page = Page(open(out['html'], encoding='utf-8').read())
    check('html: ben formato, niente codice dai file', page.ok and 'script' not in page.tags)
    check('html: match evidenziati', page.marks == ['=1+1', '<script>', '', '日本', 'Q'], page.marks)
    rows = list(csv.reader(io.StringIO(open(out['csv'], encoding='utf-8-sig', newline='').read()), delimiter=';'))
    check('csv: colonne', len(rows) == 8 and all(len(r) == 8 for r in rows), rows)
    check('csv: nessuna formula', rows[1][4] == "'=1+1" and rows[7][7] == 'Permission denied', rows)
    data = json.load(open(out['json'], encoding='utf-8'))
    check('json', data['total_matches'] == 13 and data['total_files'] == 2 and data['files'][0]['matches'][3]['match']
          == '日本' and data['errors'][0]['error'] == 'Permission denied', data)
    check('txt', 'C:\\z.zip!in/b.txt:7:2: pQr' in open(out['txt'], encoding='utf-8').read())
    for ext, _ in report.FORMATS:
        report.write(os.path.join(tmp, 'vuoto.' + ext), [], {'search': [], 'folder': ''})
    check('report vuoti', len(sheet(os.path.join(tmp, 'vuoto.xlsx'), 1)) == 1
          and json.load(open(os.path.join(tmp, 'vuoto.json'), encoding='utf-8'))['files'] == []
          and Page(open(os.path.join(tmp, 'vuoto.html'), encoding='utf-8').read()).ok)
    before = get(out['xlsx'])
    try:
        report.write(out['xlsx'], [{'path': 1}], info)
        check('report fallito: errore segnalato', False)
    except Exception:
        check('report fallito: il vecchio resta, nessun avanzo',
              get(out['xlsx']) == before and not os.path.exists(out['xlsx'] + '.tmp'))
    limits = dict(report.MAX_ROWS)
    report.MAX_ROWS.update(xlsx=3, html=3)
    report.write(os.path.join(tmp, 'lim.xlsx'), results, info)
    report.write(os.path.join(tmp, 'lim.html'), results, info)
    report.MAX_ROWS.update(limits)
    text = open(os.path.join(tmp, 'lim.html'), encoding='utf-8').read()
    check('limite di righe dichiarato', len(sheet(os.path.join(tmp, 'lim.xlsx'), 1)) == 4
          and len(Page(text).marks) == 3 and 'Only the first 3' in text)
    for code in sorted(i18n.CODES):           # i nomi dei fogli devono essere validi e diversi in ogni lingua
        i18n.load(code)
        p = os.path.join(tmp, 'l.xlsx')
        report.write(p, results, info)
        with zipfile.ZipFile(p) as z:
            names = [e.get('name') for e in ET.fromstring(z.read('xl/workbook.xml')).iterfind('.//m:sheet', NS)]
        if len({n.lower() for n in names}) != 4 or any(len(n) > 31 for n in names):
            check('nomi dei fogli ' + code, False, names)
    i18n.load('en')

    # ------------------------------------------------------------ riga di comando
    src = os.path.join(tmp, 'src')
    put(src, 'a.txt', 'uno due uno\r\ntre Uno\r\n')
    put(src, 'b.py', 'perché uno\n', 'cp1252')
    put(src, 'sub/c.txt', 'uno\n' * 1000)
    put(src, 'ign/d.txt', 'uno\n')
    put(src, '.gitignore', 'ign/\n')
    put(src, '-x.txt', 'trattino\n')
    with zipfile.ZipFile(os.path.join(src, 'z.zip'), 'w') as z:
        z.writestr('m.txt', 'uno nello zip')
    orig = {}
    for base, _, names in os.walk(src):
        for n in names:
            orig[os.path.join(base, n)] = get(os.path.join(base, n))

    def same(*but):
        return [p for p, d in orig.items() if get(p) != d and os.path.basename(p) not in but]

    rc, o, e = rdr('uno', src, '-i', '-c')
    check('conteggio', rc == 0 and 'a.txt:3\n' in o and 'c.txt:1000\n' in o and 'b.py:1\n' in o, (rc, o, e))
    rc, o, e = rdr('uno', src)
    check('tutte le righe, non solo 300', o.count('c.txt:') == 1000 and 'Uno' not in o.replace('uno', ''), (rc, e))
    check('cp1252 letto', 'perché uno' in o)
    check('niente trovato = 1', rdr('introvabile', src)[0] == 1)
    for args in (('uno', os.path.join(src, 'manca')), ('-E', '(', src), (), ('--saved', 'zzz'), ('uno', src, '--apply'),
                 ('uno', src, '--language', 'xx'), ('uno', src, '-o', os.path.join(src, 'manca', 'r.csv')),
                 ('uno', src, '--boh'), ('-E', '(u)no', src, '-r', '\\9', '--apply')):
        rc, o, e = rdr(*args, cwd=tmp)
        check('errore = 2: %s' % (args[1:],), rc == 2 and e and not o and 'Traceback' not in e, (rc, o, e))
    rc, o, e = rdr('uno', src, '-l', '--gitignore', '-m', '*.txt')
    check('--gitignore, -m, -l', len(o.split('\n')) == 3 and 'd.txt' not in o, o)
    rc, o, e = rdr('uno', src, '-l', '--no-subfolders', '--archives')
    check('--no-subfolders, --archives', 'c.txt' not in o and 'z.zip' in o, o)
    check('-x', 'c.txt' not in rdr('uno', src, '-l', '-x', 'sub')[1])
    check('-w', rdr('un', src, '-w')[0] == 1 and rdr('un', src)[0] == 0)
    rc, o, e = rdr('--', '-x', src, '-q')
    check('testo che inizia con -: --', 'Traceback' not in e)
    rc, o, e = rdr('trattino', '.', cwd=src)
    check('cartella corrente', rc == 0 and '-x.txt' in o, (o, e))
    rc, o, e = rdr('uno', 'a.txt', 'a.txt', '.\\a.txt' if os.name == 'nt' else './a.txt', '-c', cwd=src)
    check('lo stesso file una volta sola', o == 'a.txt:2\n', o)
    reps = [os.path.join(tmp, 'cli.' + x) for x in ('xlsx', 'html', 'csv', 'json', 'txt')]
    rc, o, e = rdr('uno', src, '-q', '--language', 'it', '--separator', '|', *sum((['-o', r] for r in reps), []))
    check('cinque report insieme', rc == 0 and not o and not e and all(os.path.isfile(r) for r in reps), (rc, o, e))
    i18n.load('it')
    line = i18n.tr('Line')
    i18n.load('en')
    check('report nella lingua chiesta', len(sheet(reps[0], 1)) == 1005 and sheet(reps[0], 1)[0][2] == line,
          sheet(reps[0], 1)[0])
    check('senza --apply non cambia nulla', rdr('uno', src, '-r', 'X')[0] == 0 and not same())
    saved = os.path.join(tmp, 'copie')
    rc, o, e = rdr('-E', '(u)(no)', src, '-r', '\\3\\2', '--apply', '--backup', saved, '-m', '*.txt;*.py')
    check('sostituzione', rc == 0 and get(os.path.join(src, 'a.txt')) == b'nou due nou\r\ntre Uno\r\n', (rc, e))
    check('codifica conservata', get(os.path.join(src, 'b.py')) == 'perché nou\n'.encode('cp1252'))
    check('file intero, non solo 300', get(os.path.join(src, 'sub', 'c.txt')) == b'nou\n' * 1000)
    check('zip non toccato senza --archives', not [p for p in same() if p.endswith('.zip')])
    copies = [get(os.path.join(b, n)) for b, _, ns in os.walk(saved) for n in ns]
    check('copie degli originali', orig[os.path.join(src, 'a.txt')] in copies and len(copies) == 4, len(copies))
    for p, d in orig.items():
        with open(p, 'wb') as f:
            f.write(d)
    rules = put(tmp, 'regole.csv', 'find,replace,regex,icase,word\nuno,due,0,0,1\ndue,uno,0,0,1\n')
    rc, o, e = rdr('--rules', rules, os.path.join(src, 'a.txt'), '--apply', '--no-backup')
    check('--rules scambia due parole', get(os.path.join(src, 'a.txt')) == b'due uno due\r\ntre Uno\r\n', (rc, e))
    check('gli altri file non cambiano', not same('a.txt'), same('a.txt'))
    broken = put(tmp, 'rotte.csv', 'find,replace,regex,icase,word\n(,x,1,0,0\n')
    rc, o, e = rdr('--rules', broken, src)
    check('regola sbagliata = 2', rc == 2 and 'Traceback' not in e, (rc, e))
    rc, o, e = rdr('uno', os.path.join(src, 'sub'), '-r', '', '--apply', '--no-backup', '-q')
    check('-r "" cancella', rc == 0 and get(os.path.join(src, 'sub', 'c.txt')) == b'\n' * 1000, (rc, e))
    # piu' processi: stesso risultato
    many = os.path.join(tmp, 'many')
    for i in range(900):
        put(many, 'd%d/f%d.txt' % (i % 9, i), 'riga\n' * 5 + 'ago %d ago\n' % i)
    rc, one, e = rdr('ago', many, '--processes', '1')
    rc2, more, e2 = rdr('ago', many, '--processes', '4')
    check('piu\' processi = stesso risultato, stesso ordine', rc == rc2 == 0 and one == more and one.count('\n') == 1800,
          (rc, rc2, e, e2))
    p = subprocess.Popen(CMD + ['ago', many], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    p.stdout.readline()
    p.stdout.close()
    err = p.stderr.read()
    p.wait(60)
    check('uscita chiusa a meta\' (| more)', b'Traceback' not in err and b'Exception' not in err, err)
    check('--list-saved', rdr('--list-saved')[0] == 0)
    check('settings.dat non scritto', (get(_dat) if os.path.exists(_dat) else None) == dat_before)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print('TUTTO OK' if not bad else '%d ERRORI' % bad)
sys.exit(bool(bad))
