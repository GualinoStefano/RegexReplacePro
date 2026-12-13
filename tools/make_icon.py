# -*- coding: utf-8 -*-
"""Disegna l'icona del programma e crea images/app.ico (16-256 px) e images/app.png.

    python tools\\make_icon.py               icona scelta (DESIGN qui sotto)
    python tools\\make_icon.py doc_lens      un disegno specifico
    python tools\\make_icon.py --sheet       tavola di confronto di tutti i disegni

Ogni misura viene disegnata separatamente (vettoriale), cosi' resta nitida
anche a 16 px nella barra delle applicazioni.
"""
import os
import struct
import sys

from PySide6 import QtCore, QtGui

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)
DESIGN = 'target_lines'          # disegno usato per images/app.ico

TEAL = ('#16a38b', '#0b6e5f')
AMBER = '#ffd970'
Q = QtGui.QColor
P = QtCore.QPointF
R = QtCore.QRectF


# ---------------------------------------------------------------- elementi comuni
def _tile(p, s, top, bottom, radius=0.22):
    """Quadrato arrotondato con sfumatura verticale."""
    m = max(0.5, s * 0.03)
    rect = R(m, m, s - 2 * m, s - 2 * m)
    g = QtGui.QLinearGradient(rect.topLeft(), rect.bottomLeft())
    g.setColorAt(0, Q(top))
    g.setColorAt(1, Q(bottom))
    p.setPen(QtCore.Qt.NoPen)
    p.setBrush(g)
    p.drawRoundedRect(rect, s * radius, s * radius)
    return rect


def _lens(p, s, cx, cy, r, color='#ffffff', handle_to=0.82, ring=0.085, fill=None):
    pen = QtGui.QPen(Q(color), max(1.4, s * ring))
    p.setPen(pen)
    p.setBrush(Q(fill) if fill else QtCore.Qt.NoBrush)
    p.drawEllipse(P(cx, cy), r, r)
    pen.setWidthF(max(2.0, s * ring * 1.5))
    pen.setCapStyle(QtCore.Qt.RoundCap)
    p.setPen(pen)
    k = 0.7071
    p.drawLine(P(cx + r * k * 1.05, cy + r * k * 1.05), P(s * handle_to, s * handle_to))


def _bar(p, x, y, w, h, color):
    p.setPen(QtCore.Qt.NoPen)
    p.setBrush(Q(color))
    p.drawRoundedRect(R(x, y, w, h), h * 0.45, h * 0.45)


def _text(p, rect, text, color, px, weight=QtGui.QFont.Black, family='Segoe UI'):
    f = QtGui.QFont(family)
    f.setPixelSize(max(4, int(px)))
    f.setWeight(weight)
    p.setFont(f)
    p.setPen(Q(color))
    p.drawText(rect, QtCore.Qt.AlignCenter, text)


# ---------------------------------------------------------------- disegni
def d_lens(p, s):
    """Attuale: lente con riga evidenziata, fondo verde petrolio."""
    _tile(p, s, *TEAL)
    cx, cy, r = s * 0.42, s * 0.42, s * 0.235
    h = max(1.6, s * 0.085)
    gap = max(1.0, s * 0.045)
    _bar(p, cx - r * 0.62, cy - gap / 2 - h, r, h, '#96ffffff')
    _bar(p, cx - r * 0.62, cy + gap / 2, r * 1.24, h, AMBER)
    _lens(p, s, cx, cy, r, handle_to=0.80)


def d_doc_lens(p, s):
    """Foglio con righe e una riga evidenziata, lente verde in basso a destra (senza fondo)."""
    w, h = s * 0.62, s * 0.80
    x, y = s * 0.10, s * 0.06
    fold = s * 0.17
    path = QtGui.QPainterPath()
    path.moveTo(x, y)
    path.lineTo(x + w - fold, y)
    path.lineTo(x + w, y + fold)
    path.lineTo(x + w, y + h)
    path.lineTo(x, y + h)
    path.closeSubpath()
    p.setPen(QtGui.QPen(Q('#9aa4b1'), max(1.0, s * 0.03)))
    p.setBrush(Q('#ffffff'))
    p.drawPath(path)
    p.setBrush(Q('#d9dee5'))
    corner = QtGui.QPainterPath()
    corner.moveTo(x + w - fold, y)
    corner.lineTo(x + w - fold, y + fold)
    corner.lineTo(x + w, y + fold)
    corner.closeSubpath()
    p.drawPath(corner)
    lh = max(1.2, s * 0.055)
    for i, (ww, col) in enumerate(((0.38, '#9aa4b1'), (0.46, AMBER), (0.40, '#9aa4b1'), (0.30, '#9aa4b1'))):
        _bar(p, x + s * 0.07, y + s * (0.26 + i * 0.13), s * ww, lh * (1.35 if col == AMBER else 1), col)
    _lens(p, s, s * 0.66, s * 0.64, s * 0.17, color=TEAL[1], handle_to=0.93, ring=0.075, fill='#e6f5f2')


