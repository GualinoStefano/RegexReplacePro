@echo off
rem ======================================================================
rem  RegexReplace Pro - aggiorna il repository su GitHub
rem  Esegue in ordine: COMMIT, UPDATE (fetch), PULL/MERGE, PUSH.
rem  La prima volta il push apre il browser per l'accesso a GitHub:
rem  nessuna password viene scritta in questo file.
rem ======================================================================
setlocal
cd /d "%~dp0"

rem --- il tuo nome utente GitHub (cambialo qui se lo modifichi su GitHub) ---
set GITHUB_USER=GualinoStefano
set REPO=https://github.com/%GITHUB_USER%/RegexReplacePro.git
set BRANCH=master

where git >nul 2>&1 || (echo ERRORE: git non e' installato. & goto :fine)

if exist ".git\MERGE_HEAD" (
    echo C'e' un merge non finito: risolvi i conflitti nei file indicati da "git status",
    echo poi rilancia update.bat. Per annullare il merge: git merge --abort
    goto :fine
)

rem collega (o ricollega) il repository remoto
git remote get-url origin >nul 2>&1 && git remote set-url origin %REPO% || git remote add origin %REPO%
echo Repository: %REPO%
echo.

rem ---------------------------------------------------------------- COMMIT
echo [1/4] COMMIT - salvo le modifiche locali
git add -A
git diff --cached --quiet
if not errorlevel 1 (
    echo        nessuna modifica da salvare
    goto :update
)
git status --short
echo.
set MSG=
set /p MSG=Descrizione delle modifiche (Invio = data e ora): 
if "%MSG%"=="" set MSG=Aggiornamento del %date% %time:~0,5%
git commit -q -m "%MSG%" || (echo ERRORE nel commit. & goto :fine)
echo        commit fatto: %MSG%

:update
echo.
rem ---------------------------------------------------------------- UPDATE
echo [2/4] UPDATE - scarico le novita' da GitHub (fetch)
git fetch origin
if errorlevel 1 (
    echo ERRORE: GitHub non raggiungibile, accesso negato o repository
    echo "RegexReplacePro" non ancora creato su github.com/%GITHUB_USER%.
    goto :fine
)

echo.
rem ---------------------------------------------------------------- PULL / MERGE
echo [3/4] PULL / MERGE - unisco le novita' di GitHub alle tue
git rev-parse --verify -q origin/%BRANCH% >nul
if errorlevel 1 (
    echo        su GitHub non c'e' ancora niente: salto il merge
    goto :push
)
git merge --no-edit --allow-unrelated-histories origin/%BRANCH%
if errorlevel 1 (
    echo.
    echo CONFLITTO: le stesse righe sono cambiate sia qui sia su GitHub.
    echo Apri i file elencati qui sotto, scegli la versione giusta
    echo ^(togli i segni ^<^<^<^<^<^<^< ======= ^>^>^>^>^>^>^>^) e rilancia update.bat.
    echo Per annullare il merge: git merge --abort
    git status --short
    goto :fine
)

:push
echo.
rem ---------------------------------------------------------------- PUSH
echo [4/4] PUSH - invio tutto su GitHub
git push -u origin %BRANCH%
if errorlevel 1 (echo ERRORE nel push. & goto :fine)
echo.
echo FATTO: https://github.com/%GITHUB_USER%/RegexReplacePro

:fine
echo.
pause
