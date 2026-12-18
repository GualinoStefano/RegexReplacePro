# -*- coding: utf-8 -*-
"""Anteprima del file con il match corrente e l'anteprima della sostituzione."""
import bisect
import re
import gzip
import os
import tarfile
import zipfile
from html import escape

from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import Qt

import Modules
import docreader
import globals
import textcodec
import theme
from i18n import tr
from SrObjects import textregion
from SrWidgets.elidedlabel import ElidedLabel

MAX_PREVIEW_BYTES = 30 * 1024 * 1024
MAX_HIGHLIGHTS = 3000
# Qt impiega secondi a disporre una riga di milioni di caratteri (es. JavaScript compresso):
# delle righe piu' lunghe si mostra solo un tratto intorno alla corrispondenza
MAX_LINE = 5000


class _Gutter(QtWidgets.QWidget):
    def __init__(self, editor):
        super().__init__(editor)
        self.editor = editor

    def sizeHint(self):
        return QtCore.QSize(self.editor.gutterWidth(), 0)

    def paintEvent(self, event):
        self.editor.paintGutter(event)


class CodeView(QtWidgets.QPlainTextEdit):
    """Editor in sola lettura con numeri di riga."""

    def __init__(self, parent=None):
        super().__init__(parent)
        # percorsi e codice si leggono da sinistra anche con arabo, persiano, ebraico
        self.setLayoutDirection(Qt.LeftToRight)
        self.setReadOnly(True)
        self.setLineWrapMode(QtWidgets.QPlainTextEdit.NoWrap)
        self.setFont(QtGui.QFontDatabase.systemFont(QtGui.QFontDatabase.FixedFont))
        self.setTextInteractionFlags(Qt.TextSelectableByMouse | Qt.TextSelectableByKeyboard)
        self.gutter = _Gutter(self)
        self.current_line = -1
        self.blockCountChanged.connect(self._update_margins)
        self.updateRequest.connect(self._update_gutter)
        self._update_margins()

    def gutterWidth(self):
        digits = len(str(max(1, self.blockCount())))
        return 18 + self.fontMetrics().horizontalAdvance('9') * max(digits, 3)

    def lineNumber(self, block):
        return block + 1

    def _update_margins(self, *_):
        self.setViewportMargins(self.gutterWidth(), 0, 0, 0)

    def _update_gutter(self, rect, dy):
        if dy:
            self.gutter.scroll(0, dy)
        else:
            self.gutter.update(0, rect.y(), self.gutter.width(), rect.height())

    def resizeEvent(self, e):
        super().resizeEvent(e)
        cr = self.contentsRect()
        self.gutter.setGeometry(QtCore.QRect(cr.left(), cr.top(), self.gutterWidth(), cr.height()))

    def paintGutter(self, event):
        painter = QtGui.QPainter(self.gutter)
        painter.setLayoutDirection(Qt.LeftToRight)
        painter.fillRect(event.rect(), theme.color('alt'))
        block = self.firstVisibleBlock()
        num = block.blockNumber()
        top = round(self.blockBoundingGeometry(block).translated(self.contentOffset()).top())
        bottom = top + round(self.blockBoundingRect(block).height())
        w = self.gutter.width() - 8
        h = self.fontMetrics().height()
        while block.isValid() and top <= event.rect().bottom():
            if block.isVisible() and bottom >= event.rect().top():
                cur = num == self.current_line
                painter.setPen(theme.color('accent' if cur else 'muted'))
                f = painter.font()
                f.setBold(cur)
                painter.setFont(f)
                painter.drawText(0, top, w, h, Qt.AlignRight, str(self.lineNumber(num)))
            block = block.next()
            top = bottom
            bottom = top + round(self.blockBoundingRect(block).height())
            num += 1


class _View(CodeView):
    lineActivated = QtCore.Signal(int, int)      # doppio clic: riga e colonna

    def mouseDoubleClickEvent(self, e):
        if e.button() == Qt.LeftButton:
            cur = self.cursorForPosition(e.position().toPoint())
            self.lineActivated.emit(self.lineNumber(cur.blockNumber()), cur.positionInBlock())
            e.accept()
        else:
            super().mouseDoubleClickEvent(e)


