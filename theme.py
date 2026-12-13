# -*- coding: utf-8 -*-
"""Tema grafico (chiaro / scuro / come il sistema) e colori condivisi.

I colori della selezione sono una tinta chiara (o scura) dell'accento e il
testo selezionato NON cambia colore: cosi' il match evidenziato e la riga
restano leggibili anche quando sono selezionati.
"""
import sys

from PySide6 import QtCore, QtGui, QtWidgets

from i18n import tr

import colorsys


# ---------------------------------------------------------------- utilita' colore
def _rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hex(rgb):
    return '#%02x%02x%02x' % tuple(max(0, min(255, round(c))) for c in rgb)


def _mix(a, b, t):
    """Miscela: t=0 -> a, t=1 -> b."""
    ra, rb = _rgb(a), _rgb(b)
    return _hex(tuple(x + (y - x) * t for x, y in zip(ra, rb)))


def _hsl(h, s, l):
    """h in gradi, s e l in 0..1 -> esadecimale."""
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360.0, l, s)
    return _hex((r * 255, g * 255, b * 255))


def _lum(c):
    def ch(v):
        v /= 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = _rgb(c)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


_INK = '#111418'
UI_MIN, TEXT_MIN = 3.0, 4.5          # WCAG: componente su sfondo, testo su componente


def _text_on(c):
    """Bianco o quasi nero, quello che contrasta di piu' con c."""
    return '#ffffff' if contrast(c, '#ffffff') >= contrast(c, _INK) else _INK


def solid_button(color, bg):
    """Colore pieno per un pulsante che deve SEMPRE staccarsi dallo sfondo bg.
    Parte da color e ne cambia solo la luminosita' (stessa tinta) finche' il
    pulsante contrasta con bg (>= 3:1) e il testo con il pulsante (>= 4,5:1).
    Restituisce (sfondo, testo)."""
    def ok(c):
        return contrast(c, bg) >= UI_MIN and contrast(c, _text_on(c)) >= TEXT_MIN
    if ok(color):
        return color, _text_on(color)
    r, g, b = (v / 255.0 for v in _rgb(color))
    h, l0, s = colorsys.rgb_to_hls(r, g, b)
    away = 1 if _lum(bg) < 0.18 else -1          # sfondo scuro -> schiarisci, chiaro -> scurisci
    for direction in (away, -away):
        for i in range(1, 101):
            l = l0 + direction * i * 0.01
            if not 0.0 <= l <= 1.0:
                break
            c = _hex(tuple(v * 255 for v in colorsys.hls_to_rgb(h, l, s)))
            if ok(c):
                return c, _text_on(c)
    c = '#ffffff' if away > 0 else _INK
    return c, _text_on(c)


def _shift_until(color, bg, minimum):
    """Stessa tinta, luminosita' spostata (lontano da bg) finche' contrast >= minimum."""
    if contrast(color, bg) >= minimum:
        return color
    r, g, b = (v / 255.0 for v in _rgb(color))
    h, l0, s = colorsys.rgb_to_hls(r, g, b)
    d = 1 if _lum(bg) < 0.18 else -1
    for i in range(1, 101):
        l = min(1.0, max(0.0, l0 + d * i * 0.01))
        c = _hex(tuple(v * 255 for v in colorsys.hls_to_rgb(h, l, s)))
        if contrast(c, bg) >= minimum or l in (0.0, 1.0):
            return c
    return color


DONATE_GOLD = '#ffc94a'


def _derive(p):
    """Colori calcolati, sempre a contrasto con la barra su cui stanno (panel):
    Donate oro (riconoscibile, diverso dall'accento) con bordo che si stacca
    anche dagli sfondi chiari; Stop rosso pieno; testo 'danger' leggibile."""
    p = dict(p)
    p['donate_bg'], p['donate_text'] = DONATE_GOLD, _text_on(DONATE_GOLD)
    p['donate_edge'] = _shift_until('#e0a100', p['panel'], UI_MIN)
    red = '#d93025' if not p['dark'] else '#f2665c'
    p['stop_bg'], p['stop_text'] = solid_button(red, p['panel'])
    p['error'] = _shift_until(p['error'], p['panel'], TEXT_MIN)
    return p


