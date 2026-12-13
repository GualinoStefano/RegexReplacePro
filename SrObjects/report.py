# -*- coding: utf-8 -*-
"""Report dei risultati: Excel (.xlsx), HTML, CSV, JSON e testo. Usato dalla finestra e da rdr.

    write(path, results, info)      il formato viene dall'estensione (sconosciuta = testo)

results: i dizionari del motore (mpworker.make_result). info: search = [testi cercati],
folder, replaced (vero se e' l'esito di una sostituzione). Nessuna libreria esterna: un .xlsx
e' uno zip di file XML. Il file si scrive accanto e si rinomina alla fine: se qualcosa va
storto, un report precedente resta com'era.
"""
import csv
import datetime
import json
import os
import pathlib
import re
import sys
import zipfile
from html import escape

import i18n
from i18n import tr

FORMATS = (('xlsx', 'Excel'), ('html', 'HTML'), ('csv', 'CSV'), ('json', 'JSON'), ('txt', None))
# oltre, Excel non ha altre righe e un browser non apre piu' la pagina: lo si dice nel report
MAX_ROWS = {'xlsx': 1048000, 'html': 100000}
MAX_CELL = 32000                # Excel: 32.767 caratteri per cella


def format_of(path):
    ext = os.path.splitext(path)[1].lower().lstrip('.')
    ext = 'html' if ext == 'htm' else ext
    return ext if ext in dict(FORMATS) else 'txt'


def list_separator():
    """Separatore che Excel si aspetta nei .csv su questo computer (';' con le impostazioni italiane)."""
    if sys.platform == 'win32':
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Control Panel\International') as k:
                sep = winreg.QueryValueEx(k, 'sList')[0]
            if len(sep) == 1 and sep not in '"\r\n':
                return sep
        except OSError:
            pass
    return ','


def where(r):
    return r['path'] + (('!' + r['sub']) if r['sub'] else '')


def match_line(r, m):
    return '%s:%s:%s: %s%s%s' % (where(r), m[0], m[1], m[2], m[3], m[4])


class _Summary:
    def __init__(self, results, info):
        self.files = [r for r in results if not r.get('error')]
        self.errors = [r for r in results if r.get('error')]
        self.matches = sum(r['count'] for r in self.files)
        # lo stesso file puo' comparire piu' volte (membri di un archivio): si contano i file veri
        self.file_count = len({r['path'] for r in self.files})
        self.search = list(info.get('search') or ())
        self.folder = info.get('folder') or ''
        self.replaced = bool(info.get('replaced'))
        self.date = datetime.datetime.now().replace(microsecond=0)

    def lines(self):
        """[(etichetta, valore)] per l'intestazione."""
        out = [(tr('Find'), s) for s in self.search[:50]]
        out += [(tr('In folder'), self.folder), (tr('Date'), self.date.isoformat(' ')),
                (tr('Matches'), tr('%s matches in %s files') % (self.matches, self.file_count))]
        if self.replaced:
            out.append((tr('Replace'), tr('Replaced in %s files') % self.file_count))
        if self.errors:
            out.append((tr('Error'), str(len(self.errors))))
        return out

    def rows(self, limit=None):
        """(risultato, match) per ogni riga; (risultato, None) = altri match non elencati."""
        n = 0
        for r in self.files:
            if limit is not None and n >= limit:
                return
            shown = 0
            for m in r['matches']:
                if limit is not None and n >= limit:
                    return
                n += 1
                shown += 1
                yield r, m
            if shown < r['count']:
                n += 1
                yield r, None


def _more(r):
    return tr('… %s more matches not shown') % (r['count'] - len(r['matches']))


# ---------------------------------------------------------------- testo, CSV, JSON
def _txt(f, s):
    for text in s.search:
        f.write('# search: %s\n' % text)
    f.write('# folder: %s\n\n' % s.folder)
    for r, m in s.rows():
        f.write((match_line(r, m) if m else '# %s: %s' % (where(r), _more(r))) + '\n')
    for r in s.errors:
        f.write('%s: ERROR %s\n' % (where(r), r['error']))


def _csv_cell(text):
    """Excel eseguirebbe come formula una cella che inizia cosi': il testo viene da file qualsiasi."""
    return "'" + text if text[:1] in ('=', '+', '-', '@', '\t', '\r') else text


