#!/usr/bin/env bash
# Compila la versione Mac. Da lanciare SU un Mac:  bash build_mac.sh
# Serve Python 3.10-3.14 (https://www.python.org/downloads/macos/).
# Risultato in build/:
#   RegexReplacePro-<versione>-mac-<cpu>.dmg   si apre e si trascina l'app in Applicazioni
#   RegexReplacePro-<versione>-mac-<cpu>.zip   il .app compresso
# Non e' firmato: al primo avvio tasto destro > Apri (o Impostazioni > Privacy e sicurezza > Apri comunque).
# Le impostazioni vanno in ~/Library/Application Support/RegexReplacePro.
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-python3}
"$PY" -m venv build/venv-mac
. build/venv-mac/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt "cx_Freeze>=8.7"
VERSION=$(python -c "import version; print(version.version)")
APP="RegexReplace Pro.app"
BASE="build/RegexReplacePro-$VERSION-mac-$(uname -m)"
rm -rf "build/$APP" build/*.dmg
python setup_exe.py bdist_dmg
mv build/*.dmg "$BASE.dmg"
rm -f "$BASE.zip"
ditto -c -k --sequesterRsrc --keepParent "build/$APP" "$BASE.zip"
echo "Creati $BASE.dmg e $BASE.zip"
