# -*- coding: utf-8 -*-
"""Spiegazione di un'espressione regolare in parole semplici, ed esempi pronti.

explain(regex) -> [(livello, inizio, fine, spiegazione)], nell'ordine di lettura.
I gruppi sono numerati da \\2: nel programma \\1 e' sempre l'intero risultato.
"""
import re

from i18n import tr


def examples():
    """((nome, espressione), ...), con i nomi nella lingua corrente."""
    octet = r'(?:25[0-5]|2[0-4]\d|1?\d?\d)'
    return (
        (tr('Email address'), r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+'),
        (tr('Web address (URL)'), r'https?://[^\s"' + "'" + r'<>]+'),
        (tr('IP address'), r'\b(?:%s\.){3}%s\b' % (octet, octet)),
        (tr('Date (day/month/year)'), r'\b(0?[1-9]|[12]\d|3[01])[/.-](0?[1-9]|1[0-2])[/.-](\d{4}|\d{2})\b'),
        (tr('Date (year-month-day)'), r'\b(\d{4})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])\b'),
        (tr('Time'), r'\b(?:[01]?\d|2[0-3]):[0-5]\d(?::[0-5]\d)?\b'),
        (tr('Number'), r'-?\b\d+(?:[.,]\d+)*\b'),
        (tr('Phone number'), r'\+\d{1,3}(?:[ .()-]*\d){6,12}'),
        (tr('Hexadecimal color'), r'#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b'),
        (tr('HTML tag'), r'</?[a-zA-Z][^>]*>'),
        (tr('Text in quotes'), '"[^"\\n]*"|\'[^\'\\n]*\''),
        (tr('Repeated word'), r'\b(\w+)\s+\2\b'),
        (tr('Empty lines'), r'(?m)^[ \t]*\r?\n'),
        (tr('Spaces at the end of lines'), r'(?m)[ \t]+(?=\r?$)'),
    )


def replace_tokens():
    """((testo da inserire nella sostituzione, spiegazione), ...)"""
    return (
        ('\\1', tr('the whole match')),
        ('\\2', tr('group %s, reusable in the replacement') % '\\2'),
        ('\\U', tr('from here to \\E: uppercase')),
        ('\\L', tr('from here to \\E: lowercase')),
        ('\\E', tr('end of \\U or \\L')),
        ('\\u', tr('next letter uppercase')),
        ('\\l', tr('next letter lowercase')),
        ('\\i', tr('counter: 1, 2, 3… (restarts in each file)')),
        ('\\i{001}', tr('counter with leading zeros: 001, 002…')),
        ('\\i{10,5}', tr('counter from 10, adding 5 each time')),
    )


SAMPLE = '''info@example.com, anna.rossi@mail.example.org
https://www.example.com/page?id=5
192.168.1.10  10.0.0.1
31/12/2026  2026-12-31  18:45:30
12  -3.5  1,250.00
+39 011 555 0123
#ff8800  #fff
<b class="x">bold</b>
"double" and 'single'
this is is a test

two spaces at the end  
'''


class _Parser:
    def __init__(self, src, dotall):
        self.s, self.i, self.out, self.groups = src, 0, [], 1
        self.dotall, self.multiline = dotall, False

    def add(self, depth, start, text):
        self.out.append([depth, start, self.i, text])
        return len(self.out) - 1

    def sequence(self, depth):
        """Fino alla parentesi chiusa o alla fine."""
        s, lit = self.s, None                # lit = indice della riga "il testo ..." aperta
        chars = []

        def close():
            nonlocal lit, chars
            if lit is not None:
                self.out[lit][3] = tr('the text “%s”') % ''.join(chars)
            lit, chars = None, []
        while self.i < len(s) and s[self.i] != ')':
            start, n = self.i, len(self.out)
            if s[start] == '|':
                close()
                self.i += 1
                self.add(depth, start, tr('or'))
                continue
            char, text = self.atom(depth)
            if char is not None:
                quant = self.quantifier(peek=True)
                if quant and chars:
                    close()
                if lit is None:
                    lit = self.add(depth, start, '')
                chars.append(char)
                self.out[lit][2] = self.i
                if quant:
                    close()
                    self.out[-1][3] += ', ' + self.quantifier()
                    self.out[-1][2] = self.i
                continue
            close()
            if text is None:
                continue                     # commento
            if len(self.out) == n:
                self.add(depth, start, text)
            quant = self.quantifier()
            if quant:
                self.out[n][3] += ', ' + quant
                self.out[n][2] = self.i
        close()

    def quantifier(self, peek=False):
        m = re.compile(r'([*+?]|\{(\d*)(,?)(\d*)\})([?+]?)').match(self.s, self.i)
        if not m or (m[1][0] == '{' and not (m[2] or m[4])):
            return ''
        if not peek:
            self.i = m.end()
        op, low, comma, high, lazy = m.groups()
        if op == '?':
            text = tr('optional')
        elif op == '*':
            text = tr('zero or more times')
        elif op == '+':
            text = tr('one or more times')
        elif not comma:
            text = tr('%s times') % low
        elif not high:
            text = tr('at least %s times') % low
        else:
            text = tr('from %s to %s times') % (low or '0', high)
        return text + (', ' + tr('as few as possible') if lazy == '?' else '')

    _SETS = {'d': lambda: tr('a digit'), 'w': lambda: tr('a letter, digit or _'),
             's': lambda: tr('a space, tab or line break')}
    _CTRL = {'n': '\n', 't': '\t', 'r': '\r', 'f': '\f', 'v': '\v', 'a': '\a'}

    @staticmethod
    def _show(c):
        """Carattere visibile dentro una spiegazione."""
        return {'\n': tr('line break'), '\r': tr('line break') + ' (CR)', '\t': tr('tab'), ' ': tr('space')}.get(c, c)

    def escape(self, in_class=False):
        """Dopo la barra rovesciata -> (carattere, spiegazione), uno dei due e' None."""
        s = self.s
        m = re.compile(r'\\(?:x([0-9a-fA-F]{2})|u([0-9a-fA-F]{4})|U([0-9a-fA-F]{8})|(0[0-7]{0,2}))').match(s, self.i)
        if m:
            self.i = m.end()
            return chr(int(m[4], 8) if m[4] else int(m[1] or m[2] or m[3], 16)), None
        m = re.compile(r'\\([1-9]\d?)').match(s, self.i)
        if m and not in_class:
            self.i = m.end()
            return None, tr('the same text as group %s') % ('\\' + m[1])
        c = s[self.i + 1]
        self.i += 2
        if c in self._SETS:
            return None, self._SETS[c]()
        if c.lower() in self._SETS and c.isupper():
            return None, tr('anything except: %s') % self._SETS[c.lower()]()
        if c in self._CTRL and not (c == 'b'):
            return self._CTRL[c], None
        if in_class:
            return c, None
        if c == 'b':
            return None, tr('start or end of a word')
        if c == 'B':
            return None, tr('anything except: %s') % tr('start or end of a word')
        if c == 'A':
            return None, tr('start of the file')
        if c in 'Zz':
            return None, tr('end of the file')
        return c, None

    def charclass(self):
        s = self.s
        self.i += 1
        neg = s.startswith('^', self.i)
        self.i += neg
        parts, first = [], True
        while self.i < len(s) and (first or s[self.i] != ']'):
            first = False
            char, text = self.one()
            if char is not None and s.startswith('-', self.i) and s[self.i + 1:self.i + 2] not in (']', ''):
                self.i += 1
                end, other = self.one()
                parts.append('%s–%s' % (self._show(char), self._show(end or '') or other))
            else:
                parts.append(text or self._show(char))
        self.i += 1
        return (tr('anything except: %s') if neg else tr('one of: %s')) % '  '.join(parts)

    def one(self):
        if self.s[self.i] == '\\':
            return self.escape(True)
        self.i += 1
        return self.s[self.i - 1], None

    def atom(self, depth):
        """-> (carattere, None), (None, spiegazione) oppure (None, None) se non c'e' nulla da dire."""
        s, start = self.s, self.i
        c = s[start]
        if c == '\\':
            char, text = self.escape()
            if char is not None and char in '\n\r\t\f\v\a ':
                return None, self._show(char)
            return char, text
        if c == '[':
            return None, self.charclass()
        if c == '(':
            return None, self.group(depth)
        self.i += 1
        if c == '.':
            return None, tr('any character') if self.dotall else tr('any character except a line break')
        if c == '^':
            return None, tr('start of the line') if self.multiline else tr('start of the file')
        if c == '$':
            return None, tr('end of the line') if self.multiline else tr('end of the file')
        return c, None

    @staticmethod
    def flags(letters):
        names = {'i': lambda: tr('Ignore case'), 's': lambda: tr('In regex mode "." also matches newlines'),
                 'm': lambda: tr('^ and $ apply to every line')}
        return ', '.join(names[f]() if f in names else f for f in letters if f != 'u')

    def group(self, depth):
        s, start = self.s, self.i
        m = re.compile(r'\(\?#[^)]*\)').match(s, start)
        if m:
            self.i = m.end()
            return None
        m = re.compile(r'\(\?([aiLmsux]+)\)').match(s, start)
        if m:
            self.i = m.end()
            return self.flags(m[1])
        m = re.compile(r'\(\?P=(\w+)\)').match(s, start)
        if m:
            self.i = m.end()
            return tr('the same text as group %s') % m[1]
        m = re.compile(r'\((?:\?(?:P<(\w+)>|([aiLmsux]*)(?:-[imsx]+)?:|(<?[=!])|>|\((\w+)\)))?').match(s, start)
        self.i = m.end()
        around = {'=': lambda: tr('followed by:'), '!': lambda: tr('not followed by:'),
                  '<=': lambda: tr('preceded by:'), '<!': lambda: tr('not preceded by:')}
        if m[3]:
            text = around[m[3]]()
        elif m[0] == '(' or m[1]:
            self.groups += 1
            text = tr('group %s, reusable in the replacement') % ('\\%d' % self.groups)
        else:
            text = tr('group')
            if m[2]:
                text += ' (%s)' % self.flags(m[2])
        me = self.add(depth, start, text)
        self.sequence(depth + 1)
        self.i += 1                          # parentesi chiusa
        self.out[me][2] = self.i
        return text


def explain(regex, dotall=False):
    """regex dev'essere valida (gia' compilata senza errori)."""
    p = _Parser(regex, dotall)
    head = re.match(r'(?:\(\?[aiLmsux]+\))*', regex)[0]      # opzioni per tutta l'espressione
    p.multiline, p.dotall = 'm' in head, dotall or 's' in head
    p.sequence(0)
    return [tuple(x) for x in p.out]
