# RegexReplace Pro: lietotāja rokasgrāmata

{{LANGUAGES}}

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

Programmas valodu jebkurā laikā var mainīt izvēlnē *{{&View}} → {{Language}}*.

**Meklēšana no failu pārlūka (Windows).** Sadaļā *{{&Tools}} → {{Settings…}} → {{General}}* atzīmējiet
*{{Explorer menu}}*. Pēc tam varat ar labo pogu noklikšķināt uz jebkuras mapes un izvēlēties
*{{Search here with RegexReplace Pro}}*.

**Atjauninājumi.** Programma paziņo, kad iznāk jauna versija: skatiet [14. nodaļu](#s14).

<a name="s2"></a>

## 2. Galvenais logs

![Galvenais logs](screenshots/main.png)

No augšas uz leju:

| Daļa | Kam tā paredzēta |
|---|---|
| **{{Find}}** | Meklējamais teksts vai regulārā izteiksme. |
| **{{Replace}}** | Aizstājējteksts. Atstājiet tukšu, lai dzēstu atrasto. |
| **{{In folder}}** | Mape, kurā meklē. Ierakstiet to, izvēlieties ar *{{Browse…}}* vai ievelciet mapi no failu pārlūka. |
| **{{Files}}** | Failu maskas: kuros failos meklēt, piem., `*.py;*.js`. Tukšs nozīmē visus failus. |
| **{{Exclude}}** | Izlaižamās mapes, piem., `.git;node_modules`. |
| Opciju pogas | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (skatiet [4. nodaļu](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Trīs galvenās komandas. |
| Rezultātu saraksts (pa kreisi) | Katrs atrastais fails un zem tā atrastās rindas. |
| **{{Filter results…}}** | Lauks virs saraksta, kas paslēpj jums neinteresējošos rezultātus. |
| Priekšskatījums (pa labi) | Atlasītais fails ar rindu numuriem un izceltām atbilstībām. |
| Statusa josla (apakšā) | Progress, pagājušais laiks, failu un atbilstību skaits, poga *{{Stop}}*. |

Blakus laukiem ir mazas pogas:

- **pulkstenis**: pēdējās šajā laukā ierakstītās vērtības;
- **zvaigzne**: *{{Saved searches}}* ([12. nodaļa](#s12));
- **.\*?**: *{{Regex helper}}* ([9. nodaļa](#s9));
- **A→B**: *{{Multiple replace}}* ([10. nodaļa](#s10));
- **{{Filters}}**: tikai noteikta datuma vai izmēra faili ([5. nodaļa](#s5)).

Velkot līniju starp rezultātiem un priekšskatījumu, varat mainīt to izmēru. **F4** paslēpj vai parāda priekšskatījumu
(*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Pirmā meklēšana

1. Laukā **{{Find}}** ierakstiet meklējamo vārdu, piem., `TODO`.
2. Laukā **{{In folder}}** izvēlieties sava projekta mapi.
3. Laukā **{{Files}}** ierakstiet `*.txt` (vai atstājiet tukšu, lai meklētu visos failos).
4. Nospiediet **Enter** vai noklikšķiniet uz **{{Search}}**.

Rezultāti parādās jau meklēšanas laikā. **Esc** (vai *{{Stop}}*) to aptur. Noklikšķiniet uz rindas pa kreisi, un
priekšskatījums pa labi to parādīs failā; **F3** un **Shift+F3** pāriet uz nākamo un iepriekšējo atbilstību.

*{{Search}}* nekad neko nemaina: varat meklēt tik reižu, cik vēlaties, bez riska.

<a name="s4"></a>

## 4. Meklēšanas opcijas

| Opcija | Nozīme |
|---|---|
| **{{Ignore case}}** | `Vārds`, `vārds` un `VĀRDS` ir vienādi. |
| **{{Whole word}}** | Atrod `cat`, bet ne `category`. Tikai vienkārša teksta meklēšanā; regulārā izteiksmē izmantojiet `\b`. |
| **{{Regex}}** | *{{Find}}* ir regulārā izteiksme (Python sintakse), nevis vienkāršs teksts. |
| **{{Dot all}}** | Ar *{{Regex}}* punkts `.` atbilst arī rindas beigām, tāpēc atbilstība var aptvert vairākas rindas. |
| **{{Subfolders}}** | Meklē arī mapēs, kas atrodas izvēlētajā mapē. |
| **{{Archives}}** | Meklē arī failos `.zip`, `.tar`, `.tar.gz`, `.tgz` un `.tar.bz2` un var tajos aizstāt. |
| **{{Office}}** | Meklē arī Word, Excel, PowerPoint un LibreOffice dokumentos. **Tikai meklēšana.** |
| **{{PDF}}** | Meklē arī PDF failos. **Tikai meklēšana.** |

*{{Office}}* un *{{PDF}}* dokumentos meklē pat tad, ja tie nav failu maskā, taču tie **nekad netiek mainīti**:
aizstāšana tos izlaiž, un programma par to paziņo.

<a name="s5"></a>

## 5. Failu izvēle

**Failu maskas** (*{{Files}}*). Viens vai vairāki šabloni, atdalīti ar `;`, tiek attiecināti uz faila nosaukumu:

| Maska | Faili, kuros meklē |
|---|---|
| *(tukšs)* | visi faili |
| `*.py` | Python faili |
| `*.html;*.css;*.js` | tīmekļa lapas, stili un skripti |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` ir viena rakstzīme) |

**{{Exclude}}.** Izlaižamo mapju nosaukumi, atdalīti ar `;`, atļauti `*` un `?`. Pēc noklusējuma tiek izlaistas `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` un `.vs`.

Poga **{{Filters}}**:

- **{{Modified in the last (days)}}**: tikai jauni faili;
- **{{Size at least}} / {{Size at most}}**: tikai noteikta izmēra faili;
- **{{Skip what .gitignore excludes}}**: programmētājiem, ievēro projekta `.gitignore` failus.
- **{{File also contains}} / {{File does not contain}}**: meklē tikai failos, kuros ir arī cits teksts vai kuros tā nav; arhīvos tas attiecas uz katru tajos esošo failu.

Filtri paliek spēkā, līdz tos notīrāt (*{{Reset}}*). Kamēr tie izslēdz failus, poga *{{Filters}}* ir izcelta, tāpēc
jūs vienmēr zināt, ka tie ir ieslēgti.

<a name="s6"></a>

## 6. Rezultātu lasīšana

Katrs saraksta fails rāda, cik tajā ir atbilstību; izvērsiet to, lai redzētu rindas. Kopsavilkums virs saraksta sniedz
kopējos skaitļus.

**Priekšskatījums** rāda visu failu ar rindu numuriem, kodējumu un rindu beigu veidu, katra atbilstība ir izcelta.
Kad *{{Replace}}* ir aizpildīts, lodziņš zem priekšskatījuma rāda atlasīto rindu pirms (−) un pēc (+) izmaiņas, lai
jūs varētu pārbaudīt rezultātu, pirms tiek aizskarts kāds fails.

**{{Filter results…}}** (lauks virs saraksta, **Ctrl+Shift+F**). Kamēr rakstāt, redzami paliek tikai faili un rindas,
kas satur šo tekstu:

- tas skatās faila ceļu un rezultātu rindu tekstu;
- tas neatšķir lielos un mazos burtus un tekstu uztver burtiski (bez regulārajām izteiksmēm: `.py` nozīmē ".py");
- ja sakrīt faila nosaukums, redzamas paliek visas tā rindas;
- lauka **×** vai teksta dzēšana atkal parāda visu.

Piemēri: ja ir tūkstošiem rezultātu, ierakstiet `\test\`, lai redzētu tikai *test* mapju failus, vai `import`, lai
redzētu tikai rindas, kurās ir "import".

> **Svarīgi.** Filtrs maina tikai to, **ko jūs redzat**. Tas nemaina to, kas tiek aizstāts: *{{Replace all}}* aizstāj
> visos atrastajos failos, bet *{{Replace in checked}}* visos atzīmētajos failos, arī tajos, ko filtrs paslēpj. Lai
> failu izlaistu, noņemiet tā atzīmi un izmantojiet *{{Replace in checked}}*.

Saraksta **konteksta izvēlne**: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Ļoti lieli rezultāti.** Tiek rādītas ne vairāk kā 300 rindas katram failam un kopā 100 000 rindu; pārējās
atbilstības tikai saskaita (kopsavilkums to norāda). Aizstāšana un atskaites vienmēr ietver visas atbilstības.

<a name="s7"></a>

## 7. Aizstāšana

Ir divi veidi:

- **{{Replace all}}** (Ctrl+Shift+R): meklē vēlreiz un aizstāj **visos atrastajos failos**, atzīmētos vai ne.
- **{{Replace in checked}}**: aizstāj tikai to, kas rezultātos ir atzīmēts. Katram failam un katrai rindai ir sava
  izvēles rūtiņa: noņemiet atzīmi tam, kam jāpaliek nemainītam. **Atstarpes** taustiņš atzīmē vai noņem atzīmi
  atlasītajām rindām.

**{{Replace preview}}.** Pirms kaut kas tiek ierakstīts, logs parāda izmaiņas pa vienam failam. To izmanto
*{{Replace all}}*, *{{Replace in checked}}* un *{{Multiple replace}}*; *{{Replace all}}* vispirms veic meklēšanu. Katrā
failā redzat katru rindu tādu, kāda tā ir tagad (−, atbilstība sarkanā krāsā), un tādu, kāda tā būs (+, aizstājums
zaļā krāsā). Galvenē redzams ceļš, faila numurs no kopējā skaita un cik failu jau ir apstiprināti; logs arī norāda,
vai tiks veidotas rezerves kopijas.

- **{{Replace in this file}}** (Enter): apstiprina šo failu un parāda nākamo;
- **{{Skip this file}}**: atstāj šo failu nemainītu;
- **{{Replace in all remaining files}}**: apstiprina šo failu un visus nākamos;
- **{{Cancel}}**: neaizstāj neko. Ja daži faili jau ir apstiprināti, programma vispirms jautā: *{{Replace}}* (tikai
  šos failus), *{{Replace nothing}}* vai *{{Cancel}}* (atpakaļ uz priekšskatījumu).

Nekas netiek ierakstīts līdz beigām. *{{Office}}* un *{{PDF}}* dokumenti netiek rādīti, jo tie nekad netiek mainīti.
Lai izslēgtu priekšskatījumu, noņemiet atzīmi no *{{Show this preview before every replace}}*; atkal ieslēgt to var
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Bez priekšskatījuma programma tikai prasa
apstiprinājumu un norāda, vai tiks veidotas rezerves kopijas.

Ieteicamā darba gaita:

1. aizpildiet *{{Find}}* un *{{Replace}}* un noklikšķiniet uz **{{Search}}**;
2. apskatiet rezultātus un lodziņu pirms/pēc zem priekšskatījuma;
3. noņemiet atzīmi tam, kam nav jāmainās;
4. noklikšķiniet uz **{{Replace all}}** vai **{{Replace in checked}}** un pārbaudiet katru failu priekšskatījuma logā.

Ja pēc meklēšanas maināt *{{Find}}* vai opcijas, *{{Replace in checked}}* lūdz meklēt vēlreiz, lai nekad neaizstātu
neko citu kā to, ko atzīmējāt. Fails, ko pēc meklēšanas mainījusi cita programma, netiek aizskarts.

Faili tiek saglabāti to sākotnējā kodējumā un ar sākotnējām rindu beigām (Windows vai Unix).

<a name="s8"></a>

## 8. Atsaukšana un rezerves kopijas

- **Atsaukt** (Ctrl+Z vai *{{&Search}} → {{&Undo last replace}}*) atjauno failus, ko mainīja pēdējā aizstāšana.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Ja daži faili vēlāk ir mainīti, programma brīdina un varat tos atstāt tādus, kādi tie ir. Glabājamo aizstāšanu skaitu izvēlas šeit: *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Rezerves kopijas**: sadaļā *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* izvēlieties mapi. Katrs
  fails pirms mainīšanas tiek tur nokopēts kopā ar mapju struktūru. Šīs kopijas saglabājas arī pēc programmas
  aizvēršanas.

Svarīgam darbam iestatiet rezerves kopiju mapi vai izmantojiet versiju kontroles sistēmu, piemēram, Git.

<a name="s9"></a>

## 9. Regulārās izteiksmes

Ieslēdziet **{{Regex}}**, lai izmantotu regulārās izteiksmes (Python `re` sintakse). Daži piemēri:

| Izteiksme | Atrod |
|---|---|
| `colou?r` | `color` un `colour` |
| `\d+` | vienu vai vairākus ciparus |
| `\bv\d+\.\d+` | versijas, piem., `v1.2`, `v10.0` |
| `^\s*#` | rindas, kas sākas ar `#` (komentārus) |
| `\w+@\w+\.\w+` | vienkāršas e-pasta adreses |
| `(\d{2})/(\d{2})/(\d{4})` | datumus, piem., `31/12/2026`, ar trim grupām |

**Aizstāšana ar grupām.** Laukā *{{Replace}}* `\1` ir **visa atbilstība**, bet `\2`, `\3`, … ir jūsu izteiksmes
iekavās esošās grupas secībā. Piemērs: lai `31/12/2026` pārvērstu par `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

Aizstājējā `\n` ir rindas beigas. Bez *{{Regex}}* aizstājējteksts tiek izmantots tieši tā, kā uzrakstīts.

| {{Replace}} | |
|---|---|
| `\U` | {{from here to \E: uppercase}} |
| `\L` | {{from here to \E: lowercase}} |
| `\E` | {{end of \U or \L}} |
| `\u` | {{next letter uppercase}} |
| `\l` | {{next letter lowercase}} |
| `\i` | {{counter: 1, 2, 3… (restarts in each file)}} |
| `\i{001}` | {{counter with leading zeros: 001, 002…}} |
| `\i{10,5}` | {{counter from 10, adding 5 each time}} |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**{{Regex helper}}** (**F2** vai poga *.\*?*). Izskaidro izteiksmi pa daļām, ļauj to izmēģināt ar savu tekstu un parāda
aizstāšanas rezultātu, pirms tiek aizskarts kāds fails. Pa kreisi ir gatavi šabloni e-pasta adresēm, URL, datumiem,
skaitļiem un citam.

![Regulāro izteiksmju palīgs](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Vienpadsmit īsas nodarbības no pamatiem līdz
aizstāšanai ar grupām. Katrs piemērs ar vienu klikšķi atveras palīgā.

<a name="s10"></a>

## 10. Vairākas aizstāšanas reizē

Poga **A→B** (vai **Ctrl+M**): *{{Multiple replace}}*. Pāru meklēt → aizstāt saraksts, ko piemēro kopā vienā
piegājienā.

- Katrai rindai ir savas opcijas *{{Regex}}*, *{{Ignore case}}* un *{{Whole word}}*.
- Visas rindas strādā ar sākotnējo tekstu, tāpēc `A→B` un `B→A` patiešām samaina divus vārdus vietām.
- Ja divas rindas atrod pārklājošos tekstu, uzvar tā, kas sākas agrāk, pēc tam garākā.
- Varat ielīmēt rindas no Excel vai importēt un eksportēt sarakstu kā CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** parāda, kas mainītos; **{{Replace all}}** piemēro sarakstu.

Piemērs: trīs uzrakstu tulkošana visā tīmekļa vietnē vienlaikus:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Sākums` |
| `Contact us` | `Sazinieties ar mums` |
| `Search` | `Meklēt` |

<a name="s11"></a>

## 11. Failu rediģēšana

- **Dubultklikšķis uz rezultāta rindas**: fails atveras jūsu redaktorā šajā rindā (Notepad++ pāriet tieši uz to).
  Redaktoru izvēlieties sadaļā *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; ja tas nav
  norādīts, tiek izmantots noklusējuma teksta redaktors.
- **Dubultklikšķis priekšskatījumā** (vai *{{Edit here}}*): atveras ātrais redaktors ar 30 rindām ap noklikšķināto
  rindu. **Ctrl+S** saglabā, **Esc** aizver. Tas saglabā faila kodējumu un rindu beigas un neaizskar failu, ja cita
  programma to pa to laiku ir mainījusi.

<a name="s12"></a>

## 12. Saglabātās meklēšanas un vēsture

**{{Saved searches}}** (zvaigznes poga, **Ctrl+S** saglabāšanai, **Ctrl+O** atvēršanai). Tās saglabā meklējamo tekstu,
aizstājēju, mapi, maskas, opcijas un filtrus ar jūsu izvēlētu nosaukumu. Atverot kādu no tām, lauki tiek aizpildīti,
nesākot meklēšanu, tāpēc varat tos vispirms pārbaudīt.

**{{History}}.** Katrs lauks atceras jūsu pēdējās vērtības (līdz 100). Noklikšķiniet uz pulksteņa pogas, lai tās
redzētu, vai sāciet rakstīt, lai saņemtu ieteikumus. Sadaļā *{{&Tools}} → {{History…}}* (**Ctrl+H**) varat tās
rediģēt, pārkārtot, noņemt vai notīrīt.

<a name="s13"></a>

## 13. Rezultātu eksportēšana

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Formāts ir atkarīgs no izvēlētā paplašinājuma:

- **Excel** (`.xlsx`): izceltas atbilstības ar filtriem, kā arī lapas ar failiem, meklēšanas iestatījumiem un
  iespējamām kļūdām;
- **HTML**: viena lapa jebkuram pārlūkam, ar noklikšķināmiem ceļiem;
- **CSV**, **JSON** vai **teksts** citām programmām.

Atskaitē vienmēr ir visas atbilstības, arī tās, kas pārsniedz sarakstā rādītās 300 rindas katram failam.

<a name="s14"></a>

## 14. Iestatījumi

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Katra izmaiņa stājas spēkā uzreiz.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: faili vispirms tiek lasīti kā UTF-8; ja tas neizdodas, kodējums tiek noteikts automātiski vai
  programma pēc kārtas izmēģina vēlamos kodējumus. Mainiet tos tikai tad, ja dažos failos redzamas nepareizas
  rakstzīmes.
- **{{History}}**: katra lauka iepriekšējo vērtību saraksti.

**Motīvi un valodas.** *{{&View}} → {{Theme}}* piedāvā vairāk nekā 70 gaišus un tumšus motīvus (novietojot peli,
redzams priekšskatījums); *{{&View}} → {{Language}}* piedāvā 47 valodas. Abi var sekot Windows (*{{Same as Windows}}*).

**Atjauninājumi.** Startējot programma ne biežāk kā reizi dienā pajautā GitHub, kurš Release ir jaunākais; tā
nosūta tikai programmas nosaukumu un versiju, nekādus personas datus. Ja Release ir jaunāks, paziņojums piedāvā
*{{Download}}* (atver Release lapu pārlūkā: nekas netiek automātiski lejupielādēts vai instalēts),
*{{Skip this version}}* (vairs nekādu automātisku paziņojumu par šo versiju) un *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* pārbauda uzreiz un vienmēr paziņo rezultātu. Sadaļā
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* *{{Check for updates at startup}}* ieslēdz vai izslēdz
automātisko pārbaudi, bet *{{Check now}}* pārbauda uzreiz.

**Pārcelšana uz citu datoru.** *{{&Tools}} → {{Export settings…}}* saglabā visu (vēsturi, saglabātās meklēšanas,
opcijas) failā; *{{&Tools}} → {{Import settings…}}* to ielādē otrā datorā.

**Kur atrodas iestatījumi:** `%APPDATA%\RegexReplacePro` (Windows ar instalētāju), blakus programmai (pārnēsājamā
versija), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* atver mapi.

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
| Enter (laukos) / Ctrl+Enter | {{Search}} |
| Esc | {{Stop}} |
| F3 / Shift+F3 | {{Next match}} / {{Previous match}} |
| Ctrl+F | {{Find field}} |
| Ctrl+Shift+F | {{Filter results}} |
| Ctrl+Shift+R | {{Replace &all}} |
| Ctrl+Z | {{&Undo last replace}} |
| Ctrl+Shift+Z | {{Replacement history}} |
| Ctrl+M | {{Multiple replace}} |
| Ctrl+S / Ctrl+O | {{Save this search…}} / {{Saved searches}} |
| Ctrl+E | {{Export results…}} |
| Ctrl+H | {{History…}} |
| Ctrl+, | {{Settings…}} |
| F1 | {{Regex tutorial}} |
| F2 | {{Regex helper}} |
| F4 | {{Preview panel}} |
| Enter ({{Replace preview}}) | {{Replace in this file}} |
| Atstarpe | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Jautājumi un problēmas

**Gaidītā faila nav rezultātos.** Pārbaudiet failu masku, lauku *{{Exclude}}*, opciju *{{Subfolders}}* un pogu
*{{Filters}}* (izcelta, kad ieslēgta). Pārbaudiet arī, vai *{{Filter results…}}* ir tukšs.

**Word, Excel vai PDF faili nemainījās.** Tajos tikai meklē: programma tos nekad nemaina.

**Dīvainas rakstzīmes priekšskatījumā.** Fails izmanto neparastu kodējumu: iestatiet to sadaļā
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**“Nederīga izteiksme”.** Ja *{{Regex}}* ir ieslēgts, rakstzīmēm, piemēram, `( ) [ ] . * + ? \ |`, ir īpaša nozīme. Lai
tās meklētu burtiski, pievienojiet to priekšā `\` (`\.` atrod punktu) vai izslēdziet *{{Regex}}*.

**Pirmā meklēšana ir lēna.** Parasti pretvīrusu programma pārbauda katru failu, to atverot. Nākamās meklēšanas tajā
pašā mapē ir daudz ātrākas, pateicoties meklēšanas kešatmiņai.

**Kļūdas pēc kaut ko aizstāju.** Nospiediet **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z) vai paņemiet failus no rezerves kopiju mapes.

**Ir iznākusi jauna versija, bet programma to nepaziņo.** Pārbaudiet, vai *{{Check for updates at startup}}* ir
ieslēgts (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), vai izmantojiet
*{{&Help}} → {{Check for updates…}}*. Pārbaudei vajadzīga interneta piekļuve github.com.

**Ziņot par problēmu vai ideju:** atveriet [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) vietnē
GitHub.

---

RegexReplace Pro ir brīvā programmatūra (GNU GPL 3.0). Ja tā jums noder, varat atbalstīt tās izstrādi ar
[ziedojumu](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
