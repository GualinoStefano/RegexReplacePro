#!/usr/bin/env bash
# Compila la versione Linux. Da lanciare SU Linux:  bash build_linux.sh
# Serve Python 3.10-3.14 con il modulo venv (Debian/Ubuntu: sudo apt install python3-venv libfuse2).
# Risultato in build/:
#   RegexReplacePro-<versione>-linux-<cpu>.AppImage   un solo file: chmod +x e doppio clic
#   RegexReplacePro-<versione>-linux-<cpu>.tar.gz     cartella, si avvia con ./RegexReplacePro
# Le impostazioni vanno in ~/.config/RegexReplacePro.
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-python3}
"$PY" -m venv build/venv-linux
. build/venv-linux/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt "cx_Freeze>=8.7"
VERSION=$(python -c "import version; print(version.version)")
NAME="RegexReplacePro-$VERSION-linux-$(uname -m)"
rm -rf "build/$NAME" build/appimage-out
if ! python setup_exe.py build_exe --build-exe="build/$NAME" bdist_appimage --dist-dir=build/appimage-out; then
    # Le versioni recenti di appimagetool rifiutano l'AppDir di cx_Freeze (AppRun con permessi 0500,
    # icona .DirIcon come collegamento rotto): si sistemano e si crea l'AppImage a mano.
    APPDIR="build/bdist.linux-$(uname -m)/AppDir"
    TOOL=$(ls "$HOME"/.local/bin/appimagetool-*.AppImage 2>/dev/null | head -n 1)
    if [ ! -d "$APPDIR" ] || [ -z "$TOOL" ]; then
        echo "Creazione dell'AppImage non riuscita" >&2
        exit 1
    fi
    chmod -R a+rX "$APPDIR"
    chmod a+rx "$APPDIR/AppRun"
    mkdir -p "$APPDIR/share/icons"
    cp images/app.png "$APPDIR/share/icons/app.png"
    rm -f "$APPDIR/.DirIcon"
    cp images/app.png "$APPDIR/.DirIcon"
    mkdir -p build/appimage-out
    ARCH=$(uname -m) "$TOOL" "$APPDIR" "build/appimage-out/$NAME.AppImage"
fi
mv build/appimage-out/*.AppImage "build/$NAME.AppImage"
chmod +x "build/$NAME.AppImage"
tar -C build -czf "build/$NAME.tar.gz" "$NAME"
echo "Creati build/$NAME.AppImage e build/$NAME.tar.gz"
