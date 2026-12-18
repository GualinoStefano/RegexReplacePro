# -*- coding: utf-8 -*-
"""Ricerca su piu' processi.

Questo modulo NON importa Qt: viene caricato anche dai processi worker.

Perche' i processi: con un solo processo la lettura dei file (thread) e il
calcolo (decodifica + regex) si contendono il GIL e non si sovrappongono.
Ogni worker ha il suo GIL e il suo core.

Ogni file va sempre allo stesso worker (hash del percorso): cosi' la cache
del testo, che vive dentro il worker, viene riusata nelle ricerche successive.
"""
import gzip
import multiprocessing as mp
import os
import queue
import sys
import threading
import time
import types
import zlib
from array import array
from collections import OrderedDict
from concurrent.futures import ThreadPoolExecutor

import docreader
import globals
import textcodec
from SrObjects import foldscan, scanner

MAX_SHOWN_MATCHES = 300        # righe conservate per file (la sostituzione agisce su TUTTI i match)
MAX_SHOWN_TOTAL = 100000       # righe conservate in tutto: oltre si contano solo i match
MAX_LINE_CHARS = 400           # righe piu' lunghe vengono ritagliate attorno al match
CTX_BEFORE = 120
BATCH_FILES = 48               # file per messaggio verso un worker
WORKER_IO_THREADS = 4          # letture in parallelo dentro ogni worker
INLINE_READ_BYTES = 64 * 1024 * 1024


class Cancelled(Exception):
    pass


# ---------------------------------------------------------------- compressione (cache)
try:   # Python 3.14+: zstd nella libreria standard (piu' compatto a parita' di velocita')
    from compression import zstd as _zstd

    def _compress(b):
        return _zstd.compress(b, 1)
    _decompress = _zstd.decompress
except ImportError:
    def _compress(b):
        return zlib.compress(b, 1)
    _decompress = zlib.decompress


def _clean(s):
    return s.replace('\r', '').replace('\t', '    ')


# ---------------------------------------------------------------- risultati compatti
class MatchList:
    """Elenco compatto dei match di un file.

    Invece di una tupla con tre stringhe per ogni match (circa 690 byte) tiene
    un array di 7 numeri per match e il testo di ogni riga una sola volta.
    match[i] restituisce la stessa tupla di sempre, costruita al momento:
        (riga, colonna, prima, match, dopo, start, end)
    """
    __slots__ = ('nums', 'lines')
    W = 7   # riga, colonna, start, end, indice riga, spostamento, flag ritaglio

    def __init__(self):
        self.nums = array('q')
        self.lines = []

    def __len__(self):
        return len(self.nums) // self.W

    def __bool__(self):
        return bool(self.nums)

    def __iter__(self):
        for i in range(len(self)):
            yield self._get(i)

    def __getitem__(self, i):
        if isinstance(i, slice):
            return [self._get(k) for k in range(*i.indices(len(self)))]
        n = len(self)
        if i < 0:
            i += n
        if not 0 <= i < n:
            raise IndexError(i)
        return self._get(i)

    def _get(self, i):
        b = i * self.W
        lineno, col, start, end, li, shift, flags = self.nums[b:b + self.W]
        line = self.lines[li]
        s0 = col - 1 - shift
        e0 = min(s0 + (end - start), len(line))
        pre, mt, post = line[:s0], line[s0:e0], line[e0:]
        if '\t' in line or '\r' in line:
            pre, mt, post = _clean(pre), _clean(mt), _clean(post)
        pre, post = pre.lstrip(), post.rstrip()
        if flags & 1:
            pre = '…' + pre
        if flags & 2:
            post += '…'
        return (lineno, col, pre, mt, post, start, end)

    def without(self, skipped):
        """Copia senza i match i per cui skipped(i) e' vero."""
        out = MatchList()
        out.lines = self.lines
        for i in range(len(self)):
            if not skipped(i):
                out.nums.extend(self.nums[i * self.W:(i + 1) * self.W])
        return out

    def __reduce__(self):   # pickling compatto verso/dai processi worker
        return (_rebuild_matchlist, (self.nums.tobytes(), self.lines))


def _rebuild_matchlist(raw, lines):
    m = MatchList()
    m.nums.frombytes(raw)
    m.lines = lines
    return m


# ---------------------------------------------------------------- logica pura
_SCANNERS = {}


def _scanner_for(regex):
    """Scanner accelerato per questa regex (stessi match di finditer), calcolato una volta."""
    key = (regex.pattern, regex.flags)
    sc = _SCANNERS.get(key)
    if sc is None:
        if len(_SCANNERS) > 32:
            _SCANNERS.clear()
        sc = _SCANNERS[key] = scanner.build(regex)
    return sc


