# -*- coding: utf-8 -*-
"""Campo editabile con cronologia (Settings) e storico rapido.

Storico rapido:
  - pulsante orologio dentro il campo: menu con le ultime voci (un clic e' fatta);
  - suggerimenti mentre scrivi, presi dalla cronologia (testo contenuto ovunque);
  - freccia del menu a tendina con tutta la cronologia e la ricerca (anche Alt+Giu').
"""
from PySide6 import QtCore, QtGui, QtWidgets

import Modules
import theme
from i18n import tr
from SrWidgets.picker import SearchCombo

QUICK_ITEMS = 15        # voci mostrate nel menu dello storico rapido


def history_icon(color):
    """Icona a orologio disegnata al volo nel colore del tema."""
    pm = QtGui.QPixmap(32, 32)
    pm.fill(QtCore.Qt.transparent)
    p = QtGui.QPainter(pm)
    p.setRenderHint(QtGui.QPainter.Antialiasing)
    pen = QtGui.QPen(QtGui.QColor(color), 2.6)
    pen.setCapStyle(QtCore.Qt.RoundCap)
    p.setPen(pen)
    p.drawEllipse(QtCore.QPointF(16, 16), 11, 11)
    p.drawLine(QtCore.QPointF(16, 16), QtCore.QPointF(16, 9))
    p.drawLine(QtCore.QPointF(16, 16), QtCore.QPointF(21, 19))
    p.end()
    return QtGui.QIcon(pm)


def star_icon(color):
    """Stella disegnata: il carattere ★ non c'e' nel font di Windows e cercarlo negli altri
    font costava mezzo secondo all'avvio."""
    import math
    pm = QtGui.QPixmap(32, 32)
    pm.fill(QtCore.Qt.transparent)
    p = QtGui.QPainter(pm)
    p.setRenderHint(QtGui.QPainter.Antialiasing)
    p.setPen(QtCore.Qt.NoPen)
    p.setBrush(QtGui.QColor(color))
    pts = [QtCore.QPointF(16 + (15 if i % 2 == 0 else 6.2) * math.sin(i * math.pi / 5),
                          17 - (15 if i % 2 == 0 else 6.2) * math.cos(i * math.pi / 5)) for i in range(10)]
    p.drawPolygon(QtGui.QPolygonF(pts))
    p.end()
    return QtGui.QIcon(pm)


def stopwatch(painter, rect, color):
    """Cronometro disegnato in rect (vedi star_icon: niente caratteri fuori dal font)."""
    s = min(rect.width(), rect.height())
    c = QtCore.QPointF(rect.center().x(), rect.center().y() + s * 0.06)
    r = s * 0.38
    painter.save()
    painter.setRenderHint(QtGui.QPainter.Antialiasing)
    pen = QtGui.QPen(QtGui.QColor(color), max(1.2, s / 10))
    pen.setCapStyle(QtCore.Qt.RoundCap)
    painter.setPen(pen)
    painter.setBrush(QtCore.Qt.NoBrush)
    painter.drawEllipse(c, r, r)
    painter.drawLine(c, QtCore.QPointF(c.x(), c.y() - r * 0.62))
    top = c.y() - r
    painter.drawLine(QtCore.QPointF(c.x(), top), QtCore.QPointF(c.x(), top - s * 0.1))
    painter.drawLine(QtCore.QPointF(c.x() - s * 0.12, top - s * 0.12), QtCore.QPointF(c.x() + s * 0.12, top - s * 0.12))
    painter.restore()


