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
python setup_exe.py build_exe --build-exe="build/$NAME" bdist_appimage --dist-dir=build/appimage-out
mv build/appimage-out/*.AppImage "build/$NAME.AppImage"
chmod +x "build/$NAME.AppImage"
tar -C build -czf "build/$NAME.tar.gz" "$NAME"
echo "Creati build/$NAME.AppImage e build/$NAME.tar.gz"
