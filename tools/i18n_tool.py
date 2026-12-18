# -*- coding: utf-8 -*-
"""Strumento per le traduzioni.

    python tools\\i18n_tool.py extract   aggiorna lang\\_strings.txt con tutti i tr('...') del codice
                                        (i numeri esistenti non cambiano, i testi nuovi vanno in fondo)
    python tools\\i18n_tool.py check     per ogni lingua: testi mancanti e segnaposto (%s, %d) diversi
"""
import ast
import os
import re
import sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
LANG_DIR = os.path.join(APP, 'lang')
SOURCES = ['sr.py', 'theme.py', 'modules/settings.py', 'gui/settingsGui.py', 'gui/preview.py',
           'gui/aboutGui.py', 'gui/notepadGui.py', 'gui/savedGui.py', 'gui/batchGui.py', 'gui/regexGui.py', 'gui/regexhelp.py', 'SrWidgets/filefilter.py', 'SrWidgets/combobox.py', 'SrWidgets/picker.py', 'SrWidgets/treewidget.py',
           'SrObjects/srcore.py', 'SrObjects/report.py', 'gui/inlineedit.py', 'gui/tutorialGui.py', 'gui/reviewGui.py',
           'gui/replacelogGui.py']
PLACEHOLDER = re.compile(r'%(?:\(\w+\))?[-+ #0]*\d*(?:\.\d+)?[sdifr%]')


def escape(s):
    return s.replace('\\', '\\\\').replace('\t', '\\t').replace('\n', '\\n')


def found_strings():
    out = []
    for rel in SOURCES:
        tree = ast.parse(open(os.path.join(APP, rel), encoding='utf-8').read(), rel)
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, 'id', None) in ('tr', 'N_') \
                    and node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
                out.append((node.lineno, rel, node.args[0].value))
    seen, ordered = set(), []
    for _ln, _rel, s in sorted(out, key=lambda x: (SOURCES.index(x[1]), x[0])):
        if s not in seen:
            seen.add(s)
            ordered.append(s)
    return ordered


def extract():
    import i18n
    path = os.path.join(LANG_DIR, '_strings.txt')
    old = i18n.read_table(path)
    by_text = {t: n for n, t in old.items()}
    current = found_strings()
    nxt = max(old, default=0) + 1
    table = dict(old)
    for s in current:
        if s not in by_text:
            table[nxt] = s
            by_text[s] = nxt
            nxt += 1
    used = set(by_text[s] for s in current)
    os.makedirs(LANG_DIR, exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Testi inglesi dell\'interfaccia (generato da tools/i18n_tool.py extract).\n'
                '# Ogni lingua: lang/<codice>.txt con righe "numero<TAB>traduzione".\n')
        for n in sorted(table):
            if n in used:
                f.write('%d\t%s\n' % (n, escape(table[n])))
    print('%d testi (%d nuovi)' % (len(used), len(used - set(old))))


def check():
    import i18n
    source = i18n.read_table(os.path.join(LANG_DIR, '_strings.txt'))
    bad = 0
    for code, native, english in i18n.LANGUAGES:
        if code == 'en':
            continue
        trans = i18n.read_table(os.path.join(LANG_DIR, code + '.txt'))
        missing = [n for n in source if not trans.get(n, '').strip()]
        wrong = [n for n in source if n in trans and
                 sorted(PLACEHOLDER.findall(source[n])) != sorted(PLACEHOLDER.findall(trans[n]))]
        extra = [n for n in trans if n not in source]
        status = 'OK' if not (missing or wrong) else 'DA SISTEMARE'
        bad += bool(missing or wrong)
        print('%-6s %-24s tradotti %3d/%d  mancanti %3d  segnaposto errati %d  superflui %d  %s'
              % (code, english, len(source) - len(missing), len(source), len(missing), len(wrong), len(extra), status))
        for n in wrong[:5]:
            print('        %d: %r -> %r' % (n, source[n], trans[n]))
    return bad


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'extract':
        extract()
    else:
        sys.exit(1 if check() else 0)