def d_replace_arrows(p, s):
    """Due frecce circolari (sostituisci) attorno a un quadratino ambra, fondo indaco."""
    _tile(p, s, '#5162e6', '#2c3aa8')
    c, r = s * 0.5, s * 0.25
    pen = QtGui.QPen(Q('#ffffff'), max(1.6, s * 0.09))
    pen.setCapStyle(QtCore.Qt.RoundCap)
    p.setPen(pen)
    p.setBrush(QtCore.Qt.NoBrush)
    box = R(c - r, c - r, 2 * r, 2 * r)
    p.drawArc(box, 30 * 16, 140 * 16)
    p.drawArc(box, 210 * 16, 140 * 16)
    # punte delle frecce
    p.setPen(QtCore.Qt.NoPen)
    p.setBrush(Q('#ffffff'))
    a = s * 0.11
    for (tx, ty, dx) in ((c - r * 0.87, c - r * 0.50, -1), (c + r * 0.87, c + r * 0.50, 1)):
        tri = QtGui.QPolygonF([P(tx - a * 0.6, ty - a * 0.15 * dx), P(tx + a * 0.6, ty - a * 0.15 * dx),
                               P(tx, ty + a * 0.75 * dx)])
        p.drawPolygon(tri)
    q = s * 0.14
    p.setBrush(Q(AMBER))
    p.drawRoundedRect(R(c - q / 2, c - q / 2, q, q), q * 0.25, q * 0.25)


def d_brackets(p, s):
    """Parentesi quadre bianche con un asterisco ambra (regex), fondo ardesia."""
    _tile(p, s, '#3a4a5e', '#1f2a37')
    pen = QtGui.QPen(Q('#ffffff'), max(1.6, s * 0.085))
    pen.setJoinStyle(QtCore.Qt.MiterJoin)
    p.setPen(pen)
    p.setBrush(QtCore.Qt.NoBrush)
    t, b = s * 0.25, s * 0.75
    lx, rx, arm = s * 0.25, s * 0.75, s * 0.11
    p.drawPolyline(QtGui.QPolygonF([P(lx + arm, t), P(lx, t), P(lx, b), P(lx + arm, b)]))
    p.drawPolyline(QtGui.QPolygonF([P(rx - arm, t), P(rx, t), P(rx, b), P(rx - arm, b)]))
    _text(p, R(0, s * 0.02, s, s), '*', AMBER, s * 0.62)


def d_folder_lens(p, s):
    """Cartella gialla con lente verde (cerca nelle cartelle), senza fondo."""
    x, y, w, h = s * 0.06, s * 0.20, s * 0.78, s * 0.58
    tab = QtGui.QPainterPath()
    tab.addRoundedRect(R(x, y - s * 0.07, w * 0.42, s * 0.16), s * 0.04, s * 0.04)
    p.setPen(QtCore.Qt.NoPen)
    p.setBrush(Q('#e0a020'))
    p.drawPath(tab)
    g = QtGui.QLinearGradient(P(0, y), P(0, y + h))
    g.setColorAt(0, Q('#ffcf4d'))
    g.setColorAt(1, Q('#f0a91c'))
    p.setBrush(g)
    p.drawRoundedRect(R(x, y, w, h), s * 0.06, s * 0.06)
    _lens(p, s, s * 0.63, s * 0.60, s * 0.18, color=TEAL[1], handle_to=0.94, ring=0.08, fill='#f1fbf8')


