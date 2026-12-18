# -*- coding: utf-8 -*-
"""Test del controllo degli aggiornamenti (updater.py) e dell'avviso nella finestra.

Uso:   python tests\\test_updater.py            senza rete (un server locale finge GitHub)
       python tests\\test_updater.py --online   chiede davvero a GitHub l'ultima Release
Non scrive settings.dat.
"""
import http.server
import json
import os
import sys
import threading
import time

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
for _s in (sys.stdout, sys.stderr):
    if _s is not None and hasattr(_s, 'reconfigure'):
        _s.reconfigure(encoding='utf-8', errors='replace')

import updater  # noqa: E402
import version  # noqa: E402

OK = True


def check(name, cond, extra=''):
    global OK
    OK &= bool(cond)
    print(('  OK   ' if cond else '  FAIL ') + name + (('  ' + ascii(extra)) if extra and not cond else ''))


class _Fake(http.server.BaseHTTPRequestHandler):
    reply = {}

    def do_GET(self):
        body = json.dumps(_Fake.reply).encode()
        self.send_response(200 if _Fake.reply else 404)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def main():
    print('Versioni:')
    check('19.12.74 > 19.12.73', updater.is_newer('v19.12.74', '19.12.73'))
    check('19.13 > 19.12.99', updater.is_newer('19.13', '19.12.99'))
    check('20 > 19.12.73', updater.is_newer('v20', '19.12.73'))
    check('uguale: no', not updater.is_newer('v19.12.73', '19.12.73'))
    check('19.12.73.0 = 19.12.73', not updater.is_newer('19.12.73.0', '19.12.73'))
    check('piu\' vecchia: no', not updater.is_newer('v19.12.9', '19.12.73'))
    check('testo strano: no', not updater.is_newer('latest', '19.12.73'))

    print('Una volta al giorno:')
    now = 1_000_000_000
    check('mai controllato', updater.due({'update_check': True, 'update_last_check': 0}, now))
    check('un\'ora fa: no', not updater.due({'update_check': True, 'update_last_check': now - 3600}, now))
    check('due giorni fa', updater.due({'update_check': True, 'update_last_check': now - 2 * 86400}, now))
    check('spento: no', not updater.due({'update_check': False, 'update_last_check': 0}, now))

    print('Risposta di GitHub (server locale):')
    srv = http.server.HTTPServer(('127.0.0.1', 0), _Fake)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = 'http://127.0.0.1:%d/latest' % srv.server_port
    _Fake.reply = {'tag_name': 'v99.1.2', 'html_url': 'https://github.com/%s/releases/tag/v99.1.2' % updater.REPO,
                   'body': 'notes', 'draft': False, 'prerelease': False}
    info = updater.fetch_latest(url)
    check('versione letta', info['version'] == '99.1.2', info)
    check('pagina della Release', info['url'].endswith('/releases/tag/v99.1.2'), info)
    _Fake.reply = dict(_Fake.reply, html_url='https://evil.example/x')
    check('indirizzo estraneo -> pagina ufficiale', updater.fetch_latest(url)['url'] == updater.RELEASES_URL)
    _Fake.reply = {}
    try:
        updater.fetch_latest(url)
        check('errore 404 segnalato', False)
    except updater.UpdateError:
        check('errore 404 segnalato', True)
    srv.shutdown()
    try:
        updater.fetch_latest('http://127.0.0.1:9/', timeout=2)
        check('niente rete segnalato', False)
    except updater.UpdateError:
        check('niente rete segnalato', True)

    print('Avviso nella finestra:')
    from PySide6 import QtCore, QtWidgets
    import Modules
    S = Modules.Settings
    S.save = lambda: None
    S.settings.update({'update_skip': '', 'update_last_check': 0})
    from SrObjects import replacelog
    replacelog.BASE = os.path.join(APP, 'tests', 'no_history')      # mai la cronologia vera
    import sr
    import i18n
    i18n.load('en')
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    w = sr.MainWindow()
    shown = []

    def answer(button_text):
        def tick():
            box = getattr(w, '_update_box', None)
            if box is None:
                QtCore.QTimer.singleShot(20, tick)
                return
            shown.append(box.text())
            for b in box.buttons():
                if b.text() == button_text:
                    b.click()
        QtCore.QTimer.singleShot(20, tick)
    newer = {'version': '99.0.0', 'url': updater.RELEASES_URL, 'notes': ''}
    answer('Skip this version')
    w._updates_checked(newer, None, False)
    check('avviso mostrato', shown and '99.0.0' in shown[-1] and version.version in shown[-1], shown)
    check('ora salvata', S['update_last_check'] > 0)
    check('versione saltata', S['update_skip'] == '99.0.0')
    n = len(shown)
    w._updates_checked(newer, None, False)
    check('versione saltata: niente avviso automatico', len(shown) == n)
    same = dict(newer, version=version.version)
    w._updates_checked(same, None, False)
    check('stessa versione: niente avviso', len(shown) == n)
    w.deleteLater()

    if '--online' in sys.argv:
        print('GitHub vero:')
        try:
            info = updater.fetch_latest()
            print('  ultima Release: %s  %s' % (info['version'], info['url']))
            check('risposta valida', updater.parse_version(info['version']) is not None)
        except updater.UpdateError as e:
            check('GitHub raggiungibile', False, str(e))
    print('\nTUTTO OK' if OK else '\nCI SONO ERRORI')
    return 0 if OK else 1


if __name__ == '__main__':
    rc = main()
    sys.stdout.flush()
    os._exit(rc)
