@echo off
rem Fa riconoscere a questo PC la firma "Gualino" di RegexReplace Pro.
rem Doppio clic (chiede i permessi di amministratore). Va fatto una volta per PC.
rem Il file Gualino.cer deve stare nella stessa cartella. Contiene solo la parte pubblica:
rem permette di verificare la firma, non di firmare.
rem Per toglierlo:  installa_certificato.bat /rimuovi
cd /d "%~dp0"
net session >nul 2>&1
if errorlevel 1 (
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -ArgumentList '%*' -Verb RunAs"
  exit /b
)
if /i "%~1"=="/rimuovi" (
  certutil -delstore Root E6E273649BF17AE1BA25262B606D7305A9E8515E
  certutil -delstore TrustedPublisher E6E273649BF17AE1BA25262B606D7305A9E8515E
  echo Certificato Gualino rimosso.
  pause
  exit /b
)
certutil -addstore -f Root Gualino.cer || goto :error
certutil -addstore -f TrustedPublisher Gualino.cer || goto :error
echo.
echo Fatto: questo PC ora riconosce i programmi firmati da Gualino.
pause
exit /b 0
:error
echo ERRORE: certificato non installato.
pause
exit /b 1