def _make(name, dark, hue, sat, accent, header=False, path=None):
    """Tema completo da pochi parametri: tinta/saturazione dei neutri, accento,
    chiaro o scuro, testata (pannello di ricerca) tinta con l'accento o no."""
    if not dark:
        base = '#ffffff'
        p = {
            'window': _hsl(hue, sat, 0.915), 'base': base, 'alt': _hsl(hue, sat, 0.955),
            'panel': _hsl(hue, sat, 0.962), 'text': _hsl(hue, 0.15, 0.12),
            'muted': _hsl(hue, 0.10, 0.40), 'border': _hsl(hue, sat * 0.8, 0.78),
            'accent': accent, 'accent_soft': _mix(accent, base, 0.83),
            'select': _mix(accent, base, 0.80), 'hover': _mix(accent, base, 0.91),
            'match_bg': '#ffd970', 'match_text': '#1d2125', 'repl_bg': '#c9f0d0', 'del_bg': '#ffd6d6',
            'error': '#c62828', 'path': path or '#0b5ea8', 'badge': _hsl(hue, sat, 0.88),
        }
        if header:
            p['panel'] = _mix(accent, base, 0.86)
        p['select_text'] = p['text']
    else:
        base = _hsl(hue, sat, 0.135)
        p = {
            'window': _hsl(hue, sat, 0.105), 'base': base, 'alt': _hsl(hue, sat, 0.16),
            'panel': base, 'text': '#e3e6ea', 'muted': _hsl(hue, 0.08, 0.62),
            'border': _hsl(hue, sat, 0.25), 'accent': accent,
            'accent_soft': _mix(base, accent, 0.25), 'select': _mix(base, accent, 0.33),
            'select_text': '#f2f4f6', 'hover': _hsl(hue, sat, 0.19),
            'match_bg': '#8a6d12', 'match_text': '#fff6d6', 'repl_bg': '#1f5130', 'del_bg': '#5a2328',
            'error': '#ff7b72', 'path': path or '#79b8ff', 'badge': _hsl(hue, sat, 0.21),
        }
        if header:
            p['panel'] = _mix(base, accent, 0.18)
    # testo sui pulsanti d'accento: bianco o quasi nero, quello che contrasta di piu'
    p['accent_text'] = '#ffffff' if contrast(accent, '#ffffff') >= contrast(accent, '#111418') else '#111418'
    p['name'] = name
    p['dark'] = dark
    return p


# ---------------------------------------------------------------- temi
# A, B, C: le tre varianti scelte dall'utente (valori esatti); poi temi aggiuntivi.
_A = {
    'name': 'Default light', 'dark': False,
    'window': '#e6e9ee', 'base': '#ffffff', 'alt': '#f1f3f6', 'panel': '#f3f5f8',
    'text': '#1d2125', 'muted': '#5b6470', 'border': '#bfc6d0',
    'accent': '#0e7c6b', 'accent_text': '#ffffff', 'accent_soft': '#d3ece6',
    'select': '#cfe9e2', 'select_text': '#1d2125', 'hover': '#e7f2ef',
    'match_bg': '#ffd970', 'match_text': '#1d2125', 'repl_bg': '#c9f0d0', 'del_bg': '#ffd6d6',
    'error': '#c62828', 'path': '#0b5ea8', 'badge': '#dde2e8',
}
_DARK = {
    'name': 'Default dark', 'dark': True,
    'window': '#1b1d21', 'base': '#22252a', 'alt': '#262a30', 'panel': '#22252a',
    'text': '#e3e6ea', 'muted': '#8b949e', 'border': '#383d45',
    'accent': '#2bb39b', 'accent_text': '#0c1412', 'accent_soft': '#1d3d37',
    'select': '#1f4a42', 'select_text': '#f2f4f6', 'hover': '#2a3036',
    'match_bg': '#8a6d12', 'match_text': '#fff6d6', 'repl_bg': '#1f5130', 'del_bg': '#5a2328',
    'error': '#ff7b72', 'path': '#79b8ff', 'badge': '#30353c',
}

