# -*- coding: utf-8 -*-
"""Editor veloce nel pannello di destra: le righe intorno a quella scelta, modificabili sul posto.

Mostra solo quel tratto (veloce anche con file enormi) e salvando riscrive solo quello: il resto
del file, la codifica e i fine riga restano com'erano. Se nel frattempo il file e' cambiato,
non lo tocca. Lo apre PreviewPane, uno alla volta.
"""
import gzip
import os

from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import Qt

import Modules
import globals
import textcodec
import theme
from gui.preview import CodeView
from i18n import tr
from SrObjects import textregion
from SrObjects.mpworker import _clean

CONTEXT = 30                  # righe sopra e sotto
MAX_CHARS = 300000            # oltre (file minificati) Qt si blocca: si usa l'editor normale


class _Code(CodeView):
    """Il testo, con i numeri di riga veri del file e la riga del cursore evidenziata."""
    saveRequested = QtCore.Signal()
    closeRequested = QtCore.Signal()

    def __init__(self, parent=None):
        self.first = 1
        super().__init__(parent)
        self.setReadOnly(False)
        self.setTextInteractionFlags(Qt.TextEditorInteraction)
        self.setTabStopDistance(4 * self.fontMetrics().horizontalAdvance(' '))
        self.match = None             # cursore sul testo trovato: segue le modifiche
        self.cursorPositionChanged.connect(self.mark)

    def gutterWidth(self):
        digits = len(str(self.first + self.blockCount()))
        return 18 + self.fontMetrics().horizontalAdvance('9') * max(digits, 3)

    def lineNumber(self, block):
        return self.first + block

    def mark(self):
        line = QtWidgets.QTextEdit.ExtraSelection()
        line.cursor = self.textCursor()
        line.cursor.clearSelection()
        line.format.setBackground(theme.color('hover'))
        line.format.setProperty(QtGui.QTextFormat.FullWidthSelection, True)
        marks = [line]
        if self.match is not None and self.match.hasSelection():
            hit = QtWidgets.QTextEdit.ExtraSelection()
            hit.cursor = self.match
            hit.format.setBackground(theme.color('match_bg'))
            hit.format.setForeground(theme.color('match_text'))
            marks.append(hit)
        self.setExtraSelections(marks)
        self.current_line = self.textCursor().blockNumber()
        self.gutter.update()

    def event(self, e):
        # Ctrl+S ed Esc sono anche scorciatoie della finestra (salva la ricerca, ferma)
        if e.type() == QtCore.QEvent.ShortcutOverride and \
                (e.matches(QtGui.QKeySequence.Save) or e.key() == Qt.Key_Escape):
            e.accept()
            return True
        return super().event(e)

    def keyPressEvent(self, e):
        if e.matches(QtGui.QKeySequence.Save):
            self.saveRequested.emit()
        elif e.key() == Qt.Key_Escape:
            self.closeRequested.emit()
        else:
            super().keyPressEvent(e)
        e.accept()


