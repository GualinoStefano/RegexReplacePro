# -*- coding: utf-8 -*-
"""RegexReplace Pro da riga di comando (nell'eseguibile: rdr.exe).

Stesso motore della finestra. I risultati vanno su stdout, riepilogo ed errori su stderr.
Senza --apply non modifica mai nulla. Codici di uscita: 0 trovato, 1 niente, 2 errori.
Le impostazioni (codifiche, cartella di backup, ricerche salvate) si leggono da settings.dat,
che non viene mai scritto. I testi sono in inglese; --language cambia la lingua dei report.
"""
import multiprocessing
import sys

if __name__ == '__main__':
    multiprocessing.freeze_support()     # nell'eseguibile i processi di ricerca rilanciano rdr

import argparse  # noqa: E402
import csv  # noqa: E402
import os  # noqa: E402
import shutil  # noqa: E402
import time  # noqa: E402

FOUND, NOTHING, FAILED = 0, 1, 2

EXAMPLES = '''\
examples:
  rdr "TODO" C:\\project -m "*.py;*.js"
  rdr -E "\\bv\\d+\\.\\d+" . -o versions.xlsx -o versions.html
  rdr "old name" . -r "new name"                show what would be replaced
  rdr "old name" . -r "new name" --apply        replace it, with a copy of each file:
  rdr "old name" . -r "new name" --apply --backup D:\\backup
  rdr --rules words.csv C:\\docs --apply         many replacements at once
  rdr --saved "My search" -o report.csv         a search saved in the program

exit codes: 0 = something found, 1 = nothing found, 2 = errors
'''


class Failure(Exception):
    pass


