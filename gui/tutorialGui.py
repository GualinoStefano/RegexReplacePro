# -*- coding: utf-8 -*-
"""Tutorial sulle regex (menu Help): lezioni con esempi calcolati dal vivo.

I risultati evidenziati e i testi dopo la sostituzione non sono scritti nelle lezioni:
si ottengono con lo stesso motore della ricerca, quindi sono sempre quelli veri.
"Prova" apre il Regex helper con l'esempio e il suo testo (segnale tryRequested).
"""
import re
from html import escape

from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import Qt

import globals
import i18n
import theme
from gui import tutorialtext
from i18n import tr

_CODE = re.compile(r'`([^`]+)`')
_BOLD = re.compile(r'\*\*(.+?)\*\*')
_ITAL = re.compile(r'(?<![\w*])\*([^*]+)\*(?![\w*])')


def run(find, replace, sample):
    """-> ([(inizio, fine)], testo dopo la sostituzione o None), come li darebbe la ricerca."""
    g = globals.Regex(False, False, False, True, False, find, replace or '')
    rx = g.getRegex()
    if rx is None:
        return [], None
    spans = [m.span() for m in rx.finditer(sample)]
    return spans, (rx.sub(g.getReplace(), sample) if replace is not None else None)


class TutorialGui(QtWidgets.QDialog):
    tryRequested = QtCore.Signal(str, str, str)      # espressione, sostituzione, testo di prova
    _last = 0                                        # lezione aperta l'ultima volta

    def __init__(self, parent):
        super().__init__(parent)
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setWindowTitle(tr('Regex tutorial'))
        self.setWindowFlag(Qt.WindowMaximizeButtonHint, True)
        self.lang, self.ui, self.lessons = tutorialtext.lessons(i18n.current())
        self.setLayoutDirection(Qt.LeftToRight)      # testi in inglese o italiano anche con arabo/ebraico
        area = (parent or self).screen().availableGeometry()
        self.resize(min(1040, area.width() - 80), min(740, area.height() - 80))

        root = QtWidgets.QVBoxLayout(self)
        split = QtWidgets.QSplitter(Qt.Horizontal)
        split.setChildrenCollapsible(False)
        root.addWidget(split, 1)
        self.list = QtWidgets.QListWidget()
        self.list.setObjectName('pickerList')
        for title, *_ in self.lessons:
            self.list.addItem(title)
        self.list.setMinimumWidth(min(300, self.list.sizeHintForColumn(0) + 40))
        split.addWidget(self.list)
        self.page = QtWidgets.QTextBrowser()
        self.page.setOpenLinks(False)
        self.page.anchorClicked.connect(self._link)
        split.addWidget(self.page)
        split.setStretchFactor(0, 0)
        split.setStretchFactor(1, 1)

        row = QtWidgets.QHBoxLayout()
        self.prevBtn = QtWidgets.QPushButton(self.ui['prev'])
        self.nextBtn = QtWidgets.QPushButton(self.ui['next'])
        self.where = QtWidgets.QLabel()
        self.where.setObjectName('muted')
        close = QtWidgets.QPushButton(tr('Close'))
        self.prevBtn.clicked.connect(lambda: self.list.setCurrentRow(self.list.currentRow() - 1))
        self.nextBtn.clicked.connect(lambda: self.list.setCurrentRow(self.list.currentRow() + 1))
        close.clicked.connect(self.reject)
        for b in (self.prevBtn, self.nextBtn, close):
            b.setAutoDefault(False)
        row.addWidget(self.prevBtn)
        row.addWidget(self.nextBtn)
        row.addWidget(self.where)
        row.addStretch(1)
        row.addWidget(close)
        root.addLayout(row)

        self.list.currentRowChanged.connect(self._show)
        self.list.setCurrentRow(min(TutorialGui._last, len(self.lessons) - 1))
        self.list.setFocus()

    # ------------------------------------------------------------ pagina
    @staticmethod
    def _inline(text, code_style):
        """`codice`, **grassetto**, *corsivo*; il codice puo' stare dentro il grassetto."""
        codes = []

        def keep(m):
            codes.append('<code style="%s">%s</code>' % (code_style, escape(m.group(1), False)))
            return '\x00%d\x00' % (len(codes) - 1)
        out = escape(_CODE.sub(keep, text), False)
        out = _ITAL.sub(r'<i>\1</i>', _BOLD.sub(r'<b>\1</b>', out))
        return re.sub('\x00(\\d+)\x00', lambda m: codes[int(m.group(1))], out)

    def _html(self, index):
        c = theme.C
        code = 'font-family:Consolas,monospace; background:%s; color:%s' % (c['hover'], c['text'])
        mono = 'font-family:Consolas,monospace; white-space:pre'
        title, paras, table, examples = self.lessons[index]
        h = ['<h2 style="color:%s">%s</h2>' % (c['accent'], escape(title))]
        for p in paras:
            h.append('<p style="line-height:130%%">%s</p>' % self._inline(p, code))
        if table:
            h.append('<table cellspacing="0" cellpadding="5" style="border-collapse:collapse; margin:4px 0 10px 0">')
            for sym, meaning in table:
                h.append('<tr><td style="%s; border-bottom:1px solid %s"><b>%s</b></td>'
                         '<td style="border-bottom:1px solid %s">%s</td></tr>'
                         % (code, c['border'], escape(sym), c['border'], self._inline(meaning, code)))
            h.append('</table>')
        for n, (find, replace, sample, note) in enumerate(examples):
            spans, result = run(find, replace, sample)
            marked, last = [], 0
            for a, b in spans:
                marked.append(escape(sample[last:a]))
                marked.append('<span style="background:%s; color:%s">%s</span>'
                              % (c['match_bg'], c['match_text'], escape(sample[a:b]) or '&#8203;'))
                last = b
            marked.append(escape(sample[last:]))
            rows = [(self.ui['find'], '<span style="%s"><b>%s</b></span>' % (mono, escape(find)))]
            if replace is not None:
                rows.append((self.ui['replace'], '<span style="%s">%s</span>'
                             % (mono, escape(replace) if replace else '<i>%s</i>' % escape(self.ui['empty']))))
            rows.append((self.ui['text'], '<span style="%s">%s</span>' % (mono, ''.join(marked).replace('\n', '<br>'))))
            count = len(spans)
            rows.append((self.ui['matches'], str(count) if count else self.ui['none']))
            if result is not None:
                rows.append((self.ui['result'], '<span style="%s; background:%s">%s</span>'
                             % (mono, c['repl_bg'], escape(result).replace('\n', '<br>') or '&nbsp;')))
            h.append('<table width="100%%" cellspacing="0" cellpadding="6" style="margin:12px 0 2px 0; '
                     'border:1px solid %s; background:%s">' % (c['border'], c['panel']))
            for label, value in rows:
                h.append('<tr><td width="1%%" style="color:%s; white-space:nowrap">%s</td><td>%s</td></tr>'
                         % (c['muted'], escape(label), value))
            h.append('<tr><td></td><td>%s &nbsp; <a href="try:%d" style="color:%s">▶ %s</a></td></tr></table>'
                     % (self._inline(note, code), n, c['accent'], escape(self.ui['try'])))
        return ''.join(h)

    def _show(self, index):
        if index < 0:
            return
        TutorialGui._last = index
        self.page.setHtml(self._html(index))
        self.prevBtn.setEnabled(index > 0)
        self.nextBtn.setEnabled(index < len(self.lessons) - 1)
        self.where.setText(self.ui['lesson'] % (index + 1, len(self.lessons)))

    def _link(self, url):
        s = url.toString()
        if s.startswith('try:'):
            find, replace, sample, _ = self.lessons[self.list.currentRow()][3][int(s[4:])]
            self.tryRequested.emit(find, replace or '', sample)

    def restyle(self):
        """Colori del nuovo tema."""
        self._show(self.list.currentRow())