_FILTERS = {}


def _prefilter_for(regex):
    """scanner.prefilter per questa regex, calcolato una volta."""
    key = (regex.pattern, regex.flags) if hasattr(regex, 'pattern') else id(regex)
    if key not in _FILTERS:
        if len(_FILTERS) > 32:
            _FILTERS.clear()
        _FILTERS[key] = scanner.prefilter(regex)
    return _FILTERS[key]


def search_text(regex, text, check=None, max_store=MAX_SHOWN_MATCHES):
    """-> (numero di match, MatchList)

    La riga viene estratta e memorizzata una sola volta anche se contiene
    molti match; il conteggio delle righe e' incrementale (O(n) totale).
    Si conservano al massimo max_store righe; con max_store=0 si contano solo
    i match (modalita' veloce usata quando il tetto globale e' raggiunto).
    """
    out = MatchList()
    if max_store <= 0:
        count = 0
        for _ in _scanner_for(regex)(text):
            count += 1
            if check is not None and not count % 20000:
                check()
        return count, out
    nums, lines = out.nums, out.lines
    extend, add_line = nums.extend, lines.append
    count = 0
    lineno = 1
    last = 0
    line_start = 0
    line_end = -1
    line = ''
    li = -1
    longl = False
    count_nl, rfind, find = text.count, text.rfind, text.find
    n = len(text)
    for m in _scanner_for(regex)(text):
        count += 1
        if count > max_store:
            if check is not None and not count % 20000:
                check()
            continue
        start, end = m.span()
        nl = count_nl('\n', last, start)
        if nl:
            lineno += nl
            line_start = rfind('\n', last, start) + 1
            line_end = -1
        last = start
        if line_end < 0:   # nuova riga: estratta una volta sola
            line_end = find('\n', start)
            if line_end < 0:
                line_end = n
            line = text[line_start:line_end]
            if line.endswith('\r'):
                line = line[:-1]
            longl = len(line) > MAX_LINE_CHARS
            if not longl:
                add_line(line)
                li = len(lines) - 1
        s0 = start - line_start
        if longl:
            # riga lunghissima (file minificati): si salva solo una finestra attorno al match
            e0 = min(end, line_end) - line_start
            lo = s0 - CTX_BEFORE if s0 > CTX_BEFORE else 0
            hi = lo + MAX_LINE_CHARS
            if hi < e0:
                hi = e0
            add_line(line[lo:hi])
            extend((lineno, s0 + 1, start, end, len(lines) - 1, lo,
                    (1 if lo else 0) | (2 if hi < len(line) else 0)))
        else:
            extend((lineno, s0 + 1, start, end, li, 0, 0))
        if check is not None and count % 500 == 0:
            check()
    return count, out


def make_result(path, sub, count, encoding, matches):
    return {'path': path, 'sub': sub or '', 'count': count, 'encoding': encoding,
            'matches': matches, 'more': max(0, count - len(matches)), 'error': None}


def error_result(path, msg, sub=''):
    return {'path': path, 'sub': sub, 'count': 0, 'encoding': '', 'matches': MatchList(), 'more': 0,
            'error': str(msg)}


def read_plain(path, max_bytes=None):
    """(bytes, errore). Con max_bytes i file piu' grandi tornano (None, None): letti dopo."""
    try:
        if globals.GZ_RE.match(path):
            with gzip.open(path, 'rb') as fp:
                return fp.read(), None
        # una sola apertura: dimensione dal file gia' aperto (niente stat separato)
        with open(path, 'rb', buffering=0) as fp:
            if max_bytes is not None and os.fstat(fp.fileno()).st_size > max_bytes:
                return None, None
            return fp.readall(), None
    except (OSError, EOFError) as e:
        return None, e


