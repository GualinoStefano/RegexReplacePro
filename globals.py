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


def templateError(regex, replace):
    """Messaggio se la sostituzione non e' valida per la regex (es. \\9 senza gruppo 9), o ''."""
    try:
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