THEMES = {
    # --- chiari
    'default_light': _A,
    'warm_stone': dict(_A, name='Warm stone', window='#e9e6e1', alt='#f3f1ed', panel='#f4f2ee',
                       border='#cbc4b8', badge='#e2ddd5', muted='#6a6359'),
    'green_header': dict(_A, name='Green header', window='#eceff2', alt='#f3f5f7', panel='#d9ece7',
                         border='#b4c6c1', badge='#d6e4e0', muted='#56635f'),
    'slate_blue': dict(_A, name='Slate blue', window='#dde3ea', alt='#eef2f6', panel='#eef2f6',
                       border='#a9b5c3', badge='#d3dbe5', muted='#4f5b69'),
    'ocean': _make('Ocean', False, 212, 0.30, '#1f6feb'),
    'sky_header': _make('Sky header', False, 210, 0.22, '#1a73c8', header=True),
    'lavender': _make('Lavender', False, 262, 0.30, '#6a3fd0', path='#5b3cc4'),
    'rose': _make('Rose', False, 340, 0.25, '#b0205c'),
    'coral_header': _make('Coral header', False, 15, 0.20, '#c8462a', header=True),
    'sand': _make('Sand', False, 36, 0.32, '#b4590a'),
    'mint': _make('Mint', False, 150, 0.22, '#23824a'),
    'olive': _make('Olive', False, 70, 0.20, '#5f7314'),
    'paper': dict(_make('Paper', False, 220, 0.04, '#3f4a5a'), window='#f4f4f3', alt='#fafafa',
                  panel='#fbfbfa', border='#d8d8d6', badge='#ececea'),
    'high_contrast_light': dict(_make('High contrast light', False, 220, 0.0, '#0040a8'),
                                window='#ffffff', panel='#ffffff', alt='#f2f2f2', text='#000000',
                                select_text='#000000', muted='#333333', border='#000000',
                                badge='#e6e6e6', select='#bcd4ff', hover='#e3edff'),
    # --- scuri
    'default_dark': _DARK,
    'midnight_blue': _make('Midnight blue', True, 222, 0.32, '#5b93ff'),
    'graphite': _make('Graphite', True, 220, 0.04, '#ff9f43'),
    'forest': _make('Forest', True, 150, 0.22, '#5cc86b'),
    'plum': _make('Plum', True, 285, 0.22, '#c792ea', path='#9ecbff'),
    'espresso': _make('Espresso', True, 28, 0.18, '#e0a458'),
    'deep_sea': _make('Deep sea', True, 195, 0.35, '#22b8cf'),
    'crimson_night': _make('Crimson night', True, 350, 0.16, '#ff6b81'),
    'steel_header': _make('Steel header', True, 210, 0.16, '#4fc3f7', header=True),
    'high_contrast_dark': dict(_make('High contrast dark', True, 0, 0.0, '#ffd400'),
                               window='#000000', base='#000000', panel='#000000', alt='#121212',
                               text='#ffffff', select_text='#ffffff', muted='#d0d0d0',
                               border='#ffffff', badge='#262626', select='#5c4d00', hover='#1f1f1f',
                               accent_soft='#3d3300'),
}

