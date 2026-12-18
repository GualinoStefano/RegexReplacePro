; Programma di installazione per Windows (Inno Setup 6.7+). Si crea con build_installer.bat:
;   ISCC /DAppVersion=<versione> /DSrcDir=<cartella del programma compilato> installer\RegexReplacePro.iss
; Le immagini (installer\art) si rigenerano con tools\make_installer_art.py.

#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif
#ifndef SrcDir
  #define SrcDir "..\build\setup-src"
#endif
#define AppTitle "RegexReplace Pro"
#define AppExe "RegexReplacePro.exe"
; uguale ad APP_ID in sr.py: l'icona fissata sulla barra resta unita alla finestra aperta
#define AppUserModel "Gualino.RegexReplacePro"

[Setup]
; sempre lo stesso: una versione nuova aggiorna quella installata
AppId={{CCF87665-0E00-4037-B2DB-5DA229C666D4}
AppName={#AppTitle}
AppVersion={#AppVersion}
AppVerName={#AppTitle} {#AppVersion}
AppPublisher=Gualino
AppPublisherURL=http://www.gualino.com
AppCopyright=Copyright (C) Gualino
DefaultDirName={autopf}\{#AppTitle}
; aggiornando si passa alla cartella col nome nuovo (la vecchia viene disinstallata in PrepareToInstall)
UsePreviousAppDir=no
DisableProgramGroupPage=yes
DisableWelcomePage=no
; "solo per me" (senza password di amministratore) oppure "per tutti gli utenti"
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
UsedUserAreasWarning=no
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
WizardStyle=modern dynamic
WizardImageFile=art\wizard_202x386.png,art\wizard_269x515.png,art\wizard_336x643.png,art\wizard_430x824.png,art\wizard_534x1022.png
WizardSmallImageFile=art\small_58.png,art\small_77.png,art\small_97.png,art\small_124.png,art\small_159.png
WizardImageBackColor=$3a1c0f
SetupIconFile=..\images\app.ico
UninstallDisplayIcon={app}\{#AppExe}
UninstallDisplayName={#AppTitle}
VersionInfoVersion={#AppVersion}
VersionInfoProductName={#AppTitle}
VersionInfoDescription={#AppTitle} Setup
OutputDir=..\build
OutputBaseFilename=RegexReplacePro-{#AppVersion}-setup
Compression=lzma2/ultra64
SolidCompression=yes
LZMAUseSeparateProcess=yes
#ifdef Sign
; firma digitale del Setup e del disinstallatore (build_installer.bat: /Sgualino=... /DSign)
SignTool=gualino
SignedUninstaller=yes
#endif
CloseApplications=yes
RestartApplications=no
; scelta della lingua all'avvio, con l'inglese già selezionato
ShowLanguageDialog=yes
LanguageDetectionMethod=none

[Languages]
; inglese per primo: è la lingua proposta di default
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "ar"; MessagesFile: "compiler:Languages\Arabic.isl"
Name: "hy"; MessagesFile: "compiler:Languages\Armenian.isl"
Name: "ptbr"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
Name: "bg"; MessagesFile: "compiler:Languages\Bulgarian.isl"
Name: "ca"; MessagesFile: "compiler:Languages\Catalan.isl"
Name: "co"; MessagesFile: "compiler:Languages\Corsican.isl"
Name: "cs"; MessagesFile: "compiler:Languages\Czech.isl"
Name: "da"; MessagesFile: "compiler:Languages\Danish.isl"
Name: "nl"; MessagesFile: "compiler:Languages\Dutch.isl"
Name: "fi"; MessagesFile: "compiler:Languages\Finnish.isl"
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"
Name: "de"; MessagesFile: "compiler:Languages\German.isl"
Name: "he"; MessagesFile: "compiler:Languages\Hebrew.isl"
Name: "hu"; MessagesFile: "compiler:Languages\Hungarian.isl"
Name: "it"; MessagesFile: "compiler:Languages\Italian.isl"
Name: "ja"; MessagesFile: "compiler:Languages\Japanese.isl"
Name: "ko"; MessagesFile: "compiler:Languages\Korean.isl"
Name: "no"; MessagesFile: "compiler:Languages\Norwegian.isl"
Name: "pl"; MessagesFile: "compiler:Languages\Polish.isl"
Name: "pt"; MessagesFile: "compiler:Languages\Portuguese.isl"
Name: "ru"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "sk"; MessagesFile: "compiler:Languages\Slovak.isl"
Name: "sl"; MessagesFile: "compiler:Languages\Slovenian.isl"
Name: "es"; MessagesFile: "compiler:Languages\Spanish.isl"
Name: "sv"; MessagesFile: "compiler:Languages\Swedish.isl"
Name: "ta"; MessagesFile: "compiler:Languages\Tamil.isl"
Name: "th"; MessagesFile: "compiler:Languages\Thai.isl"
Name: "tr"; MessagesFile: "compiler:Languages\Turkish.isl"
Name: "uk"; MessagesFile: "compiler:Languages\Ukrainian.isl"

[CustomMessages]
; senza prefisso: inglese, usato anche se manca una traduzione
TaskbarHint=To pin %1 to the taskbar: start it, right-click its icon on the taskbar and choose "Pin to taskbar".
DeleteSettings=Do you also want to delete your settings and search history?
ar.TaskbarHint=لتثبيت %1 على شريط المهام: شغّله، ثم انقر بزر الماوس الأيمن على أيقونته في شريط المهام واختر "تثبيت على شريط المهام".
ar.DeleteSettings=هل تريد أيضًا حذف الإعدادات وسجل البحث؟
hy.TaskbarHint=%1-ը առաջադրանքների վահանակին ամրացնելու համար՝ գործարկեք այն, աջ սեղմեք դրա պատկերակի վրա վահանակում և ընտրեք «Ամրացնել առաջադրանքների վահանակին»։
hy.DeleteSettings=Ջնջե՞լ նաև կարգավորումները և որոնման պատմությունը։
ptbr.TaskbarHint=Para fixar o %1 na barra de tarefas: abra-o, clique com o botão direito no ícone dele na barra de tarefas e escolha "Fixar na barra de tarefas".
ptbr.DeleteSettings=Deseja excluir também as configurações e o histórico de pesquisas?
bg.TaskbarHint=За да закачите %1 към лентата на задачите: стартирайте го, щракнете с десния бутон върху иконата му в лентата и изберете „Закачи към лентата на задачите“.
bg.DeleteSettings=Да се изтрият ли и настройките и историята на търсенията?
ca.TaskbarHint=Per fixar %1 a la barra de tasques: obriu-lo, feu clic amb el botó dret a la seva icona a la barra de tasques i trieu "Fixa a la barra de tasques".
ca.DeleteSettings=Voleu suprimir també la configuració i l’historial de cerques?
co.TaskbarHint=Per appiccicà %1 à a barra di l’appiecazioni: lanciatelu, cliccate cù u buttone dirittu nant’à a so icona in a barra è sceglite "Appiccicà à a barra di l’appiecazioni".
co.DeleteSettings=Vulete dinò squassà e preferenze è a cronolugia di e ricerche?
cs.TaskbarHint=Připnutí %1 na hlavní panel: spusťte jej, klikněte pravým tlačítkem na jeho ikonu na hlavním panelu a zvolte „Připnout na hlavní panel“.
cs.DeleteSettings=Chcete odstranit také nastavení a historii hledání?
da.TaskbarHint=Sådan fastgør du %1 til proceslinjen: start programmet, højreklik på ikonet på proceslinjen, og vælg "Fastgør til proceslinje".
da.DeleteSettings=Vil du også slette indstillingerne og søgehistorikken?
nl.TaskbarHint=%1 vastmaken aan de taakbalk: start het programma, klik met de rechtermuisknop op het pictogram in de taakbalk en kies "Aan taakbalk vastmaken".
nl.DeleteSettings=Wilt u ook de instellingen en de zoekgeschiedenis verwijderen?
fi.TaskbarHint=Kiinnitä %1 tehtäväpalkkiin: käynnistä se, napsauta sen kuvaketta tehtäväpalkissa hiiren kakkospainikkeella ja valitse "Kiinnitä tehtäväpalkkiin".
fi.DeleteSettings=Haluatko poistaa myös asetukset ja hakuhistorian?
fr.TaskbarHint=Pour épingler %1 à la barre des tâches : lancez-le, faites un clic droit sur son icône dans la barre des tâches et choisissez « Épingler à la barre des tâches ».
fr.DeleteSettings=Voulez-vous aussi supprimer les paramètres et l’historique des recherches ?
de.TaskbarHint=So heften Sie %1 an die Taskleiste: Starten Sie das Programm, klicken Sie mit der rechten Maustaste auf sein Symbol in der Taskleiste und wählen Sie „An Taskleiste anheften“.
de.DeleteSettings=Sollen auch die Einstellungen und der Suchverlauf gelöscht werden?
he.TaskbarHint=כדי להצמיד את %1 לשורת המשימות: הפעילו אותו, לחצו לחיצה ימנית על הסמל שלו בשורת המשימות ובחרו "הצמד לשורת המשימות".
he.DeleteSettings=האם למחוק גם את ההגדרות ואת היסטוריית החיפושים?
hu.TaskbarHint=A(z) %1 rögzítése a tálcára: indítsa el, kattintson a jobb gombbal az ikonjára a tálcán, és válassza a „Rögzítés a tálcán” lehetőséget.
hu.DeleteSettings=A beállításokat és a keresési előzményeket is törölni szeretné?
it.TaskbarHint=Per fissare %1 sulla barra delle applicazioni: avvialo, fai clic con il tasto destro sulla sua icona nella barra e scegli "Aggiungi alla barra delle applicazioni".
it.DeleteSettings=Vuoi eliminare anche le impostazioni e la cronologia delle ricerche?
ja.TaskbarHint=%1 をタスク バーにピン留めするには: 起動してタスク バーのアイコンを右クリックし、「タスク バーにピン留めする」を選びます。
ja.DeleteSettings=設定と検索履歴も削除しますか?
ko.TaskbarHint=%1을(를) 작업 표시줄에 고정하려면: 프로그램을 실행하고 작업 표시줄의 아이콘을 마우스 오른쪽 단추로 클릭한 다음 "작업 표시줄에 고정"을 선택하세요.
ko.DeleteSettings=설정과 검색 기록도 삭제하시겠습니까?
no.TaskbarHint=Slik fester du %1 til oppgavelinjen: start programmet, høyreklikk på ikonet på oppgavelinjen og velg «Fest til oppgavelinjen».
no.DeleteSettings=Vil du også slette innstillingene og søkehistorikken?
pl.TaskbarHint=Aby przypiąć %1 do paska zadań: uruchom program, kliknij prawym przyciskiem jego ikonę na pasku zadań i wybierz „Przypnij do paska zadań”.
pl.DeleteSettings=Czy usunąć także ustawienia i historię wyszukiwania?
pt.TaskbarHint=Para afixar o %1 na barra de tarefas: inicie-o, clique com o botão direito no respetivo ícone na barra de tarefas e escolha "Afixar na barra de tarefas".
pt.DeleteSettings=Pretende eliminar também as definições e o histórico de pesquisas?
ru.TaskbarHint=Чтобы закрепить %1 на панели задач: запустите программу, щёлкните правой кнопкой мыши её значок на панели задач и выберите «Закрепить на панели задач».
ru.DeleteSettings=Удалить также настройки и историю поиска?
sk.TaskbarHint=Pripnutie %1 na panel úloh: spustite ho, kliknite pravým tlačidlom na jeho ikonu na paneli úloh a vyberte „Pripnúť na panel úloh“.
sk.DeleteSettings=Chcete odstrániť aj nastavenia a históriu hľadania?
sl.TaskbarHint=Če želite %1 pripeti v opravilno vrstico: zaženite program, z desno tipko miške kliknite njegovo ikono v opravilni vrstici in izberite »Pripni v opravilno vrstico«.
sl.DeleteSettings=Ali želite izbrisati tudi nastavitve in zgodovino iskanja?
es.TaskbarHint=Para anclar %1 a la barra de tareas: ábralo, haga clic con el botón derecho en su icono de la barra de tareas y elija "Anclar a la barra de tareas".
es.DeleteSettings=¿Desea eliminar también la configuración y el historial de búsquedas?
sv.TaskbarHint=Så fäster du %1 i aktivitetsfältet: starta programmet, högerklicka på dess ikon i aktivitetsfältet och välj "Fäst i aktivitetsfältet".
sv.DeleteSettings=Vill du även ta bort inställningarna och sökhistoriken?
ta.TaskbarHint=%1 ஐப் பணிப்பட்டியில் பொருத்த: அதைத் தொடங்கி, பணிப்பட்டியில் உள்ள அதன் ஐகானில் வலது கிளிக் செய்து "பணிப்பட்டியில் பொருத்து" என்பதைத் தேர்ந்தெடுக்கவும்.
ta.DeleteSettings=அமைப்புகளையும் தேடல் வரலாற்றையும் நீக்க வேண்டுமா?
th.TaskbarHint=หากต้องการปักหมุด %1 ไว้ที่แถบงาน: เปิดโปรแกรม คลิกขวาที่ไอคอนบนแถบงาน แล้วเลือก "ปักหมุดที่แถบงาน"
th.DeleteSettings=ต้องการลบการตั้งค่าและประวัติการค้นหาด้วยหรือไม่?
tr.TaskbarHint=%1 uygulamasını görev çubuğuna sabitlemek için: programı başlatın, görev çubuğundaki simgesine sağ tıklayın ve "Görev çubuğuna sabitle"yi seçin.
tr.DeleteSettings=Ayarlar ve arama geçmişi de silinsin mi?
uk.TaskbarHint=Щоб закріпити %1 на панелі завдань: запустіть програму, клацніть правою кнопкою миші її значок на панелі завдань і виберіть «Закріпити на панелі завдань».
uk.DeleteSettings=Видалити також налаштування та історію пошуку?

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[InstallDelete]
; aggiornando: via i moduli della versione precedente
Type: filesandordirs; Name: "{app}\lib"
; il programma si chiamava "Regex Discover And Replace": via il vecchio eseguibile e i vecchi collegamenti
Type: files; Name: "{app}\RegexDiscoverReplace.exe"
Type: files; Name: "{autoprograms}\Regex Discover And Replace.lnk"
Type: files; Name: "{autodesktop}\Regex Discover And Replace.lnk"

[Files]
Source: "{#SrcDir}\*"; DestDir: "{app}"; Excludes: "settings.dat"; Flags: ignoreversion recursesubdirs createallsubdirs
; segnaposto: il programma installato tiene le impostazioni nei dati dell'utente (apppaths.py)
Source: "installed.txt"; DestDir: "{app}"; Flags: ignoreversion

[UninstallDelete]
; per sicurezza: impostazioni scritte accanto al programma da versioni vecchie
Type: files; Name: "{app}\settings.dat"

[Icons]
Name: "{autoprograms}\{#AppTitle}"; Filename: "{app}\{#AppExe}"; AppUserModelID: "{#AppUserModel}"
Name: "{autodesktop}\{#AppTitle}"; Filename: "{app}\{#AppExe}"; AppUserModelID: "{#AppUserModel}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppTitle}}"; Flags: nowait postinstall skipifsilent

[Registry]
; voce "Cerca qui" del tasto destro di Esplora file (la crea il programma, se attivata): via disinstallando
Root: HKCU; Subkey: "Software\Classes\Directory\shell\RegexReplacePro"; Flags: uninsdeletekey dontcreatekey
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\RegexReplacePro"; Flags: uninsdeletekey dontcreatekey
Root: HKCU; Subkey: "Software\Classes\Drive\shell\RegexReplacePro"; Flags: uninsdeletekey dontcreatekey
; se la voce era attiva nella versione precedente, resta attiva (puntata al programma nuovo)
Root: HKCU; Subkey: "Software\Classes\Directory\shell\RegexReplacePro"; ValueType: string; ValueName: ""; ValueData: "Search here with {#AppTitle}"; Check: MenuWasOn
Root: HKCU; Subkey: "Software\Classes\Directory\shell\RegexReplacePro"; ValueType: string; ValueName: "Icon"; ValueData: "{app}\images\app.ico"; Check: MenuWasOn
Root: HKCU; Subkey: "Software\Classes\Directory\shell\RegexReplacePro\command"; ValueType: string; ValueName: ""; ValueData: """{app}\{#AppExe}"" ""%V"""; Check: MenuWasOn
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\RegexReplacePro"; ValueType: string; ValueName: ""; ValueData: "Search here with {#AppTitle}"; Check: MenuWasOn
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\RegexReplacePro"; ValueType: string; ValueName: "Icon"; ValueData: "{app}\images\app.ico"; Check: MenuWasOn
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\RegexReplacePro\command"; ValueType: string; ValueName: ""; ValueData: """{app}\{#AppExe}"" ""%V"""; Check: MenuWasOn
Root: HKCU; Subkey: "Software\Classes\Drive\shell\RegexReplacePro"; ValueType: string; ValueName: ""; ValueData: "Search here with {#AppTitle}"; Check: MenuWasOn
Root: HKCU; Subkey: "Software\Classes\Drive\shell\RegexReplacePro"; ValueType: string; ValueName: "Icon"; ValueData: "{app}\images\app.ico"; Check: MenuWasOn
Root: HKCU; Subkey: "Software\Classes\Drive\shell\RegexReplacePro\command"; ValueType: string; ValueName: ""; ValueData: """{app}\{#AppExe}"" ""%V"""; Check: MenuWasOn

[Code]
const
  UninstallKey = 'SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall';
  OldName = 'RegexDiscoverReplace';      // nome interno delle versioni precedenti
var
  MenuOn: Boolean;

function MenuWasOn: Boolean;
begin
  Result := MenuOn;
end;

// La voce del tasto destro col vecchio nome viene tolta; se c'era (o c'e' quella nuova) la si ricrea.
procedure TakeOverMenu;
var
  Places: TArrayOfString;
  I: Integer;
begin
  MenuOn := RegKeyExists(HKCU, 'Software\Classes\Directory\shell\RegexReplacePro\command') or
            RegKeyExists(HKCU, 'Software\Classes\Directory\shell\' + OldName + '\command');
  SetArrayLength(Places, 3);
  Places[0] := 'Directory\shell'; Places[1] := 'Directory\Background\shell'; Places[2] := 'Drive\shell';
  for I := 0 to 2 do
    RegDeleteKeyIncludingSubkeys(HKCU, 'Software\Classes\' + Places[I] + '\' + OldName);
end;

// Versione precedente installata in un'altra cartella (col vecchio nome): la si disinstalla in silenzio.
// Le impostazioni restano: il programma le sposta nella cartella nuova al primo avvio.
procedure RemovePreviousFolder;
var
  Root, Code: Integer;
  Dir: String;
begin
  if IsAdminInstallMode then Root := HKLM else Root := HKCU;
  if not RegQueryStringValue(Root, UninstallKey + '\{CCF87665-0E00-4037-B2DB-5DA229C666D4}_is1', 'InstallLocation', Dir) then
    Exit;
  Dir := RemoveBackslash(Dir);
  if (CompareText(Dir, RemoveBackslash(ExpandConstant('{app}'))) <> 0) and FileExists(Dir + '\unins000.exe') then
    Exec(Dir + '\unins000.exe', '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART', '', SW_HIDE, ewWaitUntilTerminated, Code);
end;

// Versioni installate con il vecchio .msi (stessa cartella): via prima di installare,
// altrimenti in Impostazioni > App comparirebbero due voci.
procedure RemoveOldMsi(Root: Integer);
var
  Keys: TArrayOfString;
  I, Code: Integer;
  Name: String;
  IsMsi: Cardinal;
begin
  if not RegGetSubkeyNames(Root, UninstallKey, Keys) then
    Exit;
  for I := 0 to GetArrayLength(Keys) - 1 do
    if RegQueryStringValue(Root, UninstallKey + '\' + Keys[I], 'DisplayName', Name) and
       ((Name = '{#AppTitle}') or (Name = 'Regex Discover And Replace')) and
       RegQueryDWordValue(Root, UninstallKey + '\' + Keys[I], 'WindowsInstaller', IsMsi) and (IsMsi = 1) then
      Exec(ExpandConstant('{sys}\msiexec.exe'), '/x ' + Keys[I] + ' /qn /norestart', '', SW_HIDE, ewWaitUntilTerminated, Code);
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
begin
  TakeOverMenu;
  if IsAdminInstallMode then
    RemoveOldMsi(HKLM);
  RemoveOldMsi(HKCU);
  RemovePreviousFolder;
  Result := '';
end;

procedure CurPageChanged(CurPageID: Integer);
var
  Delta: Integer;
begin
  if CurPageID = wpFinished then
  begin
    WizardForm.FinishedLabel.Caption := WizardForm.FinishedLabel.Caption + #13#10#13#10 +
      FmtMessage(CustomMessage('TaskbarHint'), ['{#AppTitle}']);
    Delta := WizardForm.AdjustLabelHeight(WizardForm.FinishedLabel);
    WizardForm.RunList.Top := WizardForm.RunList.Top + Delta + ScaleY(14);
  end;
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  Data: String;
begin
  if CurUninstallStep = usPostUninstall then
  begin
    Data := ExpandConstant('{userappdata}\RegexReplacePro');
    if DirExists(Data) and not UninstallSilent and
       (MsgBox(CustomMessage('DeleteSettings'), mbConfirmation, MB_YESNO or MB_DEFBUTTON2) = IDYES) then
    begin
      DelTree(Data, True, True, True);
      // originali dei file sostituiti (apppaths.HISTORY_DIR)
      DelTree(ExpandConstant('{localappdata}\RegexReplacePro'), True, True, True);
    end;
  end;
end;