def _csv(f, s, separator=None):
    w = csv.writer(f, delimiter=separator or list_separator())
    w.writerow([tr('File'), tr('File in the archive'), tr('Line'), tr('Column'), tr('Match'), tr('Text'),
                tr('Encoding'), tr('Error')])
    cell = _csv_cell
    for r, m in s.rows():
        head = [cell(r['path']), cell(r['sub'])]
        w.writerow(head + ([m[0], m[1], cell(m[3]), cell(m[2] + m[3] + m[4]), r['encoding'], ''] if m
                           else ['', '', '', _more(r), r['encoding'], '']))
    for r in s.errors:
        w.writerow([cell(r['path']), cell(r['sub']), '', '', '', '', '', r['error']])


def _json(f, s):
    """Nomi dei campi sempre in inglese: li legge un programma."""
    head = {'search': s.search, 'folder': s.folder, 'date': s.date.isoformat(), 'replaced': s.replaced,
            'total_files': s.file_count, 'total_matches': s.matches,
            'errors': [{'path': r['path'], 'member': r['sub'], 'error': r['error']} for r in s.errors]}
    f.write(json.dumps(head, ensure_ascii=False, indent=1)[:-2] + ',\n "files": [')
    for i, r in enumerate(s.files):
        f.write((',' if i else '') + '\n  ' + json.dumps({
            'path': r['path'], 'member': r['sub'], 'encoding': r['encoding'], 'count': r['count'],
            'matches': [{'line': m[0], 'column': m[1], 'before': m[2], 'match': m[3], 'after': m[4]}
                        for m in r['matches']]}, ensure_ascii=False))
    f.write('\n ]\n}\n')


# ---------------------------------------------------------------- HTML
_CSS = '''
:root{color-scheme:light dark;--bg:#f4f5f9;--card:#fff;--fg:#1a1c23;--mut:#5c6170;--line:#d9dce6;--hit:#ffd466;--acc:#2546c4}
@media(prefers-color-scheme:dark){:root{--bg:#17191f;--card:#20232b;--fg:#e6e8ee;--mut:#9aa0b0;--line:#343946;--hit:#7a5c0e;--acc:#8fa6ff}}
body{margin:0;padding:24px 16px;background:var(--bg);color:var(--fg);font:14px/1.5 "Segoe UI",system-ui,sans-serif}
main{max-width:1100px;margin:auto}h1{font-size:22px;margin:0 0 12px}h2{font-size:17px}
table.info td{padding:2px 0;padding-inline-end:16px;vertical-align:top;overflow-wrap:anywhere}
table.info td:first-child,.n,.e{color:var(--mut)}
details{background:var(--card);border:1px solid var(--line);border-radius:8px;margin:10px 0}
summary{cursor:pointer;padding:8px 12px;overflow-wrap:anywhere}summary b{font-weight:600}
.c{border-radius:9px;background:var(--line);padding:0 8px;margin:0 6px;font-size:12px}
.m{overflow-x:auto;border-top:1px solid var(--line);padding:6px 0;direction:ltr;text-align:left}
.m table{border-collapse:collapse;font:13px/1.5 Consolas,ui-monospace,monospace}
.m td{padding:0 12px;white-space:pre;vertical-align:top}.m .n{text-align:right;user-select:none}
mark{background:var(--hit);color:inherit;border-radius:2px}a{color:var(--acc);text-decoration:none}
@media print{body{background:#fff}.m{overflow:visible}.m td{white-space:pre-wrap;overflow-wrap:anywhere}}
'''


def _link(path):
    try:
        return '<a href="%s">%s</a>' % (escape(pathlib.Path(os.path.abspath(path)).as_uri()), escape(path))
    except ValueError:
        return escape(path)


