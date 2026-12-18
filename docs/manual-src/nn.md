# RegexReplace Pro: brukarrettleiing

{{LANGUAGES}}

Denne rettleiinga forklarer steg for steg korleis du brukar programmet. Knappar og menyar heiter det programmet viser
på dette språket. Lista over funksjonar, nedlastingar og bygging frå kjeldekoden finn du i [README](../README.md).

## Innhald

1. [Installere og starte](#s1)
2. [Hovudvindauget](#s2)
3. [Det første søket ditt](#s3)
4. [Søkjealternativ](#s4)
5. [Velje filer](#s5)
6. [Lese resultata](#s6)
7. [Erstatte](#s7)
8. [Angre og tryggleikskopiar](#s8)
9. [Regulære uttrykk](#s9)
10. [Fleire erstatningar samtidig](#s10)
11. [Redigere filer](#s11)
12. [Lagra søk og historikk](#s12)
13. [Eksportere resultata](#s13)
14. [Innstillingar](#s14)
15. [Kommandolinja](#s15)
16. [Snøggtastar](#s16)
17. [Spørsmål og problem](#s17)

---

<a name="s1"></a>

## 1. Installere og starte

Last ned fila for systemet ditt frå sida
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, installasjonsprogram** (`…-setup.exe`): køyr det, vel språk og om du vil installere berre for deg sjølv
  (utan administratorpassord) eller for alle brukarar. Du kan leggje til eit ikon på skrivebordet.
- **Windows, berbar** (`…-windows-x64.zip`): pakk henne ut kvar du vil, òg på ein minnepinne, og start
  `RegexReplacePro.exe`. Innstillingane vert lagra i `settings.dat` ved sida av programmet.
- **Linux**: gjer fila `.AppImage` køyrbar (`chmod +x`) og dobbeltklikk på henne.
- **macOS**: opne `.dmg` og dra appen til *Programmer*. Første gongen høgreklikkar du og vel *Opne*.

I Windows er programmet signert med eit personleg sertifikat, så Windows kan melde om ein *ukjend utgjevar*. Viss
SmartScreen kjem fram, klikkar du *Meir informasjon → Køyr likevel*.

Språket i programmet kan endrast når som helst i *{{&View}} → {{Language}}*.

**Søk frå Filutforskar (Windows).** Kryss av for *{{Explorer menu}}* i *{{&Tools}} → {{Settings…}} → {{General}}*.
Deretter kan du høgreklikke på kva mappe som helst og velje *{{Search here with RegexReplace Pro}}*.

**Oppdateringar.** Programmet seier frå når ein ny versjon kjem: sjå [kapittel 14](#s14).

<a name="s2"></a>

## 2. Hovudvindauget

![Hovudvindauge](screenshots/main.png)

Ovanfrå og ned:

| Del | Kva han vert brukt til |
|---|---|
| **{{Find}}** | Teksten eller det regulære uttrykket det vert søkt etter. |
| **{{Replace}}** | Erstatningsteksten. La feltet stå tomt for å slette det som vert funne. |
| **{{In folder}}** | Mappa det vert søkt i. Skriv henne, vel henne med *{{Browse…}}* eller dra ei mappe frå Filutforskar til feltet. |
| **{{Files}}** | Filmasker: kva filer det vert søkt i, til dømes `*.py;*.js`. Tomt tyder alle filer. |
| **{{Exclude}}** | Mapper som vert hoppa over, til dømes `.git;node_modules`. |
| Alternativknappar | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (sjå [kapittel 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Dei tre hovudkommandoane. |
| Resultatliste (venstre) | Kvar fil som er funnen, med dei funne linjene under. |
| **{{Filter results…}}** | Eit felt over lista som gøymer resultat du ikkje er interessert i. |
| Førehandsvising (høgre) | Den valde fila med linjenummer og treffa utheva. |
| Statuslinje (nedst) | Framdrift, tid brukt, tal på filer og treff, knappen *{{Stop}}*. |

Ved sida av felta er det små knappar:

- **klokke**: dei siste oppføringane i feltet;
- **stjerne**: *{{Saved searches}}* ([kapittel 12](#s12));
- **.\*?**: *{{Regex helper}}* ([kapittel 9](#s9));
- **A→B**: *{{Multiple replace}}* ([kapittel 10](#s10));
- **{{Filters}}**: berre filer med ein viss dato eller storleik ([kapittel 5](#s5)).

Du kan dra i linja mellom resultata og førehandsvisinga for å endre storleiken. **F4** gøymer eller viser
førehandsvisinga (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Det første søket ditt

1. Skriv ordet du søkjer etter i **{{Find}}**, til dømes `TODO`.
2. Vel mappa til prosjektet ditt i **{{In folder}}**.
3. Skriv `*.txt` i **{{Files}}** (eller la feltet stå tomt for å søkje i alle filer).
4. Trykk **Enter** eller klikk **{{Search}}**.

Resultata kjem fram medan søket går. **Esc** (eller *{{Stop}}*) stoppar det. Klikk på ei linje til venstre, så viser
førehandsvisinga til høgre henne i fila; **F3** og **Skift+F3** går til neste og førre treff.

*{{Search}}* endrar aldri noko: du kan søkje så mange gonger du vil utan risiko.

<a name="s4"></a>

## 4. Søkjealternativ

| Alternativ | Tyding |
|---|---|
| **{{Ignore case}}** | `Namn`, `namn` og `NAMN` er like. |
| **{{Whole word}}** | Finn `cat`, men ikkje `category`. Berre ved vanleg tekstsøk; bruk `\b` i eit regulært uttrykk. |
| **{{Regex}}** | *{{Find}}* er eit regulært uttrykk (Python-syntaks) i staden for vanleg tekst. |
| **{{Dot all}}** | Med *{{Regex}}* treffer punktumet `.` òg linjeskift, så eit treff kan gå over fleire linjer. |
| **{{Subfolders}}** | Søkjer òg i mappene inne i den valde mappa. |
| **{{Archives}}** | Søkjer òg i `.zip`, `.tar`, `.tar.gz`, `.tgz` og `.tar.bz2`, og kan erstatte i dei. |
| **{{Office}}** | Søkjer òg i Word-, Excel-, PowerPoint- og LibreOffice-dokument. **Berre søk.** |
| **{{PDF}}** | Søkjer òg i PDF-filer. **Berre søk.** |

*{{Office}}*- og *{{PDF}}*-dokument vert gjennomsøkte sjølv om dei ikkje er med i filmaska, men dei **vert aldri
endra**: erstatningar hoppar over dei, og programmet seier frå.

<a name="s5"></a>

## 5. Velje filer

**Filmasker** (*{{Files}}*). Eitt eller fleire mønster skilde med `;`, som gjeld filnamnet:

| Maske | Filer det vert søkt i |
|---|---|
| *(tomt)* | alle filer |
| `*.py` | Python-filer |
| `*.html;*.css;*.js` | nettsider, stilar og skript |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` er eitt teikn) |

**{{Exclude}}.** Namn på mapper som vert hoppa over, skilde med `;`, med `*` og `?` tillatne. Som standard vert
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` og `.vs` hoppa over.

Knappen **{{Filters}}**:

- **{{Modified in the last (days)}}**: berre nye filer;
- **{{Size at least}} / {{Size at most}}**: berre filer av ein viss storleik;
- **{{Skip what .gitignore excludes}}**: for programmerarar, følgjer `.gitignore`-filene i prosjektet.
- **{{File also contains}} / {{File does not contain}}**: søkjer berre i filer som også inneheld, eller ikkje inneheld, ein annan tekst; i arkiv gjeld det kvar fil i arkivet.

Filtera er aktive til du fjernar dei (*{{Reset}}*). Medan dei utelukkar filer, er knappen *{{Filters}}* utheva, så du
alltid veit at dei er på.

<a name="s6"></a>

## 6. Lese resultata

Kvar fil i lista viser kor mange treff ho har; opne henne for å sjå linjene. Samandraget over lista gjev totalane.

**Førehandsvisinga** viser heile fila med linjenummer, teiknkoding og type linjeskift, og kvart treff er utheva. Når
*{{Replace}}* er fylt ut, viser ein boks under førehandsvisinga den valde linja før (−) og etter (+) endringa, så du
kan kontrollere resultatet før nokon fil vert rørt.

**{{Filter results…}}** (feltet over lista, **Ctrl+Skift+F**). Medan du skriv, er berre filene og linjene som
inneheld teksten synlege:

- det ser på stigen til fila og på teksten i resultatlinjene;
- det skil ikkje mellom store og små bokstavar og tek teksten bokstavleg (ingen regex: `.py` tyder ".py");
- når eit filnamn stemmer, er alle linjene i fila synlege;
- **×** i feltet, eller å slette teksten, viser alt igjen.

Døme: med tusenvis av resultat skriv du `\test\` for berre å sjå filer i *test*-mapper, eller `import` for berre å sjå
linjer som inneheld "import".

> **Viktig.** Filteret endrar berre **det du ser**. Det endrar ikkje kva som vert erstatta: *{{Replace all}}*
> erstattar i alle filer som er funne, og *{{Replace in checked}}* i alle avkryssa filer, òg dei filteret gøymer.
> Vil du utelate ei fil, fjernar du avkryssinga og brukar *{{Replace in checked}}*.

**Høgreklikkmenyen** i lista: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Svært store resultat.** Høgst 300 linjer per fil og 100 000 linjer totalt vert viste; utover det vert treffa berre
talde (samandraget seier frå). Erstatningar og rapportar omfattar alltid alle treff.

<a name="s7"></a>

## 7. Erstatte

Det finst to måtar:

- **{{Replace all}}** (Ctrl+Skift+R): søkjer på nytt og erstattar **i alle filer som er funne**, avkryssa eller ikkje.
- **{{Replace in checked}}**: erstattar berre det som er kryssa av i resultata. Kvar fil og kvar linje har sin eigen
  avkryssingsboks: fjern avkryssinga for det som skal vere uendra. **Mellomrom** kryssar av eller fjernar
  avkryssinga for dei valde linjene.

**{{Replace preview}}.** Før noko blir skrive, viser eit vindauge endringane éi fil om gongen. Det blir brukt av
*{{Replace all}}*, *{{Replace in checked}}* og *{{Multiple replace}}*; *{{Replace all}}* søkjer først. For kvar fil ser
du kvar linje slik ho er no (−, treffet i raudt) og slik ho blir (+, erstatninga i grønt). Overskrifta viser stien,
nummeret på fila av totalen og kor mange filer som alt er stadfesta; vindauget seier òg om det blir laga
tryggingskopiar.

- **{{Replace in this file}}** (Enter): stadfester denne fila og viser den neste;
- **{{Skip this file}}**: lèt denne fila vere uendra;
- **{{Replace in all remaining files}}**: stadfester denne fila og alle dei følgjande;
- **{{Cancel}}**: erstattar ingenting. Viss nokre filer alt er stadfesta, spør programmet først: *{{Replace}}* (berre
  dei filene), *{{Replace nothing}}* eller *{{Cancel}}* (tilbake til førehandsvisinga).

Ingenting blir skrive før til slutt. *{{Office}}*- og *{{PDF}}*-dokument blir ikkje viste, fordi dei aldri blir
endra. Fjern haken ved *{{Show this preview before every replace}}* for å slå av førehandsvisinga, og slå ho på att i
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Utan førehandsvising ber programmet berre om ei
stadfesting og seier om det blir laga tryggingskopiar.

Tilrådd arbeidsmåte:

1. fyll ut *{{Find}}* og *{{Replace}}* og klikk **{{Search}}**;
2. sjå på resultata og før/etter-boksen under førehandsvisinga;
3. fjern avkryssinga for det som ikkje skal endrast;
4. klikk på **{{Replace all}}** eller **{{Replace in checked}}** og kontroller kvar fil i førehandsvisingsvindauget.

Viss du endrar *{{Find}}* eller alternativa etter søket, ber *{{Replace in checked}}* deg om å søkje på nytt, så det
aldri vert erstatta noko anna enn det du kryssa av. Ei fil som eit anna program har endra etter søket, vert ikkje
rørt.

Filer vert lagra i den opphavlege teiknkodinga og med dei opphavlege linjeskifta (Windows eller Unix).

<a name="s8"></a>

## 8. Angre og tryggleikskopiar

- **Angre** (Ctrl+Z, eller *{{&Search}} → {{&Undo last replace}}*) gjenopprettar filene som vart endra av den siste
  erstatninga.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Om nokre filer er endra etterpå, varslar programmet, og du kan la dei vere som dei er. Talet på erstatningar som blir tekne vare på, vel du i *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Tryggleikskopiar**: vel ei mappe i *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}*. Kvar fil vert
  kopiert dit, med mappestrukturen, før ho vert endra. Kopiane vert liggjande etter at programmet er lukka.

Ved viktig arbeid: set opp ei mappe for tryggleikskopiar, eller bruk eit versjonskontrollsystem som Git.

<a name="s9"></a>

## 9. Regulære uttrykk

Slå på **{{Regex}}** for å bruke regulære uttrykk (`re`-syntaksen i Python). Nokre døme:

| Uttrykk | Finn |
|---|---|
| `colou?r` | `color` og `colour` |
| `\d+` | eitt eller fleire siffer |
| `\bv\d+\.\d+` | versjonar som `v1.2`, `v10.0` |
| `^\s*#` | linjer som byrjar med `#` (kommentarar) |
| `\w+@\w+\.\w+` | enkle e-postadresser |
| `(\d{2})/(\d{2})/(\d{4})` | datoar som `31/12/2026`, med tre grupper |

**Erstatning med grupper.** I *{{Replace}}* er `\1` **heile treffet**, og `\2`, `\3`, … er gruppene i parentes i
uttrykket ditt, i rekkjefølgje. Døme: for å gjere `31/12/2026` om til `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` i erstatninga er eit linjeskift. Utan *{{Regex}}* vert erstatninga brukt nøyaktig slik ho er skriven.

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

**{{Regex helper}}** (**F2** eller knappen *.\*?*). Forklarer uttrykket ditt bit for bit, lèt deg prøve det på din
eigen tekst og viser resultatet av erstatninga før nokon fil vert rørt. Til venstre finst ferdige mønster for
e-postadresser, URL-ar, datoar, tal og meir.

![Regex-hjelpar](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Elleve korte leksjonar, frå det grunnleggjande til
erstatningar med grupper. Kvart døme vert opna i regex-hjelparen med eitt klikk.

<a name="s10"></a>

## 10. Fleire erstatningar samtidig

Knappen **A→B** (eller **Ctrl+M**): *{{Multiple replace}}*. Ei liste med par søk → erstatt, som vert brukte samla i
éin gjennomgang.

- Kvar rad har eigne alternativ *{{Regex}}*, *{{Ignore case}}* og *{{Whole word}}*.
- Alle radene arbeider på den opphavlege teksten, så `A→B` og `B→A` byter verkeleg om to ord.
- Når to rader finn overlappande tekst, vinn den som byrjar først, deretter den lengste.
- Du kan lime inn rader frå Excel, eller importere og eksportere lista som CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** viser kva som ville vorte endra; **{{Replace all}}** brukar lista.

Døme: omset tre etikettar på ein heil nettstad på ein gong:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Heim` |
| `Contact us` | `Kontakt oss` |
| `Search` | `Søk` |

<a name="s11"></a>

## 11. Redigere filer

- **Dobbeltklikk på ei resultatlinje**: fila vert opna i redigeringsprogrammet ditt på den linja (Notepad++ hoppar
  rett dit). Vel redigeringsprogram i *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; utan eit
  vert standard tekstredigeringsprogram brukt.
- **Dobbeltklikk i førehandsvisinga** (eller *{{Edit here}}*): ei snøggredigering vert opna med 30 linjer rundt linja
  du klikka på. **Ctrl+S** lagrar, **Esc** lukkar. Ho held på teiknkodinga og linjeskifta i fila, og lèt fila vere
  urørt viss eit anna program har endra henne i mellomtida.

<a name="s12"></a>

## 12. Lagra søk og historikk

**{{Saved searches}}** (stjerneknappen, **Ctrl+S** for å lagre, **Ctrl+O** for å opne). Dei tek vare på søkjetekst,
erstatning, mappe, masker, alternativ og filter under eit namn du vel. Når du opnar eit, vert felta fylte ut utan at
søket startar, så du kan kontrollere dei først.

**{{History}}.** Kvart felt hugsar dei siste oppføringane dine (opptil 100). Klikk på klokkeknappen for å sjå dei,
eller byrj å skrive for å få forslag. I *{{&Tools}} → {{History…}}* (**Ctrl+H**) kan du redigere, endre rekkjefølgja
på, fjerne eller tømme dei.

<a name="s13"></a>

## 13. Eksportere resultata

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Formatet følgjer filtypen du vel:

- **Excel** (`.xlsx`): treff utheva og med filter, i tillegg ark med filene, søkjeinnstillingane og eventuelle feil;
- **HTML**: éi side for alle nettlesarar, med klikkbare stigar;
- **CSV**, **JSON** eller **tekst** for andre program.

Rapporten inneheld alltid alle treff, òg dei utover dei 300 linjene per fil som vert viste i lista.

<a name="s14"></a>

## 14. Innstillingar

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Kvar endring gjeld med ein gong.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: filer vert først lesne som UTF-8; viss det ikkje går, vert teiknkodinga kjend att automatisk,
  eller programmet prøver dei føretrekte kodingane i rekkjefølgje. Endre dei berre viss nokre filer viser feil teikn.
- **{{History}}**: listene over tidlegare oppføringar i kvart felt.

**Tema og språk.** *{{&View}} → {{Theme}}* tilbyr over 70 lyse og mørke tema (når du held musa over, kjem det ei
førehandsvising); *{{&View}} → {{Language}}* tilbyr 47 språk. Begge kan følgje Windows (*{{Same as Windows}}*).

**Oppdateringar.** Ved oppstart spør programmet høgst éin gong om dagen GitHub kva Release som er den nyaste; det
sender berre namnet og versjonen til programmet, ingen personopplysningar. Viss Release er nyare, tilbyr ei melding
*{{Download}}* (opnar Release-sida i nettlesaren: ingenting blir lasta ned eller installert automatisk),
*{{Skip this version}}* (ingen fleire automatiske varsel for den versjonen) og *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* sjekkar med ein gong og seier alltid resultatet. I
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* slår *{{Check for updates at startup}}* den automatiske
sjekken på eller av, og *{{Check now}}* sjekkar med ein gong.

**Flytte til ein annan PC.** *{{&Tools}} → {{Export settings…}}* lagrar alt (historikk, lagra søk, alternativ) i ei
fil; *{{&Tools}} → {{Import settings…}}* lastar henne inn på den andre PC-en.

**Kvar innstillingane ligg:** `%APPDATA%\RegexReplacePro` (Windows med installasjonsprogram), ved sida av programmet
(berbar versjon), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* opnar mappa.

<a name="s15"></a>

## 15. Kommandolinja

`rdr` brukar same motor som vindauget, for skript og planlagde oppgåver. `rdr --help` viser alle alternativa.

    rdr "TODO" C:\project -m "*.py;*.js"                søk
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             regex-søk med Excel-rapport
    rdr "old" . -r "new"                                viser kva som ville vorte endra
    rdr "old" . -r "new" --apply --backup D:\copies     erstattar og tek vare på kopiar av originalane
    rdr --saved "Namn" -o report.csv                    køyrer eit søk som er lagra i programmet

**Utan `--apply` vert ingenting endra.** Erstatningar frå kommandolinja kan ikkje angrast i vindauget, så bruk
`--backup`. Avslutningskodar: 0 funne, 1 ingenting funne, 2 feil.

<a name="s16"></a>

## 16. Snøggtastar

| Tast | Handling |
|---|---|
| Enter (i felta) / Ctrl+Enter | {{Search}} |
| Esc | {{Stop}} |
| F3 / Skift+F3 | {{Next match}} / {{Previous match}} |
| Ctrl+F | {{Find field}} |
| Ctrl+Skift+F | {{Filter results}} |
| Ctrl+Skift+R | {{Replace &all}} |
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
| Mellomrom | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Spørsmål og problem

**Ei fil eg venta meg, er ikkje i resultata.** Kontroller filmaska, feltet *{{Exclude}}*, alternativet
*{{Subfolders}}* og knappen *{{Filters}}* (utheva når han er aktiv). Kontroller òg at *{{Filter results…}}* er tomt.

**Word-, Excel- eller PDF-filer vart ikkje endra.** Det vert berre søkt i dei: programmet endrar dei aldri.

**Rare teikn i førehandsvisinga.** Fila brukar ei uvanleg teiknkoding: set henne i
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**«Ugyldig uttrykk».** Med *{{Regex}}* slått på har teikn som `( ) [ ] . * + ? \ |` ei særskild tyding. Vil du søkje
etter dei bokstavleg, set du `\` framfor (`\.` finn eit punktum) eller slår av *{{Regex}}*.

**Det første søket er tregt.** Som regel kontrollerer antivirusprogrammet kvar fil når ho vert opna. Seinare søk i
same mappe går mykje raskare takka vere søkjebufferen.

**Eg erstatta noko ved ein feil.** Trykk **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), eller hent filene frå mappa med tryggleikskopiar.

**Ein ny versjon har kome, men programmet seier ikkje frå.** Kontroller at *{{Check for updates at startup}}* er på
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), eller bruk *{{&Help}} → {{Check for updates…}}*. Sjekken
treng internettilgang til github.com.

**Melde frå om eit problem eller ein idé:** opne eit [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
på GitHub.

---

RegexReplace Pro er fri programvare (GNU GPL 3.0). Viss du har nytte av det, kan du støtte utviklinga med ei
[gåve](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
