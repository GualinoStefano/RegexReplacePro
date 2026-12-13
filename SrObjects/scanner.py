# -*- coding: utf-8 -*-
"""Ricerca regex accelerata con un "testo obbligatorio".

Il motore re di Python e' velocissimo quando l'espressione inizia con un testo
fisso (salta direttamente alle sue occorrenze). Se invece inizia con \\b, \\w+,
una classe di caratteri... prova in ogni posizione del file: anche 30 volte piu'
lento.

Qui si ricava dall'espressione un testo che DEVE comparire in ogni match
(es. "function" in \\bfunction\\s+\\w+, "@" in \\w+@\\w+) e:
  1. un file che non lo contiene non viene nemmeno analizzato con la regex;
  2. se l'espressione non puo' attraversare un a capo, la regex viene eseguita
     solo sulle righe che contengono quel testo.
I risultati sono identici alla ricerca normale: si saltano solo parti di testo
dove un match e' impossibile. Nel dubbio (costrutti non analizzati) si usa la
ricerca normale.
"""
import re

try:                                    # Python 3.11+
    from re import _parser as sre_parse
    from re import _constants as C
except ImportError:                     # pragma: no cover - Python piu' vecchi
    import sre_parse
    import sre_constants as C

_NL = 10
_CAT_WITH_NL = {C.CATEGORY_SPACE, C.CATEGORY_NOT_WORD, C.CATEGORY_NOT_DIGIT}
_REPEATS = {C.MAX_REPEAT, C.MIN_REPEAT}
if hasattr(C, 'POSSESSIVE_REPEAT'):
    _REPEATS.add(C.POSSESSIVE_REPEAT)
_ATOMIC = getattr(C, 'ATOMIC_GROUP', None)


# gli unici caratteri non ASCII che, ignorando le maiuscole, valgono una lettera ASCII (i, i, s)
# senza che lower() la dia; il segno dei kelvin diventa 'k' anche con lower()
_ASCII_TWINS = '\u0130\u0131\u017f'


class _Unsafe(Exception):
    """Costrutto che rende la ricerca per righe non equivalente: si usa quella normale."""


# ---------------------------------------------------------------- analisi
def _required_literal(items):
    """Testo fisso piu' lungo presente in OGNI match della sequenza."""
    best, run = '', []

    def flush():
        nonlocal best, run
        s = ''.join(run)
        if len(s) > len(best):
            best = s
        run = []
    for op, av in items:
        if op is C.LITERAL:
            run.append(chr(av))
            continue
        flush()
        sub = ''
        if op is C.SUBPATTERN:
            sub = _required_literal(av[-1].data)
        elif op in _REPEATS and av[0] >= 1:
            sub = _required_literal(av[2].data)
        elif _ATOMIC is not None and op is _ATOMIC:
            sub = _required_literal(av.data)
        if len(sub) > len(best):
            best = sub
    flush()
    return best


def _set_has_newline(items):
    negate, has = False, False
    for op, av in items:
        if op is C.NEGATE:
            negate = True
        elif op is C.LITERAL and av == _NL:
            has = True
        elif op is C.RANGE and av[0] <= _NL <= av[1]:
            has = True
        elif op is C.CATEGORY and av in _CAT_WITH_NL:
            has = True
        elif op not in (C.LITERAL, C.RANGE, C.CATEGORY):
            raise _Unsafe()           # forme di insieme non previste: prudenza
    return has != negate


def _can_cross_line(items, dotall):
    """True se una parte dell'espressione puo' corrispondere a un a capo.
    Solleva _Unsafe per i costrutti in cui la ricerca per righe non e' equivalente."""
    for op, av in items:
        if op is C.LITERAL:
            if av == _NL:
                return True
        elif op is C.NOT_LITERAL:
            if av != _NL:
                return True
        elif op is C.ANY:
            if dotall:
                return True
        elif op is C.IN:
            if _set_has_newline(av):
                return True
        elif op in _REPEATS:
            if _can_cross_line(av[2].data, dotall):
                return True
        elif op is C.SUBPATTERN:
            add = av[1] or 0
            if _can_cross_line(av[-1].data, dotall or bool(add & re.DOTALL)):
                return True
        elif op is C.BRANCH:
            if any(_can_cross_line(b.data, dotall) for b in av[1]):
                return True
        elif op in (C.ASSERT, C.ASSERT_NOT):
            if _can_cross_line(av[1].data, dotall):
                return True
        elif _ATOMIC is not None and op is _ATOMIC:
            if _can_cross_line(av.data, dotall):
                return True
        elif op is C.GROUPREF:
            pass                        # ripete un gruppo gia' controllato
        elif op is C.AT:
            # $ e \Z con una fine riga artificiale cambierebbero significato
            if av in (C.AT_END, C.AT_END_STRING):
                raise _Unsafe()
        else:
            raise _Unsafe()             # GROUPREF_EXISTS e altro: prudenza
    return False


