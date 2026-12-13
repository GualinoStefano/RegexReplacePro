# -*- coding: utf-8 -*-
"""Editor interno: apre e salva il file nella sua codifica originale
(UTF-8, UTF-8 con BOM, UTF-16, cp1252, ...) e con i suoi fine riga."""
import gzip
import os
import re

from PySide6 import QtCore, QtGui, QtWidgets

import Modules
import textcodec
from i18n import tr
from SrObjects import textregion

_GZ = re.compile(r'.*\.gz$', re.I)
_TGZ = re.compile(r'.*\.(tar\.gz|tgz)$', re.I)


class Notepad(QtWidgets.QDialog):

    def __init__(self, parent, fname='', match_start='', match_end='', compressed_sub_file=''):
        super().__init__(parent)
        self.parent = parent
        self.match_start = match_start
        self.match_end = match_end
        self.fname = fname
        self.compressed_sub_file = compressed_sub_file
        self.encoding = 'utf-8'
        self.newline = '\n'
        self.setWindowTitle(fname)

        self.main_layout = QtWidgets.QVBoxLayout(self)
        self.textEdit = QtWidgets.QPlainTextEdit(self)
        self.textEdit.setLineWrapMode(QtWidgets.QPlainTextEdit.NoWrap)
        font = QtGui.QFontDatabase.systemFont(QtGui.QFontDatabase.FixedFont)
        self.textEdit.setFont(font)
        self.main_layout.addWidget(self.textEdit)

        bar = QtWidgets.QHBoxLayout()
        self.infoLabel = QtWidgets.QLabel('')
        self.SaveButton = QtWidgets.QPushButton(tr('Save'))
        self.SaveButton.clicked.connect(self.save)
        self.CloseButton = QtWidgets.QPushButton(tr('Close'))
        self.CloseButton.clicked.connect(self.close)
        bar.addWidget(self.infoLabel)
        bar.addStretch(1)
        bar.addWidget(self.SaveButton)
        bar.addWidget(self.CloseButton)
        self.main_layout.addLayout(bar)

        self.loadFileContent()
        self.resize(800, 500)

    def _is_gz(self):
        return _GZ.match(self.fname) and not _TGZ.match(self.fname)

    def loadFileContent(self):
        opener = gzip.open if self._is_gz() else open
        try:
            with opener(self.fname, 'rb') as f:
                data = f.read()
        except OSError as e:
            QtWidgets.QMessageBox.critical(self, tr('Error'), str(e))
            self.SaveButton.setEnabled(False)
            return

        s = Modules.Settings
        content, self.encoding = textcodec.decode_bytes(
            data, str(s['auto_encoding']) == '1', [s['encoding%d' % i] for i in range(1, 5)])
        self.newline = '\r\n' if '\r\n' in content else '\n'
        self.content = content
        self.infoLabel.setText('%s  |  %s' % (self.encoding, 'CRLF' if self.newline == '\r\n' else 'LF'))

        self.textEdit.setPlainText(content)
        if self.match_start != '' and self.match_start is not None:
            start, end = int(self.match_start), int(self.match_end)
            # QPlainTextEdit elimina i \r: correggiamo gli offset
            start -= content.count('\r', 0, start)
            end -= content.count('\r', 0, end)
            # per Qt i caratteri oltre U+FFFF (es. le emoji) occupano due posizioni
            shown = content.replace('\r', '')
            start, end = (p + len(re.findall('[\U00010000-\U0010ffff]', shown[:p])) for p in (start, end))
            cursor = self.textEdit.textCursor()
            cursor.setPosition(start)
            cursor.setPosition(end, QtGui.QTextCursor.KeepAnchor)
            self.textEdit.setTextCursor(cursor)
            self.textEdit.centerCursor()

    def save(self):
        # toRawText: toPlainText cambierebbe gli spazi unificatori in spazi normali
        text = self.textEdit.document().toRawText().replace('\u2029', '\n')
        text = textregion.rebuild(self.content, text, self.newline)
        try:
            data = textcodec.encode_text(text, self.encoding)
        except UnicodeEncodeError:
            answer = QtWidgets.QMessageBox.question(
                self, tr('Encoding'),
                tr('The text contains characters that cannot be saved in %s.\nSave it as UTF-8?') % self.encoding)
            if answer != QtWidgets.QMessageBox.Yes:
                return
            self.encoding = 'utf-8'
            data = text.encode('utf-8')
        opener = gzip.open if self._is_gz() else open
        try:
            with opener(self.fname, 'wb') as f:
                f.write(data)
        except OSError as e:
            QtWidgets.QMessageBox.critical(self, tr('Error'), str(e))
            return
        self.close()
