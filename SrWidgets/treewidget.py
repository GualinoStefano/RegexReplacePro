# -*- coding: utf-8 -*-
"""Vista dei risultati: file (spuntabili) -> righe con il match evidenziato."""
import os
import shutil
import subprocess
import sys
from contextlib import contextmanager

from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import Qt

import Modules
import docreader
import globals
import theme
from i18n import tr
from SrObjects import report

KIND_ROLE = Qt.UserRole + 2      # 'file' | 'match' | 'more' | 'error'
PAYLOAD_ROLE = Qt.UserRole + 3   # file: dict risultato, match: tupla
FILE_ROLE = Qt.UserRole + 4      # match: dict del file a cui appartiene
_F_NONE = Qt.NoItemFlags
_F_BASE = Qt.ItemIsEnabled | Qt.ItemIsSelectable
_F_CHECK = _F_BASE | Qt.ItemIsUserCheckable
# righe di match: "mai figli" -> la vista non chiede hasChildren/rowCount per ognuna
_F_LEAF = _F_CHECK | Qt.ItemNeverHasChildren
_NO_INDEX = QtCore.QModelIndex()
# Righe di match aperte automaticamente. Ogni aggiunta di risultati fa ridisporre
# tutta la lista (~30 us per riga visibile, chiesta al modello Python): DURANTE la
# ricerca se ne aprono poche (lista reattiva), a ricerca finita si aprono le altre
# in un colpo solo. Oltre il limite i file restano chiusi (si aprono col clic).
STREAM_EXPAND_ROWS = 3000
AUTO_EXPAND_ROWS = 10000
# file elencati al massimo nella lista: con piu' righe di file Qt ricalcola la
# disposizione di tutte (chiedendole al modello Python) a ogni aggiunta e la
# finestra si blocca. Oltre questo numero, e per i file soltanto contati (oltre
# il tetto dei risultati), i file vengono contati e finiscono nell'esportazione.
MAX_LISTED_FILES = 10000


# ---------------------------------------------------------------- editor esterno
def resolve_editor(path):
    """Trova l'eseguibile dell'editor anche se spostato tra 'Program Files (x86)'
    e 'Program Files' (es. Notepad++ 32 -> 64 bit) o se e' nel PATH."""
    path = (path or '').strip().strip('"')
    if not path:
        return None
    if sys.platform == 'darwin' and path.rstrip('/').endswith('.app') and os.path.isdir(path):
        return path.rstrip('/')          # sul Mac i programmi sono cartelle .app
    norm = os.path.normpath(path)
    candidates = [path]
    pf86 = os.environ.get('ProgramFiles(x86)', r'C:\Program Files (x86)')
    pf = os.environ.get('ProgramW6432') or os.environ.get('ProgramFiles', r'C:\Program Files')
    low = norm.lower()
    if low.startswith(pf86.lower()):
        candidates.append(pf + norm[len(pf86):])
    elif low.startswith(pf.lower()):
        candidates.append(pf86 + norm[len(pf):])
    candidates.append(shutil.which(os.path.basename(norm)) or '')
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    return None


def open_with_system(parent, filename):
    try:
        if sys.platform == "win32":
            os.startfile(filename)
        else:
            subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", filename])
    except OSError as e:
        QtWidgets.QMessageBox.warning(parent, tr('Error'), tr('Cannot open:\n%s\n\n%s') % (filename, e))


