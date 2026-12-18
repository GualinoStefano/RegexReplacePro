# -*- coding: utf-8 -*-
import multiprocessing
import sys

if __name__ == '__main__':
    # PRIMA di qualsiasi altra cosa: nell'eseguibile (cx_Freeze) i processi di
    # ricerca rilanciano l'exe; qui riconoscono di essere worker e non caricano Qt
    multiprocessing.freeze_support()

import json  # noqa: E402
import os  # noqa: E402
import queue  # noqa: E402
import threading  # noqa: E402
import time  # noqa: E402

from apppaths import RES_DIR as APP_DIR  # noqa: E402

os.chdir(APP_DIR)  # le immagini sono relative alla cartella dell'app
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

# console Windows (cp1252/cp850): forziamo UTF-8 per non crashare sui print
for _stream in (sys.stdout, sys.stderr):
    if _stream is not None and hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8', errors='replace')

from PySide6 import QtCore, QtGui, QtWidgets  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402

import version  # noqa: E402
import updater  # noqa: E402
import Modules  # noqa: E402
import globals  # noqa: E402
import theme  # noqa: E402
import explorermenu  # noqa: E402
import i18n  # noqa: E402
from i18n import tr  # noqa: E402
from gui import settingsGui, aboutGui, preview, savedGui, batchGui, regexGui, tutorialGui, reviewGui, replacelogGui  # noqa: E402
from SrWidgets import treewidget, combobox, elidedlabel, filefilter, picker  # noqa: E402
from SrObjects import condition, report, grabber, srcore, mpworker, replacelog  # noqa: E402

POLL_MS = 100  # frequenza di aggiornamento della GUI durante la ricerca
FLUSH_COST_FACTOR = 4   # dopo un aggiornamento della lista costato t, il prossimo tra almeno 4*t
FLUSH_MAX_WAIT = 2.0    # ... ma mai piu' di 2 s tra un aggiornamento e l'altro
# donazione diretta: pagina Donate di PayPal (conto Business "Stefano Gualino"). L'importo lo sceglie chi
# dona sulla pagina di PayPal (10, 20, 30 euro o un altro): PayPal ignora quello passato nel link.
PAYPAL_DONATE_URL = 'https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6'


def search_options():
    return (  # chiave nelle Settings, testo, tooltip
        ('caseSensitive', tr('Ignore case'), tr('Match upper and lower case alike')),
        ('wholeWord', tr('Whole word'), tr('Only whole words (plain text search)')),
        ('regularExpression', tr('Regex'), tr('Python regular expression. \\1 = whole match, \\2.. = your groups')),
        ('dotall', tr('Dot all'), tr('In regex mode "." also matches newlines')),
    )


def scope_options():
    return (
        ('subFolders', tr('Subfolders'), tr('Search in subfolders too')),
        ('zipfiles', tr('Archives'), tr('Look inside .zip, .tar, .tar.gz, .tgz, .tar.bz2')),
        ('msoffice', tr('Office'), tr('Also search Word, Excel, PowerPoint (.docx .xlsx .pptx) and LibreOffice\n'
                               '(.odt .ods .odp) documents, even if not in the file mask.\n'
                               'Search only: these files are never modified by Replace.')),
        ('pdf', tr('PDF'), tr('Also search PDF files, even if not in the file mask.\n'
                       'Search only: PDF files are never modified by Replace.')),
    )


class _UpdateResult(QtCore.QObject):
    """Risultato del controllo degli aggiornamenti, dal thread alla finestra: (info, errore, a mano)."""
    ready = QtCore.Signal(object, object, bool)


class _TimerLabel(QtWidgets.QLabel):
    """Tempo trascorso con un cronometro disegnato davanti, nel colore del testo."""

    def paintEvent(self, e):
        super().paintEvent(e)
        if self.text():
            r = self.contentsRect()
            x = r.right() - self.fontMetrics().horizontalAdvance(self.text()) - 18
            p = QtGui.QPainter(self)
            combobox.stopwatch(p, QtCore.QRect(x, r.center().y() - 7, 14, 14),
                               self.palette().color(QtGui.QPalette.WindowText))
            p.end()


