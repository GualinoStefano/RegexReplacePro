@echo off
rem Crea il programma di installazione per Windows: build\RegexReplacePro-<versione>-setup.exe
rem Serve Inno Setup 6.7 o piu' recente:  winget install JRSoftware.InnoSetup
rem Compila in build\setup-src: build\exe.win-amd64-3.x (con le tue impostazioni) non viene toccata.
cd /d "%~dp0"
if not defined PY set PY=py -3.15
set ISCC=
for %%d in ("%LOCALAPPDATA%\Programs\Inno Setup 6" "%ProgramFiles(x86)%\Inno Setup 6" "%ProgramFiles%\Inno Setup 6") do if exist "%%~d\ISCC.exe" set ISCC="%%~d\ISCC.exe"
if not defined ISCC (
  echo Inno Setup non trovato: winget install JRSoftware.InnoSetup
  pause
  exit /b 1
)
%PY% -m pip install -r requirements.txt "cx_Freeze>=8.7"
if exist build\setup-src rmdir /s /q build\setup-src
%PY% setup_exe.py build_exe --build-exe=build\setup-src || goto :error
powershell -NoProfile -ExecutionPolicy Bypass -File tools\sign.ps1 build\setup-src\RegexReplacePro.exe build\setup-src\rdr.exe || goto :error
for /f %%v in ('%PY% -c "import version; print(version.version)"') do set VERSION=%%v
rem firma anche il Setup e il disinstallatore, se c'e' il certificato Gualino
set SIGN=
powershell -NoProfile -Command "if (Get-ChildItem Cert:\CurrentUser\My -CodeSigningCert | Where-Object { $_.Subject -like 'CN=Gualino*' -and $_.HasPrivateKey }) { exit 0 } else { exit 1 }" && set SIGN=/DSign
%ISCC% /Qp %SIGN% "/Sgualino=powershell -NoProfile -ExecutionPolicy Bypass -File $q%CD%\tools\sign.ps1$q $f" /DAppVersion=%VERSION% /DSrcDir="%CD%\build\setup-src" installer\RegexReplacePro.iss || goto :error
echo Creato build\RegexReplacePro-%VERSION%-setup.exe
pause
exit /b 0
:error
echo ERRORE
pause
exit /b 1