def _html(f, s):
    limit, title = MAX_ROWS['html'], escape(tr('Search results'))
    f.write('<!DOCTYPE html>\n<html lang="%s" dir="%s"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><style>%s</style>'
            '</head><body><main><h1>%s</h1>\n<table class="info">'
            % (i18n.current().replace('_', '-'), 'rtl' if i18n.is_rtl() else 'ltr', title, _CSS, title))
    for label, value in s.lines():
        f.write('<tr><td>%s</td><td><bdi>%s</bdi></td></tr>' % (escape(label), escape(value)))
    if s.matches > limit:
        f.write('<tr><td></td><td>%s</td></tr>' % escape(tr('Only the first %s matches are listed.') % limit))
    f.write('</table>\n')
    last = None
    for r, m in s.rows(limit):
        if r is not last:
            if last is not None:
                f.write('</table></div></details>\n')
            last = r
            sub = ' › <b><bdi>%s</bdi></b>' % escape(r['sub']) if r['sub'] else ''
            f.write('<details open><summary><bdi>%s</bdi>%s<span class="c">%s</span><bdi class="e">%s</bdi></summary>'
                    '<div class="m"><table>' % (_link(r['path']), sub, r['count'], escape(r['encoding'] or '')))
        if m:
            f.write('<tr><td class="n">%s</td><td>%s<mark>%s</mark>%s</td></tr>\n'
                    % (m[0], escape(m[2]), escape(m[3]), escape(m[4])))
        else:
            f.write('<tr><td></td><td class="e">%s</td></tr>\n' % escape(_more(r)))
    if last is not None:
        f.write('</table></div></details>\n')
    if s.errors:
        f.write('<h2>%s</h2><table class="info">' % escape(tr('Error')))
        for r in s.errors:
            f.write('<tr><td><bdi>%s</bdi></td><td>%s</td></tr>\n' % (escape(where(r)), escape(str(r['error']))))
        f.write('</table>')
    f.write('</main></body></html>\n')


# ---------------------------------------------------------------- Excel
_BAD_XML = re.compile('[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff￾￿]')
_ESCAPED = re.compile(r'_(?=x[0-9A-Fa-f]{4}_)')        # per Excel _x0041_ e' la lettera A
_NS = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
_HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
# stili: 0 normale, 1 intestazione, 2 codice (carattere a larghezza fissa)
_STYLES = (_HEAD + '<styleSheet %s><fonts count="3"><font><sz val="11"/><name val="Calibri"/></font>'
           '<font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>'
           '<font><sz val="10"/><name val="Consolas"/></font></fonts>'
           '<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/>'
           '</fill><fill><patternFill patternType="solid"><fgColor rgb="FF2546C4"/></patternFill></fill></fills>'
           '<borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="3">'
           '<xf/><xf fontId="1" fillId="2" applyFont="1" applyFill="1"/><xf fontId="2" applyFont="1"/></cellXfs>'
           '</styleSheet>' % _NS)


def _xml(text):
    text = _BAD_XML.sub('�', text[:MAX_CELL])
    return escape(_ESCAPED.sub('_x005F_', text), quote=False)


def _cell(value, style=0):
    """Testo o numero. Mai una formula: il testo che inizia con = resta testo."""
    attr = ' s="%d"' % style if style else ''
    if isinstance(value, int):
        return '<c%s><v>%d</v></c>' % (attr, value)
    if not value:
        return '<c%s/>' % attr
    return '<c%s t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (attr, _xml(value))


def _marked(m):
    """La riga trovata, con il match in rosso e grassetto."""
    out, room = [], MAX_CELL
    for text, bold, color in ((m[2], '', ''), (m[3], '<b/>', '<color rgb="FFC62828"/>'), (m[4], '', '')):
        text = text[:room]
        room -= len(text)
        if text:
            out.append('<r><rPr>%s<sz val="10"/>%s<rFont val="Consolas"/></rPr><t xml:space="preserve">%s</t></r>'
                       % (bold, color, _xml(text)))
    return '<c s="2" t="inlineStr"><is>%s</is></c>' % ''.join(out) if out else '<c s="2"/>'


def _sheet(z, n, widths, header, rows):
    rtl = ' rightToLeft="1"' if i18n.is_rtl() else ''
    pane = '<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>' if header else ''
    cols = ''.join('<col min="%d" max="%d" width="%d" customWidth="1"/>' % (i, i, w) for i, w in enumerate(widths, 1))
    with z.open('xl/worksheets/sheet%d.xml' % n, 'w', force_zip64=True) as f:
        f.write((_HEAD + '<worksheet %s><sheetViews><sheetView workbookViewId="0"%s>%s</sheetView></sheetViews>'
                 '<cols>%s</cols><sheetData>' % (_NS, rtl, pane, cols)).encode())
        buf = ['<row>%s</row>' % ''.join(_cell(h, 1) for h in header)] if header else []
        count = len(buf)
        for cells in rows:
            buf.append('<row>%s</row>' % ''.join(cells))
            count += 1
            if len(buf) >= 500:
                f.write(''.join(buf).encode())
                buf = []
        buf.append('</sheetData>')
        if header:
            buf.append('<autoFilter ref="A1:%s%d"/>' % (chr(64 + len(widths)), count))
        buf.append('</worksheet>')
        f.write(''.join(buf).encode())


