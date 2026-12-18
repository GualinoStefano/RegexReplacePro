# RegexReplace Pro: lietotāja rokasgrāmata

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · **Latviešu** · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Šajā rokasgrāmatā soli pa solim izskaidrots, kā lietot programmu. Pogas un izvēlnes ir nosauktas tā, kā programma tās
rāda šajā valodā. Funkciju sarakstu, lejupielādes un kompilēšanu no pirmkoda skatiet failā [README](../README.md).

## Saturs

1. [Instalēšana un palaišana](#s1)
2. [Galvenais logs](#s2)
3. [Pirmā meklēšana](#s3)
4. [Meklēšanas opcijas](#s4)
5. [Failu izvēle](#s5)
6. [Rezultātu lasīšana](#s6)
7. [Aizstāšana](#s7)
8. [Atsaukšana un rezerves kopijas](#s8)
9. [Regulārās izteiksmes](#s9)
10. [Vairākas aizstāšanas reizē](#s10)
11. [Failu rediģēšana](#s11)
12. [Saglabātās meklēšanas un vēsture](#s12)
13. [Rezultātu eksportēšana](#s13)
14. [Iestatījumi](#s14)
15. [Komandrinda](#s15)
16. [Īsinājumtaustiņi](#s16)
17. [Jautājumi un problēmas](#s17)

---

<a name="s1"></a>

## 1. Instalēšana un palaišana

Lejupielādējiet savai sistēmai paredzēto failu no lapas
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, instalētājs** (`…-setup.exe`): palaidiet to, izvēlieties valodu un to, vai instalēt tikai sev (bez
  administratora paroles) vai visiem lietotājiem. Varat pievienot ikonu darbvirsmā.
- **Windows, pārnēsājamā versija** (`…-windows-x64.zip`): izpakojiet to jebkur, pat USB zibatmiņā, un palaidiet
  `RegexReplacePro.exe`. Iestatījumi tiek glabāti failā `settings.dat` blakus programmai.
- **Linux**: padariet failu `.AppImage` izpildāmu (`chmod +x`) un veiciet uz tā dubultklikšķi.
- **macOS**: atveriet `.dmg` un ievelciet lietotni mapē *Lietotnes*. Pirmajā reizē noklikšķiniet ar labo pogu un
  izvēlieties *Atvērt*.

Operētājsistēmā Windows programma ir parakstīta ar personisku sertifikātu, tāpēc Windows var ziņot par *nezināmu
izdevēju*. Ja parādās SmartScreen, noklikšķiniet uz *Papildinformācija → Tomēr palaist*.

Programmas valodu jebkurā laikā var mainīt izvēlnē *Skats → Valoda*.

**Meklēšana no failu pārlūka (Windows).** Sadaļā *Rīki → Iestatījumi → Vispārīgi* atzīmējiet
*Explorer izvēlne*. Pēc tam varat ar labo pogu noklikšķināt uz jebkuras mapes un izvēlēties
*Meklēt šeit ar RegexReplace Pro*.

**Atjauninājumi.** Programma paziņo, kad iznāk jauna versija: skatiet [14. nodaļu](#s14).

<a name="s2"></a>

## 2. Galvenais logs

![Galvenais logs](screenshots/main.png)

No augšas uz leju:

| Daļa | Kam tā paredzēta |
|---|---|
| **Atrast** | Meklējamais teksts vai regulārā izteiksme. |
| **Aizstāt** | Aizstājējteksts. Atstājiet tukšu, lai dzēstu atrasto. |
| **Mapē** | Mape, kurā meklē. Ierakstiet to, izvēlieties ar *Pārlūkot* vai ievelciet mapi no failu pārlūka. |
| **Faili** | Failu maskas: kuros failos meklēt, piem., `*.py;*.js`. Tukšs nozīmē visus failus. |
| **Izslēgt** | Izlaižamās mapes, piem., `.git;node_modules`. |
| Opciju pogas | *Ignorēt reģistru*, *Vesels vārds*, *Regex*, *Punkts = viss*, *Apakšmapes*, *Arhīvi*, *Office*, *PDF* (skatiet [4. nodaļu](#s4)). |
| **Meklēt**, **Aizstāt visu**, **Aizstāt atzīmētajos** | Trīs galvenās komandas. |
| Rezultātu saraksts (pa kreisi) | Katrs atrastais fails un zem tā atrastās rindas. |
| **Filtrēt rezultātus** | Lauks virs saraksta, kas paslēpj jums neinteresējošos rezultātus. |
| Priekšskatījums (pa labi) | Atlasītais fails ar rindu numuriem un izceltām atbilstībām. |
| Statusa josla (apakšā) | Progress, pagājušais laiks, failu un atbilstību skaits, poga *Apturēt*. |

Blakus laukiem ir mazas pogas:

- **pulkstenis**: pēdējās šajā laukā ierakstītās vērtības;
- **zvaigzne**: *Saglabātās meklēšanas* ([12. nodaļa](#s12));
- **.\*?**: *Regex palīgs* ([9. nodaļa](#s9));
- **A→B**: *Vairākas aizstāšanas* ([10. nodaļa](#s10));
- **Filtri**: tikai noteikta datuma vai izmēra faili ([5. nodaļa](#s5)).

Velkot līniju starp rezultātiem un priekšskatījumu, varat mainīt to izmēru. **F4** paslēpj vai parāda priekšskatījumu
(*Skats → Priekšskatījuma panelis*).

<a name="s3"></a>

## 3. Pirmā meklēšana

1. Laukā **Atrast** ierakstiet meklējamo vārdu, piem., `TODO`.
2. Laukā **Mapē** izvēlieties sava projekta mapi.
3. Laukā **Faili** ierakstiet `*.txt` (vai atstājiet tukšu, lai meklētu visos failos).
4. Nospiediet **Enter** vai noklikšķiniet uz **Meklēt**.

Rezultāti parādās jau meklēšanas laikā. **Esc** (vai *Apturēt*) to aptur. Noklikšķiniet uz rindas pa kreisi, un
priekšskatījums pa labi to parādīs failā; **F3** un **Shift+F3** pāriet uz nākamo un iepriekšējo atbilstību.

*Meklēt* nekad neko nemaina: varat meklēt tik reižu, cik vēlaties, bez riska.

<a name="s4"></a>

## 4. Meklēšanas opcijas

| Opcija | Nozīme |
|---|---|
| **Ignorēt reģistru** | `Vārds`, `vārds` un `VĀRDS` ir vienādi. |
| **Vesels vārds** | Atrod `cat`, bet ne `category`. Tikai vienkārša teksta meklēšanā; regulārā izteiksmē izmantojiet `\b`. |
| **Regex** | *Atrast* ir regulārā izteiksme (Python sintakse), nevis vienkāršs teksts. |
| **Punkts = viss** | Ar *Regex* punkts `.` atbilst arī rindas beigām, tāpēc atbilstība var aptvert vairākas rindas. |
| **Apakšmapes** | Meklē arī mapēs, kas atrodas izvēlētajā mapē. |
| **Arhīvi** | Meklē arī failos `.zip`, `.tar`, `.tar.gz`, `.tgz` un `.tar.bz2` un var tajos aizstāt. |
| **Office** | Meklē arī Word, Excel, PowerPoint un LibreOffice dokumentos. **Tikai meklēšana.** |
| **PDF** | Meklē arī PDF failos. **Tikai meklēšana.** |

*Office* un *PDF* dokumentos meklē pat tad, ja tie nav failu maskā, taču tie **nekad netiek mainīti**:
aizstāšana tos izlaiž, un programma par to paziņo.

<a name="s5"></a>

## 5. Failu izvēle

**Failu maskas** (*Faili*). Viens vai vairāki šabloni, atdalīti ar `;`, tiek attiecināti uz faila nosaukumu:

| Maska | Faili, kuros meklē |
|---|---|
| *(tukšs)* | visi faili |
| `*.py` | Python faili |
| `*.html;*.css;*.js` | tīmekļa lapas, stili un skripti |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` ir viena rakstzīme) |

**Izslēgt.** Izlaižamo mapju nosaukumi, atdalīti ar `;`, atļauti `*` un `?`. Pēc noklusējuma tiek izlaistas `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` un `.vs`.

Poga **Filtri**:

- **Mainīti pēdējās (dienās)**: tikai jauni faili;
- **Mazākais lielums / Lielākais lielums**: tikai noteikta izmēra faili;
- **Izlaist to, ko izslēdz .gitignore**: programmētājiem, ievēro projekta `.gitignore` failus.
- **Failā ir arī / Failā nav**: meklē tikai failos, kuros ir arī cits teksts vai kuros tā nav; arhīvos tas attiecas uz katru tajos esošo failu.

Filtri paliek spēkā, līdz tos notīrāt (*Atiestatīt*). Kamēr tie izslēdz failus, poga *Filtri* ir izcelta, tāpēc
jūs vienmēr zināt, ka tie ir ieslēgti.

<a name="s6"></a>

## 6. Rezultātu lasīšana

Katrs saraksta fails rāda, cik tajā ir atbilstību; izvērsiet to, lai redzētu rindas. Kopsavilkums virs saraksta sniedz
kopējos skaitļus.

**Priekšskatījums** rāda visu failu ar rindu numuriem, kodējumu un rindu beigu veidu, katra atbilstība ir izcelta.
Kad *Aizstāt* ir aizpildīts, lodziņš zem priekšskatījuma rāda atlasīto rindu pirms (−) un pēc (+) izmaiņas, lai
jūs varētu pārbaudīt rezultātu, pirms tiek aizskarts kāds fails.

**Filtrēt rezultātus** (lauks virs saraksta, **Ctrl+Shift+F**). Kamēr rakstāt, redzami paliek tikai faili un rindas,
kas satur šo tekstu:

- tas skatās faila ceļu un rezultātu rindu tekstu;
- tas neatšķir lielos un mazos burtus un tekstu uztver burtiski (bez regulārajām izteiksmēm: `.py` nozīmē ".py");
- ja sakrīt faila nosaukums, redzamas paliek visas tā rindas;
- lauka **×** vai teksta dzēšana atkal parāda visu.

Piemēri: ja ir tūkstošiem rezultātu, ierakstiet `\test\`, lai redzētu tikai *test* mapju failus, vai `import`, lai
redzētu tikai rindas, kurās ir "import".

> **Svarīgi.** Filtrs maina tikai to, **ko jūs redzat**. Tas nemaina to, kas tiek aizstāts: *Aizstāt visu* aizstāj
> visos atrastajos failos, bet *Aizstāt atzīmētajos* visos atzīmētajos failos, arī tajos, ko filtrs paslēpj. Lai
> failu izlaistu, noņemiet tā atzīmi un izmantojiet *Aizstāt atzīmētajos*.

Saraksta **konteksta izvēlne**: *Atvērt redaktorā*, *Kopēt rindas*, *Kopēt faila ceļu*, *Atzīmēt izvēlētos*,
*Noņemt izvēlēto atzīmi*, *Atzīmēt visus*, *Noņemt visas atzīmes*, *Izvērst visu*, *Sakļaut visu*.

**Ļoti lieli rezultāti.** Tiek rādītas ne vairāk kā 300 rindas katram failam un kopā 100 000 rindu; pārējās
atbilstības tikai saskaita (kopsavilkums to norāda). Aizstāšana un atskaites vienmēr ietver visas atbilstības.

<a name="s7"></a>

## 7. Aizstāšana

Ir divi veidi:

- **Aizstāt visu** (Ctrl+Shift+R): meklē vēlreiz un aizstāj **visos atrastajos failos**, atzīmētos vai ne.
- **Aizstāt atzīmētajos**: aizstāj tikai to, kas rezultātos ir atzīmēts. Katram failam un katrai rindai ir sava
  izvēles rūtiņa: noņemiet atzīmi tam, kam jāpaliek nemainītam. **Atstarpes** taustiņš atzīmē vai noņem atzīmi
  atlasītajām rindām.

**Aizstāšanas priekšskatījums.** Pirms kaut kas tiek ierakstīts, logs parāda izmaiņas pa vienam failam. To izmanto
*Aizstāt visu*, *Aizstāt atzīmētajos* un *Vairākas aizstāšanas*; *Aizstāt visu* vispirms veic meklēšanu. Katrā
failā redzat katru rindu tādu, kāda tā ir tagad (−, atbilstība sarkanā krāsā), un tādu, kāda tā būs (+, aizstājums
zaļā krāsā). Galvenē redzams ceļš, faila numurs no kopējā skaita un cik failu jau ir apstiprināti; logs arī norāda,
vai tiks veidotas rezerves kopijas.

- **Aizstāt šajā failā** (Enter): apstiprina šo failu un parāda nākamo;
- **Izlaist šo failu**: atstāj šo failu nemainītu;
- **Aizstāt visos atlikušajos failos**: apstiprina šo failu un visus nākamos;
- **Atcelt**: neaizstāj neko. Ja daži faili jau ir apstiprināti, programma vispirms jautā: *Aizstāt* (tikai
  šos failus), *Neko neaizstāt* vai *Atcelt* (atpakaļ uz priekšskatījumu).

Nekas netiek ierakstīts līdz beigām. *Office* un *PDF* dokumenti netiek rādīti, jo tie nekad netiek mainīti.
Lai izslēgtu priekšskatījumu, noņemiet atzīmi no *Rādīt šo priekšskatījumu pirms katras aizstāšanas*; atkal ieslēgt to var
*Rīki → Iestatījumi → Vispārīgi → Aizstāšanas priekšskatījums*. Bez priekšskatījuma programma tikai prasa
apstiprinājumu un norāda, vai tiks veidotas rezerves kopijas.

Ieteicamā darba gaita:

1. aizpildiet *Atrast* un *Aizstāt* un noklikšķiniet uz **Meklēt**;
2. apskatiet rezultātus un lodziņu pirms/pēc zem priekšskatījuma;
3. noņemiet atzīmi tam, kam nav jāmainās;
4. noklikšķiniet uz **Aizstāt visu** vai **Aizstāt atzīmētajos** un pārbaudiet katru failu priekšskatījuma logā.

Ja pēc meklēšanas maināt *Atrast* vai opcijas, *Aizstāt atzīmētajos* lūdz meklēt vēlreiz, lai nekad neaizstātu
neko citu kā to, ko atzīmējāt. Fails, ko pēc meklēšanas mainījusi cita programma, netiek aizskarts.

Faili tiek saglabāti to sākotnējā kodējumā un ar sākotnējām rindu beigām (Windows vai Unix).

<a name="s8"></a>

## 8. Atsaukšana un rezerves kopijas

- **Atsaukt** (Ctrl+Z vai *Meklēt → Atsaukt pēdējo aizstāšanu*) atjauno failus, ko mainīja pēdējā aizstāšana.
- **Aizstāšanas vēsture** (Ctrl+Shift+Z): Šeit tiek glabāti pēdējo aizstāšanu mainīto failu oriģināli: tos var atjaunot arī pēc programmas aizvēršanas. Ja daži faili vēlāk ir mainīti, programma brīdina un varat tos atstāt tādus, kādi tie ir. Glabājamo aizstāšanu skaitu izvēlas šeit: *Rīki → Iestatījumi → Vispārīgi → Aizstāšanas vēsture*.
- **Rezerves kopijas**: sadaļā *Rīki → Iestatījumi → Vispārīgi → Dublējumu mape* izvēlieties mapi. Katrs
  fails pirms mainīšanas tiek tur nokopēts kopā ar mapju struktūru. Šīs kopijas saglabājas arī pēc programmas
  aizvēršanas.

Svarīgam darbam iestatiet rezerves kopiju mapi vai izmantojiet versiju kontroles sistēmu, piemēram, Git.

<a name="s9"></a>

## 9. Regulārās izteiksmes

Ieslēdziet **Regex**, lai izmantotu regulārās izteiksmes (Python `re` sintakse). Daži piemēri:

| Izteiksme | Atrod |
|---|---|
| `colou?r` | `color` un `colour` |
| `\d+` | vienu vai vairākus ciparus |
| `\bv\d+\.\d+` | versijas, piem., `v1.2`, `v10.0` |
| `^\s*#` | rindas, kas sākas ar `#` (komentārus) |
| `\w+@\w+\.\w+` | vienkāršas e-pasta adreses |
| `(\d{2})/(\d{2})/(\d{4})` | datumus, piem., `31/12/2026`, ar trim grupām |

**Aizstāšana ar grupām.** Laukā *Aizstāt* `\1` ir **visa atbilstība**, bet `\2`, `\3`, … ir jūsu izteiksmes
iekavās esošās grupas secībā. Piemērs: lai `31/12/2026` pārvērstu par `2026-12-31`:

- Atrast: `(\d{2})/(\d{2})/(\d{4})`
- Aizstāt: `\4-\3-\2`

Aizstājējā `\n` ir rindas beigas. Bez *Regex* aizstājējteksts tiek izmantots tieši tā, kā uzrakstīts.

| Aizstāt | |
|---|---|
| `\U` | no šejienes līdz \E: lielie burti |
| `\L` | no šejienes līdz \E: mazie burti |
| `\E` | \U vai \L beigas |
| `\u` | nākamais burts lielais |
| `\l` | nākamais burts mazais |
| `\i` | skaitītājs: 1, 2, 3… (katrā failā sākas no jauna) |
| `\i{001}` | skaitītājs ar nullēm priekšā: 001, 002 |
| `\i{10,5}` | skaitītājs no 10, ik pa 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex palīgs** (**F2** vai poga *.\*?*). Izskaidro izteiksmi pa daļām, ļauj to izmēģināt ar savu tekstu un parāda
aizstāšanas rezultātu, pirms tiek aizskarts kāds fails. Pa kreisi ir gatavi šabloni e-pasta adresēm, URL, datumiem,
skaitļiem un citam.

![Regulāro izteiksmju palīgs](screenshots/regex-helper.png)

**Regulāro izteiksmju pamācība** (**F1**, *Palīdzība → Regulāro izteiksmju pamācība*). Vienpadsmit īsas nodarbības no pamatiem līdz
aizstāšanai ar grupām. Katrs piemērs ar vienu klikšķi atveras palīgā.

<a name="s10"></a>

## 10. Vairākas aizstāšanas reizē

Poga **A→B** (vai **Ctrl+M**): *Vairākas aizstāšanas*. Pāru meklēt → aizstāt saraksts, ko piemēro kopā vienā
piegājienā.

- Katrai rindai ir savas opcijas *Regex*, *Ignorēt reģistru* un *Vesels vārds*.
- Visas rindas strādā ar sākotnējo tekstu, tāpēc `A→B` un `B→A` patiešām samaina divus vārdus vietām.
- Ja divas rindas atrod pārklājošos tekstu, uzvar tā, kas sākas agrāk, pēc tam garākā.
- Varat ielīmēt rindas no Excel vai importēt un eksportēt sarakstu kā CSV (*Importēt*, *Eksportēt*).
- **Meklēt** parāda, kas mainītos; **Aizstāt visu** piemēro sarakstu.

Piemērs: trīs uzrakstu tulkošana visā tīmekļa vietnē vienlaikus:

| Atrast | Aizstāt |
|---|---|
| `Home` | `Sākums` |
| `Contact us` | `Sazinieties ar mums` |
| `Search` | `Meklēt` |

<a name="s11"></a>

## 11. Failu rediģēšana

- **Dubultklikšķis uz rezultāta rindas**: fails atveras jūsu redaktorā šajā rindā (Notepad++ pāriet tieši uz to).
  Redaktoru izvēlieties sadaļā *Rīki → Iestatījumi → Vispārīgi → Ārējais redaktors*; ja tas nav
  norādīts, tiek izmantots noklusējuma teksta redaktors.
- **Dubultklikšķis priekšskatījumā** (vai *Rediģēt šeit*): atveras ātrais redaktors ar 30 rindām ap noklikšķināto
  rindu. **Ctrl+S** saglabā, **Esc** aizver. Tas saglabā faila kodējumu un rindu beigas un neaizskar failu, ja cita
  programma to pa to laiku ir mainījusi.

<a name="s12"></a>

## 12. Saglabātās meklēšanas un vēsture

**Saglabātās meklēšanas** (zvaigznes poga, **Ctrl+S** saglabāšanai, **Ctrl+O** atvēršanai). Tās saglabā meklējamo tekstu,
aizstājēju, mapi, maskas, opcijas un filtrus ar jūsu izvēlētu nosaukumu. Atverot kādu no tām, lauki tiek aizpildīti,
nesākot meklēšanu, tāpēc varat tos vispirms pārbaudīt.

**Vēsture.** Katrs lauks atceras jūsu pēdējās vērtības (līdz 100). Noklikšķiniet uz pulksteņa pogas, lai tās
redzētu, vai sāciet rakstīt, lai saņemtu ieteikumus. Sadaļā *Rīki → Vēsture* (**Ctrl+H**) varat tās
rediģēt, pārkārtot, noņemt vai notīrīt.

<a name="s13"></a>

## 13. Rezultātu eksportēšana

*Fails → Eksportēt rezultātus* (**Ctrl+E**). Formāts ir atkarīgs no izvēlētā paplašinājuma:

- **Excel** (`.xlsx`): izceltas atbilstības ar filtriem, kā arī lapas ar failiem, meklēšanas iestatījumiem un
  iespējamām kļūdām;
- **HTML**: viena lapa jebkuram pārlūkam, ar noklikšķināmiem ceļiem;
- **CSV**, **JSON** vai **teksts** citām programmām.

Atskaitē vienmēr ir visas atbilstības, arī tās, kas pārsniedz sarakstā rādītās 300 rindas katram failam.

<a name="s14"></a>

## 14. Iestatījumi

*Rīki → Iestatījumi* (**Ctrl+,**). Katra izmaiņa stājas spēkā uzreiz.

- **Vispārīgi**: *Ārējais redaktors*, *Dublējumu mape*, *Aizstāšanas vēsture*, *Motīvs*, *Valoda*, *Meklēšanas kešatmiņa*,
  *Meklēšanas procesi*, *Explorer izvēlne*, *Atjauninājumi*.
- **Kodējums**: faili vispirms tiek lasīti kā UTF-8; ja tas neizdodas, kodējums tiek noteikts automātiski vai
  programma pēc kārtas izmēģina vēlamos kodējumus. Mainiet tos tikai tad, ja dažos failos redzamas nepareizas
  rakstzīmes.
- **Vēsture**: katra lauka iepriekšējo vērtību saraksti.

**Motīvi un valodas.** *Skats → Motīvs* piedāvā vairāk nekā 70 gaišus un tumšus motīvus (novietojot peli,
redzams priekšskatījums); *Skats → Valoda* piedāvā 47 valodas. Abi var sekot Windows (*Kā sistēmā Windows*).

**Atjauninājumi.** Startējot programma ne biežāk kā reizi dienā pajautā GitHub, kurš Release ir jaunākais; tā
nosūta tikai programmas nosaukumu un versiju, nekādus personas datus. Ja Release ir jaunāks, paziņojums piedāvā
*Lejupielādēt* (atver Release lapu pārlūkā: nekas netiek automātiski lejupielādēts vai instalēts),
*Izlaist šo versiju* (vairs nekādu automātisku paziņojumu par šo versiju) un *Vēlāk*.
*Palīdzība → Meklēt atjauninājumus* pārbauda uzreiz un vienmēr paziņo rezultātu. Sadaļā
*Rīki → Iestatījumi → Vispārīgi → Atjauninājumi* *Meklēt atjauninājumus startējot* ieslēdz vai izslēdz
automātisko pārbaudi, bet *Meklēt tagad* pārbauda uzreiz.

**Pārcelšana uz citu datoru.** *Rīki → Eksportēt iestatījumus* saglabā visu (vēsturi, saglabātās meklēšanas,
opcijas) failā; *Rīki → Importēt iestatījumus* to ielādē otrā datorā.

**Kur atrodas iestatījumi:** `%APPDATA%\RegexReplacePro` (Windows ar instalētāju), blakus programmai (pārnēsājamā
versija), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Rīki → Atvērt iestatījumu mapi* atver mapi.

<a name="s15"></a>

## 15. Komandrinda

`rdr` izmanto to pašu dzinēju kā logs, skriptiem un ieplānotiem uzdevumiem. `rdr --help` uzskaita visas opcijas.

    rdr "TODO" C:\project -m "*.py;*.js"                meklēšana
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             regulārās izteiksmes meklēšana ar Excel atskaiti
    rdr "old" . -r "new"                                parāda, kas mainītos
    rdr "old" . -r "new" --apply --backup D:\copies     aizstāj un saglabā oriģinālu kopijas
    rdr --saved "Nosaukums" -o report.csv               palaiž programmā saglabātu meklēšanu

**Bez `--apply` nekas netiek mainīts.** Komandrindā veiktās aizstāšanas nevar atsaukt logā, tāpēc izmantojiet
`--backup`. Izejas kodi: 0 atrasts, 1 nekas nav atrasts, 2 kļūdas.

<a name="s16"></a>

## 16. Īsinājumtaustiņi

| Taustiņš | Darbība |
|---|---|
| Enter (laukos) / Ctrl+Enter | Meklēt |
| Esc | Apturēt |
| F3 / Shift+F3 | Nākamā atbilstība / Iepriekšējā atbilstība |
| Ctrl+F | Meklēšanas lauks |
| Ctrl+Shift+F | Filtrēt rezultātus |
| Ctrl+Shift+R | Aizstāt visu |
| Ctrl+Z | Atsaukt pēdējo aizstāšanu |
| Ctrl+Shift+Z | Aizstāšanas vēsture |
| Ctrl+M | Vairākas aizstāšanas |
| Ctrl+S / Ctrl+O | Saglabāt šo meklēšanu / Saglabātās meklēšanas |
| Ctrl+E | Eksportēt rezultātus |
| Ctrl+H | Vēsture |
| Ctrl+, | Iestatījumi |
| F1 | Regulāro izteiksmju pamācība |
| F2 | Regex palīgs |
| F4 | Priekšskatījuma panelis |
| Enter (Aizstāšanas priekšskatījums) | Aizstāt šajā failā |
| Atstarpe | Atzīmēt izvēlētos / Noņemt izvēlēto atzīmi |
| Ctrl+Q | Iziet |

<a name="s17"></a>

## 17. Jautājumi un problēmas

**Gaidītā faila nav rezultātos.** Pārbaudiet failu masku, lauku *Izslēgt*, opciju *Apakšmapes* un pogu
*Filtri* (izcelta, kad ieslēgta). Pārbaudiet arī, vai *Filtrēt rezultātus* ir tukšs.

**Word, Excel vai PDF faili nemainījās.** Tajos tikai meklē: programma tos nekad nemaina.

**Dīvainas rakstzīmes priekšskatījumā.** Fails izmanto neparastu kodējumu: iestatiet to sadaļā
*Rīki → Iestatījumi → Kodējums*.

**“Nederīga izteiksme”.** Ja *Regex* ir ieslēgts, rakstzīmēm, piemēram, `( ) [ ] . * + ? \ |`, ir īpaša nozīme. Lai
tās meklētu burtiski, pievienojiet to priekšā `\` (`\.` atrod punktu) vai izslēdziet *Regex*.

**Pirmā meklēšana ir lēna.** Parasti pretvīrusu programma pārbauda katru failu, to atverot. Nākamās meklēšanas tajā
pašā mapē ir daudz ātrākas, pateicoties meklēšanas kešatmiņai.

**Kļūdas pēc kaut ko aizstāju.** Nospiediet **Ctrl+Z** (*Aizstāšanas vēsture*: Ctrl+Shift+Z) vai paņemiet failus no rezerves kopiju mapes.

**Ir iznākusi jauna versija, bet programma to nepaziņo.** Pārbaudiet, vai *Meklēt atjauninājumus startējot* ir
ieslēgts (*Rīki → Iestatījumi → Vispārīgi → Atjauninājumi*), vai izmantojiet
*Palīdzība → Meklēt atjauninājumus*. Pārbaudei vajadzīga interneta piekļuve github.com.

**Ziņot par problēmu vai ideju:** atveriet [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) vietnē
GitHub.

---

RegexReplace Pro ir brīvā programmatūra (GNU GPL 3.0). Ja tā jums noder, varat atbalstīt tās izstrādi ar
[ziedojumu](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
