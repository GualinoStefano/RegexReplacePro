# -*- coding: utf-8 -*-
"""Motore di ricerca / sostituzione (gira in un QThread).

I risultati non vengono emessi con un segnale per ogni file: vengono messi
in una coda (deque, thread-safe) che la GUI svuota a intervalli regolari.
"""
import gzip
import io
import os
import shutil
import tarfile
import time
import zipfile
from array import array
from collections import OrderedDict, deque
from concurrent.futures import ThreadPoolExecutor

from PySide6 import QtCore

import Modules
import docreader
import globals
import textcodec
from i18n import tr
from SrObjects import mpworker, replacelog

MAX_SHOWN_MATCHES = mpworker.MAX_SHOWN_MATCHES
# sotto questo numero di file la ricerca resta su un solo processo
POOL_MIN_FILES = 50     # misurato: con i processi gia' avviati convengono da ~50 file in su
# lettura parallela dei file
# (lavoro di I/O, non di CPU: misurato su disco freddo + antivirus,
#  1 thread = 84 ms/file, 16 = 9 ms/file, 32 = 7 ms/file)
READER_THREADS = 32
PREFETCH_FILES = 96                     # file letti in anticipo al massimo
PREFETCH_MAX_BYTES = 8 * 1024 * 1024    # file piu' grandi: letti al momento


class _Stop(Exception):
    pass


CACHE = mpworker.TextCache()   # cache del percorso a processo singolo


