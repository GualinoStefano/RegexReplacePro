# -*- coding: utf-8 -*-
"""Regex helper: esempi pronti, spiegazione dell'espressione e prova su un testo."""
from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import Qt

import globals
import theme
from gui import regexhelp
from i18n import tr

MAX_TEXT = 200000           # caratteri del testo di prova esaminati
MAX_SHOWN = 1000


def _ltr(text):
    """Codice dentro un testo che puo' essere arabo o ebraico: sempre da sinistra."""
    return '\u2066%s\u2069' % text


class RegexGui(QtWidgets.QDialog):
    used = QtCore.Signal(str, str)         # (espressione, sostituzione)

    def __init__(self, parent, find='', replace='', icase=False, dotall=False):
        super().__init__(parent)
        self.icase, self.dotall = icase, dotall
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setWindowTitle(tr('Regex helper'))
        area = (parent or self).screen().availableGeometry()
        self.resize(min(1080, area.width() - 80), min(720, area.height() - 80))
        root = QtWidgets.QVBoxLayout(self)
        split = QtWidgets.QSplitter(Qt.Horizontal)
        split.setChildrenCollapsible(False)
        root.addWidget(split, 1)

        left = QtWidgets.QWidget()
        lv = QtWidgets.QVBoxLayout(left)
        lv.setContentsMargins(0, 0, 0, 0)
        lv.addWidget(self._title(tr('Ready-made examples')))
        self.list = QtWidgets.QListWidget()
        self.list.setObjectName('pickerList')
        for name, rx in regexhelp.examples():
            it = QtWidgets.QListWidgetItem(name)
            it.setData(Qt.UserRole, rx)
            it.setToolTip(rx)
            self.list.addItem(it)
        self.list.setMinimumWidth(min(320, self.list.sizeHintForColumn(0) + 40))
        self.list.currentItemChanged.connect(self._example)
        self.list.itemClicked.connect(self._example)
        lv.addWidget(self.list, 1)
        split.addWidget(left)

        right = QtWidgets.QWidget()
        rv = QtWidgets.QVBoxLayout(right)
        rv.setContentsMargins(6, 0, 0, 0)
        mono = QtGui.QFontDatabase.systemFont(QtGui.QFontDatabase.FixedFont)
        mono.setPointSizeF(max(self.font().pointSizeF(), 9) + 1)
        form = QtWidgets.QFormLayout()
        self.find, self.replace = QtWidgets.QLineEdit(find), QtWidgets.QLineEdit(replace)
        for text, edit in ((tr('Find'), self.find), (tr('Replace'), self.replace)):
            edit.setFont(mono)
            edit.setLayoutDirection(Qt.LeftToRight)
            edit.textChanged.connect(lambda *_: self.timer.start())
            if edit is self.find:
                form.addRow(text, edit)
        insert = QtWidgets.QPushButton(tr('Insert'))
        insert.setAutoDefault(False)
        menu = QtWidgets.QMenu(insert)
        for token, text in regexhelp.replace_tokens():
            menu.addAction('%s    %s' % (_ltr(token), text), lambda *_, t=token: self._insert(t))
        insert.setMenu(menu)
        row = QtWidgets.QHBoxLayout()
        row.addWidget(self.replace, 1)
        row.addWidget(insert)
        form.addRow(tr('Replace'), row)
        rv.addLayout(form)
        self.error = QtWidgets.QLabel()
        self.error.setWordWrap(True)
        rv.addWidget(self.error)

        self.parts = QtWidgets.QSplitter(Qt.Vertical)
        self.parts.setChildrenCollapsible(False)
        rv.addWidget(self.parts, 1)
        self.tree = QtWidgets.QTreeWidget()
        self.tree.setColumnCount(2)
        self.tree.setHeaderHidden(True)
        self.tree.setIndentation(16)
        self.tree.setUniformRowHeights(True)
        self.tree.setTextElideMode(Qt.ElideRight)
        self.tree.header().setStretchLastSection(True)
        self.tree.currentItemChanged.connect(self._part_selected)
        self._mono = mono
        self.parts.addWidget(self._box(tr('What it means'), self.tree))
        self.text = QtWidgets.QPlainTextEdit(regexhelp.SAMPLE)
        self.text.textChanged.connect(lambda: self.timer.start())
        self.count = QtWidgets.QLabel()
        self.count.setObjectName('muted')
        self.parts.addWidget(self._box(tr('Try it on this text'), self.text, self.count))
        self.result = QtWidgets.QPlainTextEdit()
        self.result.setReadOnly(True)
        for edit in (self.text, self.result):
            edit.setFont(mono)
            edit.setLayoutDirection(Qt.LeftToRight)
            edit.setLineWrapMode(QtWidgets.QPlainTextEdit.NoWrap)
        self.parts.addWidget(self._box(tr('Text after the replacement'), self.result))
        split.addWidget(right)
        split.setStretchFactor(0, 0)
        split.setStretchFactor(1, 1)

        row = QtWidgets.QHBoxLayout()
        row.addStretch(1)
        close = QtWidgets.QPushButton(tr('Close'))
        close.clicked.connect(self.reject)
        self.useBtn = QtWidgets.QPushButton(tr('Use in the search'))
        self.useBtn.setObjectName('primary')
        self.useBtn.setDefault(True)
        self.useBtn.clicked.connect(self._use)
        close.setAutoDefault(False)
        row.addWidget(close)
        row.addWidget(self.useBtn)
        root.addLayout(row)

        self.timer = QtCore.QTimer(self, singleShot=True, interval=150)
        self.timer.timeout.connect(self._update)
        self._update()
        self.find.setFocus()

    @staticmethod
    def _title(text):
        label = QtWidgets.QLabel(text)
        label.setObjectName('fieldLabel')
        return label

    def _box(self, title, widget, side=None):
        w = QtWidgets.QWidget()
        v = QtWidgets.QVBoxLayout(w)
        v.setContentsMargins(0, 4, 0, 4)
        v.setSpacing(4)
        top = QtWidgets.QHBoxLayout()
        top.addWidget(self._title(title))
        top.addStretch(1)
        if side is not None:
            top.addWidget(side)
        v.addLayout(top)
        v.addWidget(widget, 1)
        return w

    def _insert(self, token):
        self.replace.insert(token)
        self.replace.setFocus()

    def _example(self, item, *_):
        if item is not None:
            self.find.setText(item.data(Qt.UserRole))
            self.find.setCursorPosition(0)

    def _part_selected(self, item, *_):
        """La parte scelta nella spiegazione si seleziona nell'espressione."""
        if item is not None:
            start, end = item.data(0, Qt.UserRole)
            self.find.setSelection(start, end - start)

    def _update(self):
        self.timer.stop()
        find = self.find.text()
        g = globals.Regex(self.icase, False, self.dotall, True, False, find, self.replace.text())
        err = g.getErrorMessage()
        rx = g.getRegex() if find and not err else None
        self.useBtn.setEnabled(rx is not None)
        self._explain(find if rx is not None else '')
        msg = tr('Invalid expression:\n%s') % err if err else ''
        bad = globals.templateError(rx, g.getReplace()) if rx is not None else ''
        if bad:
            msg = tr('Replace error: %s') % bad
            self.useBtn.setEnabled(False)
        self.error.setText(msg.replace('\n', ' '))
        self.error.setStyleSheet('color: %s' % theme.C['error'])
        self.error.setVisible(bool(msg))
        self._try(rx, None if bad else g.getReplace())

    def _explain(self, find):
        self.tree.clear()
        try:
            rows = regexhelp.explain(find, self.dotall) if find else []
        except (IndexError, AttributeError, KeyError, ValueError, TypeError):
            rows = []                      # costrutto raro non previsto: la prova sul testo resta
        parents = {-1: self.tree.invisibleRootItem()}
        for depth, start, end, text in rows:
            item = QtWidgets.QTreeWidgetItem([_ltr(find[start:end]), text])
            item.setData(0, Qt.UserRole, (start, end))
            item.setFont(0, self._mono)
            item.setToolTip(0, find[start:end])
            item.setToolTip(1, text)
            parents[depth - 1].addChild(item)
            parents[depth] = item
        self.tree.expandAll()
        self.tree.resizeColumnToContents(0)
        self.tree.setColumnWidth(0, min(self.tree.columnWidth(0) + 12, 300))

    def _try(self, rx, replace):
        text = self.text.toPlainText()[:MAX_TEXT]
        sels, n = [], 0
        out, last = [], 0
        fmt = QtGui.QTextCharFormat()
        fmt.setBackground(theme.color('match_bg'))
        fmt.setForeground(theme.color('match_text'))
        # Qt conta due posizioni per i caratteri oltre U+FFFF (es. le emoji)
        wide = [i for i, c in enumerate(text) if c > '\uffff']

        def pos(i):
            return i + sum(1 for w in wide if w < i)
        expand = globals.begin(replace) if replace is not None else None
        for m in (rx.finditer(text) if rx is not None else ()):
            n += 1
            if n <= MAX_SHOWN:
                sel = QtWidgets.QTextEdit.ExtraSelection()
                cur = self.text.textCursor()
                cur.setPosition(pos(m.start()))
                cur.setPosition(pos(m.end()), QtGui.QTextCursor.KeepAnchor)
                sel.cursor, sel.format = cur, fmt
                sels.append(sel)
            if replace is not None:
                out += (text[last:m.start()], expand(m))
                last = m.end()
        self.text.setExtraSelections(sels)
        self.count.setText('' if rx is None else tr('1 match') if n == 1 else tr('%s matches') % n)
        self.result.setPlainText(''.join(out) + text[last:])
        if sels:                           # la prima corrispondenza e' sempre in vista
            bar = self.text.verticalScrollBar()
            line = sels[0].cursor.blockNumber()
            if not bar.value() <= line < bar.value() + max(1, bar.pageStep() - 1):
                bar.setValue(max(0, line - 2))

    def _use(self):
        self._update()
        if self.useBtn.isEnabled():
            self.used.emit(self.find.text(), self.replace.text())
            self.accept()