def build_parser():
    import version
    p = argparse.ArgumentParser(prog='rdr', description='Search and replace in files with RegexReplace Pro.',
                                epilog=EXAMPLES, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('args', nargs='*', metavar='TEXT PATH',
                   help='what to find, then files or folders (default: current folder). '
                        'With --saved or --rules: only files or folders')
    p.add_argument('--version', action='version', version='%(prog)s ' + version.version)
    g = p.add_argument_group('search')
    g.add_argument('-E', '--regex', action='store_true', help='TEXT is a Python regular expression')
    g.add_argument('-i', '--ignore-case', action='store_true')
    g.add_argument('-w', '--whole-word', action='store_true', help='only whole words (plain text search)')
    g.add_argument('--dot-all', action='store_true', help='in a regex "." also matches newlines')
    g.add_argument('--saved', metavar='NAME', help='use a search saved in the program')
    g.add_argument('--list-saved', action='store_true', help='list the saved searches and exit')
    g.add_argument('--rules', metavar='FILE.csv', help='many searches and replacements in one pass: columns find, '
                                                      'replace, regex, icase, word (as exported by Multiple replace)')
    g = p.add_argument_group('files')
    g.add_argument('-m', '--mask', metavar='MASK', help='file masks separated by ; (default: *)')
    g.add_argument('-x', '--exclude', metavar='NAMES', help='folders to skip, separated by ; (default: .git;.hg;...)')
    g.add_argument('--no-subfolders', action='store_true')
    g.add_argument('--archives', action='store_true', help='look inside .zip and .tar files')
    g.add_argument('--office', action='store_true', help='also search Office documents (never modified)')
    g.add_argument('--pdf', action='store_true', help='also search PDF files (never modified)')
    g.add_argument('--gitignore', action='store_true', help='skip what .gitignore excludes')
    g.add_argument('--days', type=float, metavar='N', help='only files modified in the last N days')
    g.add_argument('--min-size', type=float, metavar='MB')
    g.add_argument('--max-size', type=float, metavar='MB')
    g.add_argument('--contains', metavar='TEXT', help='only files that also contain TEXT '
                                                      '(a regex with -E; -i applies too)')
    g.add_argument('--not-contains', metavar='TEXT', help='only files that do not contain TEXT')
    g = p.add_argument_group('replace')
    g.add_argument('-r', '--replace', metavar='TEXT', help='replacement; in a regex \\1 is the whole match, '
                                                           '\\2... are your groups, \\U \\L \\u \\l \\E change case, '
                                                           '\\i \\i{001} \\i{10,5} are counters')
    g.add_argument('--apply', action='store_true', help='really modify the files (without it nothing is changed)')
    g.add_argument('--backup', metavar='FOLDER', help='copy each file there before modifying it '
                                                      '(default: the backup folder of the program, if set)')
    g.add_argument('--no-backup', action='store_true')
    g = p.add_argument_group('output')
    g.add_argument('-o', '--output', action='append', default=[], metavar='FILE',
                   help='write a report: .xlsx .html .csv .json .txt (can be repeated)')
    g.add_argument('-l', '--files-only', action='store_true', help='print only the file names')
    g.add_argument('-c', '--count', action='store_true', help='print the number of matches of each file')
    g.add_argument('-q', '--quiet', action='store_true', help='print only errors')
    g.add_argument('--separator', metavar='CHAR', help='column separator of .csv reports (default: the one of Windows)')
    g.add_argument('--language', default='en', metavar='CODE', help='language of the reports: en, it, de...')
    g.add_argument('--processes', type=int, metavar='N', help='search processes (default: automatic)')
    return p


def saved_searches(settings):
    items = settings['saved_searches']
    return [i for i in items if isinstance(i, dict) and i.get('name')] if isinstance(items, list) else []


def plan(a, settings):
    """Opzioni della riga di comando, sopra a quelle di una ricerca salvata -> dizionario."""
    out = {'search': '', 'replace': a.replace, 'mask': '*', 'exclude': settings.defaults['exclude'][0], 'paths': [],
           'subFolders': True, 'multi': None}
    out.update((k, False) for k in ('caseSensitive', 'wholeWord', 'regularExpression', 'dotall', 'zipfiles',
                                    'msoffice', 'pdf'))
    out.update(filter_days=0, filter_min_mb=0, filter_max_mb=0, filter_gitignore=False, filter_has='', filter_lacks='',
               filter_text_icase=False, filter_text_regex=False)
    paths = list(a.args)
    if a.saved and a.rules:
        raise Failure('use either --saved or --rules')
    if a.saved:
        item = next((i for i in saved_searches(settings) if i['name'].casefold() == a.saved.casefold()), None)
        if item is None:
            raise Failure('no saved search named "%s" (see --list-saved)' % a.saved)
        out['search'] = str(item.get('search') or '')
        if a.replace is None:
            out['replace'] = str(item.get('replace') or '') or None     # vuota: serve -r "" per cancellare
        out['mask'] = str(item.get('file_mask') or '') or '*'
        out['exclude'] = str(item.get('exclude') or '')
        for part in ('options', 'filters'):
            values = item.get(part)
            out.update((k, v) for k, v in (values.items() if isinstance(values, dict) else ()) if k in out)
        paths = paths or [p for p in [str(item.get('paths') or '')] if p]
    elif a.rules:
        from SrObjects import multireplace
        if a.replace is not None:
            raise Failure('with --rules the replacements are in the file: remove --replace')
        try:
            rules = [r for r in multireplace.read_file(a.rules) if r['find']]
            if not rules:
                raise Failure('no rows in %s' % a.rules)
            out['multi'] = multireplace.MultiRegex(rules)
        except multireplace.RuleError as e:
            raise Failure('%s, "%s": %s' % (a.rules, rules[e.args[0]]['find'], e.args[1]))
        except (OSError, csv.Error) as e:
            raise Failure('%s: %s' % (a.rules, e))
    else:
        if not paths or not paths[0]:
            raise Failure('nothing to search for (see rdr --help)')
        out['search'] = paths.pop(0)
    out['paths'] = paths or ['.']
    if os.name == 'nt':
        out['paths'] = [p.replace('/', '\\') for p in out['paths']]
    if a.mask is not None:
        out['mask'] = a.mask
    if a.exclude is not None:
        out['exclude'] = a.exclude
    for key, on in (('regularExpression', a.regex), ('caseSensitive', a.ignore_case), ('wholeWord', a.whole_word),
                    ('dotall', a.dot_all), ('zipfiles', a.archives), ('msoffice', a.office), ('pdf', a.pdf),
                    ('filter_gitignore', a.gitignore)):
        out[key] = out[key] is True or on
    if a.contains is not None or a.not_contains is not None:
        # al posto delle condizioni della ricerca salvata, con le opzioni date qui
        out.update(filter_has=a.contains or '', filter_lacks=a.not_contains or '',
                   filter_text_icase=a.ignore_case, filter_text_regex=a.regex)
    if a.no_subfolders:
        out['subFolders'] = False
    for key, value in (('filter_days', a.days), ('filter_min_mb', a.min_size), ('filter_max_mb', a.max_size)):
        if value is not None:
            if value < 0:
                raise Failure('negative value: %s' % value)
            out[key] = value
    if a.apply and out['replace'] is None and out['multi'] is None:
        raise Failure('--apply needs --replace TEXT (use --replace "" to delete the matches)')
    for p in out['paths']:
        if not os.path.exists(p):
            raise Failure('not found: %s' % p)
    if a.separator and len(a.separator) != 1:
        raise Failure('--separator must be one character')
    for path in a.output:
        folder = os.path.dirname(os.path.abspath(path))
        if not os.path.isdir(folder):
            raise Failure('folder of the report not found: %s' % folder)
    return out


def say(text=''):
    print(text, file=sys.stderr, flush=True)


def collect(o, owner):
    """Elenco dei file da esaminare -> (percorsi, {percorso: stat})."""
    from SrObjects import grabber
    files, stats, seen = [], {}, set()
    for path in o['paths']:
        if os.path.isdir(path):
            g = grabber.Grabber(owner, path, o['mask'], o['subFolders'], o['zipfiles'], o['exclude'], o['msoffice'],
                                o['pdf'], grabber.limits(o['filter_days'], o['filter_min_mb'], o['filter_max_mb']),
                                o['filter_gitignore'])
            g.run()
            found = g.getFileList()
            stats.update(g.stats)
        else:
            found = [path]
        for f in found:
            key = os.path.normcase(os.path.abspath(f))
            if key not in seen:
                seen.add(key)
                files.append(f)
    return files, stats


def print_results(a, results):
    from SrObjects import report
    write = sys.stdout.write
    if a.files_only:
        for name in dict.fromkeys(r['path'] for r in results):
            write(name + '\n')
        return
    for r in results:
        if a.count:
            write('%s:%s\n' % (report.where(r), r['count']))
            continue
        for m in r['matches']:
            write(report.match_line(r, m).replace('\n', ' ') + '\n')


def run(a, settings):
    import i18n
    if a.list_saved:
        for item in saved_searches(settings):
            print('%s\t%s\t%s' % (item['name'], item.get('search') or '', item.get('paths') or ''))
        return FOUND
    if a.language not in i18n.CODES:
        raise Failure('unknown language: %s' % a.language)
    o = plan(a, settings)
    backup = '' if a.no_backup else os.path.abspath(a.backup) if a.backup else (settings['backup_dir'] or '').strip()
    if a.backup and a.apply:
        os.makedirs(backup, exist_ok=True)
    # solo in memoria: anche la scansione salta la cartella di backup
    settings.settings['backup_dir'] = backup

    from PySide6 import QtCore
    from SrObjects import condition, mpworker, report, srcore
    try:
        only = condition.build({k: v if v is True or isinstance(v, str) else '' for k, v in o.items()
                                if k in condition.TEXTS + condition.FLAGS})
    except condition.ConditionError as e:
        raise Failure('invalid condition "%s": %s' % e.args)

    class Owner(QtCore.QObject):
        srworking = True
    app = QtCore.QCoreApplication.instance() or QtCore.QCoreApplication([])
    owner = Owner(app)
    srcore.POOL_MIN_FILES = 400           # avviare i processi costa piu' di una ricerca piccola
    start = time.perf_counter()
    i18n.load('en')
    files, stats = collect(o, owner)
    core = srcore.SrCore(owner, o['search'], o['replace'] or '', o['mask'], a.apply, o['caseSensitive'],
                         o['wholeWord'] and not o['regularExpression'], o['regularExpression'], False, o['dotall'],
                         o['pdf'], o['zipfiles'])
    core.office, core.multi = o['msoffice'], o['multi']
    core.condition = only
    core.max_per_file = core.max_total = report.MAX_ROWS['xlsx']
    core.cache_bytes = 0                  # una ricerca sola: la cache non serve
    srcore.CACHE.configure(0, None)
    if a.processes is not None:
        core.workers = max(1, a.processes)
    problems = []
    core.error.connect(lambda t: problems.append(str(t[0])), QtCore.Qt.DirectConnection)
    core.setFiles(files, stats)
    live = sys.stderr.isatty() and not a.quiet
    stopped = False
    core.start()
    try:
        while not core.wait(100):
            if live:
                sys.stderr.write('\r%s / %s files ' % (core.cur_file_num, len(files)))
                sys.stderr.flush()
    except KeyboardInterrupt:
        stopped = True
        owner.srworking = False
        core.wait()
    if live:
        sys.stderr.write('\r' + ' ' * 40 + '\r')
    mpworker.shutdown_pool()
    if core.undo_dir:
        shutil.rmtree(core.undo_dir, ignore_errors=True)
    if problems:
        raise Failure('; '.join(problems))

    results = sorted(core.takeResults(), key=lambda r: (os.path.normcase(r['path']), r['sub']))
    errors = [r for r in results if r.get('error')]
    good = [r for r in results if not r.get('error')]
    if not a.quiet:
        print_results(a, good)
        sys.stdout.flush()
    for r in errors:
        say('rdr: %s: %s' % (report.where(r), r['error']))
    failed = bool(errors) or stopped
    i18n.load(a.language)
    info = {'search': ['%s -> %s' % pair for pair in core.multi.source] if core.multi else [o['search']],
            'folder': '; '.join(os.path.abspath(p) for p in o['paths']), 'replaced': a.apply}
    for path in a.output:
        try:
            report.write(path, results, info, a.separator)
        except OSError as e:
            say('rdr: %s' % e)
            failed = True
    i18n.load('en')
    if not a.quiet:
        count = len({r['path'] for r in good})
        text = '%s matches in %s files (%s files inspected, %.1f s)' % (
            core.match_total, count, core.cur_file_num, time.perf_counter() - start)
        if a.apply:
            text = 'Replaced: ' + text
            if core.skipped_docs:
                text += '\n%s Office/PDF documents not modified' % core.skipped_docs
            if backup and core.undo:
                text += '\nCopies of the original files: %s' % backup
        elif (o['replace'] is not None or core.multi) and good:
            text += '\nNothing was modified: add --apply to replace.'
        if core.truncated:
            text += '\nOnly the first %s matches are listed.' % core.shown_rows
        say(('Stopped. ' if stopped else '') + text)
    return FAILED if failed else FOUND if good else NOTHING


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if stream is not None and hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8', errors='replace')
    a = build_parser().parse_args(argv)
    import modules.settings
    modules.settings.Module.save = lambda self: None      # settings.dat si legge soltanto
    import Modules
    try:
        return run(a, Modules.Settings)
    except Failure as e:
        say('rdr: %s' % e)
    except OSError as e:                  # per esempio: rdr ... | more, chiuso a meta'
        try:
            say('rdr: %s' % e)
        except OSError:
            pass
    return FAILED


if __name__ == '__main__':
    code = main()
    for s in (sys.stdout, sys.stderr):
        try:
            s.flush()
        except (AttributeError, OSError, ValueError):
            pass
    os._exit(code)                        # senza aspettare i thread di lettura