def default_text_editor():
    """L'editor di testo predefinito del sistema (Windows: il programma che apre i .txt).
    Si usa quello dei .txt e non il programma associato al file: aprire cosi' un .php, .js o .bat
    lo eseguirebbe. None su Mac e Linux, dove ci pensa il sistema (open -t / xdg-open)."""
    if sys.platform != 'win32':
        return None
    try:
        import ctypes
        from ctypes import wintypes
        query = ctypes.windll.shlwapi.AssocQueryStringW
        query.argtypes = [ctypes.c_uint, ctypes.c_int, wintypes.LPCWSTR, wintypes.LPCWSTR,
                          wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
        size = wintypes.DWORD(1024)
        buf = ctypes.create_unicode_buffer(1024)
        # ASSOCF_INIT_IGNOREUNKNOWN, ASSOCSTR_EXECUTABLE
        if query(0x400, 2, '.txt', 'open', buf, ctypes.byref(size)) == 0:
            exe = buf.value
            # le app dello Store (WindowsApps) non si avviano dal loro percorso
            if os.path.isfile(exe) and '\\windowsapps\\' not in exe.lower():
                return exe
    except (OSError, AttributeError, ValueError):
        pass
    return os.path.join(os.environ.get('SystemRoot', r'C:\Windows'), 'System32', 'notepad.exe')


def _launch_editor(editor, fname, lineno):
    if editor is None:          # Mac / Linux: editor di testo predefinito
        args = ['open', '-t', fname] if sys.platform == 'darwin' else ['xdg-open', fname]
    else:
        args = ['open', '-a', editor, fname] if editor.endswith('.app') else [editor, fname]
        if lineno and os.path.basename(editor).lower().startswith('notepad++'):
            args.insert(1, '-n%s' % lineno)  # direttamente alla riga del match
    subprocess.Popen(args)


def open_in_editor(parent, fname, start=None, end=None, sub='', lineno=None):
    """Apre il file nell'editor esterno impostato o, se non c'e', nell'editor di testo predefinito
    del sistema; quello interno solo se nessuno dei due si avvia.
    Archivi e documenti Office/PDF si aprono con il loro programma (Word, Excel,
    lettore PDF...): un editor di testo li rovinerebbe salvandoli."""
    if globals.ARCHIVE_RE.match(fname) or docreader.kind(fname):
        open_with_system(parent, fname)
        return
    configured = Modules.Settings['txt_editor']
    if configured:
        editor = resolve_editor(configured)
        err = 'file not found'
        if editor:
            if os.path.normcase(editor) != os.path.normcase(os.path.normpath(configured)):
                Modules.Settings['txt_editor'] = editor.replace('\\', '/')  # percorso aggiornato
            try:
                _launch_editor(editor, fname, lineno)
                return
            except OSError as e:
                err = str(e)
        QtWidgets.QMessageBox.warning(
            parent, tr('External editor'),
            tr("Cannot start the configured editor:\n%s\n(%s)\n\n"
            "Opening the built-in editor. You can fix the path in Settings.") % (configured, err))
    else:
        try:
            _launch_editor(default_text_editor(), fname, lineno)
            return
        except OSError:
            pass
    from gui import notepadGui
    notepad = notepadGui.Notepad(parent, fname, start if start is not None else '', end, sub)
    notepad.setModal(True)
    notepad.show()


# ---------------------------------------------------------------- modello / filtro
class ResultsModel(QtCore.QAbstractItemModel):
    """Modello leggero: legge direttamente dalle liste Python dei risultati.

    Nessun QStandardItem e nessuna conversione di dati Python in QVariant per
    riga (era il costo principale: 4 s su 50.000 risultati). L'internalId
    dell'indice codifica il livello: 0 = file, n > 0 = riga del file n-1.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.files = []      # dict risultato del motore
        # spunte: un bool per file; se solo una parte dei match e' esclusa, r['skip'] e'
        # l'insieme degli indici da lasciare come sono (-1 = la riga "altri N non mostrati")
        self.checked = []

    # struttura
    def index(self, row, column=0, parent=_NO_INDEX):
        # chiamata decine di migliaia di volte a ogni ridisposizione della lista: va veloce
        if column or row < 0:
            return QtCore.QModelIndex()
        if parent.isValid():
            if parent.internalId() == 0:
                frow = parent.row()
                r = self.files[frow]
                if row < len(r['matches']) + (1 if r['more'] else 0):
                    return self.createIndex(row, 0, frow + 1)
            return QtCore.QModelIndex()
        if row < len(self.files):
            return self.createIndex(row, 0, 0)
        return QtCore.QModelIndex()

    def parent(self, index=QtCore.QModelIndex()):
        if not index.isValid():
            return QtCore.QModelIndex()
        fid = index.internalId()
        if fid == 0:
            return QtCore.QModelIndex()
        return self.createIndex(fid - 1, 0, 0)

    def _child_count(self, frow):
        r = self.files[frow]
        return len(r['matches']) + (1 if r['more'] else 0)

    def rowCount(self, parent=QtCore.QModelIndex()):
        if not parent.isValid():
            return len(self.files)
        if parent.internalId() == 0:
            return self._child_count(parent.row())
        return 0

    def columnCount(self, parent=QtCore.QModelIndex()):
        return 1

    def hasChildren(self, parent=_NO_INDEX):
        if parent.internalId():
            return False                      # riga di match
        if not parent.isValid():
            return bool(self.files)
        r = self.files[parent.row()]
        return bool(r['matches']) or bool(r['more'])

    # accesso Python diretto (usato da vista e delegate, senza passare da QVariant)
    def node(self, index):
        """-> (kind, file_dict, match_tuple|None)"""
        if not index.isValid():
            return None, None, None
        fid = index.internalId()
        if fid == 0:
            r = self.files[index.row()]
            return ('error' if r.get('error') else 'file'), r, None
        r = self.files[fid - 1]
        row = index.row()
        if row < len(r['matches']):
            return 'match', r, r['matches'][row]
        return 'more', r, None

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None
        if role == Qt.CheckStateRole and index.internalId():
            return self._child_state(index.internalId() - 1, index.row())
        kind, r, m = self.node(index)
        if role == Qt.DisplayRole:   # usato solo dal filtro e per la copia
            if kind == 'match':
                return '%s: %s%s%s' % (m[0], m[2], m[3], m[4])
            if kind == 'more':
                return tr('… %s more matches not shown') % r['more']
            if kind == 'error':
                return '%s %s' % (r['path'], r['error'])
            return r['path'] + ((' > ' + r['sub']) if r['sub'] else '')
        if role == KIND_ROLE:
            return kind
        if role == Qt.CheckStateRole and kind == 'file':
            if not self.checked[index.row()]:
                return Qt.Unchecked
            return Qt.PartiallyChecked if r.get('skip') else Qt.Checked
        return None

    def flags(self, index):
        # flag precalcolati: in PySide6 l'operatore | sugli enum Qt costa molto
        if index.internalId():
            return _F_LEAF                    # riga di match (il caso piu' frequente)
        if not index.isValid():
            return _F_NONE
        if not self.files[index.row()].get('error'):
            return _F_CHECK
        return _F_BASE

    def setData(self, index, value, role=Qt.EditRole):
        if role != Qt.CheckStateRole or not index.isValid():
            return False
        on = Qt.CheckState(value) == Qt.Checked
        fid = index.internalId()
        if fid:
            self.setChildrenChecked(fid - 1, (index.row(),), on)
        else:
            self.setFileChecked(index.row(), on)
        return True

    # spunte
    def _child_state(self, frow, row):
        r = self.files[frow]
        key = row if row < len(r['matches']) else -1
        return Qt.Checked if self.checked[frow] and key not in (r.get('skip') or ()) else Qt.Unchecked

    def _checks_changed(self, frow):
        top = self.index(frow)
        self.dataChanged.emit(top, top, [Qt.CheckStateRole])
        n = self._child_count(frow)
        if n:
            self.dataChanged.emit(self.index(0, 0, top), self.index(n - 1, 0, top), [Qt.CheckStateRole])

    def setFileChecked(self, frow, on):
        self.checked[frow] = on
        self.files[frow]['skip'] = None
        self._checks_changed(frow)

    def setChildrenChecked(self, frow, rows, on):
        r = self.files[frow]
        n = len(r['matches'])
        keys = {row if row < n else -1 for row in rows}
        everything = set(range(n)) | ({-1} if r['more'] else set())
        skip = set(r.get('skip') or ()) if self.checked[frow] else set(everything)
        skip = skip - keys if on else skip | keys
        self.checked[frow] = skip != everything
        r['skip'] = skip if skip and skip != everything else None
        self._checks_changed(frow)

    # modifiche
    def clear(self):
        self.beginResetModel()
        self.files = []
        self.checked = []
        self.endResetModel()

    def append(self, results):
        if not results:
            return
        first = len(self.files)
        self.beginInsertRows(QtCore.QModelIndex(), first, first + len(results) - 1)
        self.files.extend(results)
        self.checked.extend([True] * len(results))
        self.endInsertRows()

    def sortByPath(self):
        """Ordina i file per percorso (i processi worker li restituiscono in ordine sparso)."""
        if len(self.files) < 2:
            return
        order = sorted(range(len(self.files)),
                       key=lambda i: (os.path.normcase(self.files[i]['path']), self.files[i]['sub']))
        if order == list(range(len(self.files))):
            return
        # reset (non layoutChanged): con 100.000+ righe la vista si azzera in un colpo
        # invece di ricalcolare riga per riga lo stato di apertura
        self.beginResetModel()
        self.files = [self.files[i] for i in order]
        self.checked = [self.checked[i] for i in order]
        self.endResetModel()

    def replaceMatches(self, frow, count, matches, skip):
        """Nuovi match di un file gia' in elenco (modificato nell'editor della lista)."""
        r = self.files[frow]
        top = self.index(frow)
        old = self._child_count(frow)
        more = max(0, count - len(matches))
        new = len(matches) + (1 if more else 0)
        if new > old:
            self.beginInsertRows(top, old, new - 1)
        elif new < old:
            self.beginRemoveRows(top, new, old - 1)
        r['count'], r['matches'], r['more'], r['skip'] = count, matches, more, skip or None
        r.pop('after', None)       # ora i match descrivono il file com'e'
        r.pop('after_sig', None)
        if new > old:
            self.endInsertRows()
        elif new < old:
            self.endRemoveRows()
        self.dataChanged.emit(top, top)
        if new:
            self.dataChanged.emit(self.index(0, 0, top), self.index(new - 1, 0, top))

    def setAllChecked(self, value):
        if not self.files:
            return
        self.checked = [value] * len(self.files)
        for r in self.files:
            if r.get('skip'):
                r['skip'] = None
        self.dataChanged.emit(self.index(0), self.index(len(self.files) - 1), [Qt.CheckStateRole])


class _Filter(QtCore.QSortFilterProxyModel):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setRecursiveFilteringEnabled(True)
        self.setAutoAcceptChildRows(True)   # filtrando per nome file restano visibili i suoi match
        self.setFilterCaseSensitivity(Qt.CaseInsensitive)


class SrTreeWidget(QtWidgets.QTreeView):
    """Albero dei risultati."""

    currentMatchChanged = QtCore.Signal(object, object)   # (file dict, match tuple | None)

    _restyling = False             # vedi restyling()

    def __init__(self, parent):
        super().__init__(parent)
        # percorsi e codice si leggono da sinistra anche con arabo, persiano, ebraico
        self.setLayoutDirection(Qt.LeftToRight)
        self.mainWindow = parent
        self.setHeaderHidden(True)
        self.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.setSelectionMode(QtWidgets.QAbstractItemView.ExtendedSelection)
        self.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.setUniformRowHeights(True)
        self.setExpandsOnDoubleClick(False)
        self.setAnimated(False)
        self.setIndentation(18)

        self.source = ResultsModel(self)
        self.proxy = _Filter(self)
        self.proxy.setSourceModel(self.source)
        self._filtering = False
        self.setModel(self.source)   # il filtro si inserisce solo quando serve
        self.delegate = ResultDelegate(self)
        self.setItemDelegate(self.delegate)

        self.file_count = 0
        self.match_count = 0
        self.expanded_rows = 0
        self.collapsed_files = 0
        self.overflow = []         # file trovati ma non elencati (solo contati)
        self._auto = None          # riga scelta dal programma, non dall'utente: (file, match)

        self.doubleClicked.connect(self._double_clicked)
        self._connect_selection()
        self.setContextMenuPolicy(Qt.CustomContextMenu)
        self.customContextMenuRequested.connect(self._context_menu)

    def _connect_selection(self):
        self.selectionModel().currentChanged.connect(self._current_changed)

    @contextmanager
    def restyling(self):
        """Durante il cambio di tema Qt farebbe ricalcolare tutte le righe (centinaia di ms con
        molti risultati), ma i temi cambiano solo i colori: le altezze restano valide."""
        self._restyling = True
        try:
            yield
        finally:
            self._restyling = False
            self.viewport().update()

    def doItemsLayout(self):
        if not self._restyling:
            super().doItemsLayout()

    def node(self, index):
        """Indice della vista (con o senza filtro) -> (kind, file, match)."""
        if self._filtering and index.isValid():
            index = self.proxy.mapToSource(index)
        return self.source.node(index)

    def updateMatches(self, r, count, matches, start, old_end, new_end):
        """I match di un file salvato dall'editor: aggiorna righe e totali. Le spunte tolte restano
        sui match fuori dal tratto modificato, e dentro se sono ancora tanti quanti prima."""
        frow = next((i for i, f in enumerate(self.source.files) if f is r), None)
        if frow is None:
            return
        old, shift = r['matches'], new_end - old_end
        skip = set(r.get('skip') or ())
        keep = skip & {-1}
        if skip - {-1}:
            where = {old[i][5]: i for i in range(len(old))}
            inside_old = [i for i in range(len(old)) if start <= old[i][5] <= old_end]
            inside_new = [i for i in range(len(matches)) if start <= matches[i][5] <= new_end]
            pairs = dict(zip(inside_new, inside_old)) if len(inside_new) == len(inside_old) else {}
            for i in range(len(matches)):
                p = matches[i][5]
                j = where.get(p) if p < start else where.get(p - shift) if p > new_end else pairs.get(i)
                if j in skip:
                    keep.add(i)
        if count <= len(matches):
            keep.discard(-1)
        self.match_count += count - r['count']
        self.file_count += bool(count) - bool(r['count'])
        self.source.replaceMatches(frow, count, matches, keep)
        self._current_changed(self.currentIndex(), None)

    # ------------------------------------------------------------ dati
    def clear(self):
        self.source.clear()
        self.file_count = 0
        self.match_count = 0
        self.overflow = []         # file trovati ma non elencati (solo contati)
        self.expanded_rows = 0
        self.collapsed_files = 0
        self._auto = None
        self.currentMatchChanged.emit(None, None)

    def addItems(self, data, clear=False):
        if clear:
            self.clear()
        if data:
            self.addResults(data)

    def addResults(self, results):
        if not results:
            return
        first = len(self.source.files)
        listed = []
        room = MAX_LISTED_FILES - first
        for r in results:
            if not r.get('error'):
                self.file_count += 1
                self.match_count += r['count']
                if not r['matches'] or room <= 0:
                    # file soltanto contato (oltre il tetto) o lista gia' piena: non elencato
                    self.overflow.append(r)
                    continue
            elif room <= 0:
                self.overflow.append(r)
                continue
            listed.append(r)
            room -= 1
        if not listed:
            return
        # con una ridisposizione gia' in programma, setExpanded si limita a segnarsi
        # il file (niente ricalcolo della lista a ogni chiamata): una sola alla fine
        self.scheduleDelayedItemsLayout()
        self.source.append(listed)
        if not self._filtering:
            # espande i nuovi file finche' le righe visibili restano poche
            idx = self.source.index
            count = self.source._child_count
            for row in range(first, len(self.source.files)):
                n = count(row)
                if not n:
                    continue          # file solo contato: niente da aprire (setExpanded costa ~1 ms)
                if self.expanded_rows + n <= STREAM_EXPAND_ROWS:
                    self.expanded_rows += n
                    self.setExpanded(idx(row), True)
                else:
                    self.collapsed_files += 1
        if not self.currentIndex().isValid():
            self.selectFirstMatch()
            self._auto = self.node(self.currentIndex())[1:]

    def _finish_at(self, cur, keep):
        """A ricerca finita: in cima, sul primo risultato. Se pero' l'utente ha gia' scelto una riga,
        o la sta modificando (keep), si resta li'."""
        if keep or self._auto is None or cur[1] is not self._auto[0] or cur[2] != self._auto[1]:
            self._reselect(cur)
            return
        self.selectFirstMatch()
        self.scrollToTop()
        if self.currentIndex().isValid():
            self.scrollTo(self.currentIndex())     # di solito si vede gia' e non si muove nulla

    def finishResults(self, keep=False):
        """A ricerca finita: apre i file rimasti chiusi fino a AUTO_EXPAND_ROWS righe
        (una sola ridisposizione)."""
        if self._filtering or not self.collapsed_files or self.expanded_rows >= AUTO_EXPAND_ROWS:
            return
        cur = self.node(self.currentIndex())
        self._expand_limited()
        self._finish_at(cur, keep)

    def layoutNow(self):
        """Esegue subito la ridisposizione in sospeso (per misurarne il costo)."""
        self.executeDelayedItemsLayout()

    def sortResults(self, keep=False):
        cur = self.node(self.currentIndex())
        self.source.sortByPath()
        if self._filtering:
            self.proxy.invalidate()
        self._expand_limited()   # aperti i primi file in ordine alfabetico
        self._finish_at(cur, keep)

    def setFilterText(self, text):
        text = text.strip()
        cur = self.node(self.currentIndex())
        if text:
            self.proxy.setFilterFixedString(text)
            if not self._filtering:
                self._filtering = True
                self.setModel(self.proxy)
                self._connect_selection()
        elif self._filtering:
            self._filtering = False
            self.setModel(self.source)
            self._connect_selection()
            self.proxy.setFilterFixedString('')
        self._expand_limited()
        self._reselect(cur)

    def _expand_limited(self):
        """Espande i file visibili fino a AUTO_EXPAND_ROWS righe di match.

        Si chiama dopo un reset del modello o un cambio di filtro, quando la vista
        e' gia' tutta chiusa: si aprono solo i primi file con righe, entro il budget
        (con 100.000+ righe ogni setExpanded costa circa 1 ms)."""
        rows = 0
        collapsed = 0
        p = self.model()
        self.scheduleDelayedItemsLayout()     # setExpanded economico: una ridisposizione sola
        if not self._filtering:
            count = self.source._child_count
            idx = self.source.index
            n_files = len(self.source.files)
            row = 0
            while row < n_files:
                n = count(row)
                if rows + n > AUTO_EXPAND_ROWS:
                    break
                rows += n
                if n:
                    self.setExpanded(idx(row), True)
                row += 1
            collapsed = sum(1 for k in range(row, n_files) if count(k))
        else:
            for r in range(p.rowCount()):
                parent = p.index(r, 0)
                n = p.rowCount(parent)
                if not n:
                    continue
                if rows + n <= AUTO_EXPAND_ROWS:
                    rows += n
                    self.setExpanded(parent, True)
                else:
                    collapsed += 1
        self.expanded_rows = rows
        self.collapsed_files = collapsed

    def _reselect(self, cur):
        """Riseleziona la stessa riga dopo ordinamento/filtro, senza scorrere tutta la lista."""
        kind, r, m = cur
        if r is None:
            return
        row = next((i for i, f in enumerate(self.source.files) if f is r), -1)
        if row < 0:
            return
        idx = self.source.index(row)
        if kind == 'match' and m is not None:
            matches = r['matches']
            j = next((k for k in range(len(matches)) if matches[k] == m), -1)
            if j >= 0:
                idx = self.source.index(j, 0, idx)
        if self._filtering:
            idx = self.proxy.mapFromSource(idx)
            if not idx.isValid():
                return
        self.setExpanded(idx.parent(), True) if idx.parent().isValid() else None
        self.setCurrentIndex(idx)
        self.scrollTo(idx)

    # ------------------------------------------------------------ selezione / navigazione
    def selectFirstMatch(self):
        p = self.model()
        for r in range(p.rowCount()):
            parent = p.index(r, 0)
            if p.rowCount(parent):
                child = p.index(0, 0, parent)
                if self.node(child)[0] == 'match':
                    self.setExpanded(parent, True)
                    self.setCurrentIndex(child)
                    return

    def nextMatch(self, step=1):
        """Match dopo (1) o prima (-1) della riga corrente, in tondo. Si parte da li' senza
        percorrere tutto l'elenco (con 27.000 righe costava mezzo secondo a ogni F3)."""
        p = self.model()
        files = p.rowCount()
        if not files:
            return
        cur = self.currentIndex()
        if not cur.isValid():
            top, row = (0, 0) if step > 0 else (files - 1, None)
        elif cur.parent().isValid():
            top, row = cur.parent().row(), cur.row() + step
        else:                                # dal file: il suo primo match, o l'ultimo del precedente
            top, row = cur.row(), 0 if step > 0 else -1
        for _ in range(files + 1):
            parent = p.index(top, 0)
            count = p.rowCount(parent)
            if row is None:
                row = 0 if step > 0 else count - 1
            while 0 <= row < count:
                target = p.index(row, 0, parent)
                if self.node(target)[0] == 'match':
                    self.setExpanded(parent, True)
                    self.setCurrentIndex(target)
                    self.scrollTo(target)
                    return
                row += step
            top, row = (top + step) % files, None

    def _current_changed(self, cur, _prev):
        kind, r, m = self.node(cur)
        if kind == 'match':
            self.currentMatchChanged.emit(r, m)
        elif kind == 'file':
            self.currentMatchChanged.emit(r, r['matches'][0] if r['matches'] else None)
        elif kind == 'more':
            self.currentMatchChanged.emit(r, None)
        elif kind == 'error':
            self.currentMatchChanged.emit(r, None)
        else:
            self.currentMatchChanged.emit(None, None)

    def checkedFiles(self):
        """Percorsi (unici, in ordine) dei file spuntati; per gli archivi l'archivio."""
        return self.selection()[0]

    def selection(self):
        """Cio' che e' spuntato -> (percorsi, scelta, match, parziale).
        scelta: {(percorso, membro dell'archivio): (indici esclusi, risultato)}, per SrCore.selection
        parziale: in almeno un file sono spuntati solo alcuni match"""
        files, plan, count = [], {}, 0
        for r, ok in zip(self.source.files, self.source.checked):
            if not ok or r.get('error') or not r['count']:
                continue
            skip = frozenset(r.get('skip') or ())
            plan[(r['path'], r['sub'])] = (skip, r)
            files.append(r['path'])
            count += r['count'] - len(skip - {-1}) - (r['more'] if -1 in skip else 0)
        return list(dict.fromkeys(files)), plan, count, any(skip for skip, _ in plan.values())

    def hasUnchecked(self):
        return any(not r.get('error') and (not ok or r.get('skip'))
                   for r, ok in zip(self.source.files, self.source.checked))

    def setSelectedChecked(self, on=None):
        """Spunta (o no) le righe selezionate; None = il contrario della riga corrente."""
        rows, tops = {}, []
        for i in self.selectionModel().selectedRows():
            i = self.proxy.mapToSource(i) if self._filtering else i
            if i.internalId():
                rows.setdefault(i.internalId() - 1, []).append(i.row())
            elif not self.source.files[i.row()].get('error'):
                tops.append(i.row())
        if on is None:
            on = self.currentIndex().data(Qt.CheckStateRole) != Qt.Checked
        for frow in tops:
            self.source.setFileChecked(frow, on)
        for frow, children in rows.items():
            if frow not in tops:             # file e righe insieme: conta il file
                self.source.setChildrenChecked(frow, children, on)

    def setAllChecked(self, checked):
        self.source.setAllChecked(bool(checked))
        self.viewport().update()

    # ------------------------------------------------------------ azioni
    def _double_clicked(self, index):
        kind, r, m = self.node(index)
        if kind == 'match':
            open_in_editor(self, r['path'], m[5], m[6], r['sub'], lineno=m[0])
        elif kind == 'file':
            self.setExpanded(index, not self.isExpanded(index))
        elif kind == 'more':
            open_in_editor(self, r['path'], sub=r['sub'])

    def openCurrent(self):
        idx = self.currentIndex()
        kind, r, m = self.node(idx)
        if kind == 'match':
            self._double_clicked(idx)
        elif r is not None:
            open_in_editor(self, r['path'], sub=r['sub'])

    def _selected_nodes(self):
        return [self.node(i) for i in self.selectionModel().selectedRows()]

    def action_copy_file_path(self):
        paths = []
        for kind, r, m in self._selected_nodes():
            if r and r['path'] not in paths:
                paths.append(r['path'])
        if paths:
            QtWidgets.QApplication.clipboard().setText('\n'.join(paths))

    def action_copy_resuls_to_clipboard(self):
        lines = []
        for kind, r, m in self._selected_nodes():
            if kind == 'match':
                lines.append(report.match_line(r, m))
            elif kind in ('file', 'error'):
                lines.append(r['path'])
        QtWidgets.QApplication.clipboard().setText('\n'.join(lines))

    def mousePressEvent(self, e):
        self._auto = None                    # da qui in poi la posizione la decide l'utente
        super().mousePressEvent(e)

    def keyPressEvent(self, e):
        if e.matches(QtGui.QKeySequence.Copy):
            self.action_copy_resuls_to_clipboard()
            return
        if e.key() in (Qt.Key_Return, Qt.Key_Enter):
            self.openCurrent()
            return
        if e.key() == Qt.Key_Space and self.selectionModel().hasSelection():
            self.setSelectedChecked()
            return
        super().keyPressEvent(e)

    def _context_menu(self, pos):
        menu = QtWidgets.QMenu(self)
        menu.addAction(tr('Open in editor'), self.openCurrent)
        menu.addSeparator()
        menu.addAction(tr('Copy lines'), self.action_copy_resuls_to_clipboard)
        menu.addAction(tr('Copy file path'), self.action_copy_file_path)
        menu.addSeparator()
        menu.addAction(tr('Check selected'), lambda: self.setSelectedChecked(True))
        menu.addAction(tr('Uncheck selected'), lambda: self.setSelectedChecked(False))
        menu.addAction(tr('Check all'), lambda: self.setAllChecked(True))
        menu.addAction(tr('Uncheck all'), lambda: self.setAllChecked(False))
        menu.addSeparator()
        menu.addAction(tr('Expand all'), self.expandAll)
        menu.addAction(tr('Collapse all'), self.collapseAll)
        menu.exec(self.viewport().mapToGlobal(pos))

    def allResults(self):
        for r in self.source.files:
            if r['count'] or r.get('error'):     # 0: i match sono spariti modificando il file
                yield ('error' if r.get('error') else 'file'), r
        for r in self.overflow:
            yield ('error' if r.get('error') else 'counted'), r


