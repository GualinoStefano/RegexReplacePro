# -*- coding: utf-8 -*-
import fnmatch
import re
import sys

zip_ext_list = ['zip', 'iso']

ZIP_RE = re.compile(r'.*\.zip$', re.I)
TAR_RE = re.compile(r'.*\.(tar|tar\.gz|tgz|tar\.bz2)$', re.I)
ARCHIVE_RE = re.compile(r'.*\.(zip|tar|tar\.gz|tgz|tar\.bz2)$', re.I)
GZ_RE = re.compile(r'.*\.gz$', re.I)

# su Windows il filesystem non distingue maiuscole/minuscole
_MASK_FLAGS = re.I if sys.platform == 'win32' else 0


def _mask_parts(mask):
    return [p.strip() for p in (mask or '').split(';') if p.strip()]


def compileMask(mask):
    """'*.py;*.php' -> regex compilata da applicare al NOME del file."""
    parts = _mask_parts(mask) or ['*']
    return re.compile('|'.join(fnmatch.translate(p) for p in parts), _MASK_FLAGS)


def getReMask(mask):
    """Compatibilita': restituisce il pattern (stringa) della maschera."""
    return compileMask(mask).pattern


def zipInMask(mask):
    return any(ARCHIVE_RE.match(p) for p in _mask_parts(mask))


class Template:
    r"""Sostituzione con maiuscole, minuscole e contatori, oltre a cio' che capisce Python:

        \U ... \E   maiuscolo           \u   solo la lettera dopo
        \L ... \E   minuscolo           \l
        \i  \i{001}  \i{10,5}   contatore: 1, 2, 3; 001, 002; 10, 15, 20

    Si chiama con un match, come una funzione di sostituzione. Il contatore riparte in ogni file:
    per ognuno serve un oggetto nuovo (vedi begin).
    """
    _TOKEN = re.compile(r'\\(?:([ULEul])|i(\{[^}]*\}?)?|.)', re.S)
    _COUNTER = re.compile(r'\{\s*(-?\d+)\s*(?:,\s*(-?\d+)\s*)?\}')

    def __init__(self, parts):
        self.parts = parts              # (tipo, valore): 't' testo per expand, 'c' maiuscole, 'n' contatore
        self.n = 0
        self.counts = any(kind == 'n' for kind, _ in parts)

    @classmethod
    def parse(cls, text):
        """-> Template, o text com'e' se non usa nulla di tutto questo. re.error se il contatore e' scritto male."""
        parts, last = [], 0
        for m in cls._TOKEN.finditer(text):
            if m[1]:
                part = ('c', m[1])
            elif m[0][1] == 'i':
                start, step, width = 1, 1, 0
                if m[2]:
                    c = cls._COUNTER.fullmatch(m[2])
                    if not c:
                        raise re.error('bad counter %s (use \\i, \\i{001} or \\i{10,5})' % m[0])
                    start, step = int(c[1]), int(c[2] or 1)
                    digits = c[1].lstrip('-')
                    width = len(c[1]) if len(digits) > 1 and digits[0] == '0' else 0
                part = ('n', (start, step, width))
            else:
                continue                # \1, \g<nome>, \n, \\...: li capisce Python
            parts += [('t', text[last:m.start()]), part]
            last = m.end()
        if not parts:
            return text
        return cls([p for p in parts + [('t', text[last:])] if p[1] != ''])

    def fresh(self):
        return Template(self.parts)

    def check(self, regex):
        for kind, value in self.parts:
            if kind == 't':
                regex.subn(value, '')

    def __call__(self, m):
        out, mode, one = [], '', ''
        for kind, value in self.parts:
            if kind == 'c':
                if value in 'ul':
                    one = value
                else:
                    mode = '' if value == 'E' else value
                continue
            if kind == 'n':
                start, step, width = value
                s = '%0*d' % (width, start + step * self.n)
            else:
                s = m.expand(value)
            if not s:
                continue
            if mode:
                s = s.upper() if mode == 'U' else s.lower()
            if one:
                s = (s[0].upper() if one == 'u' else s[0].lower()) + s[1:]
                one = ''
            out.append(s)
        self.n += 1
        return ''.join(out)


def begin(replace):
    """Sostituzione (testo, funzione o Template) -> funzione da usare sui match di UN file, in ordine."""
    if hasattr(replace, 'fresh'):
        return replace.fresh()
    return replace if callable(replace) else lambda m: m.expand(replace)


def templateError(regex, replace):
    """Messaggio se la sostituzione non e' valida per la regex (es. \\9 senza gruppo 9), o ''."""
    try:
        if isinstance(replace, str):
            replace = Template.parse(replace)
        if isinstance(replace, Template):
            replace.check(regex)
            return ''
        regex.subn(replace, '')         # Python controlla la sostituzione anche se non trova nulla
    except (re.error, IndexError) as e:
        return str(e)
    return ''


class Regex:
    """Compila la ricerca in base alle opzioni della toolbar.

    Il pattern viene sempre racchiuso in un gruppo: \\1 = intero match
    (comportamento storico, le espressioni salvate nelle Settings lo usano).
    """

    def __init__(self, caseSensitive, unicode, dotall, regularExpression, wholeWord, search, replace):
        # NB: 'caseSensitive' nella toolbar e' il pulsante "Ignore Case"
        self.ignoreCase = caseSensitive
        self.dotall = dotall
        self.regularExpression = regularExpression
        self.wholeWord = wholeWord
        self.search = search
        self.replace = replace
        self.regex = None
        self.errorMessage = ''
        self.errorArgs = ()
        self.__initialize()

    def getRegex(self):
        return self.regex

    def getErrorMessage(self):
        return self.errorMessage

    def getErrorArgs(self):
        return self.errorArgs

    def getSearch(self):
        return self.search

    def getReplace(self):
        return self.replace

    def getWriteOptions(self):
        return self.regex.flags if self.regex else 0

    def __initialize(self):
        flags = re.UNICODE
        if self.ignoreCase:
            flags |= re.IGNORECASE
        if self.regularExpression and self.dotall:
            flags |= re.DOTALL

        if self.regularExpression:
            # opzioni globali all'inizio, es. (?i) o (?is): devono restare in testa,
            # fuori dal gruppo esterno (Python 3.11+ le rifiuta in mezzo all'espressione)
            m = re.match(r'(\(\?[aiLmsux]+\))+', self.search)
            head = m.group(0) if m else ''
            pattern = head + '(' + self.search[len(head):] + ')'
        elif self.wholeWord:
            pattern = r'(\b' + re.escape(self.search) + r'\b)'
        else:
            pattern = '(' + re.escape(self.search) + ')'

        if not self.regularExpression:
            # sostituzione letterale: nessuna interpretazione di \1, \n, ...
            literal = self.replace
            self.replace = lambda m, _s=literal: _s
        else:
            try:
                self.replace = Template.parse(self.replace)
            except re.error:
                pass                         # lo segnala templateError

        if self.regularExpression:
            # "a)|(b" diventerebbe valida dentro il gruppo esterno, con un altro significato
            try:
                re.compile(self.search, flags)
            except re.error as e:
                if 'unbalanced parenthesis' in str(e):
                    self.errorMessage, self.errorArgs = str(e), e.args
                    return
            except (ValueError, OverflowError, RecursionError):
                pass                         # segnalato qui sotto
        try:
            self.regex = re.compile(pattern, flags)
            self.search = pattern
        except (re.error, ValueError, OverflowError, RecursionError) as e:   # es. (?a) o {99999999999}
            self.errorMessage = str(e)
            self.errorArgs = e.args
