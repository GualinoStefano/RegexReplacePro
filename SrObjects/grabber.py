# -*- coding: utf-8 -*-
"""Thread che raccoglie la lista dei file da ispezionare."""
import os
import queue
import time

from PySide6 import QtCore

import Modules
from SrObjects import foldscan, mpworker, replacelog
from SrObjects import gitignore as gi


MB = 1024 * 1024


def limits(days=0, low=0, high=0, now=None):
    """Giorni e MB (0 = nessun limite) -> (data minima in ns, byte minimi, byte massimi), None = nessuno."""
    since = int(((now or time.time()) - days * 86400) * 1e9) if days else None
    return since, int(low * MB) if low else None, int(high * MB) if high else None


class Grabber(QtCore.QThread):

    def __init__(self, parent, path='', mask='', subfolders=False, zipfiles=False, exclude='',
                 office=False, pdf=False, limits=(None, None, None), gitignore=False):
        super().__init__(parent)
        self.parent = parent
        self.path = path
        self.mask = mask
        self.zipfiles = zipfiles
        self.subFolders = subfolders
        self.exclude = exclude
        self.office = office      # includi .docx/.xlsx/.pptx/.odt/.ods/.odp anche fuori maschera
        self.pdf = pdf            # includi .pdf anche fuori maschera
        self.limits = limits      # (data minima ns, byte minimi, byte massimi), None = nessun limite
        self.gitignore = gitignore        # salta cio' che i file .gitignore escludono
        # contatori letti dal timer della GUI (int: lettura atomica)
        self.files_processed = 0
        self.files_found = 0
        self.files_list = []
        self.stats = {}          # percorso -> (mtime_ns, dimensione)
        # coda verso il motore (ricerca durante la scansione): una lista di (percorso, stat)
        # per ogni cartella con file da ispezionare, poi None quando la scansione finisce
        self.feed = None
        self.processes = 0       # piu' di 1: con feed, scansione nei processi di ricerca
        self.cancelled = False   # ricerca finita/fermata: la scansione si interrompe

    def getFileList(self):
        return self.files_list

    def labels(self):
        return ("Processed: %s files" % self.files_processed,
                "Found: %s files" % self.files_found)

    def _clean(self):
        self.files_list = []

    def run(self):
        try:
            self._run()
        finally:
            if self.feed is not None:
                self.feed.put(None)          # sempre, anche dopo Stop o errori: il motore non resta in attesa

    def _run(self):
        if not self.path or not os.path.isdir(self.path):
            return
        backup = (Modules.Settings['backup_dir'] or '').strip()
        opts = {'mask': self.mask, 'exclude': self.exclude, 'zipfiles': self.zipfiles, 'office': self.office,
                'pdf': self.pdf, 'subfolders': self.subFolders, 'limits': self.limits,
                'skip_dirs': [os.path.normcase(os.path.abspath(p)) for p in (backup, replacelog.BASE) if p]}
        # le regole .gitignore valgono da una cartella alle sue sottocartelle: restano in questo thread
        if self.feed is not None and self.processes > 1 and not self.gitignore:
            self._run_pool(mpworker.get_pool(self.processes), opts)
            return
        scan = foldscan.FolderScan(opts)
        stack = [(self.path, gi.above(self.path) if self.gitignore else None)]
        while stack:
            if not self.parent.srworking or self.cancelled:
                return
            files, subdirs, seen = scan.folder(*stack.pop())
            stack += subdirs
            self._found(files, seen)

    def _found(self, files, seen):
        self.files_processed += seen
        if files:
            self.files_list += [p for p, _ in files]
            self.stats.update((p, st) for p, st in files if st is not None)
            self.files_found = len(self.files_list)
            if self.feed is not None:
                self.feed.put(files)

    def _run_pool(self, pool, opts):
        """Cartelle distribuite ai processi di ricerca, che alternano scansione e ricerca: cosi' i
        file arrivano abbastanza in fretta per tutti. L'ordine dei file non e' quello alfabetico
        (i risultati vengono comunque riordinati alla fine)."""
        job = pool.new_scan()
        stack = [self.path]
        busy = [0] * pool.n                  # messaggi in corso per processo
        while stack or any(busy):
            if not self.parent.srworking or self.cancelled:
                return
            while stack and min(busy) < 2:
                wid = busy.index(min(busy))
                share = max(1, min(16, len(stack) // pool.n))
                pool.scan(wid, job, opts, stack[-share:])
                del stack[-share:]
                busy[wid] += 1
            try:
                msg = pool.scan_q.get(timeout=0.1)
            except queue.Empty:
                if not pool.alive():
                    return                   # lo segnala il motore
                continue
            if msg[0] != job:
                continue                     # scansione precedente, annullata
            _, wid, files, rest, seen = msg
            busy[wid] -= 1
            stack += rest
            self._found(files, seen)