# ---------------------------------------------------------------- disegno
class ResultDelegate(QtWidgets.QStyledItemDelegate):
    """Disegna le righe senza HTML: piu' veloce e con colori sempre leggibili,
    anche quando la riga e' selezionata."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.mono = QtGui.QFontDatabase.systemFont(QtGui.QFontDatabase.FixedFont)
        self._num_w = None
        self._size = None

    def sizeHint(self, option, index):
        if self._size is None:
            h = max(QtGui.QFontMetrics(option.font).height(), QtGui.QFontMetrics(self.mono).height())
            self._size = QtCore.QSize(200, h + 8)
        return self._size

    def paint(self, painter, option, index):
        opt = QtWidgets.QStyleOptionViewItem(option)
        self.initStyleOption(opt, index)
        widget = opt.widget
        style = widget.style() if widget else QtWidgets.QApplication.style()
        kind, r, m = self.parent().node(index)   # dati Python diretti, niente QVariant
        opt.text = ''
        style.drawControl(QtWidgets.QStyle.CE_ItemViewItem, opt, painter, widget)

        rect = style.subElementRect(QtWidgets.QStyle.SE_ItemViewItemText, opt, widget).adjusted(4, 0, -6, 0)
        selected = bool(opt.state & QtWidgets.QStyle.State_Selected)
        text_c = theme.color('select_text' if selected else 'text')
        muted = theme.color('muted')
        if kind == 'match' and opt.checkState == Qt.Unchecked:
            text_c = muted                # non verra' sostituita
        painter.save()
        painter.setLayoutDirection(Qt.LeftToRight)   # come la lista, non come l'applicazione
        painter.setClipRect(rect)
        if kind == 'file':
            self._paint_file(painter, rect, opt.font, r, text_c, muted)
        elif kind == 'match':
            self._paint_match(painter, rect, opt.font, m, text_c, muted)
        elif kind == 'error':
            painter.setPen(theme.color('error'))
            painter.setFont(opt.font)
            painter.drawText(rect, Qt.AlignVCenter | Qt.AlignLeft,
                             QtGui.QFontMetrics(opt.font).elidedText(
                                 '\u26a0  %s  \u2014  %s' % (r['path'], r['error']), Qt.ElideMiddle, rect.width()))
        else:
            f = QtGui.QFont(opt.font)
            f.setItalic(True)
            painter.setFont(f)
            painter.setPen(muted)
            painter.drawText(rect, Qt.AlignVCenter | Qt.AlignLeft,
                             tr('… %s more matches not shown') % r['more'])
        painter.restore()

    def _paint_file(self, painter, rect, font, r, text_c, muted):
        bold = QtGui.QFont(font)
        bold.setBold(True)
        fm_b, fm = QtGui.QFontMetrics(bold), QtGui.QFontMetrics(font)
        # badge con il numero di match, a destra
        badge = '%s' % r['count']
        info = r['encoding'] or ''
        bw = fm.horizontalAdvance(badge) + 14
        bh = fm.height() + 2
        right = rect.right()
        brect = QtCore.QRect(right - bw, rect.center().y() - bh // 2, bw, bh)
        painter.setRenderHint(QtGui.QPainter.Antialiasing)
        painter.setPen(Qt.NoPen)
        painter.setBrush(theme.color('badge'))
        painter.drawRoundedRect(brect, bh / 2, bh / 2)
        painter.setPen(text_c)
        painter.setFont(font)
        painter.drawText(brect, Qt.AlignCenter, badge)
        right = brect.left() - 8
        if info:
            iw = fm.horizontalAdvance(info)
            painter.setPen(muted)
            painter.drawText(QtCore.QRect(right - iw, rect.top(), iw, rect.height()), Qt.AlignVCenter, info)
            right -= iw + 12

        name = os.path.basename(r['path'])
        folder = os.path.dirname(r['path'])
        x = rect.left()
        avail = right - x
        painter.setFont(bold)
        painter.setPen(text_c)
        name_txt = fm_b.elidedText(name, Qt.ElideMiddle, max(avail, 0))
        painter.drawText(QtCore.QRect(x, rect.top(), avail, rect.height()), Qt.AlignVCenter, name_txt)
        x += fm_b.horizontalAdvance(name_txt) + 8
        painter.setFont(font)
        if r['sub']:
            sub = '\u203a ' + r['sub']
            painter.setPen(theme.color('accent'))
            sub_txt = fm.elidedText(sub, Qt.ElideMiddle, max(right - x, 0))
            painter.drawText(QtCore.QRect(x, rect.top(), right - x, rect.height()), Qt.AlignVCenter, sub_txt)
            x += fm.horizontalAdvance(sub_txt) + 8
        if right - x > 30:
            painter.setPen(muted)
            painter.drawText(QtCore.QRect(x, rect.top(), right - x, rect.height()), Qt.AlignVCenter,
                             fm.elidedText(folder, Qt.ElideLeft, right - x))

    def _paint_match(self, painter, rect, font, m, text_c, muted):
        lineno, col, pre, mt, post = m[0], m[1], m[2], m[3], m[4]
        mono = QtGui.QFont(self.mono)
        mono.setPointSizeF(max(font.pointSizeF(), 9))
        fm = QtGui.QFontMetrics(mono)
        num_w = fm.horizontalAdvance('000000')
        painter.setFont(mono)
        painter.setPen(muted)
        painter.drawText(QtCore.QRect(rect.left(), rect.top(), num_w, rect.height()),
                         Qt.AlignVCenter | Qt.AlignRight, str(lineno))
        x = rect.left() + num_w + 12
        avail = rect.right() - x
        if avail <= 0:
            return
        mt_disp = mt if mt else ' '
        mw = fm.horizontalAdvance(mt_disp)
        # il match deve essere sempre visibile: il testo prima viene accorciato a sinistra
        pre_txt = fm.elidedText(pre, Qt.ElideLeft, max(int(avail * 0.45), avail - mw - 40, 0)) if pre else ''
        pw = fm.horizontalAdvance(pre_txt)
        y, h = rect.top(), rect.height()
        painter.setPen(text_c)
        painter.drawText(QtCore.QRect(x, y, pw + 2, h), Qt.AlignVCenter, pre_txt)
        x += pw
        # match: sfondo ambra arrotondato (leggibile anche sulla riga selezionata)
        box = QtCore.QRect(x - 1, y + 3, min(mw + 2, rect.right() - x + 1), h - 6)
        painter.setRenderHint(QtGui.QPainter.Antialiasing)
        painter.setPen(Qt.NoPen)
        painter.setBrush(theme.color('match_bg'))
        painter.drawRoundedRect(box, 3, 3)
        painter.setPen(theme.color('match_text'))
        painter.drawText(QtCore.QRect(x, y, mw + 2, h), Qt.AlignVCenter, mt_disp)
        x += mw
        if x < rect.right():
            painter.setPen(text_c)
            painter.drawText(QtCore.QRect(x, y, rect.right() - x, h), Qt.AlignVCenter,
                             fm.elidedText(post, Qt.ElideRight, rect.right() - x))