class _Job(QtCore.QObject):
    """Proprietario di una ricerca fatta fuori dalla finestra (vedi _all_matches)."""
    srworking = True


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        theme.adopt(self)                  # prima dei widget: nascono gia' con lo stile giusto
        self.srworking = False
        self.settingsDialog = None
        self.grabber = None
        self.srcore = None
        self._t0 = 0.0
        self._next_flush = 0.0
        self._streaming = False
        self._done = None                  # dati del messaggio di fine ricerca
        self.treeWidget = None             # resta lo stesso anche cambiando lingua
        self._regex = None
        self._batch = None                 # MultiRegex dell'ultima ricerca, se fatta da "Multiple replace"
        self._review = False               # a ricerca finita: anteprima della sostituzione (gui/reviewGui.py)
        self._searched_in = ''             # cartella dell'ultima ricerca
        self._new_core = None              # crea un motore con i dati dell'ultima ricerca
        self._searched = None              # testo e opzioni dell'ultima ricerca (vedi _search_key)
        self._replace = None
        self._undo = None                  # ultima sostituzione annullabile (replacelog.Record)
        self._load_undo()                  # ... anche di una sessione precedente
        self._last_opts = {}
        self._cur = None
        self._appliedTheme = theme.theme_id(Modules.Settings['theme'])   # applicato da main()

        self.setWindowTitle('RegexReplace Pro %s' % version.version)
        self.setWindowIcon(QtGui.QIcon(os.path.join(APP_DIR, 'images', 'app.ico')))
        self.setMinimumSize(760, 480)
        self.setAcceptDrops(True)

        self._build_ui()

        self.pollTimer = QtCore.QTimer(self)
        self.pollTimer.setInterval(POLL_MS)
        self.pollTimer.timeout.connect(self._poll)

        self._restore_window()
        self._update_option_states()
        self._update_actions()
        self.searchInput.setFocus()

    # ================================================================ costruzione UI
    def _build_ui(self):
        """Tutto cio' che contiene testi. Richiamato anche al cambio di lingua: le parti
        vecchie vengono eliminate da Qt, la lista dei risultati passa in quelle nuove."""
        central = QtWidgets.QWidget(self)
        root = QtWidgets.QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addWidget(self._build_search_panel())
        root.addWidget(self._build_results(), 1)
        self.setCentralWidget(central)
        self._build_statusbar()
        self._build_menu()

    def _label(self, text):
        lbl = QtWidgets.QLabel(text)
        lbl.setObjectName('fieldLabel')
        return lbl

    def _chip(self, key, text, tip):
        b = QtWidgets.QToolButton()
        b.setObjectName('chip')
        b.setText(text)
        b.setToolTip(tip)
        b.setCheckable(True)
        b.setChecked(Modules.Settings[key] is True)
        b.setCursor(Qt.PointingHandCursor)
        bold = QtGui.QFont(b.font())
        bold.setBold(True)
        b.setFixedWidth(QtGui.QFontMetrics(bold).horizontalAdvance(text) + 28)  # mai testo troncato
        b.toggled.connect(self._update_option_states)
        return b

    def _plain_chip(self, text, tip):
        """Pulsante come le opzioni, ma che apre qualcosa."""
        b = QtWidgets.QToolButton()
        b.setObjectName('chip')
        b.setText(text)
        b.setToolTip(tip)
        b.setCursor(Qt.PointingHandCursor)
        bold = QtGui.QFont(b.font())
        bold.setBold(True)
        b.setFixedWidth(QtGui.QFontMetrics(bold).horizontalAdvance(text) + 28)
        return b

    # ---- filtri per data e dimensione
    def _update_filter_chip(self):
        """Acceso = i filtri stanno escludendo dei file."""
        self.filterBtn.setChecked(filefilter.active())

    def _open_filters(self):
        self._update_filter_chip()           # il clic non accende ne' spegne: lo fanno i valori
        p = filefilter.FilterPopup(self)
        p.changed.connect(self._update_filter_chip)
        p.openUnder(self.filterBtn)

    # ---- ricerche salvate
    def _fill_saved_menu(self, menu):
        menu.clear()
        menu.addAction(tr('Save this search…'), self.save_search)
        items = savedGui.load()
        if items:
            menu.addSeparator()
            fm = menu.fontMetrics()
            for item in items[:20]:
                a = menu.addAction(fm.elidedText(item['name'], Qt.ElideMiddle, 360).replace('&', '&&'))
                a.triggered.connect(lambda _=False, i=item: self.open_saved(i))
            menu.addSeparator()
            menu.addAction(tr('Saved searches') + '…', self.manage_saved)

    def save_search(self):
        data = {name: cb.currentText() for name, cb in self._fields().items()}
        data['options'] = self._options()
        data['filters'] = filefilter.values()
        name = savedGui.save(self, data)
        if name:
            self.statusLabel.setText('★ ' + name)

    def manage_saved(self):
        dlg = savedGui.SavedGui(self)
        dlg.setModal(True)
        dlg.chosen.connect(self.open_saved)
        dlg.show()
        return dlg

    def open_saved(self, item):
        """Riempie campi, opzioni e filtri; la ricerca la avvia l'utente."""
        for name, cb in self._fields().items():
            cb.setEditText(str(item.get(name) or ''))
            cb.lineEdit().setCursorPosition(0)
        opts = item.get('options')
        self._set_options(opts if isinstance(opts, dict) else {})
        filters = item.get('filters')
        filters = filters if isinstance(filters, dict) else {}
        Modules.Settings.setValues({k: filters.get(k) or 0 for k in filefilter.KEYS})
        self._update_filter_chip()
        self.statusLabel.setText('★ ' + str(item['name']))
        self.searchInput.setFocus()

    def _fields(self):
        """Chiave nelle impostazioni -> campo."""
        return {cb.name: cb for cb in (self.searchInput, self.replaceInput, self.pathInput, self.maskInput,
                                       self.excludeInput)}

    def _build_search_panel(self):
        panel = QtWidgets.QWidget()
        panel.setObjectName('searchPanel')
        g = QtWidgets.QGridLayout(panel)
        g.setContentsMargins(14, 12, 14, 12)
        g.setHorizontalSpacing(10)
        g.setVerticalSpacing(8)

        self.searchInput = combobox.ComboBox(self, 'search')
        self.searchInput.lineEdit().setPlaceholderText(tr('Text or regular expression to find'))
        self.replaceInput = combobox.ComboBox(self, 'replace')
        self.replaceInput.lineEdit().setPlaceholderText(tr('Replacement (empty = delete the match)'))
        self.replaceInput.editTextChanged.connect(lambda *_: self._refresh_preview())
        self.pathInput = combobox.ComboBox(self, 'paths')
        self.pathInput.lineEdit().setPlaceholderText(tr('Folder to search in (or drop a folder here)'))
        self.maskInput = combobox.ComboBox(self, 'file_mask')
        self.maskInput.lineEdit().setPlaceholderText('*.py;*.php')
        self.excludeInput = combobox.ComboBox(self, 'exclude')
        self.excludeInput.lineEdit().setPlaceholderText(tr('Folders to skip'))
        self.excludeInput.setToolTip(tr('Folders skipped while scanning (names or wildcards, separated by ;)'))

        self.opt = {}
        chipsBox = QtWidgets.QWidget()  # contenitore: la griglia non puo' schiacciare le chip
        chips = QtWidgets.QHBoxLayout(chipsBox)
        chips.setContentsMargins(0, 0, 0, 0)
        chips.setSpacing(6)
        for key, text, tip in search_options():
            self.opt[key] = self._chip(key, text, tip)
            chips.addWidget(self.opt[key])

        self.searchBtn = QtWidgets.QPushButton(tr('Search'))
        self.searchBtn.setObjectName('primary')
        self.searchBtn.setToolTip(tr('Search (Enter)'))
        self.searchBtn.clicked.connect(lambda: self.search())
        self.replaceAllBtn = QtWidgets.QPushButton(tr('Replace all'))
        self.replaceAllBtn.setToolTip(tr('Search and replace in every matching file'))
        self.replaceAllBtn.clicked.connect(self.search_replace)
        self.replaceCheckedBtn = QtWidgets.QPushButton(tr('Replace in checked'))
        self.replaceCheckedBtn.setToolTip(tr('Replace only the matches checked in the results'))
        self.replaceCheckedBtn.clicked.connect(self.replace_checked)
        for b in (self.searchBtn, self.replaceAllBtn, self.replaceCheckedBtn):
            b.setMinimumWidth(max(130, b.fontMetrics().horizontalAdvance(b.text()) + 44))   # mai testo troncato

        browse = QtWidgets.QPushButton(tr('Browse…'))
        browse.clicked.connect(self.selectPath)

        g.addWidget(self._label(tr('Find')), 0, 0)
        g.addWidget(self.searchInput, 0, 1, 1, 3)
        g.addWidget(chipsBox, 0, 4)
        g.addWidget(self.searchBtn, 0, 5)

        g.addWidget(self._label(tr('Replace')), 1, 0)
        g.addWidget(self.replaceInput, 1, 1, 1, 3)
        rbox = QtWidgets.QHBoxLayout()
        rbox.setSpacing(6)
        self.savedBtn = self._plain_chip('.*?', tr('Saved searches'))   # testo solo per la larghezza
        self.savedBtn.setText('')
        self.savedBtn.setIcon(combobox.star_icon(theme.C['muted']))
        self.savedBtn.setIconSize(QtCore.QSize(14, 14))
        self.savedBtn.setPopupMode(QtWidgets.QToolButton.InstantPopup)
        saved_menu = QtWidgets.QMenu(self.savedBtn)
        saved_menu.aboutToShow.connect(lambda: self._fill_saved_menu(saved_menu))
        self.savedBtn.setMenu(saved_menu)
        rbox.addWidget(self.savedBtn)
        self.helperBtn = self._plain_chip('.*?', tr('Regex helper'))
        self.helperBtn.clicked.connect(self.open_regex_helper)
        rbox.addWidget(self.helperBtn)
        self.batchBtn = self._plain_chip('A→B', tr('Multiple replace'))
        self.batchBtn.clicked.connect(self.open_batch)
        rbox.addWidget(self.batchBtn)
        rbox.addStretch(1)
        rbox.addWidget(self.replaceCheckedBtn)
        g.addLayout(rbox, 1, 4)
        g.addWidget(self.replaceAllBtn, 1, 5)

        g.addWidget(self._label(tr('In folder')), 2, 0)
        g.addWidget(self.pathInput, 2, 1, 1, 2)
        g.addWidget(browse, 2, 3)
        scope = QtWidgets.QHBoxLayout()
        scope.setSpacing(6)
        for key, text, tip in scope_options():
            self.opt[key] = self._chip(key, text, tip)
            scope.addWidget(self.opt[key])
        self.filterBtn = self._plain_chip(tr('Filters'), tr('Search only files modified recently or of a certain size'))
        self.filterBtn.setCheckable(True)
        self.filterBtn.clicked.connect(self._open_filters)
        self._update_filter_chip()
        scope.addWidget(self.filterBtn)
        scope.addStretch(1)
        g.addLayout(scope, 2, 4, 1, 2)

        g.addWidget(self._label(tr('Files')), 3, 0)
        files = QtWidgets.QHBoxLayout()
        files.setSpacing(10)
        files.addWidget(self.maskInput, 2)
        files.addWidget(self._label(tr('Exclude')))
        files.addWidget(self.excludeInput, 3)
        g.addLayout(files, 3, 1, 1, 5)
        g.setColumnStretch(1, 1)
        g.setColumnStretch(2, 1)
        return panel

    def _build_results(self):
        self.splitter = QtWidgets.QSplitter(Qt.Horizontal)
        # il pannello di destra (anteprima) si puo' chiudere trascinando il bordo
        # fino in fondo, o con View > Preview panel (F4); larghezza e stato sono ricordati
        self.splitter.setChildrenCollapsible(True)
        self.splitter.setHandleWidth(10)
        self.splitter.splitterMoved.connect(self._on_split_moved)
        self._preview_ratio = 6 / 11.0   # larghezza dell'anteprima quando e' aperta (frazione)

        left = QtWidgets.QWidget()
        lv = QtWidgets.QVBoxLayout(left)
        lv.setContentsMargins(14, 10, 4, 10)
        lv.setSpacing(6)
        top = QtWidgets.QHBoxLayout()
        self.summary = elidedlabel.ElidedLabel(tr('Ready'))
        self.summary.setObjectName('muted')
        self.filterInput = QtWidgets.QLineEdit()
        self.filterInput.setPlaceholderText(tr('Filter results…'))
        self.filterInput.setClearButtonEnabled(True)
        self.filterInput.setMaximumWidth(260)
        top.addWidget(self.summary, 1)
        top.addWidget(self.filterInput)
        lv.addLayout(top)
        if self.treeWidget is None:
            self.treeWidget = treewidget.SrTreeWidget(self)
            self.treeWidget.currentMatchChanged.connect(self._on_current_match)
        lv.addWidget(self.treeWidget, 1)
        self.filterTimer = QtCore.QTimer(left, singleShot=True, interval=200)
        self.filterTimer.timeout.connect(lambda: self.treeWidget.setFilterText(self.filterInput.text()))
        self.filterInput.textChanged.connect(lambda *_: self.filterTimer.start())

        right = QtWidgets.QWidget()
        rv = QtWidgets.QVBoxLayout(right)
        rv.setContentsMargins(4, 10, 14, 10)
        self.preview = preview.PreviewPane(right)
        rv.addWidget(self.preview)
        self.preview.openRequested.connect(self.treeWidget.openCurrent)
        self.preview.edited.connect(self._quick_saved)
        self.preview.openAtRequested.connect(lambda path, line, pos: treewidget.open_in_editor(
            self.treeWidget, path, pos, pos, lineno=line))

        self.splitter.addWidget(left)
        self.splitter.addWidget(right)
        self.splitter.setStretchFactor(0, 5)
        self.splitter.setStretchFactor(1, 6)
        self.splitter.setCollapsible(0, False)    # la lista dei risultati resta sempre
        self.splitter.setCollapsible(1, True)
        return self.splitter

    def _build_statusbar(self):
        bar = QtWidgets.QStatusBar(self)
        self.setStatusBar(bar)
        bar.setSizeGripEnabled(True)
        # un percorso lungo si accorcia: non deve spingere "Stop" fuori dalla finestra
        self.statusLabel = elidedlabel.ElidedLabel()
        self.statusLabel.setSizePolicy(QtWidgets.QSizePolicy.Ignored, QtWidgets.QSizePolicy.Preferred)
        bar.addWidget(self.statusLabel, 1)
        self.progress = QtWidgets.QProgressBar()
        self.progress.setTextVisible(False)
        self.progress.setRange(0, 100)
        self.progress.setVisible(False)
        self.stopBtn = QtWidgets.QPushButton(tr('Stop'))
        self.stopBtn.setObjectName('stopBtn')
        self.stopBtn.setToolTip(tr('Stop (Esc)'))
        self.stopBtn.clicked.connect(self.stop_search_and_replace)
        self.stopBtn.setVisible(False)
        # cronometro: da quanto tempo sta lavorando (alla fine resta sul tempo totale)
        self.timerLabel = _TimerLabel('')
        self.timerLabel.setObjectName('timer')
        self.timerLabel.setToolTip(tr('Elapsed time of the current (or last) search'))
        mono = QtGui.QFontDatabase.systemFont(QtGui.QFontDatabase.FixedFont)
        self.timerLabel.setFont(mono)
        self.timerLabel.setMinimumWidth(QtGui.QFontMetrics(mono).horizontalAdvance('00:00:00.0') + 32)
        self.timerLabel.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        # contatori: file con corrispondenze e corrispondenze trovate (totali esatti)
        self.countsLabel = QtWidgets.QLabel('')
        self.countsLabel.setObjectName('counts')
        self.countsLabel.setToolTip(tr('Files with matches · total matches found'))
        self.countsLabel.setVisible(False)
        self.countsLabel.setAlignment(Qt.AlignCenter)
        bar.addPermanentWidget(self.countsLabel)
        # i numeri mostrati "corrono" verso quelli veri (25 fotogrammi/s) invece di saltare
        self._cnt_shown = [0.0, 0.0]
        self._cnt_target = [0, 0]
        self.countsAnim = QtCore.QTimer(bar)
        self.countsAnim.setInterval(40)
        self.countsAnim.timeout.connect(self._animate_counts)
        bar.addPermanentWidget(self.timerLabel)
        bar.addPermanentWidget(self.progress)
        bar.addPermanentWidget(self.stopBtn)

    @staticmethod
    def _n(v):
        """12345 -> '12.345'."""
        return format(int(v), ',').replace(',', '.')

    def _reset_counts(self):
        """Nuova ricerca: contatori subito visibili a zero (anche durante la scansione)."""
        self.countsAnim.stop()
        self._cnt_shown = [0.0, 0.0]
        self._cnt_target = [0, 0]
        self.countsLabel.setMinimumWidth(0)
        self._render_counts(0, 0)
        self.countsLabel.setVisible(True)

    def _update_counts(self, p=None, final=False):
        """Nuovi totali '12 files with matches · 345 matches': durante la ricerca i numeri
        mostrati li raggiungono con un'animazione; a fine ricerca il valore esatto subito."""
        if p is None:
            if self.srcore is None:
                self.countsLabel.setVisible(False)
                return
            p = self.srcore.progress()
        self._cnt_target = [p['found_in'], p['matches']]
        self.countsLabel.setVisible(True)
        if final:
            self.countsAnim.stop()
            self._cnt_shown = [float(v) for v in self._cnt_target]
            self._render_counts(*self._cnt_target)
        elif not self.countsAnim.isActive() and self._cnt_shown != [float(v) for v in self._cnt_target]:
            self.countsAnim.start()

    def _animate_counts(self):
        done = True
        for i, target in enumerate(self._cnt_target):
            diff = target - self._cnt_shown[i]
            if abs(diff) <= 1:
                self._cnt_shown[i] = float(target)
            else:
                # ~1/4 della distanza a fotogramma: rapido sui grandi salti, morbido alla fine
                step = diff * 0.25
                self._cnt_shown[i] += step if abs(step) >= 1 else (1 if diff > 0 else -1)
                done = False
        self._render_counts(int(self._cnt_shown[0]), int(self._cnt_shown[1]))
        if done:
            self.countsAnim.stop()

    def _render_counts(self, files, matches):
        txt = '%s  ·  %s' % (tr('1 file with matches') if files == 1 else tr('%s files with matches') % self._n(files),
                             tr('1 match') if matches == 1 else tr('%s matches') % self._n(matches))
        lab = self.countsLabel
        if lab.text() != txt:
            lab.setText(txt)
            # larghezza che cresce soltanto: aggiungendo cifre il testo non fa ballare la barra
            w = lab.sizeHint().width()
            if w > lab.minimumWidth():
                lab.setMinimumWidth(w)

    @staticmethod
    def _fmt_elapsed(sec):
        """12.3 s -> '00:12.3'; oltre l'ora '1:02:03.4'."""
        m, s = divmod(sec, 60)
        h, m = divmod(int(m), 60)
        return ('%d:%02d:%04.1f' % (h, m, s)) if h else ('%02d:%04.1f' % (m, s))

    def _update_timer(self, final=False):
        if not self._t0:
            return
        txt = self._fmt_elapsed(time.perf_counter() - self._t0)
        if self.timerLabel.text() != txt:
            self.timerLabel.setText(txt)
        # mentre lavora: colore d'accento; a fine ricerca: grigio.
        # Lo stile si reimposta solo quando cambia (setStyleSheet costa: ri-applica lo stile)
        style = 'color: %s; font-weight: %s;' % (theme.C['muted'] if final else theme.C['accent'],
                                                 'normal' if final else 'bold')
        if self.timerLabel.styleSheet() != style:
            self.timerLabel.setStyleSheet(style)

    def _build_menu(self):
        mb = QtWidgets.QMenuBar(self)      # le azioni sono figlie della barra: spariscono con lei
        if sys.platform == 'darwin':
            mb.setNativeMenuBar(False)     # nella finestra: in alto sullo schermo non ci starebbe Donate
        self.setMenuBar(mb)

        def act(menu, text, slot, shortcut=None):
            a = QtGui.QAction(text, mb)
            if shortcut:
                a.setShortcut(QtGui.QKeySequence(shortcut))
            a.triggered.connect(slot)
            menu.addAction(a)
            return a

        m = mb.addMenu(tr('&File'))
        self.exportAct = act(m, tr('Export results…'), self.export_results, 'Ctrl+E')
        m.addSeparator()
        act(m, tr('E&xit'), self.close, 'Ctrl+Q')

        m = mb.addMenu(tr('&Search'))
        act(m, tr('&Search'), lambda: self.search(), 'Ctrl+Return')
        self.replaceAllAct = act(m, tr('Replace &all'), self.search_replace, 'Ctrl+Shift+R')
        self.replaceCheckedAct = act(m, tr('Replace in checked'), self.replace_checked)
        self.undoAct = act(m, tr('&Undo last replace'), self.undo_last_replace, 'Ctrl+Z')
        act(m, tr('Replacement history') + '…', self.open_replace_log, 'Ctrl+Shift+Z')
        m.addSeparator()
        act(m, tr('Multiple replace') + '…', self.open_batch, 'Ctrl+M')
        act(m, tr('Regex helper') + '…', self.open_regex_helper, 'F2')
        m.addSeparator()
        act(m, tr('Save this search…'), self.save_search, 'Ctrl+S')
        act(m, tr('Saved searches') + '…', self.manage_saved, 'Ctrl+O')
        m.addSeparator()
        act(m, tr('Next match'), lambda: self.treeWidget.nextMatch(1), 'F3')
        act(m, tr('Previous match'), lambda: self.treeWidget.nextMatch(-1), 'Shift+F3')
        act(m, tr('Find field'), self._focus_search, 'Ctrl+F')
        act(m, tr('Filter results'), lambda: self.filterInput.setFocus(), 'Ctrl+Shift+F')
        stop = QtGui.QAction(mb)
        stop.setShortcut(QtGui.QKeySequence(Qt.Key_Escape))
        stop.triggered.connect(self.stop_search_and_replace)
        self.addAction(stop)

        m = mb.addMenu(tr('&View'))
        self.previewAct = act(m, tr('Preview panel'), self.setPreviewVisible, 'F4')
        self.previewAct.setCheckable(True)
        self.previewAct.setToolTip(tr('Show or hide the preview on the right (you can also drag its edge)'))
        m.addSeparator()
        act(m, tr('Expand all'), self.treeWidget.expandAll)
        act(m, tr('Collapse all'), self.treeWidget.collapseAll)
        act(m, tr('Check all files'), lambda: self.treeWidget.setAllChecked(True))
        act(m, tr('Uncheck all files'), lambda: self.treeWidget.setAllChecked(False))
        m.addSeparator()
        act(m, tr('Language') + '…', self.chooseLanguage)
        act(m, tr('Theme') + '…', self.chooseTheme)
        # anteprima: passando su un tema (mouse o frecce) si vede subito;
        # chiudendo l'elenco senza scegliere torna il tema salvato
        self._themePreview = QtCore.QTimer(mb, singleShot=True, interval=30)
        self._themePreview.timeout.connect(self._preview_hovered_theme)
        self._hoveredTheme = None

        m = mb.addMenu(tr('&Tools'))
        act(m, tr('Settings…'), self.openSettingsDialog, 'Ctrl+,')
        act(m, tr('History…'), lambda: self.openSettingsDialog('history'), 'Ctrl+H')
        act(m, tr('Edit settings.dat…'), lambda: self.openSettingsDialog('advanced'))
        m.addSeparator()
        act(m, tr('Export settings…'), self.export_settings)
        act(m, tr('Import settings…'), lambda: self.openSettingsDialog('advanced')._import())
        act(m, tr('Open settings folder'), lambda: QtGui.QDesktopServices.openUrl(
            QtCore.QUrl.fromLocalFile(os.path.dirname(Modules.Settings.path))))
        m = mb.addMenu(tr('&Help'))
        act(m, tr('Regex tutorial') + '…', self.open_regex_tutorial, 'F1')
        m.addSeparator()
        act(m, tr('Donate…'), self.donate)
        m.addSeparator()
        act(m, tr('Check for updates…'), lambda: self.check_updates(manual=True))
        act(m, tr('About'), self.openAboutDialog)

        # pulsante "Donate" sempre visibile in alto a destra: apre la pagina Donate di PayPal
        self.donateBtn = QtWidgets.QToolButton(mb)
        self.donateBtn.setObjectName('donateBtn')
        self.donateBtn.setText(tr('♥  Donate'))
        self.donateBtn.setToolTip(tr('Support the development with a PayPal donation'))
        self.donateBtn.setCursor(Qt.PointingHandCursor)
        self.donateBtn.clicked.connect(self.donate)
        mb.setCornerWidget(self.donateBtn, Qt.TopRightCorner)

    # ---- aggiornamenti (updater.py)
    def auto_check_updates(self):
        """All'avvio: al massimo una volta al giorno, se attivo nelle impostazioni."""
        if updater.due(Modules.Settings):
            self.check_updates(manual=False)

    def check_updates(self, manual=True):
        if getattr(self, '_update_thread', None) is not None and self._update_thread.is_alive():
            return
        if not hasattr(self, '_update_result'):
            self._update_result = _UpdateResult(self)
            self._update_result.ready.connect(self._updates_checked)
        if manual:
            self.statusLabel.setText(tr('Checking for updates…'))
        sig = self._update_result.ready

        def work():
            try:
                sig.emit(updater.fetch_latest(), None, manual)
            except updater.UpdateError as e:
                sig.emit(None, str(e), manual)
        self._update_thread = threading.Thread(target=work, name='update-check', daemon=True)
        self._update_thread.start()

    def _updates_checked(self, info, error, manual):
        s = Modules.Settings
        if info is None:
            if manual:
                self.statusLabel.setText('')
                QtWidgets.QMessageBox.warning(self, tr('Check for updates…').rstrip('…'),
                                              tr('Could not check for updates: %s') % error)
            return
        s['update_last_check'] = int(time.time())
        newer = updater.is_newer(info['version'])
        if manual:
            self.statusLabel.setText('')
        if not newer:
            if manual:
                QtWidgets.QMessageBox.information(self, tr('Check for updates…').rstrip('…'),
                                                  tr('You have the latest version (%s).') % version.version)
            return
        if not manual and str(s['update_skip'] or '') == info['version']:
            return
        self._update_notice(info)

    def _update_notice(self, info):
        box = QtWidgets.QMessageBox(self)
        box.setIcon(QtWidgets.QMessageBox.Information)
        box.setWindowTitle(tr('Update available'))
        box.setText(tr('RegexReplace Pro %s is available (you have %s).') % (info['version'], version.version))
        box.setInformativeText(tr('Open the download page?'))
        get = box.addButton(tr('Download'), QtWidgets.QMessageBox.AcceptRole)
        skip = box.addButton(tr('Skip this version'), QtWidgets.QMessageBox.DestructiveRole)
        box.addButton(tr('Later'), QtWidgets.QMessageBox.RejectRole)
        box.setDefaultButton(get)
        self._update_box = box                # per i test
        box.exec()
        self._update_box = None
        if box.clickedButton() is get:
            if not QtGui.QDesktopServices.openUrl(QtCore.QUrl(info['url'])):
                QtWidgets.QMessageBox.information(self, tr('Update available'),
                                                  tr('Open this address in your browser:\n%s') % info['url'])
        elif box.clickedButton() is skip:
            Modules.Settings['update_skip'] = info['version']

    def donate(self):
        """Apre nel browser la pagina Donate di PayPal (l'importo si sceglie li')."""
        url = PAYPAL_DONATE_URL
        if not QtGui.QDesktopServices.openUrl(QtCore.QUrl(url)):
            QtWidgets.QMessageBox.information(self, tr('Donate'), tr('Open this address in your browser:\n%s') % url)
        else:
            self.statusLabel.setText(tr('Thank you! PayPal opened in your browser.'))

    # ================================================================ stato UI
    def _update_option_states(self, *_):
        regex = self.opt['regularExpression'].isChecked()
        self.opt['wholeWord'].setEnabled(not regex)
        if regex:
            self.opt['wholeWord'].setChecked(False)
        self.opt['dotall'].setEnabled(regex)
        if not regex:
            self.opt['dotall'].setChecked(False)

    def _update_actions(self):
        busy = self.srworking
        has = self.treeWidget.file_count > 0
        for w in (self.searchBtn, self.replaceAllBtn, self.replaceAllAct):
            w.setEnabled(not busy)
        self.replaceCheckedBtn.setEnabled(not busy and has)
        self.replaceCheckedAct.setEnabled(not busy and has)
        self.exportAct.setEnabled(has)
        self.undoAct.setEnabled(not busy and self._undo is not None)
        self.progress.setVisible(busy)
        self.stopBtn.setVisible(busy)

    def setTheme(self, key):
        key = theme.theme_id(key)
        Modules.Settings['theme'] = key
        self._apply_theme(key)

    def _apply_theme(self, key):
        """Applica un tema senza salvarlo (usato anche per l'anteprima)."""
        if getattr(self, '_appliedTheme', None) == key:
            return
        self._appliedTheme = key
        with self.treeWidget.restyling():
            theme.apply(QtWidgets.QApplication.instance(), key)
        self._repaint_theme()

    # ---- elenco dei temi (View -> Theme), con ricerca e anteprima
    def chooseTheme(self):
        p = picker.Picker(self)
        p.addChoice(tr('Same as Windows'), 'system')
        for title, items in theme.theme_groups():
            p.addTitle('%s (%d)' % (title, len(items)))
            for key, text in items:
                p.addChoice(text, key, theme.swatch(key), title)
        p.highlighted.connect(self._theme_hovered)
        p.picked.connect(self.setTheme)
        p.closed.connect(self._theme_list_closed)
        p.open(theme.theme_id(Modules.Settings['theme']))

    def _theme_hovered(self, key):
        self._hoveredTheme = key
        self._themePreview.start()           # breve attesa: scorrendo veloce non applica ogni tema

    def _preview_hovered_theme(self):
        if self._hoveredTheme:
            self._apply_theme(self._hoveredTheme)

    def _theme_list_closed(self):
        self._themePreview.stop()
        self._hoveredTheme = None
        # dopo la chiusura: se e' stato scelto un tema, setTheme l'ha gia' salvato;
        # altrimenti si torna a quello salvato
        QtCore.QTimer.singleShot(0, lambda: self._apply_theme(theme.theme_id(Modules.Settings['theme'])))

    def _repaint_theme(self):
        self.treeWidget.viewport().update()
        if self.preview.editor is not None:
            self.preview.editor.code.mark()      # colori del nuovo tema
        for cb in (self.searchInput, self.replaceInput, self.pathInput, self.maskInput, self.excludeInput):
            cb.refreshIcon()        # icona dello storico nel colore del nuovo tema
        self.savedBtn.setIcon(combobox.star_icon(theme.C['muted']))
        self._refresh_preview()

    def _focus_search(self):
        self.searchInput.setFocus()
        self.searchInput.lineEdit().selectAll()

    def _set_summary(self):
        t = self.treeWidget
        if t.file_count:
            txt = tr('%s matches in %s files') % (format(t.match_count, ',').replace(',', '.'), t.file_count)
            core = self.srcore
            if (core is not None and core.truncated) or t.overflow:
                # tetto raggiunto: i totali sono esatti, le righe mostrate sono le prime
                listed = len(t.source.files)
                txt += tr(' · listed: %s files, %s lines') % (format(listed, ',').replace(',', '.'),
                                                          format(core.shown_rows if core else 0, ',')
                                                          .replace(',', '.'))
                if t.overflow:
                    txt += tr(' (%s more files only counted)') % format(len(t.overflow), ',').replace(',', '.')
                self.summary.setToolTip(tr('Too many matches to list them all: the first %s lines are shown, '
                                        'the other matches are only counted.\nReplace still changes ALL '
                                        'matches. Refine the search or the file mask to see them.\n'
                                        '(Limit: "max_results" in Tools > Edit settings.dat)')
                                        % format(core.max_total, ','))
            elif t.collapsed_files:
                txt += tr(' · %s files collapsed (large result)') % t.collapsed_files
                self.summary.setToolTip('')
            else:
                self.summary.setToolTip('')
            self.summary.setText(txt)
        else:
            self.summary.setText(tr('No results') if not self.srworking else tr('Searching…'))

    # ================================================================ anteprima
    def _on_current_match(self, r, m):
        self._cur = (r, m)
        if self.previewVisible():            # nascosta: non carica il file (piu' veloce)
            self.preview.showMatch(r, m, self._regex, self._preview_replace())

    _SPLIT_BASE = 10000                       # le misure vengono riscalate dallo splitter

    def previewVisible(self):
        return self.splitter.sizes()[1] > 0

    def setPreviewVisible(self, on):
        if bool(on) == self.previewVisible():
            self._sync_preview_action()
            return
        if on:
            right = int(self._SPLIT_BASE * min(0.85, max(0.15, self._preview_ratio)))
            self.splitter.setSizes([self._SPLIT_BASE - right, right])
            self._refresh_preview()
        else:
            self._remember_preview_width()
            self.splitter.setSizes([self._SPLIT_BASE, 0])
        self._sync_preview_action()

    def _remember_preview_width(self):
        s = self.splitter.sizes()
        if s[1] > 0 and sum(s):
            self._preview_ratio = s[1] / float(sum(s))

    def _on_split_moved(self, *_):
        was = self.previewAct.isChecked()
        self._remember_preview_width()
        self._sync_preview_action()
        if self.previewVisible() and not was:  # appena riaperta trascinando il bordo
            self._refresh_preview()

    def _sync_preview_action(self):
        if hasattr(self, 'previewAct'):
            self.previewAct.setChecked(self.previewVisible())

    def _preview_replace(self):
        """Funzione/template di sostituzione dal campo Replace corrente."""
        if self._regex is None:
            return None
        if self._batch is not None:
            return self._batch.replacement
        r = globals.Regex(False, False, False, self._last_opts.get('regularExpression'), False,
                          'x', self.replaceInput.currentText())
        return r.getReplace()

    def _quick_saved(self, r, text, start, old_end, new_end):
        """Salvato l'editor veloce: si cercano di nuovo i match di quel file."""
        if self._regex is not None and not (self._done and self._done['replace']):
            # (dopo una sostituzione l'elenco mostra cio' che c'era prima: resta com'e')
            t = self.treeWidget
            before = t.match_count, t.file_count
            count, matches = mpworker.search_text(self._regex, text)
            t.updateMatches(r, count, matches, start, old_end, new_end)
            core = self.srcore
            core.match_total += t.match_count - before[0]
            core.found_in += t.file_count - before[1]
            self._update_counts(final=not self.srworking)
            self._set_summary()
            self._update_actions()
        self.statusLabel.setText(tr('Saved: %s') % r['path'])

    def _refresh_preview(self):
        cur = getattr(self, '_cur', None)
        if cur:
            self.preview.showMatch(cur[0], cur[1], self._regex, self._preview_replace())

    # ================================================================ ricerca
    def selectPath(self):
        destDir = QtWidgets.QFileDialog.getExistingDirectory(
            self, tr('Choose folder'), self.pathInput.currentText(), QtWidgets.QFileDialog.ShowDirsOnly)
        if destDir:
            self.pathInput.setText(os.path.normpath(destDir))

    def _set_options(self, values):
        for key, b in self.opt.items():
            b.blockSignals(True)
            b.setChecked(values.get(key) is True)
            b.blockSignals(False)
        self._update_option_states()

    def _options(self):
        return {k: b.isChecked() for k, b in self.opt.items()}

    def _poll(self):
        """Chiamato ogni POLL_MS: aggiorna contatori e mostra i nuovi risultati."""
        self._update_timer()
        core = self.srcore
        if core is not None and core.isRunning():
            self._flush_results()
            p = core.progress()
            if self.grabber is not None and self.grabber.isRunning():
                # si cerca mentre la scansione trova ancora file: totale non ancora noto
                if self.progress.maximum() != 0:
                    self.progress.setRange(0, 0)
                txt = tr('%s files searched · still scanning folders, %s found so far…') % (
                    self._n(p['inspected']), self._n(p['total']))
                if self.statusLabel.text() != txt:
                    self.statusLabel.setText(txt)
            else:
                if self.progress.maximum() == 0:
                    self.progress.setRange(0, 100)
                self.progress.setValue(p['perc'])
                cur = p['current']
                if p['sub_perc'] is not None:
                    cur = '%s  %s%%' % (cur, p['sub_perc'])
                self.statusLabel.setText(tr('%s of %s files · %s') % (self._n(p['inspected']), self._n(p['total']), cur))
            self._update_counts(p)
        elif self.grabber is not None and self.grabber.isRunning():
            if self.progress.maximum() != 0:
                self.progress.setRange(0, 0)  # indeterminato durante la scansione (una volta sola)
            txt = tr('Scanning folders… %s files, %s to inspect') % (self.grabber.files_processed,
                                                                 self.grabber.files_found)
            if self.statusLabel.text() != txt:
                self.statusLabel.setText(txt)

    def _flush_results(self, force=False):
        """Passa alla lista i risultati arrivati. Ogni aggiunta fa ridisporre tutta la
        lista (costo che cresce con le righe): l'intervallo si adatta da solo, cosi' la
        ridisposizione non occupa mai piu' di ~1/5 del tempo e la finestra non si blocca."""
        if self.srcore is None:
            return
        now = time.perf_counter()
        if not force and now < self._next_flush:
            return
        items = self.srcore.takeResults()
        if items:
            self.treeWidget.addResults(items)
            self.treeWidget.layoutNow()
            cost = time.perf_counter() - now
            self._next_flush = time.perf_counter() + min(FLUSH_MAX_WAIT, cost * FLUSH_COST_FACTOR)
            self._set_summary()
            self._update_actions()

    def grabber_finished(self):
        g = self.grabber
        self.progress.setRange(0, 100)
        if self._streaming:
            g._clean()          # il motore ha gia' tutti i file e chiude da solo la ricerca
            return
        if not self.srworking or self.srcore is None:
            self._finish()
            return
        self.srcore.setFiles(g.getFileList(), g.stats)
        g._clean()
        self.srcore.start()

    def srcore_finished(self):
        self._flush_results(force=True)
        editing = self.preview.editor is not None    # cambiare riga chiuderebbe l'editor
        if self.srcore is not None and self.srcore.used_pool:
            self.treeWidget.sortResults(editing)     # riordina e apre i primi file
        else:
            self.treeWidget.finishResults(editing)
        self._finish()

    def _finish(self):
        self.pollTimer.stop()
        if self.grabber is not None:
            self.grabber.cancelled = True    # ricerca finita o fermata: niente scansione residua
        self.progress.setRange(0, 100)
        core = self.srcore
        stopped = not self.srworking
        self.srworking = False
        if core is not None:
            p = core.progress()
            undo = core.record is not None and core.record.count > 0
            if undo:
                self._set_undo(core.record)
            self._update_counts(p, final=True)
            self._done = {'replace': core.doReplace, 'batch': core.multi is not None, 'undo': undo, 'skipped': core.skipped_docs,
                          'replaced': p['replaced'], 'inspected': p['inspected'],
                          'time': time.perf_counter() - self._t0, 'stopped': stopped}
            self.statusLabel.setText(self._done_message())
        self._update_timer(final=True)
        self._set_summary()
        self._update_actions()
        review, self._review = self._review, False
        if review and core is not None and not core.doReplace and not stopped:
            QtCore.QTimer.singleShot(0, self._review_all)

    def _done_message(self):
        """Esito dell'ultima ricerca o sostituzione, nella lingua corrente."""
        d = self._done
        if d is None:
            return ''
        if d['replace']:
            msg = tr('Replaced in %s files') % d['replaced']
            if d['undo']:
                msg += tr(' · Ctrl+Z to undo')
            if d['skipped']:
                msg += tr(' · %s Office/PDF documents not modified (search only)') % d['skipped']
        else:
            msg = tr('%s files inspected') % self._n(d['inspected'])
        msg += ' · %.2fs' % d['time']
        if d['batch']:
            msg = tr('Multiple replace') + ' · ' + msg
        return (tr('Stopped · ') + msg) if d['stopped'] else msg

    def SrCore_error(self, t):
        QtWidgets.QMessageBox.critical(self, tr('Error'), str(t[0]))

    def stop_search_and_replace(self):
        if self.srworking:
            self.srworking = False
            self.statusLabel.setText(tr('Stopping…'))

    def _search_key(self):
        """Cio' che decide quali match si trovano in un file."""
        opts = self._options()
        return (self.searchInput.currentText(),) + tuple(opts[k] for k, _, _ in search_options())

    def search(self, do_replace=False, files=None, batch=None, selection=None, review=False):
        """files: solo questi, senza guardare le cartelle. batch: MultiRegex al posto dei campi
        Find e Replace. selection: solo i match spuntati (vedi SrCore.selection).
        review: si cerca soltanto, poi l'anteprima file per file decide dove sostituire."""
        if self.srworking:
            return
        self._review = False
        p_search = self.searchInput.currentText()
        p_path = self.pathInput.currentText().strip()
        if not p_search and batch is None:
            QtWidgets.QMessageBox.warning(self, tr('Search'), tr('Type something to search for.'))
            self._focus_search()
            return
        if files is None and not os.path.isdir(p_path):
            QtWidgets.QMessageBox.warning(self, tr('Search'), tr('This folder does not exist:\n%s') % p_path)
            return
        opts = self._options()
        p_replace = self.replaceInput.currentText()
        p_mask = self.maskInput.currentText()
        if batch is None:
            rx = globals.Regex(opts['caseSensitive'], False, opts['dotall'], opts['regularExpression'],
                               opts['wholeWord'], p_search, p_replace)
            err = rx.getErrorMessage()
            if err:
                QtWidgets.QMessageBox.critical(self, tr('Regular expression'), tr('Invalid expression:\n%s') % err)
                return
            err = globals.templateError(rx.getRegex(), rx.getReplace()) if do_replace or review else ''
            if err:
                QtWidgets.QMessageBox.critical(self, tr('Regular expression'), tr('Replace error: %s') % err)
                return
        try:
            only = condition.build(filefilter.values())
        except condition.ConditionError as e:
            QtWidgets.QMessageBox.critical(self, tr('Filters'), '“%s”\n%s' % (
                e.args[0], tr('Invalid expression:\n%s') % e.args[1]))
            return
        if not self.preview.closeEditor():
            return
        self.updateSettingsValues(batch is None)
        self._last_opts = opts
        self._regex = rx.getRegex() if batch is None else batch
        self._batch = batch
        self._done = None
        self._searched = self._search_key()
        self._searched_in = p_path
        self._review = review

        self.srworking = True
        self._next_flush = 0.0
        self._t0 = time.perf_counter()
        self._update_timer()          # il cronometro parte da 00:00.0
        self.treeWidget.clear()
        self.preview.clear()
        self._cur = None
        self.progress.setValue(0)
        self.statusLabel.setText(tr('Starting…'))
        self._reset_counts()
        self._set_summary()
        self._update_actions()

        def new_core(parent, replace):
            core = srcore.SrCore(
                parent, p_search, p_replace, p_mask, replace, opts['caseSensitive'], opts['wholeWord'],
                opts['regularExpression'], False, opts['dotall'], opts['pdf'], opts['zipfiles'])
            core.office = opts['msoffice']
            core.multi = batch
            core.condition = only
            core.undo_base = replacelog.BASE if replacelog.keep(Modules.Settings) else None
            core.undo_info = {'folder': p_path, 'rules': [list(pair) for pair in batch.source]} if batch is not None \
                else {'folder': p_path, 'find': p_search, 'replace': p_replace}
            return core
        self._new_core = new_core
        self.srcore = new_core(self, do_replace)
        self.srcore.selection = selection
        self.srcore.finished.connect(self.srcore_finished)
        self.srcore.error.connect(self.SrCore_error)
        self.pollTimer.start()

        if files is not None:  # "Replace in checked": niente scansione delle cartelle
            self.grabber = None
            self.srcore.setFiles(files)
            self.srcore.start()
            return
        self.grabber = grabber.Grabber(self, p_path, p_mask, opts['subFolders'], opts['zipfiles'],
                                       self.excludeInput.currentText(), opts['msoffice'], opts['pdf'],
                                       filefilter.limits(), filefilter.values()['filter_gitignore'])
        # ricerca con i processi worker: si cerca gia' mentre la scansione delle cartelle
        # prosegue (i file passano dal Grabber al motore man mano che vengono trovati)
        self._streaming = not do_replace and self.srcore.workers > 1
        if self._streaming:
            feed = queue.SimpleQueue()
            self.grabber.feed = feed
            self.grabber.processes = self.srcore.workers
            self.srcore.setFeed(feed)
        self.grabber.finished.connect(self.grabber_finished)
        self.progress.setRange(0, 0)
        self.grabber.start()
        if self._streaming:
            self.srcore.start()

    def _backup_ok(self):
        bdir = Modules.Settings['backup_dir']
        if bdir and not os.path.isdir(bdir):
            QtWidgets.QMessageBox.critical(self, tr('Backup folder'),
                                           tr('The backup folder in Settings does not exist:\n%s') % bdir)
            return False
        return True

    def _safety_text(self):
        bdir = Modules.Settings['backup_dir']
        safety = (tr('A copy of every modified file goes to:\n%s') % bdir) if bdir else \
            tr('No backup copies. Undo (Ctrl+Z) works even after closing the program.') \
            if replacelog.keep(Modules.Settings) else \
            tr('No backup folder is set, but you can undo with Ctrl+Z until you close the program.')
        if self.opt['msoffice'].isChecked() or self.opt['pdf'].isChecked():
            safety += tr('\n\nOffice and PDF documents are only searched: they will not be modified.')
        return safety

    def _confirm_replace(self, what, batch=None, everything=False):
        if not self._backup_ok():
            return False
        rep = self.replaceInput.currentText()
        safety = self._safety_text()
        if everything and self.treeWidget.hasUnchecked():
            safety += '\n\n' + tr('The unchecked matches will be replaced too. To leave them out use “%s”.') \
                % tr('Replace in checked')
        box = QtWidgets.QMessageBox(self)
        box.setIcon(QtWidgets.QMessageBox.Question)
        box.setWindowTitle(tr('Replace'))
        if batch is not None:
            box.setText(tr('Apply the %s replacements of the list %s?') % (len(batch.rules), what))
        else:
            box.setText(tr('Replace  “%s”  with  “%s”  %s?') % (self.searchInput.currentText(), rep, what))
        box.setInformativeText(safety)
        ok = box.addButton(tr('Replace'), QtWidgets.QMessageBox.AcceptRole)
        box.addButton(tr('Cancel'), QtWidgets.QMessageBox.RejectRole)
        box.exec()
        return box.clickedButton() is ok

    def _run_review(self, entries):
        """Anteprima file per file: (confermati, tutti senza salti) oppure None se annullata."""
        if not entries:
            QtWidgets.QMessageBox.information(self, tr('Replace preview'), tr('Nothing to replace.'))
            return None
        dlg = reviewGui.ReplaceReview(self, entries, self._regex, self._preview_replace(), self._safety_text())
        self._review_dialog = dlg            # per i test
        ok = dlg.exec() == QtWidgets.QDialog.Accepted and dlg.approved
        self._review_dialog = None
        return (dlg.approved, dlg.everything()) if ok else None

    def _review_all(self):
        """Ricerca di "Replace all" (o di "Multiple replace") finita: anteprima di tutti i file trovati."""
        entries = [(r, frozenset()) for r in self.treeWidget.source.files if reviewGui.replaceable(r)]
        res = self._run_review(entries)
        if res is None:
            return
        approved, everything = res
        if everything:                       # come prima: comprende anche i file oltre la lista
            self.search(do_replace=True, batch=self._batch)
        else:
            self._replace_approved(approved)

    def _replace_approved(self, approved):
        plan = {(r['path'], r['sub']): (skip, r) for r, skip in approved}
        files = list(dict.fromkeys(r['path'] for r, _ in approved))
        self.search(do_replace=True, files=files, batch=self._batch, selection=plan)

    def search_replace(self):
        if not self.preview.closeEditor():
            return
        if reviewGui.enabled():
            if self._backup_ok():
                self.search(review=True)     # prima si cerca, poi l'anteprima (_review_all)
        elif self._confirm_replace(tr('in all matching files'), everything=True):
            self.search(do_replace=True)

    def replace_checked(self):
        if not self.preview.closeEditor():
            return
        files, plan, matches, partial = self.treeWidget.selection()
        if not files:
            QtWidgets.QMessageBox.information(self, tr('Replace'), tr('No file is checked.'))
            return
        same = self._batch is not None or self._searched == self._search_key()
        if partial and not same:
            # le spunte riguardano i match della ricerca fatta, non quelli del testo nuovo
            QtWidgets.QMessageBox.information(
                self, tr('Replace'), tr('The search has changed: search again, then choose the matches to replace.'))
            return
        if same and reviewGui.enabled():
            if self._backup_ok():
                res = self._run_review([(r, skip) for skip, r in plan.values() if reviewGui.replaceable(r)])
                if res is not None:
                    self._replace_approved(res[0])
            return
        what = tr('in %s matches of %s files') % (self._n(matches), self._n(len(files))) if same \
            else tr('in the checked files (%s)') % len(files)
        if self._confirm_replace(what, self._batch):
            self.search(do_replace=True, files=files, batch=self._batch, selection=plan)

    # ---- piu' sostituzioni insieme
    def open_batch(self):
        if self.srworking:
            return
        dlg = batchGui.BatchGui(self)
        dlg.setModal(True)
        dlg.run.connect(self._run_batch)
        dlg.show()
        return dlg

    def _run_batch(self, multi, replace):
        if replace and reviewGui.enabled():
            if self.preview.closeEditor() and self._backup_ok():
                self.search(batch=multi, review=True)
            return
        if not replace or (self.preview.closeEditor()
                           and self._confirm_replace(tr('in all matching files'), multi, True)):
            self.search(do_replace=replace, batch=multi)

    # ---- aiuto per le regex
    def open_regex_helper(self):
        regex = self.opt['regularExpression'].isChecked()
        dlg = regexGui.RegexGui(self, self.searchInput.currentText() if regex else '',
                                self.replaceInput.currentText(),
                                self.opt['caseSensitive'].isChecked(), self.opt['dotall'].isChecked())
        dlg.setModal(True)
        dlg.used.connect(self._use_regex)
        dlg.show()
        return dlg

    def open_regex_tutorial(self):
        dlg = tutorialGui.TutorialGui(self)
        dlg.setModal(True)
        dlg.tryRequested.connect(lambda f, r, s: self._tutorial_try(dlg, f, r, s))
        dlg.show()
        return dlg

    def _tutorial_try(self, tutorial, find, replace, sample):
        """Esempio del tutorial nel Regex helper, con le opzioni attuali della ricerca. Usato: si chiude anche il tutorial."""
        dlg = regexGui.RegexGui(tutorial, find, replace, self.opt['caseSensitive'].isChecked(), self.opt['dotall'].isChecked())
        dlg.text.setPlainText(sample)
        dlg.setModal(True)
        dlg.used.connect(self._use_regex)
        dlg.used.connect(lambda *_: tutorial.accept())
        dlg.show()
        return dlg

    def _use_regex(self, find, replace):
        self.opt['regularExpression'].setChecked(True)
        self.searchInput.setEditText(find)
        self.replaceInput.setEditText(replace)
        self.searchInput.lineEdit().setCursorPosition(0)
        self._focus_search()

    # ================================================================ annulla / export
    def _load_undo(self):
        """L'ultima sostituzione della cronologia, se c'e'."""
        records = replacelog.load() if replacelog.keep(Modules.Settings) else []
        self._undo = records[0] if records else None

    def _set_undo(self, record):
        self._drop_undo()
        self._undo = record
        self._prune_undo()

    def _drop_undo(self):
        """Quella nella cartella temporanea vale solo fino alla prossima o alla chiusura."""
        if self._undo is not None and self._undo.temporary:
            self._undo.delete()
        self._undo = None

    def _prune_undo(self):
        replacelog.prune(replacelog.keep(Modules.Settings), replacelog.max_bytes(Modules.Settings))

    def _restored(self, done):
        self._update_actions()
        self.preview._key = None
        self._refresh_preview()
        self.statusLabel.setText(tr('Restored %s files') % done)

    def undo_last_replace(self):
        if self.srworking or not self.preview.closeEditor():
            return
        if self._undo is not None and not self._undo.exists():
            self._load_undo()                # cancellata da un'altra finestra del programma
        if self._undo is None:
            self._update_actions()
            return
        done = replacelogGui.restore(self, self._undo)
        if done is None:
            return
        if not self._undo.exists():
            self._load_undo()                # Ctrl+Z ancora: la sostituzione precedente
        self._restored(done)

    def open_replace_log(self):
        """Cronologia delle sostituzioni: ripristino anche di quelle meno recenti."""
        if self.srworking or not self.preview.closeEditor():
            return None
        dlg = replacelogGui.ReplaceLogGui(self)
        dlg.setModal(True)

        def changed():
            if self._undo is None or not self._undo.exists():
                self._load_undo()
            self._update_actions()
        dlg.restored.connect(lambda done: (changed(), self._restored(done)))
        dlg.deleted.connect(changed)
        dlg.show()
        return dlg

    def export_results(self):
        fmts = [f for f, _ in report.FORMATS]
        masks = ['%s (*.%s)' % (name, f) for f, name in report.FORMATS if name] + \
            tr('Text (*.txt);;All files (*)').split(';;')
        last = Modules.Settings['report_format']
        last = last if last in fmts else fmts[0]
        path, mask = QtWidgets.QFileDialog.getSaveFileName(
            self, tr('Export results'), os.path.join(os.path.expanduser('~'), 'search_results.' + last),
            ';;'.join(masks), masks[fmts.index(last)])
        if not path:
            return
        if not os.path.splitext(path)[1]:
            path += '.' + (fmts[masks.index(mask)] if mask in masks[:len(fmts)] else 'txt')
        self.write_report(path)

    def write_report(self, path):
        info = {'search': self._searched[:1] if self._batch is None else
                ['%s -> %s' % pair for pair in self._batch.source],
                'folder': self._searched_in, 'replaced': bool(self._done and self._done['replace'])}
        results = self._all_matches()
        if results is None:
            return
        errors = []

        def write():
            try:
                report.write(path, results, info)
            except Exception as e:             # per esempio: il vecchio report e' aperto in Excel
                errors.append(e)
        t = threading.Thread(target=write)
        t.start()
        self._wait_for(lambda: t.join(0.03) or not t.is_alive(), tr('Export results'))
        if errors:
            QtWidgets.QMessageBox.critical(self, tr('Export results'), str(errors[0]))
            return
        Modules.Settings['report_format'] = report.format_of(path)
        self.statusLabel.setText(tr('Exported to %s') % path)

    def _wait_for(self, finished, text, cancel=None, percent=None):
        """Aspetta un lavoro tenendo viva la finestra, con un avviso se dura piu' di mezzo secondo.
        cancel: chiamata se l'utente annulla (senza, non si puo' annullare)."""
        dlg = QtWidgets.QProgressDialog(text, tr('Cancel'), 0, 100 if percent else 0, self)
        dlg.setWindowTitle(tr('Export results'))
        dlg.setWindowModality(Qt.WindowModal)
        dlg.setAutoClose(False)
        dlg.setAutoReset(False)
        dlg.setMinimumDuration(2 ** 30)        # lo si mostra qui sotto
        if cancel is None:
            dlg.setCancelButton(None)
        start = time.perf_counter()
        self.setEnabled(False)                 # niente altra ricerca finche' non ha finito
        try:
            while not finished():
                if dlg.isHidden() and time.perf_counter() - start > 0.5 and cancel is not False:
                    dlg.show()
                if percent:
                    dlg.setValue(min(99, percent()))
                QtWidgets.QApplication.processEvents()
                if cancel and dlg.wasCanceled():
                    cancel()
                    cancel = False             # annullato: si aspetta solo che il lavoro si fermi
        finally:
            self.setEnabled(True)
            dlg.hide()
            dlg.deleteLater()

    def _all_matches(self):
        """I risultati da esportare, o None se annullato. La lista ne mostra un numero limitato per
        file e in tutto: i file incompleti si cercano di nuovo, stavolta tenendo ogni riga."""
        results = [r for _, r in self.treeWidget.allResults()]
        todo = list(dict.fromkeys(r['path'] for r in results if not r.get('error') and r['more']))
        if not todo or self.srworking or (self._done and self._done['replace']):
            return results
        job = _Job(self)
        core = self._new_core(job, False)
        core.max_per_file = core.max_total = report.MAX_ROWS['xlsx']
        core.setFiles(todo)
        core.start()
        self._wait_for(lambda: core.wait(30), tr('Collecting all the matches…'),
                       lambda: setattr(job, 'srworking', False), lambda: core.progress()['perc'])
        stopped = not job.srworking
        full = {(r['path'], r['sub']): r for r in core.takeResults() if not r.get('error')}
        job.deleteLater()
        return None if stopped else [full.get((r['path'], r['sub']), r) for r in results]

    # ================================================================ finestre
    def openSettingsDialog(self, tab='general'):
        Modules.Settings.setValues(self._options())     # il dialogo parte dalle opzioni che si vedono
        self.settingsDialog = settingsGui.SettingsGui(self, tab)
        self.settingsDialog.setModal(True)
        self.settingsDialog.show()
        return self.settingsDialog

    def openHistoryFor(self, key):
        """Dallo storico rapido di un campo: gestione completa di quella cronologia."""
        dlg = self.openSettingsDialog('history')
        for row in range(dlg.histCats.count()):
            if dlg.histCats.item(row).data(Qt.UserRole) == key:
                dlg.histCats.setCurrentRow(row)
                break
        return dlg

    def warm_up_workers(self):
        try:
            n = int(Modules.Settings['processes'] or 0) or mpworker.default_workers()
        except (TypeError, ValueError):
            n = mpworker.default_workers()
        import threading                     # in background: avviare o chiudere processi richiede tempo
        if n > 1:
            job = threading.Thread(target=mpworker.get_pool, args=(n,), daemon=True, name='pool-start')
        else:
            job = threading.Thread(target=mpworker.shutdown_pool, daemon=True, name='pool-stop')
        job.start()

    def export_settings(self):
        path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, tr('Export settings'), os.path.join(os.path.expanduser('~'), 'pysr_settings.dat'),
            tr('Settings (*.dat);;All files (*)'))
        if path:
            Modules.Settings.exportTo(path)
            self.statusLabel.setText(tr('Settings exported to %s') % path)

    # ================================================================ lingua
    def chooseLanguage(self):
        p = picker.Picker(self)
        p.addChoice('%s  (%s)' % (tr('Same as Windows'), i18n.language_name(i18n.system_language())), 'system')
        for code, _native, _english in i18n.LANGUAGES:
            p.addChoice(i18n.language_name(code), code, keys=code)
        # dopo la chiusura dell'elenco: la finestra viene ricostruita
        p.picked.connect(lambda code: QtCore.QTimer.singleShot(0, lambda: self.setLanguage(code)))
        p.open(Modules.Settings['language'] or i18n.DEFAULT_LANGUAGE)

    def setLanguage(self, code):
        """Lingua scelta dal menu: salvata e applicata subito."""
        Modules.Settings['language'] = code
        self._apply_language()

    def _apply_language(self):
        """Passa alla lingua delle impostazioni senza riavviare: risultati, testi scritti,
        opzioni e anche una ricerca in corso restano come sono."""
        code = i18n.resolve(Modules.Settings['language'])
        if code == i18n.current():
            return
        fields = ('searchInput', 'replaceInput', 'pathInput', 'maskInput', 'excludeInput')
        combos = {}
        for name in fields:
            cb = getattr(self, name)
            combos[name] = (cb.items, cb.currentText(), cb.text_change, cb.activate_index)
        opts = self._options()
        filter_text = self.filterInput.text()
        split, ratio, shown = self.splitter.saveState(), self._preview_ratio, self.previewVisible()
        tree = self.treeWidget
        scroll = tree.verticalScrollBar().value(), tree.horizontalScrollBar().value()
        tree_focus = tree.hasFocus()
        status = self.statusLabel.text()
        was_done = self._done is not None and status == self._done_message()
        was_saved = status == tr('Settings saved')
        timer = self.timerLabel.text(), self.timerLabel.styleSheet()
        counts = None if self.countsLabel.isHidden() else (self._cnt_shown, self._cnt_target)
        prog = self.progress.minimum(), self.progress.maximum(), self.progress.value()
        self.countsAnim.stop()
        self.filterTimer.stop()
        self._themePreview.stop()

        code_view = self.preview.view
        code_scroll = code_view.verticalScrollBar().value(), code_view.horizontalScrollBar().value()

        editor, editor_file = self.preview.takeEditor()      # il pannello si rifa': l'editor passa a quello nuovo

        self.setUpdatesEnabled(False)
        # Qt passerebbe il pulsante Donate dalla vecchia barra dei menu a quella nuova
        self.menuBar().setCornerWidget(None, Qt.TopRightCorner)
        self.donateBtn.hide()
        self.donateBtn.deleteLater()
        def thaw():
            tree._restyling = False
            tree.viewport().update()
            if self.srworking:               # risultati arrivati nel frattempo
                tree.scheduleDelayedItemsLayout()

        tree._restyling = True               # le righe non cambiano: niente ricalcolo (vedi restyling())
        try:
            i18n.load(code)
            i18n.install_qt_translations(QtWidgets.QApplication.instance())
            self._build_ui()

            for name, (items, text, changed, activated) in combos.items():
                cb = getattr(self, name)
                cb.items = items
                cb.showItems()
                cb.blockSignals(True)
                cb.setEditText(text)
                cb.blockSignals(False)
                cb.text_change, cb.activate_index = changed, activated
            self._set_options(opts)
            self.filterInput.blockSignals(True)
            self.filterInput.setText(filter_text)
            self.filterInput.blockSignals(False)
            self.centralWidget().show()          # finche' e' nascosta non conta nelle misure
            for part in self.centralWidget().findChildren(QtWidgets.QWidget):
                part.ensurePolished()        # con lo stile applicato le misure sono quelle vere
            self.centralWidget().layout().activate()
            self._fit_min_width()
            tree.show()
            self._preview_ratio = ratio
            self.splitter.restoreState(split)
            self.centralWidget().layout().activate()
            self._sync_preview_action()
            self.timerLabel.setText(timer[0])
            self.timerLabel.setStyleSheet(timer[1])
            self.progress.setRange(prog[0], prog[1])
            self.progress.setValue(prog[2])
            if counts is not None:
                self._cnt_shown, self._cnt_target = counts
                self._render_counts(int(counts[0][0]), int(counts[0][1]))
                self.countsLabel.setVisible(True)
            if self.srcore is not None:
                self._set_summary()
            self._update_actions()
            if self.srworking:
                self._poll()
            elif was_done:
                self.statusLabel.setText(self._done_message())
            elif was_saved:
                self.statusLabel.setText(tr('Settings saved'))
            if shown or editor is not None:
                self.preview._key = None
                self._refresh_preview()
            if editor is not None:
                editor.retranslate()
                self.preview.putEditor(editor, editor_file)
        finally:
            self.setUpdatesEnabled(True)
            QtCore.QTimer.singleShot(0, thaw)
        explorermenu.refresh(tr('Search here with RegexReplace Pro'))
        (tree if tree_focus else self.searchInput).setFocus()

        def restore_scroll():              # quando le parti nuove hanno la loro misura
            if shown:
                self.preview.view.verticalScrollBar().setValue(code_scroll[0])
                self.preview.view.horizontalScrollBar().setValue(code_scroll[1])
            tree.verticalScrollBar().setValue(scroll[0])
            tree.horizontalScrollBar().setValue(scroll[1])
        QtCore.QTimer.singleShot(0, restore_scroll)

    def settingsChanged(self):
        """Dopo il salvataggio del dialogo Settings: applica tutto senza riavviare."""
        Modules.Settings.load()
        for cb in (self.searchInput, self.replaceInput, self.pathInput, self.maskInput, self.excludeInput):
            cb.reload()
        mode = theme.theme_id(Modules.Settings['theme'])
        self._appliedTheme = None          # forza la riapplicazione (anche colori cambiati)
        self._apply_theme(mode)
        self.preview._key = None  # codifiche forse cambiate: ricarica l'anteprima
        self._repaint_theme()
        self.statusLabel.setText(tr('Settings saved'))
        self._set_options({k: Modules.Settings[k] for k in self.opt})
        self._update_filter_chip()
        if not self.srworking:               # durante una ricerca il pool serve: si adegua alla prossima
            self.warm_up_workers()
        dlg = self.settingsDialog            # la lingua cambia appena il dialogo si chiude
        if dlg is not None and dlg.isVisible():
            dlg.finished.connect(lambda *_: QtCore.QTimer.singleShot(0, self._apply_language))
        else:
            self._apply_language()

    def openAboutDialog(self):
        self.aboutGui = aboutGui.AboutGui(self)
        self.aboutGui.setModal(True)
        self.aboutGui.show()

    def dragEnterEvent(self, e):
        if e.mimeData().hasUrls() and any(u.isLocalFile() for u in e.mimeData().urls()):
            e.acceptProposedAction()

    def dropEvent(self, e):
        for u in e.mimeData().urls():
            if u.isLocalFile():
                p = u.toLocalFile()
                self.pathInput.setText(os.path.normpath(p if os.path.isdir(p) else os.path.dirname(p)))
                break

    def updateSettingsValues(self, texts=True):
        """texts=False: senza i campi Find e Replace, che "Multiple replace" non usa."""
        for cb in (self.searchInput, self.replaceInput, self.pathInput, self.maskInput, self.excludeInput):
            if texts or cb not in (self.searchInput, self.replaceInput):
                cb.apply()
        Modules.Settings.setValues(self._options())

    def _fit_min_width(self):
        screen = QtGui.QGuiApplication.primaryScreen().availableGeometry()
        # la larghezza minima dipende dalla lingua: sotto questa le opzioni si sovrappongono
        need = max(760, self.minimumSizeHint().width())
        self.setMinimumWidth(min(need, max(760, screen.width() - 80)))

    def _restore_window(self):
        screen = QtGui.QGuiApplication.primaryScreen().availableGeometry()
        self._fit_min_width()
        state = Modules.Settings['main_state']
        try:
            st = json.loads(state) if state else {}
        except ValueError:
            st = {}
        if st.get('geo'):
            self.restoreGeometry(QtCore.QByteArray.fromBase64(st['geo'].encode('ascii')))
        else:
            self.resize(min(1280, screen.width() - 80), min(820, screen.height() - 80))
            self.move(screen.center() - self.rect().center())
        if st.get('split'):
            self.splitter.restoreState(QtCore.QByteArray.fromBase64(st['split'].encode('ascii')))
        try:
            self._preview_ratio = float(st.get('preview_ratio', self._preview_ratio))
        except (TypeError, ValueError):
            pass
        # anteprima nascosta di default; riaperta solo se lo era alla chiusura
        if st.get('preview', False):
            if not self.previewVisible():
                self.setPreviewVisible(True)
        else:
            self._remember_preview_width()
            self.splitter.setSizes([self._SPLIT_BASE, 0])
        self._sync_preview_action()

    def closeEvent(self, event):
        if not self.preview.closeEditor():
            event.ignore()
            return
        self.srworking = False
        for t in (self.grabber, self.srcore):
            if t is not None and t.isRunning():
                t.wait(3000)
        self._drop_undo()
        self._prune_undo()
        mpworker.shutdown_pool()
        Modules.Settings['main_state'] = json.dumps({
            'geo': bytes(self.saveGeometry().toBase64()).decode('ascii'),
            'split': bytes(self.splitter.saveState().toBase64()).decode('ascii'),
            'preview': self.previewVisible(),
            'preview_ratio': round(self._preview_ratio, 4),
        })
        event.accept()


