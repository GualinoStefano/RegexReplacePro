# -*- coding: utf-8 -*-
"""Crea una cartella di file di esempio per provare l'app a mano.

Uso:   python tests\\make_samples.py
Crea (o ricrea) tests\\sample\\ con file in varie codifiche e archivi.
"""
import io
import os
import sys
import shutil
import tarfile
import zipfile

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sample')

FILES = {
    'italiano_utf8.txt': ('utf-8', 'La città è bella.\r\nPerché la città dorme?\r\n'),
    'italiano_bom.txt': ('utf-8-sig', 'Questo file ha il BOM: città, perché, più.\n'),
    'italiano_cp1252.txt': ('cp1252', 'Vecchio file Windows: città – prezzo 10 €\n'),
    'unicode_utf16.txt': ('utf-16', 'File UTF-16: città\n'),
    'russo_cp1251.txt': ('cp1251', 'Город и город: Привет, как дела?\n'),
    'giapponese_sjis.txt': ('shift_jis', 'citta: 日本語のテキストです。\n'),
    'sottocartella/codice.py': ('utf-8', '# città\nprint("città")\nx = 1\n'),
    'non_nella_maschera.log': ('utf-8', 'città (questo file ha estensione .log)\n'),
}


def main():
    shutil.rmtree(D, ignore_errors=True)
    for name, (enc, text) in FILES.items():
        path = os.path.join(D, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as f:
            f.write(text.encode(enc))
    with open(os.path.join(D, 'binario.dat'), 'wb') as f:
        f.write(b'citt\xc3\xa0\x00\x01\x02\x03')
    with zipfile.ZipFile(os.path.join(D, 'archivio.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('dentro/zip.txt', 'Nel zip: città\n'.encode('utf-8'))
    with tarfile.open(os.path.join(D, 'archivio.tar.gz'), 'w:gz') as t:
        data = 'Nel tar: città\n'.encode('utf-8')
        info = tarfile.TarInfo('dentro/tar.txt')
        info.size = len(data)
        t.addfile(info, io.BytesIO(data))
    # documenti Office / LibreOffice / PDF (opzioni "Office" e "PDF")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import docsamples
    docsamples.make_all(os.path.join(D, 'documenti'))
    print('Creata:', D)


if __name__ == '__main__':
    main()
