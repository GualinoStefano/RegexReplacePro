# -*- coding: utf-8 -*-
"""Estrazione del testo da documenti Office/LibreOffice e PDF (sola lettura).

Formati: .docx .docm .xlsx .xlsm .pptx .pptm (Microsoft Office 2007+),
.odt .ods .odp (LibreOffice/OpenOffice), .pdf (con pypdf).
I vecchi formati binari .doc/.xls/.ppt non sono supportati.

Il testo estratto ha una riga per paragrafo / cella / riga di pagina, con un
prefisso che dice dove si trova (foglio e cella, numero di slide o di pagina).
Questi file vengono solo CERCATI: la sostituzione non li modifica mai.
Non importa Qt: viene usato anche dai processi worker.
"""
import re
import zipfile
import xml.etree.ElementTree as ET

OFFICE_RE = re.compile(r'.*\.(docx|docm|xlsx|xlsm|pptx|pptm|odt|ods|odp)$', re.I)
PDF_RE = re.compile(r'.*\.pdf$', re.I)

MAX_PART_BYTES = 200 * 1024 * 1024   # protezione da archivi malformati / "zip bomb"

_W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
_S = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
_A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
_R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
_PR = '{http://schemas.openxmlformats.org/package/2006/relationships}'
_TEXT = '{urn:oasis:names:tc:opendocument:xmlns:text:1.0}'
_TABLE = '{urn:oasis:names:tc:opendocument:xmlns:table:1.0}'


class DocumentError(Exception):
    pass


def kind(path, office=True, pdf=True):
    """'office' | 'pdf' | None, secondo estensione e opzioni attive."""
    if office and OFFICE_RE.match(path):
        return 'office'
    if pdf and PDF_RE.match(path):
        return 'pdf'
    return None


def label(path):
    """Etichetta mostrata al posto della codifica (es. 'DOCX')."""
    return path.rsplit('.', 1)[-1].upper()


def extract(path):
    """-> testo del documento. Solleva DocumentError se non leggibile."""
    low = path.lower()
    try:
        if low.endswith('.pdf'):
            return _pdf(path)
        with zipfile.ZipFile(path) as z:
            if low.endswith(('.docx', '.docm')):
                return _docx(z)
            if low.endswith(('.xlsx', '.xlsm')):
                return _xlsx(z)
            if low.endswith(('.pptx', '.pptm')):
                return _pptx(z)
            if low.endswith(('.odt', '.ods', '.odp')):
                return _odf(z)
    except DocumentError:
        raise
    except (zipfile.BadZipFile, KeyError, ET.ParseError, OSError, ValueError) as e:
        raise DocumentError('%s: %s' % (type(e).__name__, e))
    raise DocumentError('unsupported document type')


# ---------------------------------------------------------------- helpers
def _read(z, name):
    info = z.getinfo(name)
    if info.file_size > MAX_PART_BYTES:
        raise DocumentError('%s too large' % name)
    return z.read(info)


def _xml(z, name):
    return ET.fromstring(_read(z, name))


def _natural(name):
    m = re.search(r'(\d+)\.xml$', name)
    return int(m.group(1)) if m else 0


# ---------------------------------------------------------------- Word
def _docx_part(root):
    lines = []
    for p in root.iter(_W + 'p'):
        buf = []
        for el in p.iter():
            tag = el.tag
            if tag == _W + 't' and el.text:
                buf.append(el.text)
            elif tag == _W + 'tab':
                buf.append('\t')
            elif tag in (_W + 'br', _W + 'cr'):
                buf.append('\n')
        lines.append(''.join(buf))
    return lines


def _docx(z):
    names = z.namelist()
    parts = ['word/document.xml'] + sorted(
        (n for n in names if re.match(r'word/(header|footer|footnotes|endnotes|comments)\d*\.xml$', n)),
        key=lambda n: (n.rsplit('/', 1)[-1].rstrip('0123456789.xml'), _natural(n)))
    out = []
    for part in parts:
        if part not in names:
            continue
        lines = _docx_part(_xml(z, part))
        if part != 'word/document.xml' and any(lines):
            out.append('[%s]' % part.split('/')[-1][:-4])
        out.extend(lines)
    return '\n'.join(out)