class ComboBox(SearchCombo):
    """Combo editabile con la cronologia salvata nelle Settings."""

    def __init__(self, parent, name):
        super().__init__(parent)
        self.parent = parent
        self.name = name
        self.maxElements = Modules.Settings.historyLimit(name)
        self.setMaxCount(self.maxElements)
        self.setInsertPolicy(QtWidgets.QComboBox.NoInsert)
        # larghezza indipendente dalla voce piu' lunga della cronologia
        self.setSizeAdjustPolicy(QtWidgets.QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.setMinimumContentsLength(12)
        self.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
        self.items = list(Modules.Settings[name] or [])
        self.setEditable(True)
        self.text_change = False
        self.activate_index = False

        # suggerimenti mentre scrivi: voci della cronologia che CONTENGONO il testo
        self._model = QtCore.QStringListModel(self)
        comp = QtWidgets.QCompleter(self._model, self)
        comp.setFilterMode(QtCore.Qt.MatchContains)
        comp.setCaseSensitivity(QtCore.Qt.CaseInsensitive)
        comp.setCompletionMode(QtWidgets.QCompleter.PopupCompletion)
        comp.setMaxVisibleItems(12)
        comp.popup().setTextElideMode(QtCore.Qt.ElideMiddle)
        comp.activated[str].connect(self._picked)
        self.setCompleter(comp)

        # pulsante "storico rapido" dentro il campo
        self.historyAct = QtGui.QAction(history_icon(theme.C['muted']), tr('Recent'), self)
        self.historyAct.setToolTip(tr('Recent entries (quick history)'))
        self.historyAct.triggered.connect(self.showQuickHistory)
        self.lineEdit().addAction(self.historyAct, QtWidgets.QLineEdit.TrailingPosition)

        self.editTextChanged.connect(self.__editTextChanged)
        self.activated.connect(self.__activate)
        self.showItems()

    # ------------------------------------------------------------ cronologia
    def showItems(self):
        self.blockSignals(True)
        self.clear()
        self.addItems(self.items[:self.maxElements])
        self.setCurrentIndex(0)
        self.blockSignals(False)
        self._model.setStringList(self.items[:self.maxElements])

    setItems = showItems

    def reload(self):
        """Rilegge cronologia e limite dalle Settings, conservando il testo attuale."""
        text = self.currentText()
        self.maxElements = Modules.Settings.historyLimit(self.name)
        self.items = Modules.Settings.history(self.name)[:self.maxElements]
        self.setMaxCount(max(self.maxElements, 1))
        self.showItems()
        self.blockSignals(True)
        self.setEditText(text)
        self.blockSignals(False)

    def refreshIcon(self):
        """Ridisegna l'icona dello storico nel colore del tema corrente."""
        self.historyAct.setIcon(history_icon(theme.C['muted']))

    # ------------------------------------------------------------ storico rapido
    def showQuickHistory(self):
        menu = QtWidgets.QMenu(self)
        fm = self.fontMetrics()
        width = max(self.width() - 40, 200)
        entries = [e for e in self.items if e.strip()][:QUICK_ITEMS]
        if not entries:
            a = menu.addAction(tr('No history yet'))
            a.setEnabled(False)
        for e in entries:
            label = fm.elidedText(e.replace('&', '&&'), QtCore.Qt.ElideMiddle, width)
            a = menu.addAction(label)
            a.setToolTip(e)
            a.triggered.connect(lambda _=False, text=e: self._picked(text))
        menu.addSeparator()
        more = menu.addAction(tr('Manage history (%d)…') % len(self.items))
        more.triggered.connect(self._manage)
        menu.setToolTipsVisible(True)
        menu.setMinimumWidth(self.width())
        menu.exec(self.mapToGlobal(QtCore.QPoint(0, self.height())))

    def _picked(self, text):
        self.setEditText(text)
        self.activate_index = True       # al prossimo uso torna in cima alla cronologia
        self.lineEdit().setFocus()
        self.lineEdit().end(False)

    def _manage(self):
        if hasattr(self.parent, 'openHistoryFor'):
            self.parent.openHistoryFor(self.name)

    # ------------------------------------------------------------ eventi
    def __editTextChanged(self, text):
        self.text_change = True

    def __activate(self, index):
        self.text_change = False
        self.activate_index = True

    def keyReleaseEvent(self, e):
        if e.key() in (QtCore.Qt.Key_Enter, QtCore.Qt.Key_Return):
            popup = self.completer().popup() if self.completer() else None
            if not (popup and popup.isVisible()):
                self.parent.search()
        e.accept()

    def setText(self, txt):
        self.items = [txt] + [i for i in self.items if i != txt]
        self.items = self.items[:self.maxElements]
        self.showItems()
        self.text_change = True

    def text(self):
        return self.currentText()

    def apply(self):
        if self.text_change or self.activate_index:
            current = self.currentText()
            if not current.strip():          # niente voci vuote nella cronologia
                self.text_change = self.activate_index = False
                return
            self.items = ([current] + [i for i in self.items if i != current])[:self.maxElements]
            self.showItems()
            Modules.Settings.set(self.name, self.items)
            self.text_change = False
            self.activate_index = False
