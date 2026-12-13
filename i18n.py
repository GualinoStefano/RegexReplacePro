# -*- coding: utf-8 -*-
"""Lingua dell'interfaccia.

I testi del programma sono scritti in inglese e passano da tr('...'). Le traduzioni
stanno in lang/: _strings.txt e' l'elenco dei testi inglesi con un numero
(generato da tools/i18n_tool.py), <codice>.txt contiene "numero<TAB>traduzione".
La lingua si sceglie in Settings o nel menu View > Language e vale subito: i testi vengono
tradotti mentre l'interfaccia viene costruita, e al cambio sr.py la ricostruisce.

Per le lingue che Qt traduce (qtbase_*.qm) si caricano anche le traduzioni di Qt:
pulsanti standard (Si'/No/Annulla), finestre di scelta file, menu contestuali.
"""
import os
import re
import sys

from PySide6 import QtCore

from apppaths import RES_DIR

LANG_DIR = os.path.join(RES_DIR, 'lang')

# (codice, nome nella lingua stessa, nome in inglese)
LANGUAGES = (
    ('en', 'English', 'English'),
    ('ar', 'العربية', 'Arabic'),
    ('bg', 'Български', 'Bulgarian'),
    ('bn', 'বাংলা', 'Bengali'),
    ('ca', 'Català', 'Catalan'),
    ('cs', 'Čeština', 'Czech'),
    ('da', 'Dansk', 'Danish'),
    ('de', 'Deutsch', 'German'),
    ('el', 'Ελληνικά', 'Greek'),
    ('es', 'Español', 'Spanish'),
    ('et', 'Eesti', 'Estonian'),
    ('fa', 'فارسی', 'Persian'),
    ('fi', 'Suomi', 'Finnish'),
    ('fr', 'Français', 'French'),
    ('gd', 'Gàidhlig', 'Scottish Gaelic'),
    ('he', 'עברית', 'Hebrew'),
    ('hi', 'हिन्दी', 'Hindi'),
    ('hr', 'Hrvatski', 'Croatian'),
    ('hu', 'Magyar', 'Hungarian'),
    ('id', 'Bahasa Indonesia', 'Indonesian'),
    ('it', 'Italiano', 'Italian'),
    ('ja', '日本語', 'Japanese'),
    ('ka', 'ქართული', 'Georgian'),
    ('kk', 'Қазақ тілі', 'Kazakh'),
    ('ko', '한국어', 'Korean'),
    ('lg', 'Luganda', 'Ganda'),
    ('lt', 'Lietuvių', 'Lithuanian'),
    ('lv', 'Latviešu', 'Latvian'),
    ('ms', 'Bahasa Melayu', 'Malay'),
    ('nb', 'Norsk bokmål', 'Norwegian Bokmål'),
    ('nl', 'Nederlands', 'Dutch'),
    ('nn', 'Norsk nynorsk', 'Norwegian Nynorsk'),
    ('pl', 'Polski', 'Polish'),
    ('pt_BR', 'Português (Brasil)', 'Portuguese (Brazil)'),
    ('pt_PT', 'Português (Portugal)', 'Portuguese (Portugal)'),
    ('ro', 'Română', 'Romanian'),
    ('ru', 'Русский', 'Russian'),
    ('sk', 'Slovenčina', 'Slovak'),
    ('sl', 'Slovenščina', 'Slovenian'),
    ('sr', 'Српски', 'Serbian'),
    ('sv', 'Svenska', 'Swedish'),
    ('th', 'ไทย', 'Thai'),
    ('tr', 'Türkçe', 'Turkish'),
    ('uk', 'Українська', 'Ukrainian'),
    ('vi', 'Tiếng Việt', 'Vietnamese'),
    ('zh_CN', '简体中文', 'Chinese (Simplified)'),
    ('zh_TW', '繁體中文', 'Chinese (Traditional)'),
)
DEFAULT_LANGUAGE = 'en'
CODES = {c for c, _n, _e in LANGUAGES}
RTL = {'ar', 'fa', 'he'}