# ---------------------------------------------------------------- Excel
def _xlsx(z):
    names = set(z.namelist())
    shared = []
    if 'xl/sharedStrings.xml' in names:
        for si in _xml(z, 'xl/sharedStrings.xml').iter(_S + 'si'):
            shared.append(''.join(t.text or '' for t in si.iter(_S + 't')))
    # nomi dei fogli nell'ordine della cartella di lavoro
    sheets = []
    try:
        rels = {r.get('Id'): r.get('Target') for r in _xml(z, 'xl/_rels/workbook.xml.rels').iter(_PR + 'Relationship')}
        for s in _xml(z, 'xl/workbook.xml').iter(_S + 'sheet'):
            target = rels.get(s.get(_R + 'id'), '')
            target = target.lstrip('/')
            if not target.startswith('xl/'):
                target = 'xl/' + target
            sheets.append((s.get('name') or target, target))
    except KeyError:
        pass
    if not sheets:
        sheets = [(n.rsplit('/', 1)[-1][:-4], n) for n in sorted(names, key=_natural)
                  if re.match(r'xl/worksheets/sheet\d+\.xml$', n)]
    out = []
    for name, part in sheets:
        if part not in names:
            continue
        for c in _xml(z, part).iter(_S + 'c'):
            t = c.get('t')
            if t == 'inlineStr':
                val = ''.join(x.text or '' for x in c.iter(_S + 't'))
            else:
                v = c.find(_S + 'v')
                if v is None or v.text is None:
                    continue
                val = v.text
                if t == 's':
                    try:
                        val = shared[int(val)]
                    except (ValueError, IndexError):
                        pass
                elif t == 'b':
                    val = 'TRUE' if val == '1' else 'FALSE'
            if val != '':
                out.append('%s!%s: %s' % (name, c.get('r', '?'), val))
    return '\n'.join(out)


# ---------------------------------------------------------------- PowerPoint
def _pptx(z):
    slides = sorted((n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', n)), key=_natural)
    out = []
    for n, part in enumerate(slides, 1):
        for p in _xml(z, part).iter(_A + 'p'):
            text = ''.join(t.text or '' for t in p.iter(_A + 't'))
            if text:
                out.append('Slide %d: %s' % (n, text))
    return '\n'.join(out)


# ---------------------------------------------------------------- LibreOffice / OpenOffice
def _odf(z):
    out = []
    sheet = None
    data = _read(z, 'content.xml')
    import io
    for event, el in ET.iterparse(io.BytesIO(data), events=('start', 'end')):
        if event == 'start' and el.tag == _TABLE + 'table':
            sheet = el.get(_TABLE + 'name')
        elif event == 'end' and el.tag in (_TEXT + 'p', _TEXT + 'h'):
            text = ''.join(el.itertext())
            if text:
                out.append(('%s: %s' % (sheet, text)) if sheet else text)
            el.clear()
        elif event == 'end' and el.tag == _TABLE + 'table':
            sheet = None
    return '\n'.join(out)


# ---------------------------------------------------------------- PDF
def _pdf(path):
    try:
        from pypdf import PdfReader
        from pypdf.errors import PdfReadError
    except ImportError:
        raise DocumentError('pypdf is not installed (pip install pypdf)')
    try:
        reader = PdfReader(path)
        if reader.is_encrypted and not reader.decrypt(''):
            raise DocumentError('password-protected PDF')
        out = []
        for n, page in enumerate(reader.pages, 1):
            text = page.extract_text() or ''
            for line in text.splitlines():
                if line.strip():
                    out.append('p.%d: %s' % (n, line))
        return '\n'.join(out)
    except DocumentError:
        raise
    except (PdfReadError, ValueError, KeyError, TypeError, OSError) as e:
        raise DocumentError('PDF: %s' % e)
