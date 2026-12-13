@echo off
rem Crea l'eseguibile in build\exe.win-amd64-3.x\
rem Usa Python 3.15 normale ("py -3.15"). NON la variante 3.15t (senza GIL):
rem PySide6 non esiste ancora per quella variante.
rem Per usare un altro Python:  set PY=C:\Python313_64\python.exe  prima di lanciare.
cd /d "%~dp0"
if not defined PY set PY=py -3.15
%PY% -m ensurepip --upgrade
%PY% -m pip install --upgrade pip
%PY% -m pip install -r requirements.txt "cx_Freeze>=8.7"
%PY% setup_exe.py build || goto :end
rem firma digitale (tools\sign.ps1): senza il certificato Gualino viene saltata
for /d %%d in (build\exe.win-amd64-*) do powershell -NoProfile -ExecutionPolicy Bypass -File tools\sign.ps1 "%%d\RegexReplacePro.exe" "%%d\rdr.exe"
:end
pause
