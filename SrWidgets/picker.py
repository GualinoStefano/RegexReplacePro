# -*- coding: utf-8 -*-
"""Elenco a comparsa con ricerca, alto fino a meta' schermo e centrato in verticale.

  Picker       l'elenco: campo di ricerca in alto, voci sotto (anche divise in gruppi)
  SearchCombo  QComboBox che apre un Picker al posto della tendina normale

Tastiera: si scrive per filtrare, frecce / PagSu / PagGiu' per scorrere, Invio sceglie, Esc chiude.
"""
import unicodedata

from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import Qt

from i18n import tr

HEIGHT = 0.50                           # altezza massima, in frazione dello schermo
VALUE_ROLE = Qt.UserRole + 1            # valore della voce (None = titolo di gruppo)
KEYS_ROLE = Qt.UserRole + 2             # testo in cui si cerca
TITLE_ROLE = Qt.UserRole + 3            # SearchCombo: titolo del gruppo, sul separatore


def fold(text):
    """Minuscolo e senza accenti: "espanol" trova "Español"."""
    return ''.join(c for c in unicodedata.normalize('NFKD', text.casefold()) if not unicodedata.combining(c))


class Picker(QtWidgets.QFrame):
    highlighted = QtCore.Signal(object)     # valore su cui si e' spostata la selezione
    picked = QtCore.Signal(object)          # valore scelto
    closed = QtCore.Signal()

    def __init__(self, parent):
        super().__init__(parent, Qt.Popup)
        self.setObjectName('picker')
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setAttribute(Qt.WA_NoMouseReplay)      # un clic sulla tendina la chiude, non la riapre
        lay = QtWidgets.QVBoxLayout(self)
        lay.setContentsMargins(8, 8, 8, 8)
        lay.setSpacing(6)
        self.edit = QtWidgets.QLineEdit()
        self.edit.setPlaceholderText(tr('Search') + '…')
        self.edit.setClearButtonEnabled(True)
        self.edit.textChanged.connect(self._filter)
        self.edit.installEventFilter(self)
        lay.addWidget(self.edit)
        self.list = QtWidgets.QListWidget()
        self.list.setObjectName('pickerList')
        self.list.setFocusPolicy(Qt.NoFocus)        # si continua a scrivere nel campo
        self.list.setMouseTracking(True)
        self.list.setTextElideMode(Qt.ElideMiddle)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.setVerticalScrollMode(QtWidgets.QAbstractItemView.ScrollPerPixel)
        self.list.itemEntered.connect(self._hover)
        self.list.itemClicked.connect(self._pick)
        self.list.currentItemChanged.connect(self._moved)
        lay.addWidget(self.list, 1)
        self.empty = QtWidgets.QLabel(tr('No results'))
        self.empty.setObjectName('muted')
        self.empty.setAlignment(Qt.AlignCenter)
        self.empty.hide()
        lay.addWidget(self.empty, 1)
        self._mouse = None
        self._silent = False

    # ------------------------------------------------------------ voci
    def addTitle(self, text):
        it = QtWidgets.QListWidgetItem(text)
        it.setFlags(Qt.NoItemFlags)
        f = QtGui.QFont(self.font())
        f.setBold(True)
        it.setFont(f)
        self.list.addItem(it)

    def addChoice(self, text, value, icon=None, keys='', tip=''):
        it = QtWidgets.QListWidgetItem(text)
        if icon is not None and not icon.isNull():
            it.setIcon(icon)
        it.setData(VALUE_ROLE, value)
        it.setData(KEYS_ROLE, fold('%s %s' % (text, keys)))
        if tip:
            it.setToolTip(tip)
        self.list.addItem(it)

    def _items(self):
        return (self.list.item(i) for i in range(self.list.count()))

    @staticmethod
    def _is_choice(it):
        return it is not None and it.data(VALUE_ROLE) is not None

    # ------------------------------------------------------------ apertura
    def open(self, value=None, anchor=None):
        """Mostra l'elenco in linea con 'anchor' (o con la finestra), con 'value' selezionato."""
        self._silent = True
        for it in self._items():
            if self._is_choice(it) and it.data(VALUE_ROLE) == value:
                f = QtGui.QFont(self.font())
                f.setBold(True)                     # la scelta attuale resta riconoscibile
                it.setFont(f)
                self.list.setCurrentItem(it)
                break
        self._silent = False
        self.ensurePolished()
        self.list.ensurePolished()
        self._place(anchor)
        self._mouse = QtGui.QCursor.pos()
        self.show()
        self.edit.setFocus(Qt.PopupFocusReason)
        if self.list.currentItem() is not None:
            self.list.scrollToItem(self.list.currentItem(), QtWidgets.QAbstractItemView.PositionAtCenter)

    def _place(self, anchor):
        ref = anchor if anchor is not None else self.parentWidget().window()
        area = ref.screen().availableGeometry()
        rows = sum(max(self.list.sizeHintForRow(i), 0) for i in range(self.list.count()))
        m = self.layout().contentsMargins()
        frame = 2 * self.frameWidth()
        need = rows + 2 * self.list.frameWidth() + 8 + self.edit.sizeHint().height() + self.layout().spacing() \
            + m.top() + m.bottom() + frame
        limit = round(area.height() * HEIGHT)
        height = min(need, limit)
        y = area.top() + (area.height() - height) // 2      # centrato in verticale sullo schermo
        width = self.list.sizeHintForColumn(0) + m.left() + m.right() + frame + 40
        if anchor is not None:
            # i testi lunghi (cronologia) si accorciano al centro: mai piu' di 1,5 volte il campo
            width = max(anchor.width(), min(width, max(420, anchor.width() * 3 // 2)))
            tl = anchor.mapToGlobal(QtCore.QPoint(0, anchor.height() + 2))
            x = tl.x() if not self.isRightToLeft() else tl.x() + anchor.width() - width
            if need < limit:
                y = tl.y()                      # poche voci: resta attaccato al suo campo
        else:
            width = max(width, 380)
            x = ref.mapToGlobal(ref.rect().center()).x() - width // 2
        width = min(width, area.width())
        x = max(area.left(), min(x, area.right() + 1 - width))
        y = max(area.top(), min(y, area.bottom() + 1 - height))
        self.setGeometry(x, y, width, height)

    # ------------------------------------------------------------ ricerca
    def _filter(self, text):
        words = fold(text).split()
        title, first, current = None, None, self.list.currentItem()
        for it in self._items():
            if not self._is_choice(it):
                title = it
                it.setHidden(True)                  # torna visibile con la prima voce del gruppo
                continue
            ok = all(w in it.data(KEYS_ROLE) for w in words)
            it.setHidden(not ok)
            if ok:
                first = first or it
                if title is not None:
                    title.setHidden(False)
                    title = None
        self.list.setVisible(first is not None)
        self.empty.setVisible(first is None)
        self._mouse = QtGui.QCursor.pos()           # le righe si spostano sotto il mouse fermo
        if first is not None:
            if current is None or current.isHidden():
                self.list.setCurrentItem(first)
            self.list.scrollToItem(self.list.currentItem())

    # ------------------------------------------------------------ mouse e tastiera
    def _hover(self, it):
        pos = QtGui.QCursor.pos()
        if pos == self._mouse or not self._is_choice(it):
            return                                  # mouse fermo: si sta usando la tastiera
        self._mouse = None
        self.list.setAutoScroll(False)              # una riga tagliata a meta' non fa saltare l'elenco
        self.list.setCurrentItem(it)
        self.list.setAutoScroll(True)

    def _moved(self, it, _old=None):
        if not self._silent and self._is_choice(it):
            self.highlighted.emit(it.data(VALUE_ROLE))

    def _pick(self, it):
        if self._is_choice(it) and not it.isHidden():
            self.picked.emit(it.data(VALUE_ROLE))
            self.close()

    def _step(self, delta):
        rows = [i for i in range(self.list.count())
                if self._is_choice(self.list.item(i)) and not self.list.item(i).isHidden()]
        if not rows:
            return
        cur = self.list.currentRow()
        pos = rows.index(cur) + delta if cur in rows else 0
        self._mouse = QtGui.QCursor.pos()
        self.list.setCurrentRow(rows[max(0, min(pos, len(rows) - 1))])

    def eventFilter(self, obj, e):
        if obj is self.edit and e.type() == QtCore.QEvent.KeyPress:
            key = e.key()
            page = max(1, self.list.viewport().height() // max(self.list.sizeHintForRow(0), 1) - 1)
            steps = {Qt.Key_Down: 1, Qt.Key_Up: -1, Qt.Key_PageDown: page, Qt.Key_PageUp: -page}
            if key in steps and not e.modifiers() & Qt.AltModifier:
                self._step(steps[key])
                return True
            if key in (Qt.Key_Return, Qt.Key_Enter):
                if self.list.currentItem() is not None:
                    self._pick(self.list.currentItem())
                return True
            if key in (Qt.Key_Escape, Qt.Key_Tab, Qt.Key_Backtab, Qt.Key_F4) \
                    or (key in steps and e.modifiers() & Qt.AltModifier):
                self.close()
                return True
        return super().eventFilter(obj, e)

    def closeEvent(self, e):
        super().closeEvent(e)
        self.closed.emit()


class SearchCombo(QtWidgets.QComboBox):
    """QComboBox la cui tendina e' un Picker."""
    popupHidden = QtCore.Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._picker = None

    def addTitle(self, text=''):
        self.insertSeparator(self.count())
        self.setItemData(self.count() - 1, text, TITLE_ROLE)

    def addChoice(self, text, data=None, icon=None, keys=''):
        self.addItem(icon or QtGui.QIcon(), text, data)
        self.setItemData(self.count() - 1, keys, KEYS_ROLE)

    def popupVisible(self):
        return self._picker is not None

    def showPopup(self):
        if self._picker is not None or not self.count():
            return
        p = self._picker = Picker(self)
        for i in range(self.count()):
            if self.itemData(i, Qt.AccessibleDescriptionRole) == 'separator':
                if self.itemData(i, TITLE_ROLE):
                    p.addTitle(self.itemData(i, TITLE_ROLE))
                continue
            text = self.itemText(i)
            p.addChoice(text, i, self.itemIcon(i), self.itemData(i, KEYS_ROLE) or '',
                        text if len(text) > 40 else '')
        p.highlighted.connect(self.highlighted.emit)
        p.picked.connect(self._picked_row)
        p.closed.connect(self._closed)
        p.open(self.currentIndex(), self)

    def hidePopup(self):
        if self._picker is not None:
            self._picker.close()

    def _picked_row(self, row):
        self.setCurrentIndex(row)
        if self.isEditable():
            self.setEditText(self.itemText(row))    # anche se la voce era gia' quella corrente
        self.activated.emit(row)

    def _closed(self):
        self._picker = None
        self.popupHidden.emit()
        self.update()
