# -*- coding: utf-8 -*-
"""Elenco dei file da ispezionare, una cartella alla volta (niente Qt).

Lo usano il Grabber e i processi di ricerca: in un albero con centinaia di migliaia di file la
scansione e' lavoro di Python, e un solo thread non basta a dare da fare a tutti i processi.
"""
import os
import time

import docreader
import globals
from SrObjects import gitignore as gi

SLICE = 0.03            # secondi di scansione per messaggio: poi il processo torna a cercare


class FolderScan:
    """opts: mask, exclude, zipfiles, office, pdf, subfolders, limits, backup_dir (assoluta, o '')"""

    def __init__(self, opts):
        self.mask_match = globals.compileMask(opts['mask']).match
        self.zipfiles = opts['zipfiles'] and not globals.zipInMask(opts['mask'])
        exclude = (opts['exclude'] or '').strip()
        self.excluded = globals.compileMask(exclude).match if exclude else None
        self.office, self.pdf = opts['office'], opts['pdf']
        self.subfolders = opts['subfolders']
        self.limits = opts['limits']
        self.filtered = any(v is not None for v in self.limits)
        self.backup_dir = opts['backup_dir']

    def _special(self, name):
        """Fuori dalla maschera ma da cercare lo stesso: documenti e archivi."""
        if (self.office or self.pdf) and docreader.kind(name, self.office, self.pdf):
            return True
        return self.zipfiles and globals.ARCHIVE_RE.match(name)

    def _in_limits(self, entry):
        """Data e dimensione del file (per gli archivi: dell'archivio) dentro i filtri."""
        since, low, high = self.limits
        try:
            st = entry.stat()
        except OSError:
            return False
        return (since is None or st.st_mtime_ns >= since) and (low is None or st.st_size >= low) \
            and (high is None or st.st_size <= high)

    def folder(self, folder, rules=None):
        """-> ([(percorso, (mtime_ns, dimensione) o None)], [(sottocartella, regole)], file visti)
        rules: regole .gitignore in vigore (None = non usarle)."""
        files, subdirs, seen = [], [], 0
        if self.backup_dir and os.path.normcase(os.path.abspath(folder)) == self.backup_dir:
            return files, subdirs, seen      # la dir di backup non deve essere ispezionata
        mask_match, excluded = self.mask_match, self.excluded
        special = self._special if (self.office or self.pdf or self.zipfiles) else None
        try:
            # scandir: su Windows data e dimensione arrivano gratis con l'elenco della
            # cartella (nessuna apertura del file) e servono alla cache del motore
            it = os.scandir(folder)
        except OSError:
            return files, subdirs, seen
        with it:
            if rules is not None:
                it_list = list(it)
                rules = gi.enter(rules, folder, {e.name for e in it_list})
            for entry in (it if rules is None else it_list):
                name = entry.name
                try:
                    if entry.is_dir(follow_symlinks=False):
                        if self.subfolders and (excluded is None or not excluded(name)) \
                                and (rules is None or not gi.ignored(rules, name, True)):
                            subdirs.append((entry.path, None if rules is None else gi.descend(rules, name)))
                        continue
                    if not entry.is_file():
                        continue
                except OSError:
                    continue
                seen += 1
                if (mask_match(name) or (special is not None and special(name))) \
                        and (not self.filtered or self._in_limits(entry)) \
                        and (rules is None or not gi.ignored(rules, name, False)):
                    try:
                        st = entry.stat()
                        files.append((entry.path, (st.st_mtime_ns, st.st_size)))
                    except OSError:
                        files.append((entry.path, None))
        # ordine naturale (alfabetico) come os.walk, per chi usa la lista come una pila
        subdirs.sort(key=lambda d: d[0], reverse=True)
        return files, subdirs, seen

    def slice(self, folders):
        """Scandisce per SLICE secondi -> (file, cartelle ancora da fare, file visti)"""
        stack, files, seen = list(folders), [], 0
        end = time.perf_counter() + SLICE
        while stack:
            found, subdirs, n = self.folder(stack.pop())
            files += found
            stack += [d for d, _ in subdirs]
            seen += n
            if time.perf_counter() > end:
                break
        return files, stack, seen