_LINE = re.compile(r'^\s*(\d+)[\t=](.*)$')
_catalog = {}          # testo inglese -> traduzione
_current = 'en'
_qt_translators = []


def _unescape(s):
    return s.replace('\\t', '\t').replace('\\n', '\n').replace('\\\\', '\\')


def read_table(path):
    """File "numero<TAB>testo" -> {numero: testo}. Righe vuote e # ignorate."""
    out = {}
    try:
        with open(path, encoding='utf-8') as f:
            for line in f:
                line = line.rstrip('\r\n')
                if not line or line.startswith('#'):
                    continue
                # "numero<TAB>testo" oppure "numero=testo" (gli spazi iniziali del testo contano)
                m = _LINE.match(line)
                if m:
                    out[int(m.group(1))] = _unescape(m.group(2))
    except OSError:
        pass
    return out


def system_language():
    """Lingua di Windows tra quelle disponibili (es. it_IT -> it, pt_BR -> pt_BR)."""
    name = QtCore.QLocale.system().name()          # es. 'it_IT', 'zh_CN', 'pt_PT'
    if name in CODES:
        return name
    base = name.split('_')[0]
    if base in CODES:
        return base
    if base == 'pt':
        return 'pt_PT'
    if base == 'zh':
        return 'zh_TW' if name.split('_')[-1] in ('TW', 'HK', 'MO') else 'zh_CN'
    if base == 'no':
        return 'nb'
    return 'en'


def resolve(setting):
    """Valore delle impostazioni -> codice lingua. Vuoto o sconosciuto = inglese."""
    code = (setting or DEFAULT_LANGUAGE).strip()
    if code == 'system':
        return system_language()
    return code if code in CODES else DEFAULT_LANGUAGE


def load(setting):
    """Carica la lingua scelta ('system' = quella di Windows). Ritorna il codice usato."""
    global _catalog, _current
    code = resolve(setting)
    _current = code
    _catalog = {}
    if code != 'en':
        source = read_table(os.path.join(LANG_DIR, '_strings.txt'))
        trans = read_table(os.path.join(LANG_DIR, code + '.txt'))
        _catalog = {source[n]: t for n, t in trans.items() if n in source and t.strip()}
    return code


def current():
    return _current


def is_rtl():
    return _current in RTL


def tr(text):
    """Traduzione del testo inglese nella lingua corrente (se manca: inglese)."""
    return _catalog.get(text, text)


def language_name(code):
    for c, native, english in LANGUAGES:
        if c == code:
            return native if native == english else '%s — %s' % (native, english)
    return code


def install_qt_translations(app):
    """Traduzioni di Qt stesso (pulsanti standard, finestre dei file...) e direzione del testo."""
    for t in _qt_translators:
        app.removeTranslator(t)
    _qt_translators.clear()
    app.setLayoutDirection(QtCore.Qt.RightToLeft if is_rtl() else QtCore.Qt.LeftToRight)
    if _current == 'en':
        return
    dirs = []
    try:
        import PySide6
        dirs.append(os.path.join(os.path.dirname(PySide6.__file__), 'translations'))
    except ImportError:
        pass
    dirs.append(QtCore.QLibraryInfo.path(QtCore.QLibraryInfo.TranslationsPath))
    for base in ('qtbase', 'qt'):
        for d in dirs:
            t = QtCore.QTranslator(app)
            if t.load('%s_%s' % (base, _current), d) or \
                    ('_' in _current and t.load('%s_%s' % (base, _current.split('_')[0]), d)):
                app.installTranslator(t)
                _qt_translators.append(t)
                break
        if _qt_translators:
            break


def _initial():
    try:
        import Modules
        return Modules.Settings['language']
    except Exception:
        return DEFAULT_LANGUAGE


load(_initial())     # prima che l'interfaccia venga costruita: anche i testi nelle costanti