APP_ID = 'Gualino.RegexReplacePro'


def _set_windows_app_id():
    """Identita' propria per Windows: la barra delle applicazioni mostra la nostra
    icona (e raggruppa le finestre) invece dell'icona di python.exe."""
    if sys.platform == 'win32':
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)
        except (OSError, AttributeError):
            pass


def main():
    _set_windows_app_id()
    QtWidgets.QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    app = QtWidgets.QApplication(sys.argv)
    app.setApplicationName('RegexReplace Pro')
    app.setWindowIcon(QtGui.QIcon(os.path.join(APP_DIR, 'images', 'app.ico')))  # tutte le finestre
    i18n.install_qt_translations(app)       # pulsanti standard di Qt e direzione del testo
    theme.apply(app, theme.theme_id(Modules.Settings['theme']))
    window = MainWindow()
    folder = explorermenu.folder_from_args(sys.argv[1:])     # dal tasto destro in Esplora file
    if folder:
        window.pathInput.setText(folder)
    theme.watch_system(app, window._repaint_theme)
    window.show()
    # avvia i processi di ricerca in background: la prima ricerca non ne paga l'avvio
    QtCore.QTimer.singleShot(300, window.warm_up_workers)
    QtCore.QTimer.singleShot(4000, window.auto_check_updates)   # dopo l'avvio, in background
    explorermenu.refresh(tr('Search here with RegexReplace Pro'))
    rc = app.exec()
    # finestra chiusa e impostazioni gia' salvate (closeEvent): si termina subito, senza
    # aspettare thread di lettura o una regex pesante ancora in corso su un file
    mpworker.shutdown_pool()
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.flush()
        except (AttributeError, OSError, ValueError):
            pass
    os._exit(rc)


if __name__ == "__main__":
    main()