def _xlsx(path, s):
    limit = MAX_ROWS['xlsx']

    def matches():
        for r, m in s.rows(limit):
            head = [_cell(r['path']), _cell(r['sub'])]
            yield head + ([_cell(m[0]), _cell(m[1]), _cell(m[3], 2), _marked(m), _cell(r['encoding'])] if m
                          else [_cell(''), _cell(''), _cell(''), _cell(_more(r)), _cell(r['encoding'])])
    info = [[_cell(label), _cell(value)] for label, value in s.lines()]
    if s.matches > limit:
        info.append([_cell(''), _cell(tr('Only the first %s matches are listed.') % limit)])
    file_cols = [tr('File'), tr('File in the archive')]
    sheets = [
        (tr('Matches'), (60, 24, 8, 8, 30, 100, 14),
         file_cols + [tr('Line'), tr('Column'), tr('Match'), tr('Text'), tr('Encoding')], matches()),
        (tr('Files'), (90, 30, 12, 14), file_cols + [tr('Matches'), tr('Encoding')],
         ([_cell(r['path']), _cell(r['sub']), _cell(r['count']), _cell(r['encoding'])] for r in s.files[:limit])),
        (tr('Search'), (24, 100), None, info)]
    if s.errors:
        sheets.append((tr('Error'), (90, 30, 80), file_cols + [tr('Error')],
                       ([_cell(r['path']), _cell(r['sub']), _cell(str(r['error']))] for r in s.errors[:limit])))
    names = []
    for title, _, _, _ in sheets:              # massimo 31 caratteri, senza []:*?/\ e senza doppioni
        name = re.sub(r'[\[\]:*?/\\\']', ' ', title)[:28].strip() or 'Sheet'
        names.append('%s %d' % (name, len(names) + 1) if name.lower() in [n.lower() for n in names] else name)
    count = range(1, len(sheets) + 1)
    rel = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    pkg = 'http://schemas.openxmlformats.org/package/2006/'
    mime = 'application/vnd.openxmlformats-officedocument.spreadsheetml.'
    types = ''.join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="%sworksheet+xml"/>' % (i, mime)
                    for i in count)
    tabs = ''.join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (escape(n), i, i) for i, n in zip(count, names))
    links = ''.join('<Relationship Id="rId%d" Type="%s/worksheet" Target="worksheets/sheet%d.xml"/>' % (i, rel, i)
                    for i in count)
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED, compresslevel=4) as z:
        z.writestr('[Content_Types].xml', _HEAD + '<Types xmlns="%scontent-types"><Default Extension="rels" '
                   'ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Override PartName="/xl/workbook.xml" ContentType="%ssheet.main+xml"/>'
                   '<Override PartName="/xl/styles.xml" ContentType="%sstyles+xml"/>%s</Types>'
                   % (pkg, mime, mime, types))
        z.writestr('_rels/.rels', _HEAD + '<Relationships xmlns="%srelationships"><Relationship Id="rId1" '
                   'Type="%s/officeDocument" Target="xl/workbook.xml"/></Relationships>' % (pkg, rel))
        z.writestr('xl/workbook.xml', _HEAD + '<workbook %s xmlns:r="%s"><bookViews><workbookView/></bookViews>'
                   '<sheets>%s</sheets></workbook>' % (_NS, rel, tabs))
        z.writestr('xl/_rels/workbook.xml.rels', _HEAD + '<Relationships xmlns="%srelationships">%s<Relationship '
                   'Id="rId%d" Type="%s/styles" Target="styles.xml"/></Relationships>'
                   % (pkg, links, len(sheets) + 1, rel))
        z.writestr('xl/styles.xml', _STYLES)
        for i, (_, widths, header, rows) in zip(count, sheets):
            _sheet(z, i, widths, header, rows)


# ---------------------------------------------------------------- API
def write(path, results, info, separator=None):
    fmt = format_of(path)
    s = _Summary(results, info)
    tmp = path + '.tmp'
    try:
        if fmt == 'xlsx':
            _xlsx(tmp, s)
        else:
            # utf-8-sig nel CSV: senza, Excel legge male gli accenti
            with open(tmp, 'w', encoding='utf-8-sig' if fmt == 'csv' else 'utf-8', errors='replace',
                      newline='' if fmt == 'csv' else '\n') as f:
                if fmt == 'csv':
                    _csv(f, s, separator)
                else:
                    {'txt': _txt, 'json': _json, 'html': _html}[fmt](f, s)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
