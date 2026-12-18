# -*- coding: utf-8 -*-
"""Cronologia delle sostituzioni: gli originali dei file modificati, per ripristinarli anche dopo
aver chiuso il programma (niente Qt).

Una cartella per ogni sostituzione, dentro BASE:
    info.json     data, testo cercato e sostituito, cartella, numero di file
    files.jsonl   una riga per file: {"p": percorso, "c": nome della copia, "s": [mtime_ns, byte]}
    0, 1, 2...    copie degli originali
La riga di un file viene scritta PRIMA di modificarlo: se il programma si interrompe a meta' si puo'
ripristinare lo stesso. "s" e' il file dopo la sostituzione (aggiunto alla fine): se non corrisponde
piu', il file e' stato modificato dopo.
"""
import json
import os
import shutil
import stat
import tempfile
import time

from apppaths import HISTORY_DIR

BASE = HISTORY_DIR
PREFIX = 'r_'
INFO, FILES = 'info.json', 'files.jsonl'
UNFINISHED_AGE = 86400      # una sostituzione non finita puo' essere in corso in un'altra finestra


def signature(path):
    """(mtime_ns, byte) oppure None se il file non c'e'."""
    try:
        st = os.stat(path)
    except OSError:
        return None
    return st.st_mtime_ns, st.st_size


def _write(path, text):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    os.replace(tmp, path)


def _remove(path):
    """Cancella una copia, anche se l'originale era in sola lettura."""
    try:
        os.remove(path)
    except PermissionError:
        try:
            os.chmod(path, stat.S_IWRITE)
            os.remove(path)
        except OSError:
            pass
    except OSError:
        pass


class Record:
    def __init__(self, folder, info, temporary=False):
        self.dir = folder
        self.info = info
        self.temporary = temporary       # nella cartella temporanea: si cancella alla chiusura
        self._files = None
        self._journal = None

    # ------------------------------------------------------------ durante la sostituzione
    def add(self, path):
        """Copia l'originale, prima che venga modificato. -> percorso della copia"""
        path = os.path.abspath(path)
        files = self.files()
        name = str(len(files))
        copy = os.path.join(self.dir, name)
        shutil.copy2(path, copy)
        item = {'p': path, 'c': name}
        if self._journal is None:
            self._journal = open(os.path.join(self.dir, FILES), 'a', encoding='utf-8', newline='\n')
        self._journal.write(json.dumps(item) + '\n')
        self._journal.flush()
        files.append(item)
        return copy

    def finish(self):
        """Sostituzione finita (o fermata): si annota com'e' ogni file adesso."""
        if self._journal is not None:
            self._journal.close()
            self._journal = None
        kept = []
        for item in self.files():
            sig = signature(item['p'])
            if sig is not None and sig == signature(self.copy(item)):
                _remove(self.copy(item))         # scrittura non riuscita: il file e' rimasto l'originale
                continue
            item['s'] = list(sig) if sig else None
            kept.append(item)
        self._files = kept
        self.info['done'] = True
        self._save()

    def _save(self):
        files = self.files()
        self.info['files'] = len(files)
        self.info['bytes'] = sum((signature(self.copy(i)) or (0, 0))[1] for i in files)
        _write(os.path.join(self.dir, FILES), ''.join(json.dumps(i) + '\n' for i in files))
        _write(os.path.join(self.dir, INFO), json.dumps(self.info))

    # ------------------------------------------------------------ lettura
    def files(self):
        if self._files is None:
            self._files = []
            try:
                with open(os.path.join(self.dir, FILES), encoding='utf-8') as f:
                    for line in f:
                        try:
                            item = json.loads(line)
                            item['p'], item['c']
                        except (ValueError, KeyError, TypeError):
                            continue             # ultima riga scritta a meta'
                        if item['c'] == os.path.basename(item['c']):
                            self._files.append(item)
            except OSError:
                pass
        return self._files

    def copy(self, item):
        return os.path.join(self.dir, item['c'])

    @property
    def count(self):
        n = self.info.get('files')
        return n if isinstance(n, int) else len(self.files())

    @property
    def size(self):
        n = self.info.get('bytes')
        return n if isinstance(n, int) else sum((signature(self.copy(i)) or (0, 0))[1] for i in self.files())

    @property
    def time(self):
        t = self.info.get('time')
        return t if isinstance(t, (int, float)) else 0

    def exists(self):
        return os.path.isfile(os.path.join(self.dir, INFO))

    def is_changed(self, item):
        """Il file non e' piu' quello lasciato dalla sostituzione (o non c'e' piu')."""
        now = signature(item['p'])
        if now is None:
            return True
        after = item.get('s')
        return now != (tuple(after) if after else None) and now != signature(self.copy(item))

    def changed(self):
        """Percorsi dei file modificati o cancellati dopo la sostituzione."""
        return [i['p'] for i in self.files() if self.is_changed(i)]

    # ------------------------------------------------------------ ripristino
    def restore(self, skip=()):
        """Rimette gli originali, tranne i percorsi in skip. -> (ripristinati, errori)
        I file saltati o non riusciti restano nella cronologia; se non ne resta nessuno la voce sparisce."""
        skip = set(skip)
        left, used, errors = [], [], []
        for item in self.files():
            if item['p'] in skip:
                left.append(item)
                continue
            try:
                shutil.copy2(self.copy(item), item['p'])
                used.append(item)
            except OSError as e:
                errors.append('%s: %s' % (item['p'], e))
                left.append(item)
        if not left:
            self.delete()
        elif used:
            self._files = left
            try:
                self._save()                     # prima l'elenco, poi le copie che non servono piu'
            except OSError as e:
                errors.append(str(e))
            else:
                for item in used:
                    _remove(self.copy(item))
        return len(used), errors

    def delete(self):
        if self._journal is not None:
            self._journal.close()
            self._journal = None
        # prima info.json: una cancellazione interrotta non lascia una voce a meta' nell'elenco
        _remove(os.path.join(self.dir, INFO))
        try:
            names = os.listdir(self.dir)
        except OSError:
            names = []
        for name in names:
            _remove(os.path.join(self.dir, name))
        try:
            os.rmdir(self.dir)
        except OSError:
            pass


