# -*- coding: utf-8 -*-
"""Cronologia delle sostituzioni: elenco, file modificati e ripristino (dati: SrObjects/replacelog.py)."""

from PySide6 import QtCore, QtWidgets
from PySide6.QtCore import Qt

import theme
from i18n import tr
from SrObjects import replacelog

MAX_FILES = 1000        # file elencati (e controllati) per ogni sostituzione


def _short(text, limit=80):
    text = ' '.join(str(text or '').split())
    return text if len(text) <= limit else text[:limit - 1] + '…'


def title(record):
    """Cosa e' stato sostituito, su una riga."""
    rules = record.info.get('rules')
    if rules:
        pairs = ', '.join('%s → %s' % (_short(a, 20), _short(b, 20)) for a, b in rules[:3])
        return '%s (%d):  %s%s' % (tr('Multiple replace'), len(rules), pairs, '…' if len(rules) > 3 else '')
    return '“%s”  →  “%s”' % (_short(record.info.get('find')), _short(record.info.get('replace')))


def when(record):
    stamp = QtCore.QDateTime.fromSecsSinceEpoch(int(record.time))
    return QtCore.QLocale().toString(stamp, QtCore.QLocale.ShortFormat)


def ask_restore(parent, record):
    """Conferma del ripristino. -> percorsi da lasciare come sono, oppure None = annullato"""
    text = tr('Restore the files modified by this replace (%s)?') % record.count
    text += '\n\n%s\n%s' % (title(record), when(record))
    changed = record.changed()
    if not changed:
        ok = QtWidgets.QMessageBox.question(parent, tr('Undo'), text) == QtWidgets.QMessageBox.Yes
        return [] if ok else None
    box = QtWidgets.QMessageBox(parent)
    box.setIcon(QtWidgets.QMessageBox.Warning)
    box.setWindowTitle(tr('Undo'))
    box.setText(text)
    box.setInformativeText(tr('%s of these files were changed or deleted after the replace: '
                              'restoring them loses those changes.') % len(changed))
    box.setDetailedText('\n'.join(changed[:MAX_FILES]))
    everything = box.addButton(tr('Restore all'), QtWidgets.QMessageBox.DestructiveRole)
    some = None
    if len(changed) < record.count:
        some = box.addButton(tr('Only the unchanged files'), QtWidgets.QMessageBox.AcceptRole)
    cancel = box.addButton(tr('Cancel'), QtWidgets.QMessageBox.RejectRole)
    box.setDefaultButton(some or cancel)
    box.setEscapeButton(cancel)
    box.exec()
    if box.clickedButton() is everything:
        return []
    return changed if some is not None and box.clickedButton() is some else None


def restore(parent, record):
    """Chiede conferma e ripristina. -> file ripristinati, oppure None = annullato"""
    skip = ask_restore(parent, record)
    if skip is None:
        return None
    done, errors = record.restore(skip)
    if errors:
        QtWidgets.QMessageBox.warning(parent, tr('Undo'), tr('Restored %s files, errors:\n%s')
                                      % (done, '\n'.join(errors[:20])))
    return done


