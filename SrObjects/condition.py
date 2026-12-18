# -*- coding: utf-8 -*-
"""Condizioni sul contenuto dei file (niente Qt: lo usano anche i processi di ricerca).

Un file con risultati vale solo se contiene anche un testo, o se non ne contiene un altro. Si
controlla dopo la ricerca, quindi costa solo per i file che hanno gia' dei risultati. Negli archivi
vale per ogni file contenuto.
"""
import globals

TEXTS = ('filter_has', 'filter_lacks')
FLAGS = ('filter_text_icase', 'filter_text_regex')


class ConditionError(Exception):
    """Espressione non valida: args = (testo, messaggio)."""


class Condition:
    def __init__(self, has='', lacks='', icase=False, regex=False):
        self.has, self.lacks = (self._compile(t, icase, regex) if t else None for t in (has, lacks))

    @staticmethod
    def _compile(text, icase, regex):
        g = globals.Regex(icase, False, False, regex, False, text, '')
        if g.getErrorMessage():
            raise ConditionError(text, g.getErrorMessage())
        return g.getRegex()

    def ok(self, text):
        return (self.has is None or self.has.search(text) is not None) \
            and (self.lacks is None or self.lacks.search(text) is None)


def build(values):
    """Dai filtri (vedi filefilter.values) -> Condition, o None se non ce ne sono. ConditionError."""
    has, lacks = (values.get(k) or '' for k in TEXTS)
    if not (has or lacks):
        return None
    return Condition(has, lacks, *(values.get(k) is True for k in FLAGS))
