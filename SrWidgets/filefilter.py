# -*- coding: utf-8 -*-
"""Filtri sui file per data, dimensione e contenuto: valori nelle impostazioni e riquadro per cambiarli."""
from PySide6 import QtCore, QtWidgets
from PySide6.QtCore import Qt

import Modules
import theme
from i18n import tr
from SrObjects import condition, grabber

LIMITS = ('filter_days', 'filter_min_mb', 'filter_max_mb')     # 0 = nessun limite
KEYS = LIMITS + ('filter_gitignore',) + condition.TEXTS + condition.FLAGS


def _number(v):
    try:
        return max(0.0, float(v))
    except (TypeError, ValueError):
        return 0.0


def values():
    """Filtri attuali, sempre numeri validi (settings.dat si puo' modificare a mano)."""
    out = {k: _number(Modules.Settings[k]) for k in LIMITS}
    for k in ('filter_gitignore',) + condition.FLAGS:
        out[k] = Modules.Settings[k] is True
    for k in condition.TEXTS:
        v = Modules.Settings[k]
        out[k] = v if isinstance(v, str) else ''
    return out


def active(v=None):
    return any(x for k, x in (v or values()).items() if k not in condition.FLAGS)


def limits(v=None, now=None):
    """-> (data minima in ns, byte minimi, byte massimi); None = nessun limite."""
    v = v or values()
    return grabber.limits(*(v[k] for k in LIMITS), now=now)


class FilterPopup(QtWidgets.QFrame):
    changed = QtCore.Signal()

    def __init__(self, parent):
        super().__init__(parent, Qt.Popup)
        self.setObjectName('picker')
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setAttribute(Qt.WA_NoMouseReplay)
        f = QtWidgets.QFormLayout(self)
        f.setContentsMargins(16, 14, 16, 14)
        f.setVerticalSpacing(10)
        v = values()
        self.days = QtWidgets.QSpinBox()
        self.days.setRange(0, 36500)
        self.days.setValue(int(v['filter_days']))
        self.low, self.high = QtWidgets.QDoubleSpinBox(), QtWidgets.QDoubleSpinBox()
        for spin, key in ((self.low, 'filter_min_mb'), (self.high, 'filter_max_mb')):
            spin.setRange(0, 1024 * 1024)
            spin.setDecimals(2)
            spin.setSuffix(' MB')
            spin.setValue(v[key])
        for spin, text in ((self.days, tr('Modified in the last (days)')), (self.low, tr('Size at least')),
                           (self.high, tr('Size at most'))):
            spin.setSpecialValueText(tr('Any'))
            spin.setMinimumWidth(130)
            spin.valueChanged.connect(self._store)
            f.addRow(text, spin)
        self.gitignore = QtWidgets.QCheckBox(tr('Skip what .gitignore excludes'))
        self.gitignore.setChecked(v['filter_gitignore'])
        self.gitignore.toggled.connect(self._store)
        f.addRow(self.gitignore)
        self.has, self.lacks = QtWidgets.QLineEdit(v['filter_has']), QtWidgets.QLineEdit(v['filter_lacks'])
        self._typing = QtCore.QTimer(self, singleShot=True, interval=400)    # non si salva a ogni tasto
        self._typing.timeout.connect(self._store)
        for edit, text in ((self.has, tr('File also contains')), (self.lacks, tr('File does not contain'))):
            edit.setMinimumWidth(220)
            edit.setClearButtonEnabled(True)
            edit.textChanged.connect(self._typed)
            edit.returnPressed.connect(self.close)
            f.addRow(text, edit)
        self.icase, self.regex = QtWidgets.QCheckBox(tr('Ignore case')), QtWidgets.QCheckBox(tr('Regex'))
        row = QtWidgets.QHBoxLayout()
        row.setSpacing(18)
        for box, key in ((self.icase, 'filter_text_icase'), (self.regex, 'filter_text_regex')):
            box.setChecked(v[key])
            box.toggled.connect(self._typed)
            row.addWidget(box)
        row.addStretch(1)
        f.addRow('', row)
        self._check()
        reset = QtWidgets.QPushButton(tr('Reset'))
        reset.clicked.connect(self._reset)
        f.addRow('', reset)

    def _check(self):
        """Espressioni non valide: segnate nel campo (la ricerca si rifiuta di partire)."""
        for edit in (self.has, self.lacks):
            try:
                condition.Condition(edit.text(), '', self.icase.isChecked(), self.regex.isChecked())
                err = ''
            except condition.ConditionError as e:
                err = tr('Invalid expression:\n%s') % e.args[1]
            edit.setToolTip(err)
            edit.setStyleSheet('QLineEdit { border: 1px solid %s; }' % theme.C['error'] if err else '')

    def _typed(self, *_):
        self._check()
        self._typing.start()

    def hideEvent(self, event):
        if self._typing.isActive():
            self._store()
        super().hideEvent(event)

    def _store(self, *_):
        self._typing.stop()
        Modules.Settings.setValues({'filter_days': self.days.value(), 'filter_min_mb': round(self.low.value(), 2),
                                    'filter_max_mb': round(self.high.value(), 2),
                                    'filter_gitignore': self.gitignore.isChecked(),
                                    'filter_has': self.has.text(), 'filter_lacks': self.lacks.text(),
                                    'filter_text_icase': self.icase.isChecked(),
                                    'filter_text_regex': self.regex.isChecked()})
        self.changed.emit()

    def _reset(self):
        for spin in (self.days, self.low, self.high):
            spin.setValue(0)
        for box in (self.gitignore, self.icase, self.regex):
            box.setChecked(False)
        self.has.clear()
        self.lacks.clear()
        self.close()

    def openUnder(self, anchor):
        self.adjustSize()
        area = anchor.screen().availableGeometry()
        pos = anchor.mapToGlobal(QtCore.QPoint(0, anchor.height() + 4))
        if self.isRightToLeft():
            pos.setX(pos.x() + anchor.width() - self.width())
        self.move(max(area.left(), min(pos.x(), area.right() - self.width())),
                  max(area.top(), min(pos.y(), area.bottom() - self.height())))
        self.show()
        self.days.setFocus()
        self.days.selectAll()