class ReplaceLogGui(QtWidgets.QDialog):
    restored = QtCore.Signal(int)
    deleted = QtCore.Signal()

    def __init__(self, parent):
        super().__init__(parent)
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setWindowTitle(tr('Replacement history'))
        self.resize(760, 560)
        lay = QtWidgets.QVBoxLayout(self)
        self.hint = QtWidgets.QLabel()
        self.hint.setObjectName('muted')
        self.hint.setWordWrap(True)
        lay.addWidget(self.hint)
        split = QtWidgets.QSplitter(Qt.Vertical)
        split.setChildrenCollapsible(False)
        self.list = QtWidgets.QListWidget()
        self.list.setObjectName('pickerList')
        self.list.setTextElideMode(Qt.ElideRight)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.currentItemChanged.connect(self._show)
        split.addWidget(self.list)
        self.fileList = QtWidgets.QListWidget()
        self.fileList.setTextElideMode(Qt.ElideMiddle)
        self.fileList.setSelectionMode(QtWidgets.QAbstractItemView.NoSelection)
        split.addWidget(self.fileList)
        split.setStretchFactor(0, 3)
        split.setStretchFactor(1, 2)
        lay.addWidget(split, 1)
        row = QtWidgets.QHBoxLayout()
        self.deleteBtn = QtWidgets.QPushButton(tr('Delete'))
        self.deleteBtn.clicked.connect(self._delete)
        self.clearBtn = QtWidgets.QPushButton(tr('Delete all'))
        self.clearBtn.clicked.connect(self._clear)
        for b in (self.deleteBtn, self.clearBtn):
            b.setObjectName('danger')
        close = QtWidgets.QPushButton(tr('Close'))
        close.clicked.connect(self.reject)
        self.restoreBtn = QtWidgets.QPushButton(tr('Restore…'))
        self.restoreBtn.setObjectName('primary')
        self.restoreBtn.clicked.connect(self._restore)
        for b in (self.deleteBtn, self.clearBtn, close, self.restoreBtn):
            b.setAutoDefault(False)
        row.addWidget(self.deleteBtn)
        row.addWidget(self.clearBtn)
        row.addStretch(1)
        row.addWidget(close)
        row.addWidget(self.restoreBtn)
        lay.addLayout(row)
        self.fill()

    def fill(self):
        row = max(0, self.list.currentRow())
        self.list.clear()
        records = replacelog.load()
        locale = QtCore.QLocale()
        for r in records:
            detail = '   ·   '.join(x for x in (
                when(r), tr('%s files') % locale.toString(r.count), locale.formattedDataSize(r.size),
                r.info.get('folder')) if x)
            it = QtWidgets.QListWidgetItem('%s\n%s' % (title(r), detail))
            it.setData(Qt.UserRole, r)
            it.setToolTip('\n'.join('%s  →  %s' % (a, b) for a, b in (r.info.get('rules') or [])[:40]) or detail)
            self.list.addItem(it)
        if records:
            self.hint.setText(tr('The originals of the files modified by the last replacements are kept here: '
                                 'you can restore them even after closing the program.'))
        else:
            self.hint.setText(tr('No history yet'))
        self.list.setCurrentRow(min(row, len(records) - 1))
        self._show()

    def current(self):
        it = self.list.currentItem()
        return it.data(Qt.UserRole) if it is not None else None

    def _show(self, *_):
        r = self.current()
        for b in (self.deleteBtn, self.clearBtn, self.restoreBtn):
            b.setEnabled(r is not None)
        self.fileList.clear()
        if r is None:
            return
        for item in r.files()[:MAX_FILES]:
            changed = r.is_changed(item)
            it = QtWidgets.QListWidgetItem(item['p'] + ('   —   ' + tr('changed afterwards') if changed else ''))
            it.setToolTip(item['p'])
            if changed:
                it.setForeground(theme.color('error'))
            self.fileList.addItem(it)
        if r.count > MAX_FILES:
            self.fileList.addItem('…')

    def _restore(self):
        r = self.current()
        if r is None:
            return
        done = restore(self, r)
        if done is not None:
            self.fill()
            self.restored.emit(done)

    def _ask_delete(self, text):
        return QtWidgets.QMessageBox.question(
            self, tr('Delete'), text + '\n' + tr('The files stay as they are, but you can no longer undo.')) \
            == QtWidgets.QMessageBox.Yes

    def _delete(self):
        r = self.current()
        if r is not None and self._ask_delete(tr('Delete “%s”?') % title(r)):
            r.delete()
            self.fill()
            self.deleted.emit()

    def _clear(self):
        if self._ask_delete(tr('Delete “%s”?') % tr('Replacement history')):
            for r in replacelog.load():
                r.delete()
            self.fill()
            self.deleted.emit()
