# -*- coding: utf-8 -*-
"""Un tratto di righe dentro un testo, modificabile senza toccare il resto (niente Qt).

Serve a chi mostra il testo in una casella di Qt, dove ogni fine riga diventa '\\n':
rebuild() rimette quelli originali, anche nei file che ne mescolano di diversi.
"""
import re
from bisect import bisect_right
from collections import Counter

# i caratteri che per Qt iniziano una riga nuova
EOL = re.compile('\r\n|[\n\r\u2029]')


def show(text):
    return EOL.sub('\n', text)


def around(text, offset=None, line=1, count=30):
    """count righe sopra e sotto quella di offset (o la numero line) ->
    (inizio e fine nel testo senza l'ultimo fine riga, numero della prima riga, riga cercata nel tratto da 0)."""
    starts, ends = [0], []
    for m in EOL.finditer(text):
        ends.append(m.start())
        starts.append(m.end())
    ends.append(len(text))
    row = bisect_right(starts, offset) - 1 if offset is not None else min(max(line, 1), len(starts)) - 1
    first, last = max(0, row - count), min(len(starts) - 1, row + count)
    return starts[first], ends[last], first + 1, row - first


def _split(text):
    """-> (righe, fine riga di ognuna; l'ultima non ne ha)"""
    parts = re.split('(%s)' % EOL.pattern, text)
    return parts[::2], parts[1::2]


def rebuild(old, new, default='\n'):
    """new (solo '\\n') con i fine riga di old dove le righe sono rimaste, altrove con il piu' usato."""
    a, eols = _split(old)
    b = new.split('\n')
    usual = Counter(eols).most_common(1)[0][0] if eols else default
    limit = min(len(a), len(b))
    head = 0
    while head < limit and a[head] == b[head]:
        head += 1
    tail = 0
    while tail < limit - head and a[-1 - tail] == b[-1 - tail]:
        tail += 1
    shift = len(a) - len(b)
    out = []
    for i, line in enumerate(b[:-1]):
        j = i if i < head or not shift else i + shift if i >= len(b) - tail else -1
        out += [line, eols[j] if 0 <= j < len(eols) else usual]
    out.append(b[-1])
    text = ''.join(out)
    # un \r, una riga vuota e un \n di fila diventerebbero un solo \r\n: allora tutti uguali
    return text if show(text) == new else usual.join(b)
