# -*- coding: utf-8 -*-
"""Immagini del programma di installazione (Inno Setup), negli stessi colori dell'icona.

    py -3.15 tools\\make_installer_art.py

Crea in installer/art/:
  wizard_<l>x<a>.png   pannello a sinistra delle pagine di benvenuto e di fine (proporzione 164:314),
                       nelle dimensioni consigliate per gli schermi al 100%, 125%, 150%, 200% e 250%
  small_<n>.png        icona in alto a destra nelle altre pagine
Va rilanciato quando cambia la versione (e' scritta nel pannello).
"""
import os
import random
import sys

from PySide6 import QtCore, QtGui

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
sys.path.insert(0, os.path.join(APP, 'tools'))
import make_icon  # noqa: E402
import version  # noqa: E402

OUT = os.path.join(APP, 'installer', 'art')
WIZARD = ((202, 386), (269, 515), (336, 643), (430, 824), (534, 1022))
SMALL = (58, 77, 97, 124, 159)
TOP, BOTTOM = '#2a4a8a', '#0f1c3a'
AMBER = make_icon.AMBER


def Q(c):
    return QtGui.QColor(c)


def _bar(p, x, y, w, h, color):
    p.setPen(QtCore.Qt.NoPen)
    p.setBrush(Q(color))
    p.drawRoundedRect(QtCore.QRectF(x, y, w, h), h / 2, h / 2)


def wizard(w, h):
    s = w / 202.0                                   # unita': il pannello al 100%
    img = QtGui.QImage(w, h, QtGui.QImage.Format_ARGB32)
    p = QtGui.QPainter(img)
    p.setRenderHint(QtGui.QPainter.Antialiasing)
    p.setRenderHint(QtGui.QPainter.TextAntialiasing)
    g = QtGui.QLinearGradient(0, 0, w * 0.35, h)
    g.setColorAt(0, Q(TOP))
    g.setColorAt(1, Q(BOTTOM))
    p.fillRect(img.rect(), g)

    # righe di "codice" in trasparenza, una trovata in ambra (come nell'icona)
    rnd = random.Random(7)
    lh, step = 4.2 * s, 13 * s
    y, n = 16 * s, 0
    while y < h - 10 * s:
        indent = (rnd.choice((0, 0, 1, 2)) * 12 + 14) * s
        width = rnd.uniform(0.25, 0.7) * w
        if n == 22:
            _bar(p, indent, y - lh * 0.35, width * 0.45, lh * 1.7, AMBER + '')
            _bar(p, indent + width * 0.5, y, width * 0.4, lh, '#30f1f5ff')
        else:
            _bar(p, indent, y, min(width, w - indent - 10 * s), lh, '#1ff1f5ff')
        y += step
        n += 1
    # velatura al centro: il testo resta leggibile sopra le righe
    v = QtGui.QLinearGradient(0, h * 0.18, 0, h * 0.72)
    v.setColorAt(0, QtGui.QColor(15, 28, 58, 0))
    v.setColorAt(0.25, QtGui.QColor(15, 28, 58, 215))
    v.setColorAt(0.8, QtGui.QColor(15, 28, 58, 215))
    v.setColorAt(1, QtGui.QColor(15, 28, 58, 0))
    p.fillRect(QtCore.QRectF(0, h * 0.18, w, h * 0.54), v)

    icon = make_icon.draw(int(96 * s))
    p.drawImage(QtCore.QPointF((w - icon.width()) / 2, h * 0.24), icon)

    def text(y0, txt, px, weight, color):
        f = QtGui.QFont('Segoe UI')
        f.setPixelSize(max(6, int(px * s)))
        f.setWeight(weight)
        p.setFont(f)
        p.setPen(Q(color))
        p.drawText(QtCore.QRectF(8 * s, y0, w - 16 * s, px * s * 1.5), QtCore.Qt.AlignHCenter | QtCore.Qt.AlignVCenter, txt)
    top = h * 0.24 + icon.height() + 16 * s
    text(top, 'RegexReplace', 19, QtGui.QFont.Bold, '#ffffff')
    text(top + 26 * s, 'Pro', 19, QtGui.QFont.Bold, '#ffffff')
    _bar(p, w / 2 - 18 * s, top + 60 * s, 36 * s, 3 * s, AMBER)
    text(top + 70 * s, version.version, 11, QtGui.QFont.Normal, '#b8c6e6')
    p.end()
    return img


def main():
    app = QtGui.QGuiApplication.instance() or QtGui.QGuiApplication(sys.argv)  # noqa: F841
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        if name.endswith('.png'):
            os.remove(os.path.join(OUT, name))
    for w, h in WIZARD:
        wizard(w, h).save(os.path.join(OUT, 'wizard_%dx%d.png' % (w, h)))
    for n in SMALL:
        make_icon.draw(n).save(os.path.join(OUT, 'small_%d.png' % n))
    print('Create le immagini in', OUT)


if __name__ == '__main__':
    main()
