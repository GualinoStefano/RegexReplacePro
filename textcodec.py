# -*- coding: utf-8 -*-
"""Decodifica/codifica dei contenuti dei file, UTF-8 first.

Strategia (veloce e senza perdita di dati):
  1. BOM (UTF-8 / UTF-16 / UTF-32) -> codifica certa
  2. UTF-8 strict -> il caso piu' comune, costa pochissimo
  3. rilevamento automatico (cchardet se installato, altrimenti
     charset_normalizer) su un campione, oppure la lista di codifiche
     configurata nelle Settings
  4. fallback finale latin-1: non fallisce mai ed e' reversibile byte per
     byte, quindi una sostituzione non corrompe mai il file.
"""
import codecs
import zlib

try:  # molto veloce (C), opzionale
    import cchardet as _cchardet
except ImportError:
    _cchardet = None

_cn = False          # charset_normalizer: caricato alla prima rilevazione (all'avvio costava ~0,1 s)


def _normalizer():
    global _cn
    if _cn is False:
        try:
            import charset_normalizer as _cn
        except ImportError:
            _cn = None
    return _cn

SAMPLE_SIZE = 64 * 1024
NEAR_CHAOS = 0.1   # candidate di charset_normalizer considerate "a pari merito"
BINARY_PROBE = 8 * 1024

_BOMS = (
    (codecs.BOM_UTF32_LE, 'utf-32'),
    (codecs.BOM_UTF32_BE, 'utf-32'),
    (codecs.BOM_UTF8, 'utf-8-sig'),
    (codecs.BOM_UTF16_LE, 'utf-16'),
    (codecs.BOM_UTF16_BE, 'utf-16'),
)


def bom_encoding(data):
    for bom, enc in _BOMS:
        if data.startswith(bom):
            return enc
    return None


def is_binary(data):
    """Euristica: un NUL nei primi KB (senza BOM UTF-16/32) = file binario."""
    if bom_encoding(data):
        return False
    return b'\x00' in data[:BINARY_PROBE]


def _norm(enc):
    try:
        return codecs.lookup(enc).name
    except (LookupError, TypeError):
        return None


# codifiche a 8 bit in alfabeto latino: statisticamente quasi indistinguibili
_LATIN_8BIT = {_norm(e) for e in (
    'cp1250', 'cp1252', 'cp1254', 'cp1257', 'cp1258', 'latin_1', 'iso8859_2', 'iso8859_3',
    'iso8859_4', 'iso8859_9', 'iso8859_10', 'iso8859_13', 'iso8859_14', 'iso8859_15',
    'iso8859_16', 'mac_roman', 'mac_latin2', 'mac_iceland', 'mac_turkish', 'mac_croatian',
    'mac_romanian', 'cp437', 'cp850', 'cp852', 'cp858', 'cp860', 'cp863', 'cp865')} - {None}


# mai usate per dei file veri (UTF-16 senza BOM compreso: un a capo contiene un NUL, quindi risulta
# binario), ma charset_normalizer le propone per i testi brevissimi: 'perch\xe9 uno' diventava urdu
_UNLIKELY = {_norm(e) for e in ('cp1006', 'cp1125', 'ptcp154', 'utf_16_le', 'utf_16_be')} - {None}


def detect(sample, preferred=()):
    """Restituisce il nome della codifica rilevata, o None.

    Con charset_normalizer, tra le candidate quasi a pari merito (chaos entro
    NEAR_CHAOS dalla migliore, frequente sui testi brevi) vincono:
      1. le codifiche 'preferred', cioe' quelle configurate nelle Settings;
      2. altrimenti quella linguisticamente piu' coerente (es. un breve testo
         Big5 risulta cp949 per un soffio, ma con coerenza zero).
    """
    if _cchardet is not None:
        res = _cchardet.detect(sample)
        return res.get('encoding') if res else None
    if _normalizer() is not None:
        matches = [m for m in _cn.from_bytes(sample) if _norm(m.encoding) not in _UNLIKELY]
        if not matches:
            return None
        best_chaos = min(m.chaos for m in matches)
        near = [m for m in matches if m.chaos <= best_chaos + NEAR_CHAOS]
        near_norm = {_norm(m.encoding): m.encoding for m in near}
        for p in preferred:
            hit = near_norm.get(_norm(p)) if p else None
            if hit:
                return hit
        return max(near, key=lambda m: (m.coherence, -m.chaos)).encoding
    return None


def _try(data, enc):
    try:
        return data.decode(enc)
    except (UnicodeDecodeError, LookupError):
        return None


def decode_bytes(data, auto=True, candidates=()):
    """bytes -> (testo, codifica). Non perde mai dati."""
    if not data:
        return '', 'utf-8'

    enc = bom_encoding(data)
    if enc:
        text = _try(data, enc)
        if text is not None:
            return text, enc

    text = _try(data, 'utf-8')
    if text is not None:
        return text, 'utf-8'

    tried = {'utf-8'}
    if auto:
        preferred = tuple(candidates) + ('cp1252',)
        enc = detect(data[:SAMPLE_SIZE], preferred)
        if enc and _norm(enc) in _LATIN_8BIT:
            # tra le codifiche latine a 8 bit il rilevamento statistico e'
            # inaffidabile: vince quella configurata, se decodifica senza errori
            for p in preferred:
                if p and _norm(p) in _LATIN_8BIT:
                    text = _try(data, p)
                    if text is not None:
                        return text, p
        if enc and enc.lower() not in tried:
            tried.add(enc.lower())
            text = _try(data, enc)
            if text is not None:
                return text, enc

    for enc in candidates:
        if enc and enc.lower() not in tried:
            tried.add(enc.lower())
            text = _try(data, enc)
            if text is not None:
                return text, enc

    return data.decode('latin-1'), 'latin-1'


def encode_text(text, encoding):
    """testo -> bytes nella codifica originale (BOM incluso per utf-8-sig/16/32)."""
    return text.encode(encoding)


def text_signature(text):
    """Impronta di un testo, per riconoscere un file ancora uguale a come e' stato scritto."""
    return zlib.crc32(text.encode('utf-8', 'surrogatepass'))