# ---- 50 temi aggiuntivi: (id, nome, scuro?, tinta, saturazione neutri, accento, testata colorata?)
_MORE = [
    # chiari
    ('glacier', 'Glacier', False, 200, 0.25, '#0b7fab', False),
    ('meadow', 'Meadow', False, 95, 0.22, '#3f7f1a', False),
    ('apricot', 'Apricot', False, 28, 0.35, '#b85500', False),
    ('orchid', 'Orchid', False, 300, 0.22, '#9a2f92', False),
    ('cobalt', 'Cobalt', False, 225, 0.30, '#2546c4', False),
    ('teal_breeze', 'Teal breeze', False, 180, 0.25, '#0f7a80', False),
    ('ruby', 'Ruby', False, 355, 0.22, '#b3123a', False),
    ('honey', 'Honey', False, 45, 0.40, '#8f6300', False),
    ('pine', 'Pine', False, 140, 0.18, '#1d6b45', False),
    ('denim', 'Denim', False, 215, 0.20, '#2f5f98', False),
    ('peach', 'Peach', False, 20, 0.40, '#bb4a26', False),
    ('lilac', 'Lilac', False, 275, 0.25, '#7341bd', False),
    ('sage', 'Sage', False, 110, 0.12, '#4a7238', False),
    ('ice', 'Ice', False, 195, 0.15, '#13709e', False),
    ('terracotta', 'Terracotta', False, 12, 0.25, '#ad401c', False),
    ('moss', 'Moss', False, 85, 0.18, '#567314', False),
    ('indigo_day', 'Indigo day', False, 240, 0.22, '#3d3db8', False),
    ('cherry', 'Cherry', False, 345, 0.30, '#b81449', False),
    ('linen', 'Linen', False, 40, 0.20, '#76552b', False),
    ('fog', 'Fog', False, 210, 0.06, '#4d5c6d', False),
    ('aqua_header', 'Aqua header', False, 185, 0.20, '#0a8086', True),
    ('violet_header', 'Violet header', False, 265, 0.20, '#6a3dc4', True),
    ('amber_header', 'Amber header', False, 38, 0.30, '#a35f00', True),
    ('pine_header', 'Pine header', False, 145, 0.18, '#1f7448', True),
    ('berry_header', 'Berry header', False, 330, 0.22, '#ab1d62', True),
    # scuri
    ('abyss', 'Abyss', True, 230, 0.40, '#6e8bff', False),
    ('charcoal', 'Charcoal', True, 0, 0.0, '#4dd0e1', False),
    ('moonlight', 'Moonlight', True, 225, 0.12, '#a0b4ff', False),
    ('jungle', 'Jungle', True, 140, 0.30, '#4ade80', False),
    ('amethyst', 'Amethyst', True, 275, 0.25, '#b388ff', False),
    ('ember', 'Ember', True, 15, 0.22, '#ff8a5b', False),
    ('lagoon', 'Lagoon', True, 185, 0.30, '#2dd4bf', False),
    ('rosewood', 'Rosewood', True, 345, 0.18, '#f48fb1', False),
    ('olive_night', 'Olive night', True, 75, 0.18, '#c5d86d', False),
    ('cocoa', 'Cocoa', True, 25, 0.20, '#d7a86e', False),
    ('arctic_night', 'Arctic night', True, 205, 0.25, '#7dd3fc', False),
    ('volcano', 'Volcano', True, 5, 0.25, '#ff6a52', False),
    ('galaxy', 'Galaxy', True, 255, 0.30, '#9d7dff', False),
    ('emerald_night', 'Emerald night', True, 155, 0.28, '#34d399', False),
    ('dusk', 'Dusk', True, 20, 0.28, '#ffb454', False),
    ('ink', 'Ink', True, 215, 0.20, '#82aaff', False),
    ('slate_night', 'Slate night', True, 210, 0.10, '#94a3b8', False),
    ('wine', 'Wine', True, 340, 0.25, '#e07a9f', False),
    ('tundra', 'Tundra', True, 180, 0.08, '#8fd3d3', False),
    ('copper', 'Copper', True, 20, 0.15, '#e39b6b', False),
    ('neon_header', 'Neon header', True, 270, 0.20, '#c084fc', True),
    ('sea_header', 'Sea header', True, 200, 0.30, '#38bdf8', True),
    ('lime_header', 'Lime header', True, 90, 0.15, '#a3e635', True),
    ('rust_header', 'Rust header', True, 15, 0.20, '#fb923c', True),
    ('teal_header', 'Teal header', True, 175, 0.25, '#2dd4bf', True),
]
for _id, _name, _dark, _hue, _sat, _acc, _hdr in _MORE:
    THEMES[_id] = _make(_name, _dark, _hue, _sat, _acc, header=_hdr)