class TextCache:
    """Cache dei file gia' letti, valida finche' (mtime, dimensione) non cambiano.

    Tiene i byte ORIGINALI e la codifica gia' rilevata: lo scopo e' non riaprire i file (ogni
    apertura costa una scansione dell'antivirus). Finche' lo spazio basta i byte restano cosi'
    come sono; quando non basta piu' i piu' vecchi vengono compressi (zstd o zlib, ~4 volte meno
    RAM) e solo dopo, se serve ancora spazio, tolti. Decomprimere costa: su un PC portatile
    era meta' del tempo di una ricerca ripetuta.
    """

    def __init__(self):
        self.data = OrderedDict()   # path -> ((mtime_ns, size), blob|None, enc, is_doc, compresso?)
        self.plain = OrderedDict()  # path dei blob non compressi, dal piu' vecchio
        self.size = 0               # byte occupati
        self.limit = 256 * 1024 * 1024
        self.sig = None
        self.hits = self.misses = 0

    @property
    def chars(self):                # compatibilita' (statistiche)
        return self.size

    def configure(self, limit_bytes, sig):
        self.limit = max(0, int(limit_bytes))
        if sig != self.sig or not self.limit:
            self.clear()
            self.sig = sig
        self._fit()

    def clear(self):
        self.data = OrderedDict()
        self.plain = OrderedDict()
        self.size = 0

    def _fit(self):
        """Rientra nel limite: prima comprime i blob piu' vecchi, poi toglie i file piu' vecchi."""
        while self.size > self.limit and self.data:
            if self.plain:
                path, _ = self.plain.popitem(last=False)
                st, blob, enc, is_doc, _packed = self.data[path]
                packed = _compress(blob)
                self.data[path] = (st, packed, enc, is_doc, True)
                self.size += len(packed) - len(blob)
            else:
                self._pop_oldest()

    def _pop_oldest(self):
        path, e = self.data.popitem(last=False)
        self.plain.pop(path, None)
        self.size -= len(e[1]) if e[1] else 0

    def has(self, path, st):
        e = self.data.get(path)
        return e is not None and st is not None and e[0] == st

    def get(self, path, st, may_match=None):
        """-> None se assente; (None, None) se file binario/vuoto noto; (testo, codifica).
        may_match (scanner.prefilter): se dice che non c'e' nessun match il testo e' ''."""
        e = self.data.get(path)
        if e is None or st is None or e[0] != st:
            self.misses += 1
            return None
        self.data.move_to_end(path)
        self.hits += 1
        if e[1] is None:
            return None, None
        raw = _decompress(e[1]) if e[4] else e[1]
        if may_match is not None and not e[3] and raw.isascii() and not may_match(raw):
            return '', e[2]
        if e[3]:
            return raw.decode('utf-8'), e[2]
        try:
            return raw.decode(e[2]), e[2]
        except (UnicodeDecodeError, LookupError):
            return textcodec.decode_bytes(raw)

    def _store(self, path, st, blob, enc, is_doc):
        if st is None or not self.limit:
            return
        self.drop(path)
        packed = False
        if blob and len(blob) > self.limit // 4:
            blob, packed = _compress(blob), True     # file enorme: compresso subito
            if len(blob) > self.limit // 4:
                return
        self.data[path] = (st, blob, enc, is_doc, packed)
        if blob and not packed:
            self.plain[path] = None
        self.size += len(blob) if blob else 0
        self._fit()

    def put_bytes(self, path, st, data, enc):
        """File di testo: byte originali + codifica rilevata (data=None: binario/vuoto)."""
        if self.limit:
            self._store(path, st, bytes(data) if data else None, enc, False)

    def put_text(self, path, st, text, label):
        """Documento Office/PDF: testo estratto."""
        self._store(path, st, text.encode('utf-8'), label, True)

    def drop(self, path):
        e = self.data.pop(path, None)
        self.plain.pop(path, None)
        if e is not None and e[1]:
            self.size -= len(e[1])


def search_file(path, st, data, regex, cache, auto, candidates, check=None, max_store=MAX_SHOWN_MATCHES,
                condition=None):
    """Cerca in un file gia' letto (o in cache). -> dict risultato o None."""
    may_match = _prefilter_for(regex)
    if data is None:
        got = cache.get(path, st, may_match)
        if got is None or got[0] is None:
            return None
        text, enc = got
    else:
        if not data or textcodec.is_binary(data):
            cache.put_bytes(path, st, None, None)
            return None
        if may_match is not None and data.isascii() and not may_match(data):
            cache.put_bytes(path, st, data, 'utf-8')     # un file ASCII si decodifica sempre cosi'
            return None
        text, enc = textcodec.decode_bytes(data, auto, candidates)
        cache.put_bytes(path, st, data, enc)
    count, matches = search_text(regex, text, check, max_store)
    if not count or (condition is not None and not condition.ok(text)):
        return None
    return make_result(path, '', count, enc, matches)


