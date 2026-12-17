"""Crea i manuali docs/MANUAL*.md dai modelli in docs/manual-src/<codice>.md.

Nei modelli i testi dell'interfaccia si scrivono in inglese tra doppie graffe, per esempio
{{Replace all}} o {{&Tools}}: lo script li sostituisce con la traduzione di lang/<codice>.txt,
cosi' il manuale usa le stesse parole che il programma mostra in quella lingua.
I testi senza traduzione restano in inglese. {{LANGUAGES}} diventa l'elenco dei manuali.

    python tools\\make_manuals.py          crea tutti i manuali
    python tools\\make_manuals.py --check  controlla soltanto (nessun file scritto)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

LANG_DIR = os.path.join(ROOT, 'lang')
SRC_DIR = os.path.join(ROOT, 'docs', 'manual-src')
OUT_DIR = os.path.join(ROOT, 'docs')
PLACEHOLDER = re.compile(r'\{\{([^{}]+)\}\}')
LINE = re.compile(r'^(\d+)[\t=](.*)$')


def read_table(path):
    out = {}
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\r\n')
            m = LINE.match(line)
            if m and not line.startswith('#'):
                out[int(m.group(1))] = m.group(2).replace('\\n', ' ').replace('\\t', ' ').replace('\\\\', '\\')
    return out


def languages():
    """[(codice, nome nativo)] nell'ordine di i18n.LANGUAGES, letto senza importare Qt."""
    text = open(os.path.join(ROOT, 'i18n.py'), encoding='utf-8').read()
    block = text[text.index('LANGUAGES = ('):]
    block = block[:block.index('\n)\n')]
    return re.findall(r"\('([a-zA-Z_]+)', '([^']+)', '[^']+'\)", block)


def clean(label):
    """Etichetta come si cita nel testo: senza & dei tasti rapidi, puntini finali, %s o %d."""
    # "(&A)" in coda (giapponese, cinese, coreano, …): il tasto rapido sparisce del tutto
    label = re.sub(r'\s*\(&[^&)]\)', '', label)
    label = label.replace('&&', '\0').replace('&', '').replace('\0', '&')
    label = re.sub(r'\s*%[sd]\s*$', '', label)
    label = re.sub(r'(…|\.\.\.)\s*$', '', label)
    return label.strip()


def file_name(code):
    return 'MANUAL.md' if code == 'en' else 'MANUAL.%s.md' % code


def build(check=False):
    source = read_table(os.path.join(LANG_DIR, '_strings.txt'))
    ids = {}
    for n, text in source.items():
        ids.setdefault(text, n)
        ids.setdefault(text.replace('&', ''), n)
    langs = languages()
    names = dict(langs)
    problems = 0
    written = 0
    for code, _native in langs:
        src = os.path.join(SRC_DIR, code + '.md')
        if not os.path.exists(src):
            print('manca il modello:', os.path.relpath(src, ROOT))
            problems += 1
            continue
        trans = {} if code == 'en' else read_table(os.path.join(LANG_DIR, code + '.txt'))
        bar = ' · '.join(('**%s**' % names[c]) if c == code else '[%s](%s)' % (names[c], file_name(c))
                         for c, _n in langs)
        missing = []

        def sub(m, trans=trans, bar=bar, missing=missing):
            key = m.group(1)
            if key == 'LANGUAGES':
                return bar
            n = ids.get(key)
            if n is None:
                missing.append(key)
                return key
            return clean(trans.get(n) or source[n])

        text = PLACEHOLDER.sub(sub, open(src, encoding='utf-8').read())
        if missing:
            print('%s: testi non presenti in lang/_strings.txt: %s' % (code, ', '.join(sorted(set(missing)))))
            problems += 1
        if not check:
            with open(os.path.join(OUT_DIR, file_name(code)), 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
            written += 1
    print('%d manuali scritti, %d problemi' % (written, problems) if not check else '%d problemi' % problems)
    return problems


if __name__ == '__main__':
    sys.exit(1 if build('--check' in sys.argv) else 0)