for _p in THEMES.values():
    _p['chevron'] = 'images/chevron_dark.svg' if _p['dark'] else 'images/chevron_light.svg'
    _p['chevron_up'] = 'images/chevron_up_dark.svg' if _p['dark'] else 'images/chevron_up_light.svg'
    # spunta delle caselle: dello stesso colore del testo sui pulsanti d'accento
    _p['partial'] = 'images/partial.svg' if _p['accent_text'] == '#ffffff' else 'images/partial_dark.svg'
    _p['check'] = 'images/check.svg' if _p['accent_text'] == '#ffffff' else 'images/check_dark.svg'

LEGACY = {'light': 'default_light', 'dark': 'default_dark'}   # vecchi valori in settings.dat
DEFAULT_THEME = 'cobalt'
PALETTES = {'light': THEMES['default_light'], 'dark': THEMES['default_dark']}  # compatibilita'


def theme_id(value):
    """Valore delle impostazioni -> id tema valido ('system' compreso)."""
    value = LEGACY.get(value, value)
    return value if value == 'system' or value in THEMES else DEFAULT_THEME


def theme_groups():
    """Temi raggruppati per i menu: [(titolo, [(id, nome), ...]), ...]"""
    def header(k, v):
        return 'header' in k
    groups = [(tr('Light'), lambda k, v: not v['dark'] and not header(k, v)),
              (tr('Light with colored header'), lambda k, v: not v['dark'] and header(k, v)),
              (tr('Dark'), lambda k, v: v['dark'] and not header(k, v)),
              (tr('Dark with colored header'), lambda k, v: v['dark'] and header(k, v))]
    return [(title, [(k, v['name']) for k, v in THEMES.items() if test(k, v)]) for title, test in groups]


def light_themes():
    return [(k, v['name']) for k, v in THEMES.items() if not v['dark']]


def dark_themes():
    return [(k, v['name']) for k, v in THEMES.items() if v['dark']]


def swatch(key, size=16):
    """Icona-anteprima del tema: sfondo, pannello e accento."""
    p = THEMES[key]
    pm = QtGui.QPixmap(size, size)
    pm.fill(QtCore.Qt.transparent)
    qp = QtGui.QPainter(pm)
    qp.setRenderHint(QtGui.QPainter.Antialiasing)
    qp.setPen(QtGui.QPen(QtGui.QColor(p['border']), 1))
    qp.setBrush(QtGui.QColor(p['window']))
    qp.drawRoundedRect(QtCore.QRectF(0.5, 0.5, size - 1, size - 1), 3, 3)
    qp.setPen(QtCore.Qt.NoPen)
    qp.setBrush(QtGui.QColor(p['panel']))
    qp.drawRect(QtCore.QRectF(1.5, 1.5, size - 3, size * 0.38))
    qp.setBrush(QtGui.QColor(p['accent']))
    qp.drawRoundedRect(QtCore.QRectF(size * 0.25, size * 0.58, size * 0.5, size * 0.22), 1.5, 1.5)
    qp.end()
    return QtGui.QIcon(pm)


C = dict(THEMES[DEFAULT_THEME])  # colori correnti, letti dai widget
_fusion_app = None
_mode = DEFAULT_THEME
_sheet = ''                        # foglio di stile del tema corrente


def is_dark():
    return bool(C.get('dark'))


def _system_is_dark():
    try:
        return QtGui.QGuiApplication.styleHints().colorScheme() == QtCore.Qt.ColorScheme.Dark
    except AttributeError:
        return False


def color(name):
    return QtGui.QColor(C[name])