class _Popup(QtWidgets.QDialog):
    """Finestra dell'editor veloce, davanti al programma (che resta bloccato finche' e' aperta)."""
    _geo = None                      # posizione e dimensioni scelte dall'utente (fino alla chiusura del programma)

    def __init__(self, pane, editor):
        super().__init__(pane.window())
        self.pane = pane
        self.setWindowTitle(os.path.basename(editor.path))
        self.setWindowFlag(Qt.WindowMaximizeButtonHint, True)
        self.setWindowModality(Qt.WindowModal)
        lay = QtWidgets.QVBoxLayout(self)
        lay.setContentsMargins(4, 4, 4, 4)
        lay.addWidget(editor)
        if _Popup._geo is None or not self.restoreGeometry(_Popup._geo):
            main = pane.window().frameGeometry()
            self.resize(max(640, int(main.width() * 0.75)), max(420, int(main.height() * 0.8)))
            r = self.frameGeometry()
            r.moveCenter(main.center())
            self.move(r.topLeft())

    def done(self, result):          # Esc e la X della finestra: chiude l'editor (che chiede se salvare)
        self.pane.closeEditor()

    def finish(self):
        _Popup._geo = self.saveGeometry()
        super().done(0)
        self.deleteLater()


class PreviewPane(QtWidgets.QWidget):
    """Doppio clic su una riga: l'editor veloce (inlineedit.py) si apre in una finestra."""
    openRequested = QtCore.Signal()
    openAtRequested = QtCore.Signal(str, int, int)       # percorso, riga, posizione: editor predefinito
    edited = QtCore.Signal(object, str, int, int, int)   # dict del file + InlineEditor.saved

    def __init__(self, parent=None):
        super().__init__(parent)
        lay = QtWidgets.QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)

        self.head = QtWidgets.QWidget()
        head = QtWidgets.QHBoxLayout(self.head)
        head.setContentsMargins(0, 0, 0, 0)
        self.title = QtWidgets.QLabel(tr('No result selected'))
        self.title.setObjectName('previewTitle')
        self.title.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.title.setMinimumWidth(40)      # un nome lungo non spinge fuori il pulsante
        self.info = ElidedLabel()
        self.info.setObjectName('muted')
        self.openBtn = QtWidgets.QPushButton(tr('Open in editor'))
        self.openBtn.setEnabled(False)
        self.openBtn.clicked.connect(self.openRequested)
        head.addWidget(self.title, 1)
        head.addWidget(self.info)
        self.editBtn = QtWidgets.QPushButton(tr('Edit here'))
        self.editBtn.setEnabled(False)
        self.editBtn.clicked.connect(lambda: self.edit())
        head.addWidget(self.editBtn)
        head.addWidget(self.openBtn)
        lay.addWidget(self.head)

        self.view = _View(self)
        self.view.lineActivated.connect(self.edit)
        lay.addWidget(self.view, 1)

        self.replaceBox = QtWidgets.QLabel()
        self.replaceBox.setLayoutDirection(Qt.LeftToRight)
        self.replaceBox.setTextFormat(Qt.RichText)
        self.replaceBox.setWordWrap(True)
        self.replaceBox.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.replaceBox.setVisible(False)
        lay.addWidget(self.replaceBox)

        self.editor = None       # editor veloce aperto, e il dict del suo file
        self._edited = None
        self._popup = None       # la sua finestra
        self._last = (None, None, None, None)    # ultima richiesta di showMatch
        self._asking = False
        self._saving = False

        self._key = None
        self._text = ''          # testo come mostrato (solo \n)
        self._raw = ''           # testo decodificato originale (offset del motore)
        self._crlf = []          # posizioni dei \r\n nel testo originale
        self._enc = ''
        self._long = []          # righe troppo lunghe: (inizio, fine) in _text
        self._wide = []          # posizioni mostrate dei caratteri che per Qt ne valgono due (es. emoji)
        self._cuts = None        # tratti non mostrati: (inizio, fine) in _text; None = testo da mostrare
        self._sig = None         # impronta di _raw (textcodec.text_signature), calcolata se serve

    # ------------------------------------------------------------ caricamento
    def _read(self, path, sub):
        return read_bytes(path, sub)

    def _load(self, path, sub):
        key = (path, sub, os.path.getmtime(path) if os.path.exists(path) else 0)
        if key == self._key:
            return True
        if not sub and docreader.kind(path):
            # documento Office/PDF: stesso testo estratto usato dal motore
            # (cosi' gli offset dei match coincidono)
            try:
                raw, self._enc = docreader.extract(path), docreader.label(path)
            except docreader.DocumentError as e:
                self._key = None
                self.view.setPlainText('')
                self.info.setText(str(e))
                return False
        else:
            try:
                data = self._read(path, sub)
            except (OSError, KeyError, zipfile.BadZipFile, tarfile.TarError, EOFError) as e:
                self._key = None
                self.view.setPlainText('')
                self.info.setText(str(e))
                return False
            s = Modules.Settings
            raw, self._enc = textcodec.decode_bytes(
                data, str(s['auto_encoding']) == '1', [s['encoding%d' % i] for i in range(1, 5)])
        self._raw = raw
        self._sig = None
        crlf, i = [], raw.find('\r\n')
        while i >= 0:
            crlf.append(i)
            i = raw.find('\r\n', i + 2)
        self._crlf = crlf
        self._text = raw.replace('\r\n', '\n').replace('\r', '\n')
        self._long, start = [], 0
        if len(self._text) > MAX_LINE:
            for line in self._text.split('\n'):
                if len(line) > MAX_LINE:
                    self._long.append((start, start + len(line)))
                start += len(line) + 1
        self._cuts = None
        self._key = key
        return True

    def _show_text(self, pos):
        """Mette il testo nell'editor; delle righe lunghissime solo il tratto intorno a pos."""
        cuts = []
        for a, b in self._long:
            s = max(a, min(pos - MAX_LINE // 4, b - MAX_LINE)) if a <= pos <= b else a
            s = a + (s - a) // 1000 * 1000       # a passi: tra match vicini il testo non cambia
            if s > a:
                cuts.append((a, s))
            e = s + MAX_LINE
            if b - e > 1000:                     # vicino alla fine si mostra tutto il resto
                cuts.append((e, b))
        if cuts == self._cuts:
            return
        self._cuts = cuts
        parts, i = [], 0
        for x, y in cuts:
            parts += [self._text[i:x], '…']
            i = y
        shown = ''.join(parts) + self._text[i:] if cuts else self._text
        self._wide = [m.start() for m in re.finditer('[\U00010000-\U0010ffff]', shown)]
        self.view.setPlainText(shown)

    def _pos(self, offset):
        """offset nel testo originale -> posizione nell'editor (i \\r\\n diventano \\n)."""
        pos = offset - bisect.bisect_left(self._crlf, offset)
        shift = 0
        for x, y in self._cuts or ():
            if pos < x:
                break
            if pos < y:
                pos = x                          # nel tratto non mostrato: sul segno "…"
                break
            shift += y - x - 1
        pos -= shift
        return pos + bisect.bisect_left(self._wide, pos)

    # ------------------------------------------------------------ editor veloce
    def edit(self, line=None, column=None):
        """Modifica qui il file mostrato, intorno a una riga (None = quella del match corrente).
        Archivi, documenti e righe enormi vanno all'editor predefinito."""
        r, m = self._last[0], self._last[1]
        if r is None or r.get('error') or self._key is None or self.editor is not None:
            return
        current = self.view.current_line + 1 if m else 0
        line = line or current or 1
        if self._cuts:
            column = None                        # riga mostrata a pezzi: la colonna non corrisponde
        if not r['sub'] and not globals.ARCHIVE_RE.match(r['path']) and not docreader.kind(r['path']):
            from gui import inlineedit
            editor = inlineedit.InlineEditor(self, r['path'], line, column, m if line == current else None)
            if editor.ok:
                self.putEditor(editor, r)
                self._popup.activateWindow()
                editor.setFocus()
                editor.code.centerCursor()
                return
            editor.deleteLater()
        self.openAtRequested.emit(r['path'], line, textregion.around(self._raw, None, line, 0)[0])

    def putEditor(self, editor, r):
        self.editor, self._edited = editor, r
        editor.closeRequested.connect(self.closeEditor)
        editor.openRequested.connect(self._to_default_editor)
        editor.saved.connect(self._editor_saved)
        self._popup = _Popup(self, editor)
        self._popup.show()
        editor.show()

    def takeEditor(self):
        """Stacca l'editor senza chiuderlo (la finestra si rifa' quando cambia la lingua)."""
        editor, r = self.editor, self._edited
        if editor is not None:
            editor.closeRequested.disconnect(self.closeEditor)
            editor.openRequested.disconnect(self._to_default_editor)
            editor.saved.disconnect(self._editor_saved)
            editor.hide()
            editor.setParent(None)
        if self._popup is not None:
            self._popup.finish()
            self._popup = None
        self.editor = self._edited = None
        return editor, r

    def closeEditor(self, ask=True, show=True):
        """-> falso se l'utente vuole tenerlo aperto."""
        if self.editor is None:
            return True
        if ask and not self.editor.mayClose():
            return False
        line, same = self.editor.place()[0], self._edited is self._last[0]
        editor, _ = self.takeEditor()
        editor.deleteLater()
        self._key = None                         # il file puo' essere cambiato: si rilegge
        if show:
            self.showMatch(*self._last)
            if same and self._key is not None:   # si resta dove si stava modificando
                cur = self.view.textCursor()
                cur.setPosition(self.view.document().findBlockByNumber(
                    min(line, self.view.blockCount()) - 1).position())
                self.view.setTextCursor(cur)
                self.view.centerCursor()
            self.view.setFocus()
        return True

    def _to_default_editor(self):
        path = self._edited['path']
        if self.editor.mayClose():
            line, offset = self.editor.place()
            self.closeEditor(False)
            self.openAtRequested.emit(path, line, offset)

    def _editor_saved(self, *args):
        self._saving = True                      # la lista cambia i match: l'editor resta aperto
        try:
            self.edited.emit(self._edited, *args)
        finally:
            self._saving = False

    def _other_match(self):
        """Scelto un altro risultato con l'editor aperto: si chiude, chiedendo se ci sono modifiche."""
        self._asking = False
        self.closeEditor()

    # ------------------------------------------------------------ API
    def clear(self):
        self.closeEditor(False, False)
        self._last = (None, None, None, None)
        self.editBtn.setEnabled(False)
        self._key = None
        self.view.setPlainText('')
        self.view.current_line = -1
        self.title.setText(tr('No result selected'))
        self.info.setText('')
        self.openBtn.setEnabled(False)
        self.replaceBox.setVisible(False)

    def showMatch(self, r, m, regex=None, replace=None):
        before, self._last = self._last, (r, m, regex, replace)
        if self.editor is not None:
            # cambiati solo i campi, il tema o i match del file appena salvato: l'editor resta
            if not self._saving and (r is not before[0] or m != before[1]) and not self._asking:
                self._asking = True              # dopo: ora siamo dentro un clic sulla lista
                QtCore.QTimer.singleShot(0, self._other_match)
            return
        if r is None:
            self.clear()
            return
        self.openBtn.setEnabled(True)
        self.editBtn.setEnabled(not r.get('error'))
        name = os.path.basename(r['path']) + (('  ›  ' + r['sub']) if r['sub'] else '')
        self.title.setText(name)
        self.title.setToolTip(r['path'])
        if r.get('error'):
            self.view.setPlainText(r['error'])
            self.info.setText('')
            self._key = None
            return
        if not self._load(r['path'], r['sub']):
            return
        # dopo una sostituzione i match descrivono il file di prima: sul file scritto si evidenzia
        # il testo nuovo (r['after']); se il file e' cambiato ancora (Annulla, altri programmi) i vecchi
        after = r.get('after')
        if after is not None:
            if self._sig is None:
                self._sig = textcodec.text_signature(self._raw)
            if self._sig != r.get('after_sig'):
                after = None

        def span(i, mm):
            if after is not None and 2 * i + 1 < len(after):
                return after[2 * i], after[2 * i + 1]
            return mm[5], mm[6]
        if m is not None:
            ms = r['matches']
            cur = next((i for i in range(len(ms)) if ms[i][5] == m[5]), len(ms))
            ms_, me_ = span(cur, m)
        self._show_text(ms_ - bisect.bisect_left(self._crlf, ms_) if m is not None else 0)
        nl = 'CRLF' if self._crlf else 'LF'
        self.info.setText(tr('%s · %s · %s matches') % (self._enc, nl, r['count']))

        # tutti i match del file evidenziati, quello corrente piu' marcato
        sels = []
        fmt_all = QtGui.QTextCharFormat()
        bg = theme.color('match_bg')
        bg.setAlpha(110)
        fmt_all.setBackground(bg)
        for i, mm in enumerate(r['matches'][:MAX_HIGHLIGHTS]):
            a, b = span(i, mm)
            sel = QtWidgets.QTextEdit.ExtraSelection()
            cur = self.view.textCursor()
            cur.setPosition(self._pos(a))
            cur.setPosition(self._pos(b), QtGui.QTextCursor.KeepAnchor)
            if not cur.hasSelection():
                continue
            sel.cursor = cur
            sel.format = fmt_all
            sels.append(sel)

        if m is not None:
            line = QtWidgets.QTextEdit.ExtraSelection()
            lf = QtGui.QTextCharFormat()
            lf.setBackground(theme.color('hover'))
            lf.setProperty(QtGui.QTextFormat.FullWidthSelection, True)
            c = self.view.textCursor()
            c.setPosition(self._pos(ms_))
            line.cursor = c
            line.format = lf
            cur_sel = QtWidgets.QTextEdit.ExtraSelection()
            cf = QtGui.QTextCharFormat()
            cf.setBackground(theme.color('match_bg'))
            cf.setForeground(theme.color('match_text'))
            cf.setFontWeight(QtGui.QFont.Bold)
            cc = self.view.textCursor()
            cc.setPosition(self._pos(ms_))
            cc.setPosition(self._pos(me_), QtGui.QTextCursor.KeepAnchor)
            cur_sel.cursor = cc
            cur_sel.format = cf
            sels = [line] + sels + [cur_sel]
            self.view.current_line = c.blockNumber()
            nav = self.view.textCursor()
            nav.setPosition(self._pos(ms_))
            self.view.setTextCursor(nav)
            self.view.centerCursor()
        self.view.setExtraSelections(sels)
        self.view.gutter.update()
        if not r['sub'] and docreader.kind(r['path']):
            # i documenti Office/PDF vengono solo cercati: niente anteprima di sostituzione
            self.replaceBox.setText('<span style="color:%s">%s</span>' % (
                theme.C['muted'], escape(tr('%s document: search only. Replace never modifies Office or PDF files.')
                                         % self._enc)))
            self.replaceBox.setVisible(True)
            return
        if after is not None:
            self.replaceBox.setVisible(False)    # gia' sostituito: niente anteprima "prima/dopo"
            return
        self._show_replace(m, regex, replace)

    def _show_replace(self, m, regex, replace):
        if m is None or regex is None or replace is None:
            self.replaceBox.setVisible(False)
            return
        mo = regex.search(self._raw, m[5])
        if not mo or mo.start() != m[5]:
            self.replaceBox.setVisible(False)
            return
        try:
            new = _nth_text(regex, replace, self._raw, mo)
        except (re_error_types()) as e:
            self.replaceBox.setText('<span style="color:%s">%s</span>'
                                    % (theme.C['error'], escape(tr('Replace error: %s') % e)))
            self.replaceBox.setVisible(True)
            return
        pre, mt, post = m[2], m[3], m[4]
        c = theme.C
        span = '<span style="background:%s;color:%s">%s</span>'
        mono = 'font-family:Consolas,\'Courier New\',monospace'
        before = escape(pre) + (span % (c['del_bg'], c['text'], escape(mt) or '&nbsp;')) + escape(post)
        after = escape(pre) + (span % (c['repl_bg'], c['text'], escape(new.replace('\n', '↵')) or '&nbsp;')) \
            + escape(post)
        self.replaceBox.setText(
            '<div dir="ltr" align="left" style="%s">'
            '<span style="color:%s">%s</span><br>'
            '<span style="color:%s">−</span> %s<br>'
            '<span style="color:%s">+</span> %s</div>'
            % (mono, c['muted'], escape(tr('Replace preview — line %s') % m[0]), c['error'], before, c['accent'], after))
        self.replaceBox.setVisible(True)


READ_ERRORS = (OSError, KeyError, zipfile.BadZipFile, tarfile.TarError, EOFError)


def read_bytes(path, sub):
    """Contenuto di un file, o di un membro (sub) di un archivio zip/tar."""
    if sub:
        if globals.ZIP_RE.match(path):
            with zipfile.ZipFile(path) as z:
                return z.read(sub)
        with tarfile.open(path, 'r:*') as t:
            return t.extractfile(sub).read()
    if os.path.getsize(path) > MAX_PREVIEW_BYTES:
        raise OSError('file too large for preview')
    opener = gzip.open if globals.GZ_RE.match(path) else open
    with opener(path, 'rb') as f:
        return f.read()


def read_text(path, sub):
    """Testo decodificato come lo legge il motore (gli offset dei match valgono qui).
    Errori: READ_ERRORS."""
    s = Modules.Settings
    raw, _enc = textcodec.decode_bytes(read_bytes(path, sub), str(s['auto_encoding']) == '1',
                                       [s['encoding%d' % i] for i in range(1, 5)])
    return raw


def _nth_text(regex, replace, raw, mo):
    """Sostituzione del match mo; con un contatore prima si contano i match che lo precedono."""
    fn = globals.begin(replace)
    if getattr(fn, 'counts', False):
        for other in regex.finditer(raw):
            if other.start() >= mo.start():
                break
            fn(other)
    return fn(mo)


def replacement_text(regex, replace, raw, m):
    """Testo che prende il posto del match m (tupla del motore) in raw; None se il match non c'e' piu'.
    replace: funzione di globals.begin, la stessa per tutti i match del file, chiamata in ordine.
    Errori della sostituzione: re_error_types()."""
    mo = regex.search(raw, m[5])
    if not mo or mo.start() != m[5]:
        return None
    return replace(mo)


def re_error_types():
    import re
    return (re.error, IndexError)
