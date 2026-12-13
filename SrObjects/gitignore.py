# -*- coding: utf-8 -*-
"""Regole dei file .gitignore, come le applica git.

Durante la scansione ogni cartella porta con se' le regole in vigore: una tupla di
(Rules, prefisso), dove il prefisso e' il percorso della cartella rispetto al .gitignore.
Vince l'ultima riga che corrisponde, nel .gitignore piu' vicino al file.
"""
import os
import re
import sys

_FLAGS = re.S | (re.I if sys.platform in ('win32', 'darwin') else 0)    # come core.ignorecase di git
_MAX = 4 * 1024 * 1024


def _class(p, i):
    """'[...]' a partire da i -> (regex, posizione dopo) o None se non chiusa."""
    j, neg, out = i + 1, False, []
    if j < len(p) and p[j] in '!^':
        neg, j = True, j + 1
    first = True
    while j < len(p):
        c = p[j]
        if c == ']' and not first:
            return '(?!/)[%s%s]' % ('^' if neg else '', ''.join(out)), j + 1
        first = False
        m = re.compile(r'\[:(\w+):\]').match(p, j)
        if m:
            names = {'alpha': 'a-zA-Z', 'digit': '0-9', 'alnum': 'a-zA-Z0-9', 'lower': 'a-z', 'upper': 'A-Z',
                     'space': r'\s', 'xdigit': '0-9a-fA-F', 'punct': r'!-/:-@\[-`{-~', 'blank': r' \t'}
            out.append(names.get(m.group(1), ''))
            j = m.end()
            continue
        if c == '\\' and j + 1 < len(p):
            j += 1
            out.append('\\' + p[j] if not p[j].isalnum() else p[j])
        elif c == '-' and out and j + 1 < len(p) and p[j + 1] != ']':
            out.append('-')
        else:
            out.append('\\' + c if c in '\\^-[]&~|' else c)
        j += 1
    return None


def translate(p):
    """Riga gia' ripulita (senza !, senza / finale) -> regex sul percorso relativo, o None se non valida."""
    anchored = '/' in p
    p = p[1:] if p.startswith('/') else p
    out = [] if anchored else ['(?:.*/)?']
    i, n = 0, len(p)
    while i < n:
        c = p[i]
        if p.startswith('**/', i) and (i == 0 or p[i - 1] == '/'):
            out.append('(?:.*/)?')
            i += 3
        elif p[i:] == '/**':
            out.append('/.+')
            break
        elif c == '*':
            while i < n and p[i] == '*':
                i += 1
            out.append('[^/]*')
        elif c == '?':
            out.append('[^/]')
            i += 1
        elif c == '[':
            got = _class(p, i)
            if got is None:
                return None
            out.append(got[0])
            i = got[1]
        elif c == '\\':
            if i + 1 >= n:
                return None
            out.append(re.escape(p[i + 1]))
            i += 2
        else:
            out.append(re.escape(c))
            i += 1
    return ''.join(out)


class Rules:
    __slots__ = ('items', 'any')

    def __init__(self, text):
        self.items = []                 # (regex, riammesso, solo cartelle), dall'ultima riga alla prima
        sources = []
        for line in text.splitlines():
            while line.endswith(' ') and not line.endswith('\\ '):
                line = line[:-1]
            if not line or line.startswith('#'):
                continue
            keep = line.startswith('!')
            line = line[1:] if keep else line
            only_dirs = line.endswith('/')
            line = line[:-1] if only_dirs else line
            rx = translate(line) if line else None
            if rx is None:
                continue
            try:
                self.items.append((re.compile(rx, _FLAGS), keep, only_dirs))
            except re.error:
                continue
            sources.append(rx)
        self.items.reverse()
        # una regex sola per scartare subito i nomi (quasi tutti) che non interessano a nessuna riga
        self.any = re.compile('|'.join('(?:%s)' % s for s in sources), _FLAGS) if sources else None

    def match(self, rel, is_dir):
        """True = ignorato, False = riammesso da una riga con !, None = nessuna regola."""
        if self.any is None or not self.any.fullmatch(rel):
            return None
        for rx, keep, only_dirs in self.items:
            if (is_dir or not only_dirs) and rx.fullmatch(rel):
                return not keep
        return None


def _load(path):
    try:
        if os.path.getsize(path) > _MAX:
            return None
        with open(path, encoding='utf-8-sig', errors='replace') as f:
            rules = Rules(f.read())
        return rules if rules.items else None
    except OSError:
        return None


def _with(sets, path, prefix):
    rules = _load(path)
    return sets + ((rules, prefix),) if rules else sets


def above(root):
    """Regole ereditate dalle cartelle sopra root, fino a quella che contiene .git."""
    root = os.path.abspath(root)
    if os.path.exists(os.path.join(root, '.git')):
        return ()
    up, prefix = [], ''
    folder = root
    while True:
        parent = os.path.dirname(folder)
        if parent == folder:
            return ()                   # fuori da un repository: contano solo i .gitignore trovati
        prefix = os.path.basename(folder) + '/' + prefix
        folder = parent
        up.append((folder, prefix))
        if os.path.exists(os.path.join(folder, '.git')):
            break
    sets = _with((), os.path.join(folder, '.git', 'info', 'exclude'), prefix)
    for folder, prefix in reversed(up):
        sets = _with(sets, os.path.join(folder, '.gitignore'), prefix)
    return sets


def enter(sets, folder, names):
    """Regole per il contenuto di folder, sapendo i nomi che contiene."""
    if '.git' in names:                 # un repository a se': quelle di fuori non valgono
        sets = _with((), os.path.join(folder, '.git', 'info', 'exclude'), '')
    if '.gitignore' in names:
        sets = _with(sets, os.path.join(folder, '.gitignore'), '')
    return sets


def descend(sets, name):
    return tuple((rules, prefix + name + '/') for rules, prefix in sets)


def ignored(sets, name, is_dir):
    if is_dir and name == '.git':
        return True
    for rules, prefix in reversed(sets):
        got = rules.match(prefix + name, is_dir)
        if got is not None:
            return got
    return False