def _palette(c):
    p = QtGui.QPalette()
    q = QtGui.QColor
    roles = QtGui.QPalette.ColorRole
    p.setColor(roles.Window, q(c['window']))
    p.setColor(roles.WindowText, q(c['text']))
    p.setColor(roles.Base, q(c['base']))
    p.setColor(roles.AlternateBase, q(c['alt']))
    p.setColor(roles.Text, q(c['text']))
    p.setColor(roles.Button, q(c['panel']))
    p.setColor(roles.ButtonText, q(c['text']))
    p.setColor(roles.ToolTipBase, q(c['panel']))
    p.setColor(roles.ToolTipText, q(c['text']))
    p.setColor(roles.PlaceholderText, q(c['muted']))
    p.setColor(roles.Highlight, q(c['select']))
    p.setColor(roles.HighlightedText, q(c['select_text']))
    p.setColor(roles.Link, q(c['path']))
    p.setColor(roles.Mid, q(c['border']))
    p.setColor(roles.Midlight, q(c['border']))
    p.setColor(roles.Dark, q(c['border']))
    for group in (QtGui.QPalette.Disabled,):
        p.setColor(group, roles.Text, q(c['muted']))
        p.setColor(group, roles.WindowText, q(c['muted']))
        p.setColor(group, roles.ButtonText, q(c['muted']))
    return p