class SrCore(QtCore.QThread):

    error = QtCore.Signal(tuple)

    def __init__(self, parent, search, replace, mask, doReplace, caseSensitive, wholeWord,
                 regularExpression, unicode, dotall, pdf, inspectzipfiles):
        super().__init__(parent)
        self.parent = parent
        self.search = search
        self.replace = replace
        self.mask = mask
        self.doReplace = doReplace
        self.caseSensitive = caseSensitive
        self.wholeWord = wholeWord
        self.regularExpression = regularExpression
        self.unicode = unicode
        self.dotall = dotall
        self.pdf = pdf
        self.inspectZipFiles = inspectzipfiles

        self.files = []
        self.pending = deque()
        self.found_in = 0
        self.cur_file_num = 0
        self.replaced_files = 0
        self.current = ''
        self.sub_perc = None

        self.match_total = 0
        self.undo = []          # [(file originale, copia)] per "Annulla sostituzione"
        self.undo_dir = None
        self.undo_base = None       # cartella della cronologia delle sostituzioni; None = temporanea
        self.undo_info = {}         # testo cercato, cartella...: vedi replacelog
        self.record = None          # replacelog.Record di questa sostituzione
        self.multi = None           # MultiRegex: piu' sostituzioni insieme, al posto di search/replace
        # sostituzione solo dei match spuntati: {(percorso, membro dell'archivio): (esclusi, risultato)}
        # esclusi = indici dei match da lasciare come sono; -1 = quelli oltre la lista mostrata
        self.selection = None
        self.condition = None       # condition.Condition: solo i file che contengono (o no) un altro testo
        s = Modules.Settings
        self.backup_dir = (s['backup_dir'] or '').strip()
        self.auto_encoding = str(s['auto_encoding']) == '1'
        self.candidates = [s['encoding%d' % i] for i in range(1, 5)]
        self.stats = {}
        try:
            cache_mb = int(s['cache_mb'])
        except (TypeError, ValueError):
            cache_mb = 1024
        self.cache_bytes = max(0, cache_mb) * 1024 * 1024
        CACHE.configure(self.cache_bytes, (self.auto_encoding, tuple(self.candidates)))
        try:
            self.workers = int(s['processes'] or 0) or mpworker.default_workers()
        except (TypeError, ValueError):
            self.workers = mpworker.default_workers()
        self.used_pool = False
        self.cache_hits = 0
        self.current_job = None
        self.office = False         # cerca anche in docx/xlsx/pptx/odt/ods/odp (sola lettura)
        self.skipped_docs = 0       # documenti saltati in sostituzione (non vengono mai modificati)
        # tetto alle righe conservate: oltre si contano solo i match (la sostituzione li fa tutti)
        try:
            self.max_total = max(1000, int(s['max_results'] or mpworker.MAX_SHOWN_TOTAL))
        except (TypeError, ValueError):
            self.max_total = mpworker.MAX_SHOWN_TOTAL
        self.max_per_file = mpworker.MAX_SHOWN_MATCHES
        self.shown_rows = 0
        self.truncated = False
        self._count_only_sent = False
        self._feed = None           # coda dal Grabber (ricerca durante la scansione)
        self.feeding = False        # True finche' la scansione sta ancora trovando file

    # ------------------------------------------------------------ API GUI
    def setFiles(self, files, stats=None):
        self.files = list(files)
        self.stats = stats or {}

    def setFeed(self, feed):
        """Ricerca durante la scansione: i file arrivano dalla coda del Grabber
        (liste di (percorso, stat), poi None a scansione finita)."""
        self.files = []
        self.stats = {}
        self._feed = feed

    @property
    def streaming(self):
        return self._feed is not None

    def takeResults(self):
        out = []
        pop = self.pending.popleft
        try:
            while True:
                out.append(pop())
        except IndexError:
            pass
        return out

    def progress(self):
        total = len(self.files) or 1
        return {
            'inspected': self.cur_file_num,
            'total': len(self.files),
            'found_in': self.found_in,
            'matches': self.match_total,
            'shown': self.shown_rows,
            'truncated': self.truncated,
            'replaced': self.replaced_files,
            'perc': min(100, self.cur_file_num * 100 // total),
            'current': self.current,
            'sub_perc': self.sub_perc,
        }

    def getResults(self):
        return []

    # ------------------------------------------------------------ helpers
    def _check_stop(self):
        if not self.parent.srworking:
            raise _Stop()

    def _error(self, path, msg, sub=''):
        self.pending.append({'path': path, 'sub': sub, 'count': 0, 'encoding': '',
                             'matches': [], 'more': 0, 'error': str(msg)})

    def _decode(self, data):
        return textcodec.decode_bytes(data, self.auto_encoding, self.candidates)

    def _backup(self, path):
        """Prima di modificare un file: copia per l'Annulla + backup utente."""
        if not self.doReplace:
            return
        if self.record is None:
            self.record = replacelog.create(self.undo_info, self.undo_base)
            self.undo_dir = self.record.dir
        self.undo.append((path, self.record.add(path)))
        if self.backup_dir:
            # struttura delle cartelle conservata: niente collisioni tra file omonimi
            drive, rest = os.path.splitdrive(os.path.abspath(path))
            dest = os.path.join(self.backup_dir, drive.replace(':', '').strip('\\/'), rest.lstrip('\\/'))
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy2(path, dest)

    def processFileContent(self, fname, text, sub_name='', encoding=''):
        """Cerca nel testo e accoda il risultato. Ritorna il numero di match."""
        count, matches = mpworker.search_text(self.regex, text, self._check_stop, self._store())
        self._found = None
        # (con una selezione i file sono gia' stati scelti: le condizioni non contano piu')
        if count and self.condition is not None and self.selection is None and not self.condition.ok(text):
            return 0
        if count:
            self._found = self._account(mpworker.make_result(fname, sub_name, count, encoding, matches))
        return count

    def _substitute(self, text, skipped=None, track=0):
        """Sostituisce i match (tranne quelli con skipped(i) vero).
        -> (testo nuovo, sostituzioni, inizio e fine nel testo nuovo dei primi `track` sostituiti)"""
        replace = globals.begin(self.replace)     # i contatori ripartono in ogni file
        out, last, n, pos, spans = [], 0, 0, 0, array('q')
        for i, m in enumerate(self.regex.finditer(text)):
            if skipped is not None and skipped(i):
                continue
            rep = replace(m)
            pos += m.start() - last
            if n < track:
                spans.extend((pos, pos + len(rep)))
            out += (text[last:m.start()], rep)
            pos += len(rep)
            last = m.end()
            n += 1
        out.append(text[last:])
        return ''.join(out), n, spans

    @staticmethod
    def _mark_after(r, new_text, spans):
        """Il risultato descrive il file prima della sostituzione: l'anteprima, sul file nuovo,
        evidenzia il testo sostituito (r['after']) se il file e' ancora quello scritto (r['after_sig'])."""
        if r is not None and spans:
            r['after'] = spans
            r['after_sig'] = textcodec.text_signature(new_text)

    # ------------------------------------------------------------ tetto ai risultati
    def _store(self):
        """Righe da conservare per il prossimo file: 0 = tetto raggiunto, solo conteggio."""
        return 0 if self.shown_rows >= self.max_total else self.max_per_file

    def _account(self, r):
        """Conta un risultato e lo accoda; oltre il tetto ne conserva solo il conteggio."""
        self.found_in += 1
        self.match_total += r['count']
        if self.shown_rows >= self.max_total and r['matches']:
            r['matches'] = mpworker.MatchList()   # arrivato in volo dopo il tetto
            r['more'] = r['count']
        self.shown_rows += len(r['matches'])
        if r['more']:
            self.truncated = self.truncated or self.shown_rows >= self.max_total
        self.pending.append(r)
        return r

    def _process_bytes(self, display_name, data, sub_name=''):
        """Ritorna i nuovi bytes se la sostituzione ha modificato il contenuto, altrimenti None."""
        if not data or textcodec.is_binary(data):
            return None
        text, enc = self._decode(data)
        if self.selection is not None:
            picked = self.selection.get((display_name, sub_name))
            if picked is None:
                return None
            if picked[0]:
                new_text, n = self._replace_picked(display_name, sub_name, text, enc, *picked)
                return self._encode(display_name, new_text, enc) if n and new_text != text else None
        found = self.processFileContent(display_name, text, sub_name, enc)
        if not (found and self.doReplace):
            return None
        r = self._found
        new_text, n, spans = self._substitute(text, track=len(r['matches']) if r else 0)
        if not n or new_text == text:
            return None
        self._mark_after(r, new_text, spans)
        return self._encode(display_name, new_text, enc)

    def _replace_picked(self, path, sub, text, enc, skip, old):
        """Sostituisce solo i match spuntati. -> (testo, numero di sostituzioni)
        I match si riconoscono dalla posizione: se il file non e' piu' quello della
        ricerca non si tocca nulla."""
        count, matches = mpworker.search_text(self.regex, text, self._check_stop)
        seen = old['matches']
        if count != old['count'] or matches.nums != seen.nums or matches.lines != seen.lines:
            self._error(path, tr('The file changed after the search: not modified. Search again.'), sub)
            return text, 0
        listed, rest = len(matches), -1 in skip

        def skipped(i):
            return i in skip or (rest and i >= listed)
        kept = matches.without(skipped) if self._store() else mpworker.MatchList()
        # i sostituiti elencati (kept) vengono prima degli altri: i primi len(kept)
        new_text, n, spans = self._substitute(text, skipped, len(kept))
        if n:
            self._mark_after(self._account(mpworker.make_result(path, sub, n, enc, kept)), new_text, spans)
        return new_text, n

    def _encode(self, display_name, new_text, enc):
        try:
            return textcodec.encode_text(new_text, enc)
        except UnicodeEncodeError as e:
            self._error(display_name, 'cannot save in %s: %s' % (enc, e))
            return None

    # ------------------------------------------------------------ file types
    @staticmethod
    def _read_plain(path, prefetch=False):
        """(bytes, errore). In prefetch i file enormi vengono rimandati (None, None)."""
        return mpworker.read_plain(path, PREFETCH_MAX_BYTES if prefetch else None)

    def _process_plain(self, path, prefetched=None):
        opener = gzip.open if globals.GZ_RE.match(path) else open
        data, err = prefetched if prefetched else (None, None)
        if data is None and err is None:
            data, err = self._read_plain(path)
        if err is not None:
            self._error(path, err)
            return
        if not self.doReplace:
            # sola ricerca: decodifica una volta e metti in cache per le prossime
            st = self.stats.get(path)
            if not data or textcodec.is_binary(data):
                CACHE.put_bytes(path, st, None, None)
                return
            text, enc = self._decode(data)
            CACHE.put_bytes(path, st, data, enc)
            self.processFileContent(path, text, '', enc)
            return
        CACHE.drop(path)
        new = self._process_bytes(path, data)
        if new is not None:
            try:
                self._backup(path)
                with opener(path, 'wb') as fp:
                    fp.write(new)
                self.replaced_files += 1
            except OSError as e:
                self._error(path, e)

    def _process_doc(self, path):
        """Documento Office/PDF: testo estratto e cercato (mai modificato)."""
        try:
            r = mpworker.search_document(path, self.stats.get(path), self.regex, CACHE, self._check_stop,
                                         self._store(), self.condition)
        except docreader.DocumentError as e:
            self._error(path, e)
            return
        if r is not None:
            self._account(r)

    def _process_zip(self, path):
        tmp = path + '.regexsrtmp'
        out = None
        changed = False
        try:
            with zipfile.ZipFile(path, 'r') as zin:
                if self.doReplace:
                    out = zipfile.ZipFile(tmp, 'w', compression=zipfile.ZIP_DEFLATED, allowZip64=True)
                infos = zin.infolist()
                n = len(infos) or 1
                for i, info in enumerate(infos, 1):
                    self._check_stop()
                    self.sub_perc = i * 100 // n
                    match = not info.is_dir() and self.mask_re.match(os.path.basename(info.filename))
                    if not (match or out):
                        continue
                    data = zin.read(info)
                    if match:
                        new = self._process_bytes(path, data, info.filename)
                        if new is not None:
                            data = new
                            changed = True
                    if out:
                        out.writestr(info, data)  # conserva date e compressione
            if out:
                out.close()
                out = None
                if changed:
                    self._backup(path)
                    os.replace(tmp, path)
                    self.replaced_files += 1
        except _Stop:
            raise
        except (OSError, zipfile.BadZipFile, RuntimeError, EOFError) as e:
            self._error(path, e)
        finally:
            if out:
                out.close()
            if os.path.exists(tmp):
                os.remove(tmp)
            self.sub_perc = None

    def _process_tar(self, path):
        low = path.lower()
        wmode = 'w:gz' if low.endswith(('.gz', '.tgz')) else 'w:bz2' if low.endswith('.bz2') else 'w'
        tmp = path + '.regexsrtmp'
        out = None
        changed = False
        try:
            with tarfile.open(path, 'r:*') as tin:
                if self.doReplace:
                    out = tarfile.open(tmp, wmode)
                members = tin.getmembers()
                n = len(members) or 1
                for i, member in enumerate(members, 1):
                    self._check_stop()
                    self.sub_perc = i * 100 // n
                    if not member.isfile():
                        if out:
                            out.addfile(member)
                        continue
                    match = self.mask_re.match(os.path.basename(member.name))
                    if not (match or out):
                        continue
                    data = tin.extractfile(member).read()
                    if match:
                        new = self._process_bytes(path, data, member.name)
                        if new is not None:
                            data = new
                            changed = True
                    if out:
                        member.size = len(data)
                        out.addfile(member, io.BytesIO(data))
            if out:
                out.close()
                out = None
                if changed:
                    self._backup(path)
                    os.replace(tmp, path)
                    self.replaced_files += 1
        except _Stop:
            raise
        except (OSError, tarfile.TarError, EOFError) as e:
            self._error(path, e)
        finally:
            if out:
                out.close()
            if os.path.exists(tmp):
                os.remove(tmp)
            self.sub_perc = None

    # ------------------------------------------------------------ main loop
    # ------------------------------------------------------------ multi-processo
    def _use_pool(self, plain):
        if self.doReplace or self.workers <= 1 or len(plain) < POOL_MIN_FILES:
            return None
        try:
            return mpworker.get_pool(self.workers)
        except Exception:  # pragma: no cover - ambiente senza multiprocessing
            return None

    def _kind(self, path):
        if (self.office or self.pdf) and docreader.kind(path, self.office, self.pdf):
            # documenti Office/PDF: solo ricerca, mai modificati
            return 'skipdoc' if self.doReplace else 'doc'
        if self.inspectZipFiles and globals.ZIP_RE.match(path):
            return 'zip'
        if self.inspectZipFiles and globals.TAR_RE.match(path):
            return 'tar'
        return 'plain'

    def _drain_feed(self, timeout, buf, archives):
        """Prende i file arrivati dalla scansione (aspettando al massimo timeout s):
        i normali in buf (per i worker), gli archivi in archives."""
        import queue as _q
        feed = self._feed
        try:
            item = feed.get(timeout=timeout) if timeout else feed.get_nowait()
        except _q.Empty:
            return
        files, stats, kind = self.files, self.stats, self._kind
        while True:
            if item is None:
                self.feeding = False
                return
            for p, st in item:
                files.append(p)
                if st is not None:
                    stats[p] = st
                k = kind(p)
                if k in ('plain', 'doc'):
                    buf.append((p, st))
                elif k in ('zip', 'tar'):
                    archives.append(p)
            try:
                item = feed.get_nowait()
            except _q.Empty:
                return

    def _wait_feed_end(self):
        """Senza processi worker: aspetta la fine della scansione e prende tutta la lista."""
        buf, archives = [], []
        self.feeding = True
        while self.feeding:
            self._check_stop()
            self._drain_feed(0.1, buf, archives)

    def _run_pool(self, pool, plain, archives):
        """Ricerca: file normali ai processi worker, archivi in questo thread.
        In modalita' streaming i file arrivano dalla scansione ancora in corso e
        vengono inviati ai worker a lotti, mentre si raccolgono i risultati."""
        import queue as _q
        self.used_pool = True
        job = pool.new_job({
            'regex': self.regex, 'condition': self.condition, 'auto': self.auto_encoding, 'candidates': self.candidates,
            'office': self.office, 'pdf': self.pdf, 'per_file': self.max_per_file,
            'cache_bytes': self.cache_bytes // pool.n, 'sig': (self.auto_encoding, tuple(self.candidates)),
        })
        self.current_job = (pool, job)
        expected = pool.submit(job, [(p, self.stats.get(p)) for p in plain])
        got = 0
        archives = list(archives)
        idle = 0.0
        buf = []
        self.feeding = self._feed is not None
        submit_min = mpworker.BATCH_FILES * pool.n      # lotti pieni per tutti i worker
        last_submit = time.perf_counter()
        try:
            while True:
                self._check_stop()
                if self.feeding:
                    # se non c'e' altro da fare si aspetta la scansione (senza girare a vuoto)
                    self._drain_feed(0 if (got < expected or archives) else 0.05, buf, archives)
                if buf and (not self.feeding or len(buf) >= submit_min
                            or time.perf_counter() - last_submit > 0.1):
                    expected += pool.submit(job, buf)
                    buf = []
                    last_submit = time.perf_counter()
                if not (self.feeding or got < expected or archives):
                    if self._feed is not None and not pool.alive():
                        # processo morto durante la scansione: l'elenco dei file non e' completo
                        self.error.emit((tr('A search process stopped unexpectedly. Please search again.'), ()))
                        mpworker.shutdown_pool()
                    break
                if got >= expected and not archives:
                    continue                    # solo in attesa della scansione
                if archives:
                    # un archivio alla volta, poi raccolta dei risultati dei worker
                    path = archives.pop(0)
                    self.current = path
                    if globals.ZIP_RE.match(path):
                        self._process_zip(path)
                    else:
                        self._process_tar(path)
                    self.cur_file_num += 1
                    timeout = 0
                else:
                    timeout = 0.02 if self.feeding else 0.05
                burst = 0
                while got < expected:
                    if self.feeding and burst >= 64:
                        break                   # torna a passare ai worker i file nuovi della scansione
                    burst += 1
                    try:
                        msg = pool.out_q.get(timeout=timeout) if timeout else pool.out_q.get_nowait()
                    except _q.Empty:
                        break
                    timeout = 0
                    if msg[0] == 'ready':
                        pool.ready.add(msg[1])
                        continue
                    if msg[0] != 'res' or msg[1] != job:
                        continue   # messaggio di una ricerca precedente annullata
                    _, _, wid, results, nfiles, hits = msg
                    got += 1
                    idle = 0.0
                    self.cur_file_num += nfiles
                    self.cache_hits += hits
                    for r in results:
                        if r.get('error'):
                            self.pending.append(r)
                        else:
                            self._account(r)
                            self.current = r['path']
                    if self.shown_rows >= self.max_total and not self._count_only_sent:
                        # tetto raggiunto: da ora i worker contano soltanto (niente righe da trasferire)
                        pool.set_count_only(job)
                        self._count_only_sent = True
                else:
                    continue
                if not archives:
                    idle += 0.05
                    if idle > 5 and not pool.alive():
                        self.error.emit((tr('A search process stopped unexpectedly. Please search again.'), ()))
                        mpworker.shutdown_pool()
                        return
        except _Stop:
            pool.cancel(job)
            raise

    # ------------------------------------------------------------ main loop
    def run(self):
        try:
            self._run()
        finally:
            if self.record is not None:
                try:
                    self.record.finish()
                except OSError as e:
                    self._error(self.record.dir, e)

    def _run(self):
        if not self.search and self.multi is None:
            self.error.emit((tr('Search pattern is empty'), ()))
            return
        if self.multi is not None:
            self.regex, self.replace = self.multi, self.multi.replacement
        else:
            r = globals.Regex(self.caseSensitive, self.unicode, self.dotall, self.regularExpression,
                              self.wholeWord, self.search, self.replace)
            if r.getErrorMessage():
                self.error.emit((r.getErrorMessage(), r.getErrorArgs()))
                return
            self.regex = r.getRegex()
            self.replace = r.getReplace()
            if self.doReplace:
                err = globals.templateError(self.regex, self.replace)
                if err:
                    self.error.emit((tr('Replace error: %s') % err, ()))
                    return
        self.mask_re = globals.compileMask(self.mask)

        if self.backup_dir and self.doReplace and not os.path.isdir(self.backup_dir):
            self.error.emit((tr('Invalid backup dir: %s') % self.backup_dir, ()))
            return

        kind = self._kind
        if self._feed is not None:
            # ricerca durante la scansione: con i processi worker i file partono subito
            mp_pool = None if (self.doReplace or self.workers <= 1) else self._use_pool(['x'] * POOL_MIN_FILES)
            if mp_pool is not None:
                try:
                    self._run_pool(mp_pool, [], [])
                except _Stop:
                    pass
                return
            try:
                self._wait_feed_end()       # altrimenti: lista completa e percorso normale
            except _Stop:
                return

        kinds = [(p, kind(p)) for p in self.files]
        plain = [p for p, k in kinds if k in ('plain', 'doc')]   # i worker gestiscono anche i documenti
        mp_pool = self._use_pool(plain)
        if mp_pool is not None:
            try:
                self._run_pool(mp_pool, plain, [p for p, k in kinds if k in ('zip', 'tar')])
            except _Stop:
                pass
            return

        # Percorso a processo singolo (sostituzione, ricerche piccole).
        # Lettura in parallelo: aprire un file su Windows costa molto (disco
        # freddo, antivirus che scansiona a ogni open). Piu' thread lettori
        # (l'I/O rilascia il GIL) caricano in anticipo i file successivi mentre
        # questo thread analizza quello corrente, nell'ordine originale.
        pool = ThreadPoolExecutor(max_workers=READER_THREADS, thread_name_prefix='sr-read')
        window = deque()
        files = iter(kinds)

        def fill():
            while len(window) < PREFETCH_FILES:
                item = next(files, None)
                if item is None:
                    return
                path, k = item
                fut = None
                if k == 'plain':
                    if not self.doReplace and CACHE.has(path, self.stats.get(path)):
                        k = 'cached'   # decompresso solo al momento dell'uso
                    else:
                        fut = pool.submit(self._read_plain, path, True)
                window.append((path, k, fut))

        try:
            fill()
            while window:
                self._check_stop()
                path, k, fut = window.popleft()
                fill()
                self.current = path
                if k == 'zip':
                    self._process_zip(path)
                elif k == 'tar':
                    self._process_tar(path)
                elif k == 'cached':
                    got = CACHE.get(path, self.stats.get(path))
                    if got is not None and got[0] is not None:   # (None, None) = binario/vuoto noto
                        self.processFileContent(path, got[0], '', got[1])
                elif k == 'doc':
                    self._process_doc(path)
                elif k == 'skipdoc':
                    self.skipped_docs += 1
                else:
                    self._process_plain(path, fut.result())
                self.cur_file_num += 1
        except _Stop:
            pass
        finally:
            pool.shutdown(wait=False, cancel_futures=True)


def restore_undo(undo):
    """Ripristina i file modificati dall'ultima sostituzione. -> (ripristinati, errori)"""
    done, errors = 0, []
    for path, copy in reversed(undo):
        try:
            shutil.copy2(copy, path)
            done += 1
        except OSError as e:
            errors.append('%s: %s' % (path, e))
    return done, errors