def create(info, base=None):
    """Nuova voce in base; None, o base non scrivibile = nella cartella temporanea."""
    info = dict(info, time=time.time())
    prefix = PREFIX + time.strftime('%Y%m%d_%H%M%S_')
    for folder in ((base, None) if base else (None,)):
        try:
            if folder:
                os.makedirs(folder, exist_ok=True)
            path = tempfile.mkdtemp(prefix=prefix if folder else 'pysr_undo_', dir=folder)
            _write(os.path.join(path, INFO), json.dumps(info))
            return Record(path, info, temporary=folder is None)
        except OSError:
            if folder is None:
                raise


def load(base=None):
    """Voci salvate, dalla piu' recente."""
    base = base or BASE
    out = []
    try:
        names = os.listdir(base)
    except OSError:
        return out
    for name in names:
        if not name.startswith(PREFIX):
            continue
        folder = os.path.join(base, name)
        try:
            with open(os.path.join(folder, INFO), encoding='utf-8') as f:
                info = json.load(f)
        except (OSError, ValueError):
            continue
        if isinstance(info, dict):
            r = Record(folder, info)
            if r.count:
                out.append(r)
    out.sort(key=lambda r: r.time, reverse=True)
    return out


def prune(keep, max_bytes=0, base=None):
    """Tiene le ultime `keep` voci, entro max_bytes (0 = senza limite); la piu' recente resta comunque."""
    total = 0
    for i, r in enumerate(load(base)):
        total += r.size
        if i < keep and (i == 0 or not max_bytes or total <= max_bytes):
            continue
        if not r.info.get('done') and time.time() - r.time < UNFINISHED_AGE:
            continue
        r.delete()


def number(settings, key, default):
    try:
        return max(0, int(settings[key]))
    except (TypeError, ValueError):
        return default


def keep(settings):
    """Quante sostituzioni conservare dopo la chiusura (0 = nessuna)."""
    return number(settings, 'undo_keep', 20)


def max_bytes(settings):
    return number(settings, 'undo_max_mb', 1024) * 1024 * 1024
