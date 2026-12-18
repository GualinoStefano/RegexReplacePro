# -*- coding: utf-8 -*-
"""Anteprima della sostituzione, un file alla volta, prima di modificare qualcosa.

Per ogni file mostra ogni riga com'e' (−) e come diventerebbe (+). Si sceglie:
sostituire in questo file, saltarlo, sostituire in tutti i file rimanenti, o annullare.
Niente viene scritto qui: alla fine `approved` dice in quali file sostituire."""
from html import escape

from PySide6 import QtCore, QtWidgets
from PySide6.QtCore import Qt

import Modules
import docreader
import globals
import theme
from i18n import tr
from gui import preview

MAX_ROWS = 300            # righe mostrate per file (come l'elenco dei risultati)
MAX_SHOWN = 400           # caratteri di contesto per lato, oltre si taglia con "…"


def replaceable(r):
    """Il file si puo' modificare: niente errori, ha dei match, non e' un documento Office/PDF."""
    return not r.get('error') and r['count'] and not (not r['sub'] and docreader.kind(r['path']))


def enabled():
    v = Modules.Settings['replace_review']
    return v not in (False, 0, '0', 'false', 'False')


def _clip(s, left):
    if len(s) <= MAX_SHOWN:
        return s
    return ('…' + s[-MAX_SHOWN:]) if left else (s[:MAX_SHOWN] + '…')


