# -*- coding: utf-8 -*-
"""Ricerche salvate: un nome per testo, sostituzione, cartella, maschere, opzioni e filtri.

Stanno in settings.dat, chiave saved_searches: lista di dizionari con almeno "name".
"""
from PySide6 import QtCore, QtWidgets
from PySide6.QtCore import Qt

import Modules
from i18n import tr
from SrWidgets.picker import fold


def load():
    items = Modules.Settings['saved_searches']
    return [dict(i) for i in items if isinstance(i, dict) and i.get('name')] if isinstance(items, list) else []


def store(items):
    Modules.Settings['saved_searches'] = sorted(items, key=lambda i: fold(str(i['name'])))


def ask_name(parent, title, text, own=None):
    """Chiede un nome; se esiste gia' (e non e' 'own') chiede conferma. None = annullato."""
    name, ok = QtWidgets.QInputDialog.getText(parent, title, tr('Name'), QtWidgets.QLineEdit.Normal, text)
    name = ' '.join(name.split())
    if not ok or not name:
        return None
    if name != own and any(i['name'] == name for i in load()):
        if QtWidgets.QMessageBox.question(parent, title, tr('“%s” already exists. Replace it?') % name) \
                != QtWidgets.QMessageBox.Yes:
            return None
    return name


def save(parent, data):
    """Salva la ricerca descritta da data (senza nome). Ritorna il nome o None."""
    name = ask_name(parent, tr('Save this search…').rstrip('…'), data.get('search', '')[:60])
    if name is None:
        return None
    store([i for i in load() if i['name'] != name] + [dict(data, name=name)])
    return name


class SavedGui(QtWidgets.QDialog):
    chosen = QtCore.Signal(object)

    def __init__(self, parent):
        super().__init__(parent)
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setWindowTitle(tr('Saved searches'))
        self.resize(620, 440)
        lay = QtWidgets.QVBoxLayout(self)
        self.edit = QtWidgets.QLineEdit()
        self.edit.setPlaceholderText(tr('Search') + '…')
        self.edit.setClearButtonEnabled(True)
        self.edit.textChanged.connect(lambda *_: self._fill())
        lay.addWidget(self.edit)
        self.list = QtWidgets.QListWidget()
        self.list.setObjectName('pickerList')
        self.list.setTextElideMode(Qt.ElideRight)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.itemActivated.connect(lambda *_: self._open())
        self.list.currentItemChanged.connect(self._update)
        lay.addWidget(self.list, 1)
        row = QtWidgets.QHBoxLayout()
        self.renameBtn = QtWidgets.QPushButton(tr('Rename…'))
        self.renameBtn.clicked.connect(self._rename)
        self.deleteBtn = QtWidgets.QPushButton(tr('Delete'))
        self.deleteBtn.setObjectName('danger')
        self.deleteBtn.clicked.connect(self._delete)
        close = QtWidgets.QPushButton(tr('Close'))
        close.clicked.connect(self.reject)
        self.openBtn = QtWidgets.QPushButton(tr('Open'))
        self.openBtn.setObjectName('primary')
        self.openBtn.setDefault(True)
        self.openBtn.clicked.connect(self._open)
        for b in (self.renameBtn, self.deleteBtn, close):
            b.setAutoDefault(False)
        row.addWidget(self.renameBtn)
        row.addWidget(self.deleteBtn)
        row.addStretch(1)
        row.addWidget(close)
        row.addWidget(self.openBtn)
        lay.addLayout(row)
        self._fill()

    def _fill(self, select=None):
        words = fold(self.edit.text()).split()
        self.list.clear()
        for item in load():
            detail = '   ·   '.join(str(item.get(k) or '') for k in ('search', 'paths') if item.get(k))
            if not all(w in fold('%s %s' % (item['name'], detail)) for w in words):
                continue
            it = QtWidgets.QListWidgetItem('%s\n%s' % (item['name'], detail.replace('\n', ' ')))
            it.setData(Qt.UserRole, item)
            it.setToolTip(detail)
            self.list.addItem(it)
            if item['name'] == select:
                self.list.setCurrentItem(it)
        if self.list.currentItem() is None:
            self.list.setCurrentRow(0)
        self._update()

    def _update(self, *_):
        for b in (self.renameBtn, self.deleteBtn, self.openBtn):
            b.setEnabled(self.list.currentItem() is not None)

    def _current(self):
        it = self.list.currentItem()
        return it.data(Qt.UserRole) if it is not None else None

    def _open(self):
        item = self._current()
        if item:
            self.chosen.emit(item)
            self.accept()

    def _rename(self):
        item = self._current()
        if not item:
            return
        name = ask_name(self, tr('Rename…').rstrip('…'), item['name'], own=item['name'])
        if name and name != item['name']:
            store([i for i in load() if i['name'] not in (name, item['name'])] + [dict(item, name=name)])
            self._fill(name)

    def _delete(self):
        item = self._current()
        if item and QtWidgets.QMessageBox.question(self, tr('Delete'), tr('Delete “%s”?') % item['name']) \
                == QtWidgets.QMessageBox.Yes:
            store([i for i in load() if i['name'] != item['name']])
            self._fill()
