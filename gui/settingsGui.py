# -*- coding: utf-8 -*-
"""Gestione delle impostazioni (settings.dat): generali, codifiche,
cronologie e modifica diretta di tutte le chiavi."""
import copy
import json
import os
import sys

from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import Qt

import Modules
import explorermenu
import theme
import i18n
from i18n import tr, LANGUAGES, language_name
from modules.settings import HISTORY_LISTS, HISTORY_SIZE
from SrObjects import replacelog
from SrWidgets.picker import SearchCombo

encodings = [
    '', 'UTF-8', 'WINDOWS-1252', 'ISO-8859-1', 'ISO-8859-15', 'WINDOWS-1250', 'WINDOWS-1251',
    'WINDOWS-1253', 'WINDOWS-1255', 'ISO-8859-2', 'ISO-8859-5', 'ISO-8859-7', 'ISO-8859-8',
    'KOI8-R', 'IBM855', 'IBM866', 'x-mac-cyrillic', 'Big5', 'GB18030', 'HZ-GB-2312', 'EUC-TW',
    'EUC-JP', 'Shift_JIS', 'ISO-2022-JP', 'EUC-KR', 'ISO-2022-KR', 'ISO-2022-CN', 'TIS-620',
    'UTF-16LE', 'UTF-16BE', 'UTF-32LE', 'UTF-32BE',
]

TAB_INDEX = {'general': 0, 'encoding': 1, 'history': 2, 'advanced': 3}
_HIDDEN_KEYS = {'main_state', 'main_size', 'main_pos', 'settings_version'}