def search_document(path, st, regex, cache, check=None, max_store=MAX_SHOWN_MATCHES, condition=None):
    """Documento Office/PDF: testo estratto (o dalla cache). -> dict risultato o None.
    Solleva docreader.DocumentError se il documento non e' leggibile."""
    got = cache.get(path, st)
    if got is not None and got[0] is not None:
        text, lab = got
    else:
        text, lab = docreader.extract(path), docreader.label(path)
        cache.put_text(path, st, text, lab)
    count, matches = search_text(regex, text, check, max_store)
    if not count or (condition is not None and not condition.ok(text)):
        return None
    return make_result(path, '', count, lab, matches)


# ---------------------------------------------------------------- processo worker
def _watch_parent():
    """Se il programma principale muore (crash, chiusura forzata) il worker
    termina da solo invece di restare in attesa per sempre."""
    parent = mp.parent_process()
    if parent is None:
        return

    def watch():
        parent.join()
        os._exit(0)
    threading.Thread(target=watch, daemon=True, name='parent-watch').start()


def worker_main(wid, in_q, out_q, scan_q, cancelled, count_only):
    _watch_parent()
    cache = TextCache()
    io = ThreadPoolExecutor(WORKER_IO_THREADS, thread_name_prefix='w%d-read' % wid)
    params = {}
    scan_job, scan = None, None
    out_q.put(('ready', wid))
    while True:
        msg = in_q.get()
        kind = msg[0]
        if kind == 'quit':
            break
        if kind == 'job':
            params = msg[2]
            cache.configure(params['cache_bytes'], params['sig'])
            continue
        if kind == 'clear':
            cache.clear()
            continue
        if kind == 'scan':
            if msg[1] != scan_job:
                scan_job, scan = msg[1], foldscan.FolderScan(msg[2])
            scan_q.put((scan_job, wid) + scan.slice(msg[3]))
            continue
        if kind != 'files':
            continue
        job, items = msg[1], msg[2]
        if job <= cancelled.value or params.get('job') != job:
            out_q.put(('res', job, wid, [], len(items), 0))
            continue
        regex, auto, cands = params['regex'], params['auto'], params['candidates']
        condition = params.get('condition')
        office, pdf = params.get('office', False), params.get('pdf', False)

        def check():
            if job <= cancelled.value:
                raise Cancelled()

        def store():
            # tetto globale raggiunto (lo decide il processo principale): solo conteggio
            return 0 if count_only.value == job else params.get('per_file', MAX_SHOWN_MATCHES)
        results = []
        hits = 0
        done = 0
        try:
            # letture in parallelo solo per i file non in cache
            futs = {}
            docs = set()
            for path, st in items:
                if (office or pdf) and docreader.kind(path, office, pdf):
                    docs.add(path)          # estratti piu' sotto, non letti come testo
                elif not cache.has(path, st):
                    futs[path] = io.submit(read_plain, path, INLINE_READ_BYTES)
                else:
                    hits += 1
            for path, st in items:
                check()
                if path in docs:
                    try:
                        r = search_document(path, st, regex, cache, check, store(), condition)
                    except docreader.DocumentError as e:
                        r = error_result(path, e)
                    if r is not None:
                        results.append(r)
                    done += 1
                    continue
                fut = futs.get(path)
                if fut is None:
                    r = search_file(path, st, None, regex, cache, auto, cands, check, store(), condition)
                else:
                    data, err = fut.result()
                    if err is None and data is None:      # file enorme: lettura ora
                        data, err = read_plain(path)
                    if err is not None:
                        results.append(error_result(path, err))
                        done += 1
                        continue
                    r = search_file(path, st, data, regex, cache, auto, cands, check, store(), condition)
                if r is not None:
                    results.append(r)
                done += 1
        except Cancelled:
            for f in futs.values():
                f.cancel()
        except Exception as e:  # mai far morire il worker
            results.append(error_result(items[done][0] if done < len(items) else '?', 'worker: %r' % e))
        out_q.put(('res', job, wid, results, len(items), hits))
    io.shutdown(wait=False, cancel_futures=True)


# ---------------------------------------------------------------- pool (lato GUI)
def default_workers():
    return max(2, min(8, (os.cpu_count() or 4) - 1))