class ReplaceReview(QtWidgets.QDialog):
    """entries: [(risultato, esclusi)] con esclusi = indici dei match da lasciare
    (-1 = quelli oltre la lista mostrata), come in SrTreeWidget.selection()."""

    def __init__(self, parent, entries, regex, replace, safety=''):
        super().__init__(parent)
        self.entries = list(entries)
        self.regex, self.replace = regex, replace
        self.approved = []        # [(risultato, esclusi)] confermati
        self.skipped = 0
        self.pos = 0
        self.setWindowTitle(tr('Replace preview'))
        self.setMinimumSize(640, 420)
        self.resize(980, 620)

        v = QtWidgets.QVBoxLayout(self)
        self.counter = QtWidgets.QLabel()
        self.counter.setObjectName('muted')
        self.title = QtWidgets.QLabel()
        self.title.setTextInteractionFlags(Qt.TextSelectableByMouse)
        f = self.title.font()
        f.setBold(True)
        self.title.setFont(f)
        self.title.setLayoutDirection(Qt.LeftToRight)
        head = QtWidgets.QHBoxLayout()
        head.addWidget(self.title, 1)
        head.addWidget(self.counter)
        v.addLayout(head)
        self.info = QtWidgets.QLabel()
        self.info.setObjectName('muted')
        v.addWidget(self.info)

        self.view = QtWidgets.QTextBrowser()
        self.view.setOpenLinks(False)
        self.view.setLayoutDirection(Qt.LeftToRight)
        self.view.setLineWrapMode(QtWidgets.QTextEdit.NoWrap)
        v.addWidget(self.view, 1)

        if safety:
            note = QtWidgets.QLabel(safety)
            note.setObjectName('muted')
            note.setWordWrap(True)
            v.addWidget(note)

        self.always = QtWidgets.QCheckBox(tr('Show this preview before every replace'))
        self.always.setChecked(True)
        self.always.toggled.connect(lambda on: Modules.Settings.set('replace_review', bool(on)))

        row = QtWidgets.QHBoxLayout()
        row.addWidget(self.always)
        row.addStretch(1)
        self.thisBtn = QtWidgets.QPushButton(tr('Replace in this file'))
        self.skipBtn = QtWidgets.QPushButton(tr('Skip this file'))
        self.allBtn = QtWidgets.QPushButton(tr('Replace in all remaining files'))
        self.cancelBtn = QtWidgets.QPushButton(tr('Cancel'))
        for b in (self.thisBtn, self.skipBtn, self.allBtn, self.cancelBtn):
            b.setAutoDefault(False)
            row.addWidget(b)
        self.thisBtn.setDefault(True)
        self.thisBtn.clicked.connect(self.replace_this)
        self.skipBtn.clicked.connect(self.skip_this)
        self.allBtn.clicked.connect(self.replace_rest)
        self.cancelBtn.clicked.connect(self.reject)
        v.addLayout(row)
        self._show()

    # ------------------------------------------------------------ scelte
    def replace_this(self):
        self.approved.append(self.entries[self.pos])
        self._next()

    def skip_this(self):
        self.skipped += 1
        self._next()

    def replace_rest(self):
        self.approved.extend(self.entries[self.pos:])
        self.pos = len(self.entries)
        self._end()

    def everything(self):
        """Confermati tutti i file, senza salti."""
        return not self.skipped and len(self.approved) == len(self.entries)

    def reject(self):
        """Annulla (anche Esc o la X). Se qualche file e' gia' confermato si chiede cosa farne."""
        if self.approved and self.pos < len(self.entries):
            box = QtWidgets.QMessageBox(self)
            box.setIcon(QtWidgets.QMessageBox.Question)
            box.setWindowTitle(tr('Replace preview'))
            box.setText(tr('Replace in the %s files already confirmed?') % len(self.approved))
            yes = box.addButton(tr('Replace'), QtWidgets.QMessageBox.AcceptRole)
            no = box.addButton(tr('Replace nothing'), QtWidgets.QMessageBox.DestructiveRole)
            box.addButton(tr('Cancel'), QtWidgets.QMessageBox.RejectRole)   # torna all'anteprima
            box.exec()
            if box.clickedButton() is yes:
                self.accept()
                return
            if box.clickedButton() is not no:
                return
        self.approved = []
        super().reject()

    def _next(self):
        self.pos += 1
        if self.pos >= len(self.entries):
            self._end()
        else:
            self._show()

    def _end(self):
        if self.approved:
            self.accept()
        else:
            super().reject()

    # ------------------------------------------------------------ contenuto
    def _show(self):
        r, skip = self.entries[self.pos]
        n = len(self.entries)
        self.counter.setText(tr('File %s of %s') % (self.pos + 1, n)
                             + ('  ·  ' + tr('Files confirmed: %s') % len(self.approved) if self.approved else ''))
        self.title.setText(r['path'] + (('  ›  ' + r['sub']) if r['sub'] else ''))
        self.allBtn.setVisible(n - self.pos > 1)
        self.view.setHtml(self._html(r, skip))
        self.view.verticalScrollBar().setValue(0)
        self.view.horizontalScrollBar().setValue(0)
        self.thisBtn.setFocus()

    def _html(self, r, skip):
        c = theme.C
        mono = "font-family:Consolas,'Courier New',monospace"
        try:
            raw = preview.read_text(r['path'], r['sub'])
        except preview.READ_ERRORS as e:
            raw = None
            err = str(e)
        shown = [(i, m) for i, m in enumerate(r['matches']) if i not in skip][:MAX_ROWS]
        hidden = r['count'] - len(r['matches']) if -1 not in skip else 0
        total = len([i for i in range(len(r['matches'])) if i not in skip]) + hidden
        self.info.setText(tr('1 replacement in this file') if total == 1
                          else tr('%s replacements in this file') % total)
        if raw is None:
            return '<p style="color:%s">%s</p>' % (c['error'], escape(tr('Cannot read the file: %s') % err))
        mark = '<span style="background:%s;color:%s">%s</span>'
        out = ['<div dir="ltr" align="left" style="%s">' % mono]
        replace = globals.begin(self.replace)
        for i, m in shown:
            try:
                new = preview.replacement_text(self.regex, replace, raw, m)
            except preview.re_error_types() as e:
                out.append('<p style="color:%s">%s</p>' % (c['error'], escape(tr('Replace error: %s') % e)))
                break
            pre, mt, post = _clip(m[2], True), m[3], _clip(m[4], False)
            before = escape(pre) + (mark % (c['del_bg'], c['text'], escape(mt.replace('\n', '↵')) or '&nbsp;')) \
                + escape(post)
            if new is None:          # il file e' cambiato dopo la ricerca: il motore lo lascera' com'e'
                after = '<span style="color:%s">?</span>' % c['muted']
            else:
                after = escape(pre) + (mark % (c['repl_bg'], c['text'], escape(new.replace('\n', '↵')) or '&nbsp;')) \
                    + escape(post)
            out.append('<p style="margin:0 0 8px 0"><span style="color:%s">%s</span><br>'
                       '<span style="color:%s">−</span>&nbsp;%s<br>'
                       '<span style="color:%s">+</span>&nbsp;%s</p>'
                       % (c['muted'], escape(tr('Line %s') % m[0]), c['error'], before, c['accent'], after))
        more = total - len(shown)
        if more > 0:
            out.append('<p style="color:%s">%s</p>' % (c['muted'], escape(tr('… %s more matches not shown') % more)))
        out.append('</div>')
        return ''.join(out)
