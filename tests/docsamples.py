# -*- coding: utf-8 -*-
"""Crea documenti di prova minimi ma validi (docx, xlsx, pptx, odt, ods, pdf)."""
import os
import zipfile

_CT = ('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/'
       'content-types"><Default Extension="xml" ContentType="application/xml"/><Default Extension="rels" '
       'ContentType="application/vnd.openxmlformats-package.relationships+xml"/>%s</Types>')


def _zip(path, files):
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data.encode('utf-8') if isinstance(data, str) else data)


def docx(path, paragraphs, header=None):
    w = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    body = ''.join('<w:p><w:r><w:t xml:space="preserve">%s</w:t></w:r></w:p>' % p for p in paragraphs)
    files = {
        '[Content_Types].xml': _CT % '<Override PartName="/word/document.xml" ContentType="application/'
                                     'vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>',
        'word/document.xml': '<?xml version="1.0" encoding="UTF-8"?><w:document %s><w:body>%s</w:body></w:document>'
                             % (w, body),
    }
    if header:
        files['word/header1.xml'] = ('<?xml version="1.0" encoding="UTF-8"?><w:hdr %s><w:p><w:r><w:t>%s</w:t></w:r>'
                                     '</w:p></w:hdr>' % (w, header))
    _zip(path, files)


def xlsx(path, sheets):
    """sheets = {'Nome': {'A1': 'testo', 'B2': 3}}"""
    s = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
    r = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    shared, files, wb_sheets, rels = [], {}, [], []
    for i, (name, cells) in enumerate(sheets.items(), 1):
        cxml = []
        for ref, val in cells.items():
            if isinstance(val, str):
                shared.append(val)
                cxml.append('<c r="%s" t="s"><v>%d</v></c>' % (ref, len(shared) - 1))
            else:
                cxml.append('<c r="%s"><v>%s</v></c>' % (ref, val))
        files['xl/worksheets/sheet%d.xml' % i] = ('<?xml version="1.0" encoding="UTF-8"?><worksheet %s><sheetData>'
                                                  '<row r="1">%s</row></sheetData></worksheet>' % (s, ''.join(cxml)))
        wb_sheets.append('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (name, i, i))
        rels.append('<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/'
                    'relationships/worksheet" Target="worksheets/sheet%d.xml"/>' % (i, i))
    files['[Content_Types].xml'] = _CT % ''
    files['xl/workbook.xml'] = ('<?xml version="1.0" encoding="UTF-8"?><workbook %s %s><sheets>%s</sheets>'
                                '</workbook>' % (s, r, ''.join(wb_sheets)))
    files['xl/_rels/workbook.xml.rels'] = ('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://'
                                           'schemas.openxmlformats.org/package/2006/relationships">%s'
                                           '</Relationships>' % ''.join(rels))
    files['xl/sharedStrings.xml'] = ('<?xml version="1.0" encoding="UTF-8"?><sst %s>%s</sst>'
                                     % (s, ''.join('<si><t>%s</t></si>' % t for t in shared)))
    _zip(path, files)


def pptx(path, slides):
    a = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
    p = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
    files = {'[Content_Types].xml': _CT % ''}
    for i, texts in enumerate(slides, 1):
        paras = ''.join('<a:p><a:r><a:t>%s</a:t></a:r></a:p>' % t for t in texts)
        files['ppt/slides/slide%d.xml' % i] = ('<?xml version="1.0" encoding="UTF-8"?><p:sld %s %s><p:cSld><p:spTree>'
                                               '<p:sp><p:txBody>%s</p:txBody></p:sp></p:spTree></p:cSld></p:sld>'
                                               % (a, p, paras))
    _zip(path, files)


def _odf(path, mime, body):
    ns = ('xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
          'xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" '
          'xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0"')
    _zip(path, {'mimetype': mime,
                'content.xml': '<?xml version="1.0" encoding="UTF-8"?><office:document-content %s><office:body>%s'
                               '</office:body></office:document-content>' % (ns, body)})


def odt(path, paragraphs):
    _odf(path, 'application/vnd.oasis.opendocument.text',
         '<office:text>%s</office:text>' % ''.join('<text:p>%s</text:p>' % p for p in paragraphs))


def ods(path, sheets):
    """sheets = {'Nome': ['cella', 'cella']}"""
    tables = ''.join('<table:table table:name="%s"><table:table-row>%s</table:table-row></table:table>'
                     % (n, ''.join('<table:table-cell><text:p>%s</text:p></table:table-cell>' % c for c in cells))
                     for n, cells in sheets.items())
    _odf(path, 'application/vnd.oasis.opendocument.spreadsheet', '<office:spreadsheet>%s</office:spreadsheet>' % tables)


def pdf(path, pages):
    """PDF minimo scritto a mano (Helvetica, WinAnsi): una riga di testo per pagina."""
    objs = []
    n = len(pages)
    kids = ' '.join('%d 0 R' % (4 + 2 * i) for i in range(n))
    objs.append(b'<< /Type /Catalog /Pages 2 0 R >>')
    objs.append(('<< /Type /Pages /Kids [%s] /Count %d >>' % (kids, n)).encode())
    objs.append(b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>')
    for i, text in enumerate(pages):
        esc = text.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)').encode('cp1252')
        stream = b'BT /F1 14 Tf 72 720 Td (' + esc + b') Tj ET'
        objs.append(('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> '
                     '/Contents %d 0 R >>' % (5 + 2 * i)).encode())
        objs.append(b'<< /Length %d >>\nstream\n' % len(stream) + stream + b'\nendstream')
    out = bytearray(b'%PDF-1.4\n')
    offsets = []
    for i, o in enumerate(objs, 1):
        offsets.append(len(out))
        out += b'%d 0 obj\n' % i + o + b'\nendobj\n'
    xref = len(out)
    out += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objs) + 1)
    for off in offsets:
        out += b'%010d 00000 n \n' % off
    out += b'trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (len(objs) + 1, xref)
    with open(path, 'wb') as f:
        f.write(bytes(out))


def make_all(folder):
    """Crea un documento di ogni tipo in folder, ognuno con 'città' dentro."""
    os.makedirs(folder, exist_ok=True)
    docx(os.path.join(folder, 'lettera.docx'), ['Gentile cliente,', 'la città di Torino ringrazia.'],
         header='Intestazione: città')
    xlsx(os.path.join(folder, 'tabella.xlsx'), {'Clienti': {'A1': 'Nome', 'B1': 'città', 'C1': 42}})
    pptx(os.path.join(folder, 'slide.pptx'), [['Titolo'], ['Seconda slide sulla città']])
    odt(os.path.join(folder, 'testo.odt'), ['Documento LibreOffice', 'una città sul mare'])
    ods(os.path.join(folder, 'foglio.ods'), {'Dati': ['uno', 'la città']})
    pdf(os.path.join(folder, 'manuale.pdf'), ['Prima pagina', 'Nel PDF: città'])
