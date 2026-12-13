# -*- coding: utf-8 -*-
"""Filtri sui file per data e dimensione: valori nelle impostazioni e riquadro per cambiarli."""
from PySide6 import QtCore, QtWidgets
from PySide6.QtCore import Qt

import Modules
from i18n import tr
from SrObjects import grabber

LIMITS = ('filter_days', 'filter_min_mb', 'filter_max_mb')     # 0 = nessun limite
KEYS = LIMITS + ('filter_gitignore',)


def _number(v):
    try:
        return max(0.0, float(v))
    except (TypeError, ValueError):
        return 0.0


def values():
    """Filtri attuali, sempre numeri validi (settings.dat si puo' modificare a mano)."""
    out = {k: _number(Modules.Settings[k]) for k in LIMITS}
    out['filter_gitignore'] = Modules.Settings['filter_gitignore'] is True
    return out


def active(v=None):
    return any((v or values()).values())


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
        reset = QtWidgets.QPushButton(tr('Reset'))
        reset.clicked.connect(self._reset)
        f.addRow('', reset)

    def _store(self, *_):
        Modules.Settings.setValues({'filter_days': self.days.value(), 'filter_min_mb': round(self.low.value(), 2),
                                    'filter_max_mb': round(self.high.value(), 2),
                                    'filter_gitignore': self.gitignore.isChecked()})
        self.changed.emit()

    def _reset(self):
        for spin in (self.days, self.low, self.high):
            spin.setValue(0)
        self.gitignore.setChecked(False)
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