def d_highlighter(p, s):
    """Scheda bianca con righe di testo, una evidenziata in ambra da un pennarello verde."""
    _tile(p, s, '#ffffff', '#eef1f5', radius=0.18)
    p.setPen(QtGui.QPen(Q('#c4cbd4'), max(1.0, s * 0.025)))
    p.setBrush(QtCore.Qt.NoBrush)
    m = max(0.5, s * 0.03)
    p.drawRoundedRect(R(m, m, s - 2 * m, s - 2 * m), s * 0.18, s * 0.18)
    lh = max(1.2, s * 0.06)
    _bar(p, s * 0.16, s * 0.24, s * 0.56, lh, '#5b6470')
    _bar(p, s * 0.13, s * 0.42, s * 0.60, lh * 2.0, AMBER)
    _bar(p, s * 0.16, s * 0.46, s * 0.50, lh, '#5b6470')
    _bar(p, s * 0.16, s * 0.68, s * 0.40, lh, '#5b6470')
    # pennarello in diagonale
    p.save()
    p.translate(s * 0.74, s * 0.58)
    p.rotate(45)
    p.setPen(QtCore.Qt.NoPen)
    p.setBrush(Q(TEAL[1]))
    p.drawRoundedRect(R(-s * 0.07, -s * 0.28, s * 0.14, s * 0.36), s * 0.04, s * 0.04)
    p.setBrush(Q(AMBER))
    tip = QtGui.QPolygonF([P(-s * 0.07, s * 0.08), P(s * 0.07, s * 0.08), P(0, s * 0.19)])
    p.drawPolygon(tip)
    p.restore()


def d_regex_badge(p, s):
    """Cerchio verde con '.*' bianco e una lineetta ambra (regex), molto leggibile."""
    m = max(0.5, s * 0.03)
    g = QtGui.QLinearGradient(P(0, 0), P(0, s))
    g.setColorAt(0, Q(TEAL[0]))
    g.setColorAt(1, Q(TEAL[1]))
    p.setPen(QtCore.Qt.NoPen)
    p.setBrush(g)
    p.drawEllipse(R(m, m, s - 2 * m, s - 2 * m))
    p.setBrush(Q('#ffffff'))
    d = max(2.0, s * 0.15)
    p.drawEllipse(R(s * 0.24, s * 0.50 - d / 2, d, d))
    _text(p, R(s * 0.36, s * 0.12, s * 0.46, s * 0.62), '*', '#ffffff', s * 0.62)
    _bar(p, s * 0.24, s * 0.68, s * 0.52, max(1.4, s * 0.08), AMBER)


def d_ab_swap(p, s):
    """'A' che diventa 'B' con una freccia curva (trova e sostituisci), fondo corallo."""
    _tile(p, s, '#f0714f', '#c94a2b')
    _text(p, R(s * 0.06, s * 0.04, s * 0.48, s * 0.50), 'A', '#ffffff', s * 0.44)
    _text(p, R(s * 0.46, s * 0.46, s * 0.48, s * 0.50), 'B', AMBER, s * 0.44)
    pen = QtGui.QPen(Q('#ffffff'), max(1.3, s * 0.06))
    pen.setCapStyle(QtCore.Qt.RoundCap)
    p.setPen(pen)
    p.setBrush(QtCore.Qt.NoBrush)
    path = QtGui.QPainterPath(P(s * 0.62, s * 0.22))
    path.quadTo(P(s * 0.82, s * 0.24), P(s * 0.80, s * 0.42))
    p.drawPath(path)
    p.setPen(QtCore.Qt.NoPen)
    p.setBrush(Q('#ffffff'))
    a = s * 0.09
    p.drawPolygon(QtGui.QPolygonF([P(s * 0.80 - a, s * 0.38), P(s * 0.80 + a, s * 0.38), P(s * 0.80, s * 0.50)]))


def d_target_lines(p, s):
    """Righe di testo su fondo blu notte: una riga 'trovata' in ambra con lente."""
    _tile(p, s, '#2a4a8a', '#162a55')
    lh = max(1.2, s * 0.065)
    _bar(p, s * 0.16, s * 0.22, s * 0.58, lh, '#7ff1f5ff')
    _bar(p, s * 0.16, s * 0.40, s * 0.30, lh * 1.5, AMBER)
    _bar(p, s * 0.50, s * 0.42, s * 0.30, lh, '#7ff1f5ff')
    _bar(p, s * 0.16, s * 0.62, s * 0.46, lh, '#7ff1f5ff')
    _lens(p, s, s * 0.66, s * 0.66, s * 0.14, color='#ffffff', handle_to=0.88, ring=0.07)


DESIGNS = {
    'lens': ('lente con riga evidenziata', d_lens),
    'doc_lens': ('Foglio con riga evidenziata + lente', d_doc_lens),
    'replace_arrows': ('Frecce circolari "sostituisci" (indaco)', d_replace_arrows),
    'brackets': ('Parentesi regex [ * ] (ardesia)', d_brackets),
    'folder_lens': ('Cartella + lente', d_folder_lens),
    'highlighter': ('Scheda con evidenziatore', d_highlighter),
    'regex_badge': ('Cerchio con .* (regex)', d_regex_badge),
    'ab_swap': ('A che diventa B (corallo)', d_ab_swap),
    'target_lines': ('Righe con match ambra + lente (blu notte)', d_target_lines),
}


