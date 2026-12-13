# -*- coding: utf-8 -*-
"""Etichetta che accorcia con "…" il testo troppo lungo invece di allargare la finestra.

text() resta il testo completo, che si legge anche passandoci sopra con il mouse.
Nei testi "12 di 345 file · C:\\percorso\\lungo" si accorcia solo l'ultima parte, al centro.
"""
from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import Qt

SEPARATOR = ' · '


class ElidedLabel(QtWidgets.QLabel):
    def __init__(self, text='', parent=None):
        super().__init__(text, parent)
        self.setTextFormat(Qt.PlainText)

    def minimumSizeHint(self):
        return QtCore.QSize(min(40, super().sizeHint().width()), super().minimumSizeHint().height())

    def shownText(self):
        text, fm, width = self.text(), self.fontMetrics(), self.contentsRect().width()
        if fm.horizontalAdvance(text) <= width:
            return text
        head, sep, tail = text.rpartition(SEPARATOR)
        room = width - fm.horizontalAdvance(head + sep)
        if sep and room >= 60:
            return head + sep + fm.elidedText(tail, Qt.ElideMiddle, room)
        return fm.elidedText(text, Qt.ElideRight, width)

    def paintEvent(self, event):
        shown = self.shownText()
        if shown == self.text():
            super().paintEvent(event)
            return
        painter = QtGui.QPainter(self)
        self.drawFrame(painter)
        align = QtWidgets.QStyle.visualAlignment(self.layoutDirection(), self.alignment())
        self.style().drawItemText(painter, self.contentsRect(), int(align), self.palette(), self.isEnabled(),
                                  shown, self.foregroundRole())

    def event(self, e):
        if e.type() == QtCore.QEvent.ToolTip and not self.toolTip() and self.shownText() != self.text():
            QtWidgets.QToolTip.showText(e.globalPos(), self.text(), self)
            return True
        return super().event(e)