class SettingsGui(QtWidgets.QDialog):
    """tab: 'general' | 'encoding' | 'history' | 'advanced'"""

    def __init__(self, parent, tab='general'):
        super().__init__(parent)
        self.main = parent
        self.setWindowTitle(tr('Settings'))
        self.resize(820, 560)
        self.S = Modules.Settings
        self._load_data()

        lay = QtWidgets.QVBoxLayout(self)
        self.tabs = QtWidgets.QTabWidget()
        general = self._general_tab()
        scroll = QtWidgets.QScrollArea()     # schermi bassi: la scheda scorre e Save resta visibile
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QtWidgets.QFrame.NoFrame)
        scroll.setWidget(general)
        scroll.viewport().setAutoFillBackground(False)
        general.setAutoFillBackground(False)
        self.tabs.addTab(scroll, tr('General'))
        self.tabs.addTab(self._encoding_tab(), tr('Encoding'))
        self.tabs.addTab(self._history_tab(), tr('History'))
        self.tabs.addTab(self._advanced_tab(), 'settings.dat')
        self.tabs.currentChanged.connect(self._tab_changed)
        lay.addWidget(self.tabs, 1)

        bottom = QtWidgets.QHBoxLayout()
        self.pathLabel = QtWidgets.QLabel(tr('File: %s') % self.S.path)
        self.pathLabel.setObjectName('muted')
        self.pathLabel.setTextInteractionFlags(Qt.TextSelectableByMouse)
        save = QtWidgets.QPushButton(tr('Save'))
        save.setObjectName('primary')
        save.setDefault(True)
        save.clicked.connect(self.save)
        cancel = QtWidgets.QPushButton(tr('Cancel'))
        cancel.clicked.connect(self.reject)
        bottom.addWidget(self.pathLabel, 1)
        bottom.addWidget(cancel)
        bottom.addWidget(save)
        lay.addLayout(bottom)

        # abbastanza alta per tutte le righe di General, anche con i testi lunghi di alcune lingue
        # (la misura vera si conosce solo con stile e larghezza definitivi: vedi showEvent)
        self._general, self._scroll, self._fitted = general, scroll, False
        self.tabs.setCurrentIndex(TAB_INDEX.get(tab, 0))
        self._tab_changed(self.tabs.currentIndex())

    def showEvent(self, event):
        super().showEvent(event)
        if self._fitted:
            return
        self._fitted = True
        for _ in range(2):                   # senza barra di scorrimento la scheda e' piu' larga e piu' bassa
            self.layout().activate()
            tab = self.tabs.currentWidget()
            width = tab.width() if tab is not None else self.width()
            f = self._general.layout()
            need = f.totalHeightForWidth(width) if f.hasHeightForWidth() else f.sizeHint().height()
            chrome = self.height() - (tab.height() if tab is not None else 0)
            room = self.screen().availableGeometry().height() - 60      # barra del titolo e un po' di margine
            self.resize(self.width(), min(room, max(560, chrome + need + 2)))
        area = self.screen().availableGeometry()
        if self.frameGeometry().bottom() > area.bottom():
            self.move(self.x(), max(area.top(), area.bottom() - self.frameGeometry().height()))

    # ------------------------------------------------------------ dati
    def _load_data(self):
        self.S.load()
        self.data = {k: copy.deepcopy(self.S.get(k)) for k in self.S.keys()}
        self.orig = copy.deepcopy(self.data)
        self._hist_key = None

    # ------------------------------------------------------------ General
    def _row(self, *widgets):
        h = QtWidgets.QHBoxLayout()
        for w in widgets:
            h.addWidget(w)
        return h

    def _general_tab(self):
        w = QtWidgets.QWidget()
        f = QtWidgets.QFormLayout(w)
        f.setContentsMargins(18, 18, 18, 18)
        f.setVerticalSpacing(12)

        self.editorEdit = QtWidgets.QLineEdit(self.data.get('txt_editor') or '')
        self.editorEdit.setPlaceholderText(tr('Empty = default text editor'))
        self.editorEdit.textChanged.connect(self._check_editor)
        b = QtWidgets.QPushButton(tr('Browse…'))
        b.clicked.connect(self._browse_editor)
        f.addRow(tr('External editor'), self._row(self.editorEdit, b))
        self.editorStatus = QtWidgets.QLabel()
        self.editorStatus.setObjectName('muted')
        f.addRow('', self.editorStatus)

        self.backupEdit = QtWidgets.QLineEdit(self.data.get('backup_dir') or '')
        self.backupEdit.setPlaceholderText(tr('Empty = no backup copy (Undo is still available)'))
        self.backupEdit.textChanged.connect(self._check_backup)
        b2 = QtWidgets.QPushButton(tr('Browse…'))
        b2.clicked.connect(self._browse_backup)
        f.addRow(tr('Backup folder'), self._row(self.backupEdit, b2))
        self.backupStatus = QtWidgets.QLabel()
        self.backupStatus.setObjectName('muted')
        f.addRow('', self.backupStatus)

        self.undoSpin = QtWidgets.QSpinBox()
        self.undoSpin.setRange(0, 1000)
        self.undoSpin.setValue(replacelog.number(self.data, 'undo_keep', 20))
        self.undoSpin.valueChanged.connect(self._check_backup)
        f.addRow(tr('Replacement history'), self.undoSpin)
        uinfo = QtWidgets.QLabel(tr('Number of replacements you can undo even after closing the program: their original '
                                    'files are kept, up to %s MB. 0 = only until you close the program.')
                                 % replacelog.number(self.data, 'undo_max_mb', 1024))
        uinfo.setObjectName('muted')
        uinfo.setWordWrap(True)
        f.addRow('', uinfo)

        self.themeCombo = SearchCombo()
        self.themeCombo.addChoice(tr('Same as Windows'), 'system')
        for title, items in theme.theme_groups():
            self.themeCombo.addTitle(title)
            for key, text in items:
                dark = theme.THEMES[key]['dark']
                self.themeCombo.addChoice((tr('%s  (dark)') % text) if dark else text, key, theme.swatch(key), title)
        self._orig_theme = theme.theme_id(self.data.get('theme'))
        self.themeCombo.setCurrentIndex(max(0, self.themeCombo.findData(self._orig_theme)))
        # anteprima dal vivo: il tema si applica subito, "Cancel" torna a quello di prima
        self.themeCombo.currentIndexChanged.connect(self._preview_theme)
        # scorrendo la tendina aperta (mouse o frecce) il tema si vede subito;
        # chiudendola senza scegliere torna quello selezionato
        self._hoverTimer = QtCore.QTimer(self, singleShot=True, interval=30)
        self._hoverTimer.timeout.connect(self._preview_highlighted)
        self._highlighted = None
        self.themeCombo.highlighted.connect(self._theme_highlighted)
        self.themeCombo.popupHidden.connect(self._theme_popup_closed)
        f.addRow(tr('Theme'), self.themeCombo)

        self.langCombo = SearchCombo()
        self.langCombo.addChoice('%s  (%s)' % (tr('Same as Windows'), language_name(i18n.system_language())), 'system')
        self.langCombo.addTitle()
        for code, _native, _english in LANGUAGES:
            self.langCombo.addChoice(language_name(code), code, keys=code)
        self.langCombo.setCurrentIndex(max(0, self.langCombo.findData(self.data.get('language') or i18n.DEFAULT_LANGUAGE)))
        f.addRow(tr('Language'), self.langCombo)

        self.cacheSpin = QtWidgets.QSpinBox()
        self.cacheSpin.setRange(0, 16384)
        self.cacheSpin.setSingleStep(64)
        self.cacheSpin.setSuffix(' MB')
        try:
            self.cacheSpin.setValue(int(self.data.get('cache_mb')))
        except (TypeError, ValueError):
            self.cacheSpin.setValue(1024)
        f.addRow(tr('Search cache'), self.cacheSpin)
        cinfo = QtWidgets.QLabel(tr('Files already searched are kept in memory (compressed, about 5 times '
                                 'smaller): searching the same folder again does not reopen unchanged files. '
                                 '1024 MB hold about 4 GB of source files (measured). 0 = off.'))
        cinfo.setObjectName('muted')
        cinfo.setWordWrap(True)
        f.addRow('', cinfo)

        from SrObjects import mpworker
        self.procSpin = QtWidgets.QSpinBox()
        self.procSpin.setRange(0, 32)
        self.procSpin.setSpecialValueText(tr('Automatic (%d)') % mpworker.default_workers())
        try:
            self.procSpin.setValue(int(self.data.get('processes') or 0))
        except (TypeError, ValueError):
            self.procSpin.setValue(0)
        f.addRow(tr('Search processes'), self.procSpin)
        pinfo = QtWidgets.QLabel(tr('Large searches run on several processes (CPU cores) in parallel. '
                                 '1 = single process.'))
        pinfo.setObjectName('muted')
        pinfo.setWordWrap(True)
        f.addRow('', pinfo)

        self.reviewCheck = QtWidgets.QCheckBox(tr('Show this preview before every replace'))
        self.reviewCheck.setChecked(self.data.get('replace_review') not in (False, 0, '0', 'false', 'False'))
        f.addRow(tr('Replace preview'), self.reviewCheck)

        self.updateCheck = QtWidgets.QCheckBox(tr('Check for updates at startup'))
        self.updateCheck.setChecked(self.data.get('update_check') not in (False, 0, '0', 'false', 'False'))
        now = QtWidgets.QPushButton(tr('Check now'))
        now.clicked.connect(self._check_updates_now)
        row = self._row(self.updateCheck, now)
        row.setStretch(0, 1)                 # il pulsante resta della sua misura
        f.addRow(tr('Updates'), row)

        self.explorerCheck = None
        if explorermenu.AVAILABLE:
            self.explorerCheck = QtWidgets.QCheckBox(tr('Right-click a folder to search in it'))
            self.explorerCheck.setChecked(explorermenu.installed())
            f.addRow(tr('Explorer menu'), self.explorerCheck)

        self._check_editor()
        self._check_backup()
        return w

    def _check_updates_now(self):
        main = self.parent()
        if hasattr(main, 'check_updates'):
            main.check_updates(manual=True)

    def _check_editor(self, *_):
        from SrWidgets.treewidget import resolve_editor
        txt = self.editorEdit.text().strip()
        if not txt:
            from SrWidgets.treewidget import default_text_editor
            exe = default_text_editor()
            name = os.path.splitext(os.path.basename(exe))[0] if exe else ('TextEdit' if sys.platform == 'darwin' else 'xdg-open')
            self.editorStatus.setText(tr('Files open in the default text editor: %s') % name)
            return
        found = resolve_editor(txt)
        if not found:
            self.editorStatus.setText('<span style="color:%s">%s</span>'
                                      % (theme.C['error'], tr('Not found: the built-in editor will be used.')))
        elif os.path.normcase(found) != os.path.normcase(os.path.normpath(txt)):
            self.editorStatus.setText(tr('Found at %s (will be updated)') % found)
        else:
            self.editorStatus.setText(tr('✓ Found'))

    def _check_backup(self, *_):
        txt = self.backupEdit.text().strip()
        if not txt:
            self.backupStatus.setText(tr('No backup copies. Undo (Ctrl+Z) works even after closing the program.')
                                      if self.undoSpin.value() else
                                      tr('No backup copies. Undo (Ctrl+Z) works until you close the program.'))
        elif os.path.isdir(txt):
            self.backupStatus.setText(tr('✓ A copy of each modified file is kept here, with its folder structure.'))
        else:
            self.backupStatus.setText('<span style="color:%s">%s</span>' % (theme.C['error'], tr('This folder does not exist.')))

    def _browse_editor(self):
        start = self.editorEdit.text() or os.environ.get('ProgramFiles', os.path.expanduser('~'))
        kinds = tr('Programs (*.exe);;All files (*)')
        if sys.platform != 'win32':
            kinds = kinds.split(';;')[-1]        # i programmi non finiscono in .exe
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, tr('Choose text editor'), start, kinds)
        if path:
            self.editorEdit.setText(path)

    def _browse_backup(self):
        start = self.backupEdit.text() or os.path.expanduser('~')
        path = QtWidgets.QFileDialog.getExistingDirectory(self, tr('Choose backup folder'), start)
        if path:
            self.backupEdit.setText(os.path.normpath(path))

    # ------------------------------------------------------------ Encoding
    def _encoding_tab(self):
        w = QtWidgets.QWidget()
        f = QtWidgets.QFormLayout(w)
        f.setContentsMargins(18, 18, 18, 18)
        f.setVerticalSpacing(12)
        info = QtWidgets.QLabel(
            tr('Files are read as UTF-8 first (and by their BOM if they have one). If that fails, the '
            'encoding is detected automatically or taken from the list below, in order.\n'
            'Files are always saved back in their original encoding.'))
        info.setWordWrap(True)
        info.setObjectName('muted')
        f.addRow(info)
        self.autoEnc = QtWidgets.QCheckBox(tr('Detect the encoding automatically'))
        self.autoEnc.setChecked(str(self.data.get('auto_encoding')) == '1')
        f.addRow('', self.autoEnc)
        self.encCombos = []
        for i in range(1, 5):
            cb = SearchCombo()
            cb.setEditable(True)
            cb.addItems(encodings)
            cb.setCurrentText(self.data.get('encoding%d' % i) or '')
            self.encCombos.append(cb)
            f.addRow(tr('Preferred encoding %d') % i, cb)
        return w

    # ------------------------------------------------------------ History
    def _history_tab(self):
        w = QtWidgets.QWidget()
        h = QtWidgets.QHBoxLayout(w)
        h.setContentsMargins(18, 18, 18, 18)

        left = QtWidgets.QVBoxLayout()
        self.histCats = QtWidgets.QListWidget()
        self.histCats.setMaximumWidth(200)
        for key, label in HISTORY_LISTS:
            it = QtWidgets.QListWidgetItem(tr(label))
            it.setData(Qt.UserRole, key)
            self.histCats.addItem(it)
        self.histCats.currentRowChanged.connect(self._hist_select)
        clear_all = QtWidgets.QPushButton(tr('Clear all histories'))
        clear_all.setObjectName('danger')
        clear_all.clicked.connect(self._hist_clear_all)
        left.addWidget(self.histCats, 1)
        left.addWidget(clear_all)
        h.addLayout(left)

        right = QtWidgets.QVBoxLayout()
        top = QtWidgets.QHBoxLayout()
        self.histTitle = QtWidgets.QLabel()
        self.histTitle.setObjectName('previewTitle')
        self.histLimit = QtWidgets.QSpinBox()
        self.histLimit.setRange(1, 999)
        self.histLimit.setSuffix(tr(' entries'))
        self.histLimit.valueChanged.connect(self._hist_limit_changed)
        top.addWidget(self.histTitle, 1)
        top.addWidget(QtWidgets.QLabel(tr('Keep up to')))
        top.addWidget(self.histLimit)
        right.addLayout(top)

        self.histList = QtWidgets.QListWidget()
        self.histList.setSelectionMode(QtWidgets.QAbstractItemView.ExtendedSelection)
        self.histList.setDragDropMode(QtWidgets.QAbstractItemView.InternalMove)
        self.histList.setEditTriggers(QtWidgets.QAbstractItemView.DoubleClicked
                                      | QtWidgets.QAbstractItemView.EditKeyPressed)
        self.histList.model().rowsInserted.connect(lambda *_: self._hist_update_title())
        self.histList.model().rowsRemoved.connect(lambda *_: self._hist_update_title())
        right.addWidget(self.histList, 1)
        hint = QtWidgets.QLabel(tr('Double-click to edit, drag to reorder. The first entry is the most recent.'))
        hint.setObjectName('muted')
        right.addWidget(hint)

        btns = QtWidgets.QHBoxLayout()
        for text, slot in ((tr('Add…'), self._hist_add), (tr('Remove selected'), self._hist_remove),
                           (tr('Remove duplicates'), self._hist_dedupe), (tr('Clear list'), self._hist_clear)):
            b = QtWidgets.QPushButton(text)
            b.clicked.connect(slot)
            btns.addWidget(b)
        btns.addStretch(1)
        right.addLayout(btns)
        h.addLayout(right, 1)
        return w

    def _hist_commit(self):
        """Lista a video -> self.data."""
        if self._hist_key is None:
            return
        items = [self.histList.item(i).text() for i in range(self.histList.count())]
        self.data[self._hist_key] = [i for i in items if i.strip()]
        self.data['%s_elements' % self._hist_key] = self.histLimit.value()

    def _hist_select(self, row):
        self._hist_commit()
        if row < 0:
            return
        key = self.histCats.item(row).data(Qt.UserRole)
        self._hist_key = None  # evita commit durante il caricamento
        self.histList.clear()
        for entry in self.data.get(key) or []:
            it = QtWidgets.QListWidgetItem(entry)
            it.setFlags(it.flags() | Qt.ItemIsEditable)
            it.setToolTip(entry)
            self.histList.addItem(it)
        self.histLimit.blockSignals(True)
        try:
            self.histLimit.setValue(int(self.data.get('%s_elements' % key) or HISTORY_SIZE))
        except (TypeError, ValueError):
            self.histLimit.setValue(HISTORY_SIZE)
        self.histLimit.blockSignals(False)
        self._hist_key = key
        self._hist_update_title()

    def _hist_update_title(self):
        if self._hist_key is None:
            return
        label = tr(dict(HISTORY_LISTS)[self._hist_key])
        n, lim = self.histList.count(), self.histLimit.value()
        extra = ('  — ' + tr('the oldest %d will be dropped') % (n - lim)) if n > lim else ''
        self.histTitle.setText(tr('%s: %d entries') % (label, n) + extra)

    def _hist_limit_changed(self, *_):
        self._hist_update_title()

    def _hist_add(self):
        text, ok = QtWidgets.QInputDialog.getText(self, tr('Add entry'), tr('New entry (goes on top):'))
        if ok and text.strip():
            it = QtWidgets.QListWidgetItem(text)
            it.setFlags(it.flags() | Qt.ItemIsEditable)
            self.histList.insertItem(0, it)

    def _hist_remove(self):
        for it in self.histList.selectedItems():
            self.histList.takeItem(self.histList.row(it))

    def _hist_dedupe(self):
        seen = set()
        for i in reversed(range(self.histList.count())):
            pass
        keep = []
        for i in range(self.histList.count()):
            t = self.histList.item(i).text()
            if t not in seen:
                seen.add(t)
                keep.append(t)
        self.histList.clear()
        for t in keep:
            it = QtWidgets.QListWidgetItem(t)
            it.setFlags(it.flags() | Qt.ItemIsEditable)
            self.histList.addItem(it)

    def _hist_clear(self):
        if self.histList.count() and QtWidgets.QMessageBox.question(
                self, tr('Clear'), tr('Remove all %d entries of this list?') % self.histList.count()) \
                == QtWidgets.QMessageBox.Yes:
            self.histList.clear()

    def _hist_clear_all(self):
        if QtWidgets.QMessageBox.question(self, tr('Clear'), tr('Remove the entries of ALL histories?')) \
                != QtWidgets.QMessageBox.Yes:
            return
        for key, _ in HISTORY_LISTS:
            self.data[key] = []
        self.histList.clear()

    # ------------------------------------------------------------ settings.dat
    def _advanced_tab(self):
        w = QtWidgets.QWidget()
        v = QtWidgets.QVBoxLayout(w)
        v.setContentsMargins(18, 18, 18, 18)
        btns = QtWidgets.QHBoxLayout()
        for text, slot in ((tr('Open folder'), self._open_folder), (tr('Export…'), self._export),
                           (tr('Import…'), self._import), (tr('Reset to defaults'), self._reset)):
            b = QtWidgets.QPushButton(text)
            if slot == self._reset:
                b.setObjectName('danger')
            b.clicked.connect(slot)
            btns.addWidget(b)
        btns.addStretch(1)
        v.addLayout(btns)
        hint = QtWidgets.QLabel(tr('Every key of settings.dat. Values are JSON (strings in quotes, '
                                'lists in [ ]). Keys in italics use the default value.'))
        hint.setObjectName('muted')
        hint.setWordWrap(True)
        v.addWidget(hint)
        self.table = QtWidgets.QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(['Key', 'Value (JSON)'])
        self.table.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.itemChanged.connect(self._table_changed)
        v.addWidget(self.table, 1)
        return w

    def _fill_table(self):
        self.table.blockSignals(True)
        keys = [k for k in sorted(self.data) if k not in _HIDDEN_KEYS]
        self.table.setRowCount(len(keys))
        for r, k in enumerate(keys):
            ki = QtWidgets.QTableWidgetItem(k)
            ki.setFlags(ki.flags() & ~Qt.ItemIsEditable)
            if self.S.isDefault(k) and self.data[k] == self.orig.get(k):
                f = ki.font()
                f.setItalic(True)
                ki.setFont(f)
                ki.setForeground(theme.color('muted'))
            vi = QtWidgets.QTableWidgetItem(json.dumps(self.data[k], ensure_ascii=False))
            vi.setData(Qt.UserRole, k)
            vi.setToolTip(vi.text()[:2000])
            self.table.setItem(r, 0, ki)
            self.table.setItem(r, 1, vi)
        self.table.blockSignals(False)
        self._bad = set()

    def _table_changed(self, item):
        if item.column() != 1:
            return
        key = item.data(Qt.UserRole)
        try:
            self.data[key] = json.loads(item.text())
            self._bad.discard(key)
            item.setBackground(QtGui.QBrush())
        except ValueError:
            self._bad.add(key)
            bg = theme.color('del_bg')
            item.setBackground(bg)

    def _tab_changed(self, idx):
        # sincronizza i dati tra le schede; uscendo da settings.dat valgono i
        # valori della tabella (gia' in self.data), non quelli dei form
        prev = getattr(self, '_prev_tab', None)
        self._prev_tab = idx
        if prev == TAB_INDEX['advanced']:
            self._hist_key = None
        else:
            self._commit_forms()
        if idx == TAB_INDEX['advanced']:
            self._fill_table()
        elif idx == TAB_INDEX['history']:
            row = self.histCats.currentRow()
            self._hist_key = None
            self.histCats.setCurrentRow(-1)
            self.histCats.setCurrentRow(row if row >= 0 else 0)
        else:
            self._refresh_forms()

    def _commit_forms(self):
        self._hist_commit()
        if not hasattr(self, 'encCombos'):
            return
        self.data['txt_editor'] = self.editorEdit.text().strip()
        self.data['backup_dir'] = self.backupEdit.text().strip()
        self.data['theme'] = self.themeCombo.currentData()
        self.data['language'] = self.langCombo.currentData() or i18n.DEFAULT_LANGUAGE
        self.data['cache_mb'] = self.cacheSpin.value()
        self.data['processes'] = self.procSpin.value()
        self.data['undo_keep'] = self.undoSpin.value()
        self.data['replace_review'] = self.reviewCheck.isChecked()
        self.data['update_check'] = self.updateCheck.isChecked()
        self.data['auto_encoding'] = '1' if self.autoEnc.isChecked() else '0'
        for i, cb in enumerate(self.encCombos, 1):
            self.data['encoding%d' % i] = cb.currentText().strip()

    def _refresh_forms(self):
        """self.data -> campi (dopo modifiche nella scheda settings.dat)."""
        self.editorEdit.setText(self.data.get('txt_editor') or '')
        self.backupEdit.setText(self.data.get('backup_dir') or '')
        self.themeCombo.setCurrentIndex(max(0, self.themeCombo.findData(theme.theme_id(self.data.get('theme')))))
        self.langCombo.setCurrentIndex(max(0, self.langCombo.findData(self.data.get('language') or i18n.DEFAULT_LANGUAGE)))
        try:
            self.cacheSpin.setValue(int(self.data.get('cache_mb')))
            self.procSpin.setValue(int(self.data.get('processes') or 0))
        except (TypeError, ValueError):
            pass
        self.undoSpin.setValue(replacelog.number(self.data, 'undo_keep', 20))
        self.reviewCheck.setChecked(self.data.get('replace_review') not in (False, 0, '0', 'false', 'False'))
        self.updateCheck.setChecked(self.data.get('update_check') not in (False, 0, '0', 'false', 'False'))
        self.autoEnc.setChecked(str(self.data.get('auto_encoding')) == '1')
        for i, cb in enumerate(self.encCombos, 1):
            cb.setCurrentText(self.data.get('encoding%d' % i) or '')

    def _open_folder(self):
        QtGui.QDesktopServices.openUrl(QtCore.QUrl.fromLocalFile(os.path.dirname(self.S.path)))

    def _export(self):
        path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, tr('Export settings'), os.path.join(os.path.expanduser('~'), 'pysr_settings.dat'),
            tr('Settings (*.dat);;All files (*)'))
        if path:
            self.S.exportTo(path)
            QtWidgets.QMessageBox.information(self, tr('Export'), tr('Settings saved to:\n%s') % path)

    def _import(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, tr('Import settings'), os.path.expanduser('~'),
                                                        tr('Settings (*.dat);;All files (*)'))
        if not path:
            return
        try:
            self.S.parse(path)
        except (OSError, ValueError) as e:
            QtWidgets.QMessageBox.critical(self, tr('Import'), tr('Invalid settings file:\n%s') % e)
            return
        if QtWidgets.QMessageBox.question(self, tr('Import'), tr('Replace all current settings with this file?')) \
                != QtWidgets.QMessageBox.Yes:
            return
        n = self.S.importFrom(path)
        self._applied(tr('Imported %d settings.') % n)

    def _reset(self):
        if QtWidgets.QMessageBox.question(
                self, tr('Reset'), tr('Restore all default settings?\nAll histories will be cleared too.')) \
                != QtWidgets.QMessageBox.Yes:
            return
        self.S.reset()
        self._applied(tr('Default settings restored.'))

    def _applied(self, msg):
        if hasattr(self.main, 'settingsChanged'):
            self.main.settingsChanged()
        QtWidgets.QMessageBox.information(self, tr('Settings'), msg)
        self.accept()

    # ------------------------------------------------------------ anteprima tema
    def _apply_theme_now(self, key):
        if hasattr(self.main, '_apply_theme'):
            self.main._apply_theme(key)      # la finestra principale sa quale tema e' applicato
        else:
            theme.apply(QtWidgets.QApplication.instance(), key)

    def _theme_highlighted(self, index):
        key = self.themeCombo.itemData(index)
        if key:
            self._highlighted = key
            self._hoverTimer.start()

    def _preview_highlighted(self):
        if self._highlighted and self.themeCombo.popupVisible():
            self._apply_theme_now(self._highlighted)

    def _theme_popup_closed(self):
        self._hoverTimer.stop()
        self._highlighted = None
        QtCore.QTimer.singleShot(0, self._preview_theme)   # torna al tema selezionato nella tendina

    def _preview_theme(self, *_):
        if getattr(self, '_closing', False):
            return
        key = self.themeCombo.currentData()
        if key:
            self._apply_theme_now(key)

    def _stop_previews(self):
        # chiudendo il dialogo Qt chiude anche la tendina: nessuna anteprima dopo questo punto
        self._closing = True
        self._hoverTimer.stop()
        for sig, slot in ((self.themeCombo.currentIndexChanged, self._preview_theme),
                          (self.themeCombo.highlighted, self._theme_highlighted),
                          (self.themeCombo.popupHidden, self._theme_popup_closed)):
            try:
                sig.disconnect(slot)
            except (RuntimeError, TypeError):
                pass

    def reject(self):
        # "Cancel": se il tema e' stato provato, si torna a quello di prima
        self._stop_previews()
        self._apply_theme_now(self._orig_theme)
        super().reject()

    # ------------------------------------------------------------ salvataggio
    def _apply_explorer_menu(self):
        if self.explorerCheck is None or self.explorerCheck.isChecked() == explorermenu.installed():
            return
        try:
            if self.explorerCheck.isChecked():
                explorermenu.install(tr('Search here with RegexReplace Pro'))
            else:
                explorermenu.uninstall()
        except OSError as e:
            QtWidgets.QMessageBox.critical(self, tr('Explorer menu'), str(e))

    def save(self):
        if self.tabs.currentIndex() != TAB_INDEX['advanced']:
            self._commit_forms()
        if getattr(self, '_bad', None):
            QtWidgets.QMessageBox.warning(self, 'settings.dat', tr('Invalid JSON value for: %s')
                                          % ', '.join(sorted(self._bad)))
            self.tabs.setCurrentIndex(TAB_INDEX['advanced'])
            return
        for key, _ in HISTORY_LISTS:  # le cronologie rispettano il limite
            try:
                lim = max(1, int(self.data.get('%s_elements' % key) or HISTORY_SIZE))
            except (TypeError, ValueError):
                lim = HISTORY_SIZE
            self.data[key] = list(self.data.get(key) or [])[:lim]
        self._apply_explorer_menu()
        changed = {k: v for k, v in self.data.items() if v != self.orig.get(k)}
        if changed:
            self.S.setValues(changed)
            if hasattr(self.main, 'settingsChanged'):
                self.main.settingsChanged()
        self.accept()

    # compatibilita' con il vecchio nome
    updateSettingsValues = save