def draw(size, design=None):
    img = QtGui.QImage(size, size, QtGui.QImage.Format_ARGB32)
    img.fill(QtCore.Qt.transparent)
    p = QtGui.QPainter(img)
    p.setRenderHint(QtGui.QPainter.Antialiasing)
    p.setRenderHint(QtGui.QPainter.TextAntialiasing)
    DESIGNS[design or DESIGN][1](p, float(size))
    p.end()
    return img


def png_bytes(img):
    buf = QtCore.QBuffer()
    buf.open(QtCore.QIODevice.WriteOnly)
    img.save(buf, 'PNG')
    return bytes(buf.data())


def write_ico(path, images):
    """ICO con voci PNG (formato supportato da Windows Vista in poi)."""
    blobs = [png_bytes(im) for im in images]
    header = struct.pack('<HHH', 0, 1, len(blobs))
    offset = 6 + 16 * len(blobs)
    entries = b''
    for im, data in zip(images, blobs):
        w = im.width()
        entries += struct.pack('<BBBBHHII', 0 if w >= 256 else w, 0 if w >= 256 else w, 0, 0, 1, 32,
                               len(data), offset)
        offset += len(data)
    with open(path, 'wb') as f:
        f.write(header + entries + b''.join(blobs))


def sheet(out):
    """Tavola di confronto: ogni disegno in 5 misure, su chiaro e su scuro."""
    sizes = (16, 24, 32, 48, 96)
    row_h, label_w, pad = 120, 330, 18
    width = label_w + 2 * (sum(sizes) + pad * (len(sizes) + 1)) + pad
    keys = [k for k in DESIGNS if k != 'lens'] + ['lens']
    img = QtGui.QImage(width, row_h * len(keys) + 20, QtGui.QImage.Format_RGB32)
    img.fill(Q('#ffffff'))
    p = QtGui.QPainter(img)
    half = (width - label_w) // 2
    p.fillRect(label_w + half, 0, half, img.height(), Q('#202124'))
    for i, k in enumerate(keys):
        y = 10 + i * row_h
        label = '%d. %s' % (i + 1, DESIGNS[k][0]) if k != 'lens' else '(attuale) ' + DESIGNS[k][0]
        f = QtGui.QFont('Segoe UI')
        f.setPixelSize(15)
        f.setBold(True)
        p.setFont(f)
        p.setPen(Q('#1d2125'))
        p.drawText(R(12, y, label_w - 20, row_h), QtCore.Qt.AlignVCenter | QtCore.Qt.TextWordWrap, label)
        for side in (0, 1):
            x = label_w + side * half + pad
            for sz in sizes:
                p.drawImage(int(x), int(y + (row_h - sz) / 2), draw(sz, k))
                x += sz + pad
        p.setPen(Q('#e3e6ea'))
        p.drawLine(0, y + row_h - 1, label_w + half, y + row_h - 1)
    p.end()
    img.save(out)
    return out


def write_icns(path, images):
    """Icona per Mac: immagini PNG da 128, 256, 512 e 1024 px in un file .icns."""
    kinds = {128: b'ic07', 256: b'ic08', 512: b'ic09', 1024: b'ic10'}
    body = b''
    for img in images:
        buf = QtCore.QBuffer()
        buf.open(QtCore.QIODevice.WriteOnly)
        img.save(buf, 'PNG')
        data = bytes(buf.data())
        body += kinds[img.width()] + (len(data) + 8).to_bytes(4, 'big') + data
    with open(path, 'wb') as f:
        f.write(b'icns' + (len(body) + 8).to_bytes(4, 'big') + body)


def main():
    app = QtGui.QGuiApplication.instance() or QtGui.QGuiApplication(sys.argv)  # noqa: F841
    if '--sheet' in sys.argv:
        print('Tavola:', sheet(os.path.join(APP, 'icone_proposte.png')))
        return
    design = next((a for a in sys.argv[1:] if a in DESIGNS), DESIGN)
    images = [draw(s, design) for s in SIZES]
    write_ico(os.path.join(APP, 'images', 'app.ico'), images)
    write_icns(os.path.join(APP, 'images', 'app.icns'), [draw(s, design) for s in (128, 256, 512, 1024)])
    images[-1].save(os.path.join(APP, 'images', 'app.png'))
    print('Creati images/app.ico (%s px) e images/app.png con il disegno "%s"' % (', '.join(map(str, SIZES)), design))


if __name__ == '__main__':
    main()
