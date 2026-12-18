# -*- coding: utf-8 -*-
"""Piu' ricerche (e sostituzioni) eseguite insieme, in una passata sola.

MultiRegex si usa al posto di una regex compilata: finditer, search e subn. Tutte le righe
lavorano sul testo ORIGINALE, quindi A->B e B->A scambiano due parole e cio' che si vede nei
risultati e' esattamente cio' che viene sostituito. Se due righe si sovrappongono vince quella
che inizia prima, poi la piu' lunga, poi la prima dell'elenco.
"""
import csv
import heapq

import globals
from SrObjects import report, scanner

FLAGS = ('regex', 'icase', 'word')
HEADER = ['find', 'replace'] + list(FLAGS)     # prima riga del file esportato
TRUE = ('1', 'true', 'yes', 'x')


def read_table(text):
    """Testo di un .csv o incollato da un foglio di calcolo -> righe. Separatore: quello presente
    in ogni riga tra tab, punto e virgola e virgola."""
    rows = []
    for delimiter in dict.fromkeys('\t;,' + report.list_separator()):
        rows = [r for r in csv.reader(text.splitlines(), delimiter=delimiter) if any(r)]
        if rows and all(len(r) > 1 for r in rows):
            break
    if rows and [c.strip().lower() for c in rows[0][:2]] == HEADER[:2]:
        rows = rows[1:]
    out = []
    for r in rows:
        r = r + [''] * (5 - len(r))
        rule = {'on': True, 'find': r[0], 'replace': r[1]}
        rule.update((k, r[2 + i].strip().lower() in TRUE) for i, k in enumerate(FLAGS))
        out.append(rule)
    return out


def read_file(path):
    """Righe di un .csv. OSError o csv.Error se non si legge."""
    with open(path, 'rb') as f:
        data = f.read()
    try:
        text = data.decode('utf-8-sig')
    except UnicodeDecodeError:
        text = data.decode('cp1252', 'replace')       # Excel salva cosi' i .csv normali
    return read_table(text)


class RuleError(Exception):
    """Riga non valida: args = (numero della riga, messaggio, vero se il problema e' la sostituzione)."""


class _Replacement:
    """Sostituzione della riga che ha trovato il match. I contatori sono uno per riga e ripartono in
    ogni file: vedi globals.begin."""

    def __init__(self, by_rx):
        self.by_rx = by_rx              # regex -> testo letterale (str) o (sostituzione,)
        self.ready = {}
        self.counts = any(getattr(r[0], 'counts', False) for r in by_rx.values() if not isinstance(r, str))

    def fresh(self):
        return _Replacement(self.by_rx)

    def __call__(self, m):
        rep = self.by_rx[m.re]
        if isinstance(rep, str):
            return rep
        fn = self.ready.get(m.re)
        if fn is None:
            fn = self.ready[m.re] = globals.begin(rep[0])
        return fn(m)


class MultiRegex:
    flags = 0

    def __init__(self, rules):
        """rules: dizionari con find, replace, regex, icase, word (gia' senza righe vuote o spente)."""
        self.rules = []                 # (regex compilata, sostituzione, letterale?)
        self.source = [(r['find'], r.get('replace') or '') for r in rules]
        for i, r in enumerate(rules):
            is_rx = bool(r.get('regex'))
            g = globals.Regex(bool(r.get('icase')), False, False, is_rx, bool(r.get('word')) and not is_rx,
                              r['find'], r.get('replace') or '')
            if g.getErrorMessage():
                raise RuleError(i, g.getErrorMessage(), False)
            rx = g.getRegex()
            if is_rx:
                err = globals.templateError(rx, g.getReplace())
                if err:
                    raise RuleError(i, err, True)
            self.rules.append((rx, r.get('replace') or '', not is_rx))
        self.pattern = repr([(rx.pattern, rx.flags) for rx, _, _ in self.rules])     # chiave per le cache
        by_rx = {}
        for rx, rep, literal in self.rules:
            by_rx.setdefault(rx, rep if literal else (globals.Template.parse(rep),))
        self.replacement = _Replacement(by_rx)

    def finditer(self, text):
        heap = []
        for k, (rx, _, _) in enumerate(self.rules):
            it = iter(scanner.build(rx)(text))
            m = next(it, None)
            if m is not None:
                heap.append((m.start(), -m.end(), k, m, it))
        heapq.heapify(heap)
        last = 0
        while heap:
            start, _, k, m, it = heap[0]
            if start < last:                    # coperto dal match precedente: riparte da dopo
                it = self.rules[k][0].finditer(text, last)
            else:
                yield m
                last = m.end()
            m = next(it, None)
            if m is None:
                heapq.heappop(heap)
            else:
                heapq.heapreplace(heap, (m.start(), -m.end(), k, m, it))

    def search(self, text, pos=0):
        found = [m for m in (rx.search(text, pos) for rx, _, _ in self.rules) if m]
        return min(found, key=lambda m: (m.start(), -m.end())) if found else None

    def subn(self, replace, text):
        replace = globals.begin(replace)
        out, last, n = [], 0, 0
        for n, m in enumerate(self.finditer(text), 1):
            out += (text[last:m.start()], replace(m))
            last = m.end()
        out.append(text[last:])
        return ''.join(out), n