_QSS = """
QMainWindow, QDialog {{ background: {window}; }}
QWidget#searchPanel {{ background: {panel}; border-bottom: 1px solid {border}; }}
QLabel#fieldLabel {{ color: {muted}; font-weight: 600; }}
QLabel#muted {{ color: {muted}; }}
QLabel#previewTitle {{ font-weight: 600; padding: 2px 0; }}
QComboBox, QLineEdit {{
    background: {base}; color: {text}; border: 1px solid {border}; border-radius: 6px;
    padding: 4px 8px; min-height: 22px; selection-background-color: {accent_soft};
    selection-color: {text};
}}
QComboBox:focus, QLineEdit:focus {{ border: 1px solid {accent}; }}
QComboBox::drop-down {{ border: none; width: 22px; }}
QComboBox::down-arrow {{ image: url({chevron}); width: 12px; height: 12px; }}
QComboBox QAbstractItemView {{
    background: {base}; color: {text}; border: 1px solid {border};
    selection-background-color: {select}; selection-color: {select_text};
}}
QFrame#inlineEdit {{ background: {panel}; border: 1px solid {accent}; border-radius: 6px; }}
QFrame#picker {{ background: {panel}; border: 1px solid {border}; }}
QListWidget#pickerList {{ background: {base}; color: {text}; border: 1px solid {border}; border-radius: 6px; outline: 0; }}
QListWidget#pickerList::item {{ padding: 4px 8px; }}
QListWidget#pickerList::item:disabled {{ color: {muted}; }}
QListWidget#pickerList::item:selected {{ background: {select}; color: {select_text}; }}
QPushButton {{
    background: {panel}; color: {text}; border: 1px solid {border}; border-radius: 6px;
    padding: 5px 14px; min-height: 22px;
}}
QPushButton:hover {{ background: {hover}; }}
QPushButton#small {{ padding: 1px 10px; min-height: 20px; }}
QPushButton:disabled {{ color: {muted}; }}
QPushButton#primary {{ background: {accent}; color: {accent_text}; border: 1px solid {accent}; font-weight: 600; }}
QPushButton#primary:hover {{ background: {accent}; border: 1px solid {text}; }}
QPushButton#danger:enabled {{ color: {error}; }}
QPushButton#stopBtn {{
    background: {stop_bg}; color: {stop_text}; border: 1px solid {stop_bg}; font-weight: 600;
}}
QPushButton#stopBtn:hover {{ background: {stop_bg}; border: 1px solid {text}; }}
QToolButton#donateBtn {{
    background: {donate_bg}; color: {donate_text}; border: 1px solid {donate_edge}; border-radius: 11px;
    padding: 2px 14px; margin: 2px 8px; font-weight: 600;
}}
QToolButton#donateBtn:hover {{ background: {donate_bg}; border: 1px solid {text}; }}
QToolButton#donateBtn::menu-indicator {{ image: none; width: 0; }}
QToolButton#chip {{
    background: {base}; color: {muted}; border: 1px solid {border}; border-radius: 11px;
    padding: 3px 10px; font-weight: 600;
}}
QToolButton#chip::menu-indicator {{ image: none; width: 0; }}
QToolButton#chip:hover {{ color: {text}; }}
QToolButton#chip:checked {{ background: {accent_soft}; color: {accent}; border: 1px solid {accent}; }}
QToolButton#chip:disabled {{ color: {border}; }}
QTreeView, QPlainTextEdit {{
    background: {base}; color: {text}; border: 1px solid {border}; border-radius: 6px;
    selection-background-color: {select}; selection-color: {select_text};
}}
QTreeView::item:hover {{ background: {hover}; }}
QTreeView::indicator, QTableView::indicator, QCheckBox::indicator {{
    width: 14px; height: 14px; border: 1px solid {muted}; border-radius: 3px; background: {base};
}}
QTreeView::indicator:checked, QTableView::indicator:checked, QCheckBox::indicator:checked {{
    background: {accent}; border: 1px solid {accent}; image: url({check});
}}
QTreeView::indicator:indeterminate {{
    background: {accent}; border: 1px solid {accent}; image: url({partial});
}}
QSplitter::handle {{ background: {window}; }}
QStatusBar {{ background: {panel}; border-top: 1px solid {border}; color: {muted}; }}
QStatusBar QLabel {{ color: {muted}; padding: 0 6px; }}
QStatusBar QLabel#counts {{
    color: {text}; font-weight: 600; background: {badge}; border: 1px solid {border};
    border-radius: 9px; padding: 1px 10px; margin: 2px 4px;
}}
QProgressBar {{ background: {badge}; border: none; border-radius: 3px; max-height: 6px; min-width: 160px; }}
QProgressBar::chunk {{ background: {accent}; border-radius: 3px; }}
QMenuBar {{ background: {panel}; color: {text}; border-bottom: 1px solid {border}; }}
QMenuBar::item:selected {{ background: {hover}; }}
QMenu {{ background: {panel}; color: {text}; border: 1px solid {border}; }}
QMenu::item:selected {{ background: {select}; color: {select_text}; }}
QToolTip {{ background: {panel}; color: {text}; border: 1px solid {border}; padding: 4px; }}
QTabWidget::pane {{ border: 1px solid {border}; border-radius: 6px; background: {panel}; top: -1px; }}
QTabBar::tab {{
    background: {badge}; color: {text}; border: 1px solid {border}; border-bottom: none;
    border-top-left-radius: 6px; border-top-right-radius: 6px; padding: 6px 16px; margin-right: 3px;
}}
QTabBar::tab:hover {{ background: {hover}; }}
QTabBar::tab:selected {{
    background: {panel}; color: {accent}; font-weight: 600; border-color: {border};
    border-bottom: 3px solid {accent};
}}
QAbstractSpinBox {{
    background: {base}; color: {text}; border: 1px solid {border}; border-radius: 6px;
    padding: 3px 24px 3px 6px; min-height: 22px;
}}
QAbstractSpinBox:focus {{ border: 1px solid {accent}; }}
QAbstractSpinBox QLineEdit {{ border: none; background: transparent; padding: 0; min-height: 0; }}
QAbstractSpinBox::up-button, QAbstractSpinBox::down-button {{
    subcontrol-origin: border; width: 20px; background: {alt}; border-left: 1px solid {border};
}}
QAbstractSpinBox::up-button {{ subcontrol-position: top right; border-top-right-radius: 6px;
                       border-bottom: 1px solid {border}; }}
QAbstractSpinBox::down-button {{ subcontrol-position: bottom right; border-bottom-right-radius: 6px; }}
QAbstractSpinBox::up-button:hover, QAbstractSpinBox::down-button:hover {{ background: {hover}; }}
QAbstractSpinBox::up-button:pressed, QAbstractSpinBox::down-button:pressed {{ background: {accent_soft}; }}
QAbstractSpinBox::up-arrow {{ image: url({chevron_up}); width: 10px; height: 10px; }}
QAbstractSpinBox::down-arrow {{ image: url({chevron}); width: 10px; height: 10px; }}
"""