def analyze(regex):
    """-> (testo obbligatorio o '', primo carattere se e' fisso o '', ricerca per righe possibile?)"""
    try:
        parsed = sre_parse.parse(regex.pattern, regex.flags)
    except Exception:
        return '', '', False
    items = list(parsed.data)
    # il motore aggiunge sempre un gruppo esterno: si guarda dentro
    while len(items) == 1 and items[0][0] is C.SUBPATTERN:
        items = list(items[0][1][-1].data)
    lit = _required_literal(items)
    prefix = chr(items[0][1]) if items and items[0][0] is C.LITERAL else ''
    try:
        line_ok = not _can_cross_line(items, bool(regex.flags & re.DOTALL))
    except _Unsafe:
        line_ok = False
    if regex.flags & re.MULTILINE:
        line_ok = False
    return lit, prefix, line_ok


# ---------------------------------------------------------------- filtro sui byte
def prefilter(regex):
    """-> funzione bytes -> False se nel file non puo' esserci nessun match, o None.

    Solo per file ASCII (chi la usa lo controlla con bytes.isascii()): li' ogni codifica
    usata dal programma da' gli stessi caratteri, e nessun carattere non ASCII puo'
    valere una lettera del testo obbligatorio ignorando le maiuscole. Cosi' i file che non
    lo contengono non vengono nemmeno decodificati."""
    if not isinstance(regex, re.Pattern):
        return None
    lit = analyze(regex)[0]
    if not lit or not lit.isascii():
        return None
    if bool(regex.flags & re.IGNORECASE) or bool(re.search(r'\(\?[a-zA-Z]*i', regex.pattern)):
        low = lit.lower().encode('ascii')
        return lambda raw: low in raw.lower()
    b = lit.encode('ascii')
    return lambda raw: b in raw


# ---------------------------------------------------------------- scanner
def build(regex):
    """-> funzione text -> iteratore di match (stessi match di regex.finditer(text))."""
    if not isinstance(regex, re.Pattern):
        return regex.finditer           # MultiRegex: accelera da se' ognuna delle sue ricerche
    lit, prefix, line_ok = analyze(regex)
    icase = bool(regex.flags & re.IGNORECASE) or bool(re.search(r'\(\?[a-zA-Z]*i', regex.pattern))
    slow_prefix = icase and lit.isascii() and len(lit) > 1 and prefix and prefix.isalpha()
    if not lit or (prefix and not slow_prefix):
        # senza testo obbligatorio non c'e' nulla da sfruttare; con un prefisso fisso
        # il motore re salta gia' da solo alle occorrenze (e' gia' veloce), ma non quando
        # ignora le maiuscole e inizia con una lettera: allora prova ogni posizione, fino a
        # ~8 volte piu' lento di lower() + find(). Una lettera sola e' troppo frequente per guadagnarci
        return regex.finditer
    lit_re = re.compile(re.escape(lit), re.IGNORECASE) if icase else None
    lit_low = lit.lower()
    by_line = line_ok

    def finder(text):
        """-> funzione pos -> prima occorrenza del testo obbligatorio da pos (-1 se assente)."""
        if not icase:
            return lambda pos: text.find(lit, pos)
        if lit_low.isascii() and text.isascii():
            # testo ASCII: minuscolo sui byte, due volte piu' veloce, stesse posizioni
            low, lit_b = text.encode('ascii').lower(), lit_low.encode('ascii')
            return lambda pos: low.find(lit_b, pos)
        if lit_low.isascii() and not any(c in text for c in _ASCII_TWINS):
            low = text.lower()
            if len(low) == len(text):   # minuscolo senza cambiare le posizioni
                return lambda pos: low.find(lit_low, pos)

        def f(pos):
            m = lit_re.search(text, pos)
            return m.start() if m else -1
        return f

    def scan(text):
        find = finder(text)
        first = find(0)
        if first < 0:
            return iter(())             # il testo obbligatorio non c'e': nessun match possibile
        if not by_line:
            return regex.finditer(text)
        return _by_line(text, find, first)

    def _by_line(text, find, pos):
        n = len(text)
        rfind, tfind, fiter = text.rfind, text.find, regex.finditer
        while pos >= 0:
            ls = rfind('\n', 0, pos) + 1
            le = tfind('\n', pos)
            if le < 0:
                le = n
            yield from fiter(text, ls, le)
            if le >= n:
                return
            pos = find(le + 1)
    return scan
