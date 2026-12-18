# -*- coding: utf-8 -*-
"""Modulo di gestione Settings (file settings.dat, sempre in UTF-8)."""
import json
import os
import sys
import threading

from modules import module_interface

from apppaths import DATA_DIR

HISTORY_SIZE = 100
SETTINGS_VERSION = 2
# elenchi con cronologia: chiave -> descrizione
def N_(text):
    """Segna un testo da tradurre senza tradurlo qui (lo traduce chi lo mostra, con tr)."""
    return text


HISTORY_LISTS = (
    ('search', N_('Find')),
    ('replace', N_('Replace')),
    ('paths', N_('Folders')),
    ('file_mask', N_('File masks')),
    ('exclude', N_('Exclude')),
)


class Module(module_interface.DatabaseModule):
    def __init__(self, module_pool):
        self.mpool = module_pool
        self.fname = os.path.join(DATA_DIR, 'settings.dat')
        self.settings = {}
        self.unused_lines = []
        self._lock = threading.Lock()
        self.defaults = {
            'wholeWord': False,
            'regularExpression': False,
            'msoffice': False,
            'replace': [],
            'caseSensitive': False,
            'file_color': "#0000ff",
            'unicode': False,
            'main_size': "937, 813",
            'dotall': False,
            'paths': [],
            'paths_elements': HISTORY_SIZE,
            'file_mask_elements': HISTORY_SIZE,
            'main_pos': "919, 49",
            'txt_editor': "",
            'replace_elements': HISTORY_SIZE,
            'openoffice': False,
            'subFolders': True,
            'auto_encoding': "1",
            'encoding1': "UTF-8",
            'encoding2': "WINDOWS-1252",
            'encoding3': "Big5",
            'encoding4': "x-mac-cyrillic",
            'zipfiles': False,
            'backup_dir': "",
            'search': [],
            'search_elements': HISTORY_SIZE,
            'file_mask': [],
            'pdf': False,
            'find_color': "#ff0000",
            'exclude': [".git;.hg;.svn;node_modules;__pycache__;.venv;venv;.idea;.vs"],
            'exclude_elements': HISTORY_SIZE,
            'theme': "cobalt",          # id di un tema (theme.py) oppure system = come Windows
            'language': "en",           # codice (en, it, de, pt_BR...) oppure system = lingua di Windows
            'main_state': "",
            'cache_mb': 1024,           # cache (compressa ~4x) delle ricerche ripetute: 1 GB tiene ~4 GB di sorgenti
            'max_results': 100000,      # righe di risultati conservate (oltre: solo conteggio)
            'filter_days': 0,           # solo file modificati negli ultimi N giorni (0 = tutti)
            'filter_min_mb': 0,         # dimensione minima e massima dei file in MB (0 = nessun limite)
            'filter_max_mb': 0,
            'filter_gitignore': False,  # salta cio' che i file .gitignore escludono
            'filter_has': "",           # solo file che contengono anche questo testo (SrObjects/condition.py)
            'filter_lacks': "",         # ... e che non contengono questo
            'filter_text_icase': False, # i due testi: ignora maiuscole, espressioni regolari
            'filter_text_regex': False,
            'batch_rules': [],          # elenco di "Multiple replace" (gui/batchGui.py)
            'report_format': "xlsx",    # ultimo formato scelto in "Export results"
            'saved_searches': [],       # ricerche salvate (gui/savedGui.py)
            'processes': 0,             # processi di ricerca: 0 = automatico, 1 = disattivato
            'update_check': True,       # all'avvio controlla se c'e' una versione nuova (updater.py)
            'update_last_check': 0,     # ora dell'ultimo controllo riuscito (secondi)
            'update_skip': "",          # versione nuova da non segnalare piu' ("Skip this version")
            'undo_keep': 20,            # sostituzioni annullabili anche dopo la chiusura (SrObjects/replacelog.py), 0 = no
            'undo_max_mb': 1024,        # spazio massimo per i loro originali (l'ultima resta sempre)
            'replace_review': True,     # anteprima file per file prima di sostituire (gui/reviewGui.py)
        }
        self.load()
        self._migrate()

    def _migrate(self):
        """Aggiornamenti una tantum di settings.dat."""
        if int(self.settings.get('settings_version', 1) or 1) >= SETTINGS_VERSION:
            return
        for key, _ in HISTORY_LISTS:          # v2: cronologie da 100 voci
            self.settings['%s_elements' % key] = HISTORY_SIZE
        self.settings['settings_version'] = SETTINGS_VERSION
        try:
            self.save()
        except OSError:
            pass                              # cartella in sola lettura: si prosegue

    @property
    def path(self):
        return self.fname

    def keys(self):
        """Tutte le chiavi note: salvate + predefinite."""
        return sorted(set(self.defaults) | set(self.settings))

    def isDefault(self, k):
        return k not in self.settings

    def history(self, key):
        return list(self.get(key) or [])

    def historyLimit(self, key):
        try:
            return max(1, int(self.get('%s_elements' % key)))
        except (TypeError, ValueError):
            return HISTORY_SIZE

    def reset(self):
        """Torna ai valori predefiniti (le cronologie vengono svuotate)."""
        self.settings = {'settings_version': SETTINGS_VERSION}
        self.unused_lines = []
        self.save()

    @staticmethod
    def parse(path):
        """Legge un file nel formato di settings.dat -> dict. ValueError se non valido."""
        out = {}
        with open(path, 'r', encoding='utf-8-sig') as f:
            for n, line in enumerate(f, 1):
                line = line.strip()
                if not line or line[0] in '#;<':
                    continue
                if '=' not in line:
                    raise ValueError('line %d: missing "="' % n)
                key, val = line.split('=', 1)
                try:
                    out[key.strip()] = json.loads(val.strip())
                except ValueError as e:
                    raise ValueError('line %d (%s): %s' % (n, key.strip(), e))
        return out

    def importFrom(self, path):
        data = self.parse(path)
        self.settings = data
        self.settings['settings_version'] = SETTINGS_VERSION
        self.save()
        return len(data)

    def exportTo(self, path):
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            for k in sorted(self.settings):
                f.write('%s=%s\n' % (k, json.dumps(self.settings[k], ensure_ascii=False)))

    def name(self):
        return "Settings"

    def load(self):
        self.settings = {}
        self.unused_lines = []
        if not os.path.isfile(self.fname):
            return
        # utf-8-sig: tollera un eventuale BOM scritto da editor Windows
        with open(self.fname, 'r', encoding='utf-8-sig', errors='replace') as f:
            for line in f:
                line = line.strip()
                if line and line[0] not in '#;<' and '=' in line:
                    key, val = line.split('=', 1)
                    try:
                        self.settings[key.strip()] = json.loads(val.strip())
                    except ValueError:
                        self.unused_lines.append(line)
                elif line:
                    self.unused_lines.append(line)

    def get(self, k):
        if k in self.settings:
            return self.settings[k]
        return self.defaults.get(k, '')

    def set(self, k, val):
        self.settings[k] = val
        self.save()

    def setValues(self, dictionary):
        self.settings.update(dictionary)
        self.save()

    def save(self):
        # scrittura atomica: un crash non lascia mai settings.dat troncato
        tmp = self.fname + '.tmp'
        with self._lock:
            with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
                for k, val in self.settings.items():
                    f.write('%s=%s\n' % (k, json.dumps(val, ensure_ascii=False)))
                for line in self.unused_lines:
                    f.write('%s\n' % line)
            os.replace(tmp, self.fname)

    def version(self):
        return '3.4'

    def __getitem__(self, k):
        return self.get(k)

    def __setitem__(self, k, val):
        self.set(k, val)

    def __getattr__(self, k):
        if k.startswith('_'):
            raise AttributeError(k)
        return self.get(k)
