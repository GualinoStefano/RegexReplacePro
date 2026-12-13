# -*- coding: utf-8 -*-
"""Multiple replace: un elenco "trova -> sostituisci" eseguito in una passata sola.

L'elenco sta in settings.dat, chiave batch_rules. Cartella, file e filtri sono quelli della
finestra principale; ignora maiuscole, parola intera e regex si scelgono riga per riga.
"""
import csv
import os

from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import Qt

import Modules
from i18n import tr
from SrObjects import multireplace, report

FLAGS, HEADER = multireplace.FLAGS, multireplace.HEADER        # FLAGS: colonne 2, 3, 4


def load():
    rules = Modules.Settings['batch_rules']
    return [dict(r) for r in rules if isinstance(r, dict)] if isinstance(rules, list) else []


class BatchGui(QtWidgets.QDialog):
    run = QtCore.Signal(object, bool)          # (MultiRegex, vero = sostituisci)

    def __init__(self, parent):
        super().__init__(parent)
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setWindowTitle(tr('Multiple replace'))
        self.resize(860, 520)
        lay = QtWidgets.QVBoxLayout(self)
        hint = QtWidgets.QLabel(tr('All rows are applied together to the original text, so A→B and B→A swap two words. '
                                   'You can paste columns copied from Excel.'))
        hint.setObjectName('muted')
        hint.setWordWrap(True)
        lay.addWidget(hint)

        self.table = QtWidgets.QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels([tr('Find'), tr('Replace'), tr('Regex'), tr('Ignore case'),
                                              tr('Whole word')])
        head = self.table.horizontalHeader()
        head.setSectionResizeMode(QtWidgets.QHeaderView.ResizeToContents)
        head.setSectionResizeMode(0, QtWidgets.QHeaderView.Stretch)
        head.setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.installEventFilter(self)
        lay.addWidget(self.table, 1)

        row = QtWidgets.QHBoxLayout()
        for text, slot in ((tr('Add entry'), self._add), (tr('Remove selected'), self._remove),
                           (tr('Import…'), self._import), (tr('Export…'), self._export)):
            b = QtWidgets.QPushButton(text)
            b.setAutoDefault(False)
            b.clicked.connect(slot)
            row.addWidget(b)
        row.addStretch(1)
        lay.addLayout(row)
        row = QtWidgets.QHBoxLayout()
        row.addStretch(1)
        close = QtWidgets.QPushButton(tr('Close'))
        close.clicked.connect(self.reject)
        self.replaceBtn = QtWidgets.QPushButton(tr('Replace all'))
        self.replaceBtn.clicked.connect(lambda: self._run(True))
        self.searchBtn = QtWidgets.QPushButton(tr('Search'))
        self.searchBtn.setObjectName('primary')
        self.searchBtn.clicked.connect(lambda: self._run(False))
        for b in (close, self.replaceBtn, self.searchBtn):
            b.setAutoDefault(False)
            row.addWidget(b)
        lay.addLayout(row)

        for rule in load():
            self._append(rule)
        if not self.table.rowCount():
            self._append({})
        self.table.setCurrentCell(0, 0)

    # ------------------------------------------------------------ righe
    def _append(self, rule):
        n = self.table.rowCount()
        self.table.insertRow(n)
        for col, key in enumerate(('find', 'replace') + FLAGS):
            it = QtWidgets.QTableWidgetItem(str(rule.get(key) or '') if col < 2 else '')
            flags = Qt.ItemIsEnabled | Qt.ItemIsSelectable
            if col < 2:
                flags |= Qt.ItemIsEditable
            if col != 1:
                flags |= Qt.ItemIsUserCheckable
                on = rule.get('on', True) if col == 0 else rule.get(key)
                it.setCheckState(Qt.Checked if on else Qt.Unchecked)
            it.setFlags(flags)
            self.table.setItem(n, col, it)
        return n

    def _rule(self, row):
        item = self.table.item
        rule = {'on': item(row, 0).checkState() == Qt.Checked, 'find': item(row, 0).text(),
                'replace': item(row, 1).text()}
        rule.update((k, item(row, 2 + i).checkState() == Qt.Checked) for i, k in enumerate(FLAGS))
        return rule

    def rules(self):
        """[(numero di riga, riga)] delle righe con un testo da cercare."""
        rows = ((i, self._rule(i)) for i in range(self.table.rowCount()))
        return [(i, r) for i, r in rows if r['find']]

    def _extend(self, rules):
        """Aggiunge righe, al posto di quelle vuote in fondo."""
        while self.table.rowCount():
            last = self._rule(self.table.rowCount() - 1)
            if last['find'] or last['replace']:
                break
            self.table.removeRow(self.table.rowCount() - 1)
        for rule in rules:
            self.table.setCurrentCell(self._append(rule), 0)

    def _add(self):
        self.table.setCurrentCell(self._append({}), 0)
        self.table.setFocus()
        self.table.editItem(self.table.currentItem())

    def _remove(self):
        for row in sorted({i.row() for i in self.table.selectedIndexes()}, reverse=True):
            self.table.removeRow(row)

    def eventFilter(self, obj, e):
        if obj is self.table and e.type() == QtCore.QEvent.KeyPress:
            if e.matches(QtGui.QKeySequence.Paste):
                rules = multireplace.read_table(QtWidgets.QApplication.clipboard().text())
                if rules:
                    self._extend(rules)
                return True
            if e.key() == Qt.Key_Delete:
                self._remove()
                return True
        return super().eventFilter(obj, e)

    # ------------------------------------------------------------ file
    def _import(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, tr('Import'), os.path.expanduser('~'),
                                                        'CSV (*.csv *.tsv *.txt)')
        if not path:
            return
        try:
            self._extend(multireplace.read_file(path))
        except (OSError, csv.Error) as e:
            QtWidgets.QMessageBox.critical(self, tr('Import'), str(e))

    def _export(self):
        path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, tr('Export'), os.path.join(os.path.expanduser('~'), 'replacements.csv'), 'CSV (*.csv)')
        if not path:
            return
        try:
            with open(path, 'w', encoding='utf-8-sig', newline='') as f:
                w = csv.writer(f, delimiter=report.list_separator())
                w.writerow(HEADER)
                for _, r in self.rules():
                    w.writerow([r['find'], r['replace']] + [int(r[k]) for k in FLAGS])
        except OSError as e:
            QtWidgets.QMessageBox.critical(self, tr('Export'), str(e))

    # ------------------------------------------------------------ esecuzione
    def _run(self, replace):
        active = [(i, r) for i, r in self.rules() if r['on']]
        if not active:
            QtWidgets.QMessageBox.warning(self, self.windowTitle(), tr('Type something to search for.'))
            return
        try:
            multi = multireplace.MultiRegex([r for _, r in active])
        except multireplace.RuleError as e:
            n, msg, in_replace = e.args
            self.table.setCurrentCell(active[n][0], 1 if in_replace else 0)
            QtWidgets.QMessageBox.critical(self, self.windowTitle(),
                                           (tr('Replace error: %s') if in_replace else tr('Invalid expression:\n%s')) % msg)
            return
        self.accept()
        self.run.emit(multi, replace)

    def done(self, result):
        # una cella ancora in modifica viene confermata
        self.table.setCurrentItem(None)
        Modules.Settings['batch_rules'] = [r for _, r in self.rules()]
        super().done(result)