class WorkerPool:
    """Processi persistenti, ciascuno con la sua coda: affinita' file -> worker."""

    def __init__(self, n):
        self.n = n
        self.ctx = mp.get_context('spawn')
        self.out_q = self.ctx.Queue()
        self.scan_q = self.ctx.Queue()      # risposte alle richieste di scansione (le legge il Grabber)
        self.scans = 0
        self.in_qs = [self.ctx.Queue() for _ in range(n)]
        self.cancelled = self.ctx.Value('q', 0, lock=False)
        self.count_only = self.ctx.Value('q', 0, lock=False)   # job oltre il tetto dei risultati
        self.procs = []
        self.ready = set()
        self.job = 0
        self.lock = threading.Lock()

    def start(self):
        main = sys.modules.get('__main__')
        # i worker NON devono reimportare sr.py (Qt, settings...): con 'spawn'
        # il modulo principale viene rieseguito nei figli se ha __file__
        sys.modules['__main__'] = types.ModuleType('__main__')
        try:
            for wid in range(self.n):
                p = self.ctx.Process(target=worker_main, name='pysr-worker-%d' % wid,
                                     args=(wid, self.in_qs[wid], self.out_q, self.scan_q, self.cancelled, self.count_only),
                                     daemon=True)
                p.start()
                self.procs.append(p)
        finally:
            if main is not None:
                sys.modules['__main__'] = main
        return self

    def alive(self):
        return bool(self.procs) and all(p.is_alive() for p in self.procs)

    def wait_ready(self, timeout):
        """Attende i messaggi 'ready' (all'avvio). True se tutti pronti."""
        end = timeout
        t0 = time.monotonic()
        while len(self.ready) < self.n:
            left = end - (time.monotonic() - t0)
            if left <= 0:
                return False
            try:
                msg = self.out_q.get(timeout=left)
            except queue.Empty:
                return False
            if msg[0] == 'ready':
                self.ready.add(msg[1])
        return True

    def worker_for(self, path):
        return zlib.crc32(os.path.normcase(path).encode('utf-8', 'surrogatepass')) % self.n

    def new_job(self, params):
        with self.lock:
            self.job += 1
            job = self.job
        params = dict(params, job=job)
        for q in self.in_qs:
            q.put(('job', job, params))
        return job

    def submit(self, job, items):
        """items: [(path, stat)]. Ritorna il numero di messaggi (batch) inviati."""
        per = [[] for _ in range(self.n)]
        for it in items:
            per[self.worker_for(it[0])].append(it)
        batches = [[lst[i:i + BATCH_FILES] for i in range(0, len(lst), BATCH_FILES)] for lst in per]
        sent = 0
        # invio intercalato: tutti i worker iniziano subito
        for i in range(max((len(b) for b in batches), default=0)):
            for wid, b in enumerate(batches):
                if i < len(b):
                    self.in_qs[wid].put(('files', job, b[i]))
                    sent += 1
        return sent

    def new_scan(self):
        with self.lock:
            self.scans += 1
            return self.scans

    def scan(self, wid, job, opts, folders):
        self.in_qs[wid].put(('scan', job, opts, folders))

    def set_count_only(self, job):
        """Da qui in poi i worker contano soltanto i match di questo job."""
        self.count_only.value = job

    def cancel(self, job):
        if job > self.cancelled.value:
            self.cancelled.value = job

    def clear_caches(self):
        for q in self.in_qs:
            q.put(('clear',))

    def shutdown(self):
        for q in self.in_qs:
            try:
                q.put(('quit',))
            except (OSError, ValueError):
                pass
        # un'attesa sola per tutti: durante una ricerca i worker non escono da soli (nessuno legge
        # piu' i loro risultati) e aspettarli uno a uno bloccava la chiusura anche 30 secondi.
        # Leggono soltanto: terminarli non perde nulla
        end = time.monotonic() + 0.5
        for p in self.procs:
            p.join(timeout=max(0, end - time.monotonic()))
        for p in self.procs:
            if p.is_alive():
                p.terminate()
        for p in self.procs:
            p.join(timeout=1)
        self.procs = []
        # i worker sono terminati: le code non devono aspettare di "svuotarsi" verso di
        # loro all'uscita di Python (altrimenti il programma resta appeso senza finestra)
        for q in self.in_qs + [self.out_q, self.scan_q]:
            try:
                q.cancel_join_thread()
                q.close()
            except (OSError, ValueError, AttributeError):
                pass


_POOL = None
_POOL_LOCK = threading.Lock()


def get_pool(n=None, start_if_needed=True):
    """Pool condiviso (avviato una volta, riusato per tutte le ricerche)."""
    global _POOL
    with _POOL_LOCK:
        want = n or default_workers()
        if _POOL is not None and (not _POOL.alive() or _POOL.n != want):
            _POOL.shutdown()
            _POOL = None
        if _POOL is None and start_if_needed and want > 1:
            _POOL = WorkerPool(want).start()
        return _POOL


def shutdown_pool():
    global _POOL
    with _POOL_LOCK:
        if _POOL is not None:
            _POOL.shutdown()
            _POOL = None