class InlineEditor(QtWidgets.QFrame):
    saved = QtCore.Signal(str, int, int, int)     # testo del file, inizio del tratto, fine prima, fine ora
    closeRequested = QtCore.Signal()
    openRequested = QtCore.Signal()

    def __init__(self, parent, path, line, column=None, m=None):
        """m: match da evidenziare, se e' su quella riga. column None = cursore sul match."""
        super().__init__(parent)
        self.setObjectName('inlineEdit')
        self.path = path
        lay = QtWidgets.QVBoxLayout(self)
        lay.setContentsMargins(8, 4, 6, 6)
        lay.setSpacing(4)
        head = QtWidgets.QHBoxLayout()
        head.setSpacing(6)
        self.title = QtWidgets.QLabel()
        self.title.setObjectName('previewTitle')
        self.title.setMinimumWidth(40)
        self.saveBtn = QtWidgets.QPushButton()
        self.saveBtn.clicked.connect(self.save)
        self.openBtn = QtWidgets.QPushButton()
        self.openBtn.clicked.connect(self.openRequested)
        self.closeBtn = QtWidgets.QPushButton()
        self.closeBtn.clicked.connect(self.closeRequested)
        head.addWidget(self.title, 1)
        for b in (self.saveBtn, self.openBtn, self.closeBtn):
            b.setObjectName('small')
            head.addWidget(b)
        lay.addLayout(head)
        self.code = _Code(self)
        self.code.saveRequested.connect(self.save)
        self.code.closeRequested.connect(self.closeRequested)
        self.code.document().modificationChanged.connect(self._changed)
        self.code.blockCountChanged.connect(lambda *_: self._changed())
        lay.addWidget(self.code, 1)
        self.setFocusProxy(self.code)
        self.ok = self._load(line, column, m)
        self.retranslate()

    # ------------------------------------------------------------ testo
    def _opener(self):
        return gzip.open if globals.GZ_RE.match(self.path) else open

    def _read(self):
        with self._opener()(self.path, 'rb') as f:
            return f.read()

    def _shown(self):
        # toPlainText() cambierebbe gli spazi unificatori in spazi normali
        return self.code.document().toRawText().replace('\u2029', '\n')

    def _load(self, line, column, m):
        """Falso se qui non si puo' modificare (illeggibile, righe enormi, caratteri che Qt perde)."""
        try:
            self._data = self._read()
        except (OSError, EOFError):
            return False
        s = Modules.Settings
        self._text, self.encoding = textcodec.decode_bytes(
            self._data, str(s['auto_encoding']) == '1', [s['encoding%d' % i] for i in range(1, 5)])
        start, end = (m[5], m[6]) if m else (0, 0)
        # il file puo' essere cambiato dopo la ricerca: allora vale solo il numero di riga
        valid = m is not None and end <= len(self._text) and _clean(self._text[start:end]).startswith(m[3])
        self._from, self._to, self.code.first, row = textregion.around(
            self._text, None, line, CONTEXT)
        valid = valid and self._from <= start <= self._to
        if self._to - self._from > MAX_CHARS:
            return False
        shown = textregion.show(self._text[self._from:self._to])
        self.code.setPlainText(shown)
        if self._shown() != shown:
            return False
        doc = self.code.document()
        cur = self.code.textCursor()
        block = doc.findBlockByNumber(row)
        cur.setPosition(block.position() + min(column or 0, block.length() - 1))
        if valid:
            def pos(offset):             # per Qt i caratteri oltre U+FFFF (es. le emoji) valgono due
                part = textregion.show(self._text[self._from:min(offset, self._to)])
                return len(part) + sum(c > '\uffff' for c in part)
            if column is None:
                cur.setPosition(pos(start))
            hit = QtGui.QTextCursor(doc)
            hit.setPosition(pos(start))
            hit.setPosition(pos(end), QtGui.QTextCursor.KeepAnchor)
            self.code.match = hit
        self.code.setTextCursor(cur)
        self.code.mark()
        return True

    def isModified(self):
        return self.code.document().isModified()

    def save(self):
        """-> falso se non e' stato possibile salvare (l'editor resta com'e')."""
        if not self.isModified():
            return True
        try:
            if self._read() != self._data:
                QtWidgets.QMessageBox.warning(self.window(), tr('Save'), tr(
                    'Another program has changed this file: it was not saved. '
                    'Copy your changes, close this editor and open it again.'))
                return False
        except (OSError, EOFError) as e:
            QtWidgets.QMessageBox.critical(self.window(), tr('Error'), str(e))
            return False
        old = self._text[self._from:self._to]
        new = textregion.rebuild(old, self._shown(), '\r\n' if '\r\n' in self._text else '\n')
        text = self._text[:self._from] + new + self._text[self._to:]
        encoding = self.encoding
        try:
            data = textcodec.encode_text(text, encoding)
        except UnicodeEncodeError:
            if QtWidgets.QMessageBox.question(
                    self.window(), tr('Encoding'),
                    tr('The text contains characters that cannot be saved in %s.\nSave it as UTF-8?') % encoding) \
                    != QtWidgets.QMessageBox.Yes:
                return False
            encoding = 'utf-8'
            data = text.encode(encoding)
        try:
            with self._opener()(self.path, 'wb') as f:
                f.write(data)
        except OSError as e:
            QtWidgets.QMessageBox.critical(self.window(), tr('Error'), str(e))
            return False
        self._data, self._text, self.encoding = data, text, encoding
        before, self._to = self._to, self._from + len(new)
        self.code.document().setModified(False)
        self.saved.emit(text, self._from, before, self._to)
        return True

    def mayClose(self):
        """Chiede che fare delle modifiche non salvate. -> falso = resta aperto."""
        if not self.isModified():
            return True
        box = QtWidgets.QMessageBox(self.window())
        box.setIcon(QtWidgets.QMessageBox.Question)
        box.setWindowTitle(tr('Save'))
        box.setText(tr('Save the changes to %s?') % os.path.basename(self.path))
        yes = box.addButton(tr('Save'), QtWidgets.QMessageBox.AcceptRole)
        no = box.addButton(tr("Don't save"), QtWidgets.QMessageBox.DestructiveRole)
        cancel = box.addButton(tr('Cancel'), QtWidgets.QMessageBox.RejectRole)
        box.setDefaultButton(yes)
        box.setEscapeButton(cancel)
        box.exec()
        if box.clickedButton() is yes:
            return self.save()
        return box.clickedButton() is no

    # ------------------------------------------------------------ aspetto
    def _changed(self, *_):
        self.saveBtn.setEnabled(self.isModified())
        first = self.code.first
        self.title.setText('%s%s  ·  %s' % (
            '● ' if self.isModified() else '', os.path.basename(self.path),
            tr('Lines %s–%s') % (first, first + self.code.blockCount() - 1)))

    def retranslate(self):
        self.saveBtn.setText(tr('Save'))
        self.saveBtn.setToolTip('Ctrl+S')
        self.openBtn.setText(tr('Open in editor'))
        self.closeBtn.setText(tr('Close'))
        self.closeBtn.setToolTip('Esc')
        self.title.setToolTip(self.path)
        self._changed()

    def place(self):
        """(riga del cursore, posizione del suo inizio nel testo salvato)"""
        line = self.code.lineNumber(self.code.textCursor().blockNumber())
        return line, textregion.around(self._text, None, line, 0)[0]
