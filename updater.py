# -*- coding: utf-8 -*-
"""Controllo degli aggiornamenti: l'ultima Release pubblicata su GitHub.

Si legge soltanto https://api.github.com/repos/<repo>/releases/latest (nessun dato dell'utente,
solo il nome del programma e la versione nello User-Agent). Niente viene scaricato o installato:
se c'e' una versione nuova si apre la pagina della Release nel browser."""
import json
import re
import ssl
import time
import urllib.request

import version

REPO = 'GualinoStefano/RegexReplacePro'
API_URL = 'https://api.github.com/repos/%s/releases/latest' % REPO
RELEASES_URL = 'https://github.com/%s/releases/latest' % REPO
TIMEOUT = 8                       # secondi
CHECK_EVERY = 24 * 3600           # controllo automatico: al massimo una volta al giorno


class UpdateError(Exception):
    pass


def parse_version(text):
    """'v19.12.73' -> (19, 12, 73); None se non e' una versione."""
    m = re.match(r'^\s*v?(\d+(?:\.\d+)*)', str(text or ''))
    return tuple(int(p) for p in m.group(1).split('.')) if m else None


def is_newer(latest, current=None):
    a, b = parse_version(latest), parse_version(current or version.version)
    if a is None or b is None:
        return False
    n = max(len(a), len(b))
    return a + (0,) * (n - len(a)) > b + (0,) * (n - len(b))


def fetch_latest(url=API_URL, timeout=TIMEOUT):
    """Ultima Release -> {'version': '19.12.73', 'url': pagina della Release, 'notes': testo}.
    UpdateError se non si riesce a saperlo (niente rete, GitHub non risponde, risposta strana)."""
    req = urllib.request.Request(url, headers={
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'RegexReplacePro/%s' % version.version,
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ssl.create_default_context()) as r:
            data = json.loads(r.read(1024 * 1024).decode('utf-8'))
    except (OSError, ValueError) as e:            # URLError, timeout, SSL e JSON non valido
        raise UpdateError(str(getattr(e, 'reason', e)))
    tag = data.get('tag_name') if isinstance(data, dict) else None
    if not parse_version(tag) or data.get('draft') or data.get('prerelease'):
        raise UpdateError('no release')
    page = str(data.get('html_url') or '')
    if not page.startswith('https://github.com/%s/' % REPO):
        page = RELEASES_URL
    return {'version': str(tag).lstrip('vV'), 'url': page, 'notes': str(data.get('body') or '')}


def enabled(settings):
    return settings['update_check'] not in (False, 0, '0', 'false', 'False')


def due(settings, now=None):
    """Controllo automatico attivo e l'ultimo e' di almeno un giorno fa."""
    if not enabled(settings):
        return False
    try:
        last = float(settings['update_last_check'] or 0)
    except (TypeError, ValueError):
        last = 0
    now = time.time() if now is None else now
    return not (0 < now - last < CHECK_EVERY)