def apply(app, mode=None):
    """Applica il tema. mode: 'system' oppure l'id di un tema.

    Il foglio di stile va sulle finestre e non su QApplication: con app.setStyleSheet
    Qt ristilizza ogni widget piu' volte (~4) e il cambio di tema costa 2-3 volte tanto."""
    global _mode, _sheet
    if mode:
        _mode = theme_id(mode)
    name = theme_id(_mode)
    if name == 'system':
        name = 'default_dark' if _system_is_dark() else 'default_light'
    C.clear()
    C.update(_derive(THEMES[name]))
    global _fusion_app
    if _fusion_app is not app:                      # una volta sola: ricrearlo costa ~0,1-0,4 s
        app.setStyle(QtWidgets.QStyleFactory.create('Fusion'))
        _fusion_app = app
    app.setPalette(_palette(C))
    _sheet = _QSS.format(**C)
    # senza il filtro eventi in Python durante il cambio: riceverebbe migliaia di eventi
    if _frame_filter is not None:
        app.removeEventFilter(_frame_filter)
    try:
        for w in app.topLevelWidgets():
            adopt(w)
            if w.isVisible():
                style_window_frame(w)
    finally:
        _install_frame_filter(app)


def adopt(w):
    """Da' lo stile del tema a una finestra senza genitore (le altre lo ereditano)."""
    if w.parentWidget() is None and w.windowType() in (QtCore.Qt.Window, QtCore.Qt.Dialog) \
            and w.styleSheet() != _sheet:
        w.setStyleSheet(_sheet)


# ---------------------------------------------------------------- cornice finestra (Windows 11)
_DWMWA_USE_IMMERSIVE_DARK_MODE = 20
_DWMWA_BORDER_COLOR = 34


def style_window_frame(w):
    """Bordo della finestra nel colore d'accento (si stacca da uno sfondo bianco)
    e barra del titolo scura col tema scuro. Ignorato dove non supportato."""
    if sys.platform != 'win32' or w.windowType() not in (QtCore.Qt.Window, QtCore.Qt.Dialog):
        return
    try:
        import ctypes
        hwnd = ctypes.c_void_p(int(w.winId()))
        dwm = ctypes.windll.dwmapi
        dark = ctypes.c_int(1 if is_dark() else 0)
        dwm.DwmSetWindowAttribute(hwnd, _DWMWA_USE_IMMERSIVE_DARK_MODE, ctypes.byref(dark), 4)
        c = QtGui.QColor(C['accent'])
        colorref = ctypes.c_uint(c.red() | (c.green() << 8) | (c.blue() << 16))
        dwm.DwmSetWindowAttribute(hwnd, _DWMWA_BORDER_COLOR, ctypes.byref(colorref), 4)
    except (OSError, AttributeError, ValueError):
        pass


class _FrameFilter(QtCore.QObject):
    def eventFilter(self, obj, event):
        if event.type() == QtCore.QEvent.Show and isinstance(obj, QtWidgets.QWidget) and obj.isWindow():
            adopt(obj)
            style_window_frame(obj)
        return False


_frame_filter = None


def _install_frame_filter(app):
    global _frame_filter
    if _frame_filter is None:
        _frame_filter = _FrameFilter(app)
    app.installEventFilter(_frame_filter)


def watch_system(app, callback=None):
    """Riapplica il tema quando Windows passa da chiaro a scuro (modalita' 'system')."""
    try:
        hints = QtGui.QGuiApplication.styleHints()

        def changed(*_):
            if _mode == 'system':
                apply(app)
                if callback:
                    callback()
        hints.colorSchemeChanged.connect(changed)
    except AttributeError:
        pass
