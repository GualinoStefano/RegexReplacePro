# RegexReplace Pro: brukarrettleiing

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · **Norsk nynorsk** · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

Språket i programmet kan endrast når som helst i *Vis → Språk*.

**Søk frå Filutforskar (Windows).** Kryss av for *Utforskar-meny* i *Verktøy → Innstillingar → Generelt*.
Deretter kan du høgreklikke på kva mappe som helst og velje *Søk her med RegexReplace Pro*.

**Oppdateringar.** Programmet seier frå når ein ny versjon kjem: sjå [kapittel 14](#s14).

<a name="s2"></a>

## 2. Hovudvindauget

![Hovudvindauge](screenshots/main.png)

Ovanfrå og ned:

| Del | Kva han vert brukt til |
|---|---|
| **Finn** | Teksten eller det regulære uttrykket det vert søkt etter. |
| **Byt ut** | Erstatningsteksten. La feltet stå tomt for å slette det som vert funne. |
| **I mappe** | Mappa det vert søkt i. Skriv henne, vel henne med *Bla gjennom* eller dra ei mappe frå Filutforskar til feltet. |
| **Filer** | Filmasker: kva filer det vert søkt i, til dømes `*.py;*.js`. Tomt tyder alle filer. |
| **Utelat** | Mapper som vert hoppa over, til dømes `.git;node_modules`. |
| Alternativknappar | *Ignorer store/små bokstavar*, *Heile ord*, *Regex*, *Punktum = alt*, *Undermapper*, *Arkiv*, *Office*, *PDF* (sjå [kapittel 4](#s4)). |
| **Søk**, **Byt ut alle**, **Byt ut i avmerkte** | Dei tre hovudkommandoane. |
| Resultatliste (venstre) | Kvar fil som er funnen, med dei funne linjene under. |
| **Filtrer resultat** | Eit felt over lista som gøymer resultat du ikkje er interessert i. |
| Førehandsvising (høgre) | Den valde fila med linjenummer og treffa utheva. |
| Statuslinje (nedst) | Framdrift, tid brukt, tal på filer og treff, knappen *Stopp*. |

Ved sida av felta er det små knappar:

- **klokke**: dei siste oppføringane i feltet;
- **stjerne**: *Lagra søk* ([kapittel 12](#s12));
- **.\*?**: *Regex-hjelp* ([kapittel 9](#s9));
- **A→B**: *Byt ut fleire* ([kapittel 10](#s10));
- **Filter**: berre filer med ein viss dato eller storleik ([kapittel 5](#s5)).

Du kan dra i linja mellom resultata og førehandsvisinga for å endre storleiken. **F4** gøymer eller viser
førehandsvisinga (*Vis → Førehandsvising*).

<a name="s3"></a>

## 3. Det første søket ditt

1. Skriv ordet du søkjer etter i **Finn**, til dømes `TODO`.
2. Vel mappa til prosjektet ditt i **I mappe**.
3. Skriv `*.txt` i **Filer** (eller la feltet stå tomt for å søkje i alle filer).
4. Trykk **Enter** eller klikk **Søk**.

Resultata kjem fram medan søket går. **Esc** (eller *Stopp*) stoppar det. Klikk på ei linje til venstre, så viser
førehandsvisinga til høgre henne i fila; **F3** og **Skift+F3** går til neste og førre treff.

*Søk* endrar aldri noko: du kan søkje så mange gonger du vil utan risiko.

<a name="s4"></a>

## 4. Søkjealternativ

| Alternativ | Tyding |
|---|---|
| **Ignorer store/små bokstavar** | `Namn`, `namn` og `NAMN` er like. |
| **Heile ord** | Finn `cat`, men ikkje `category`. Berre ved vanleg tekstsøk; bruk `\b` i eit regulært uttrykk. |
| **Regex** | *Finn* er eit regulært uttrykk (Python-syntaks) i staden for vanleg tekst. |
| **Punktum = alt** | Med *Regex* treffer punktumet `.` òg linjeskift, så eit treff kan gå over fleire linjer. |
| **Undermapper** | Søkjer òg i mappene inne i den valde mappa. |
| **Arkiv** | Søkjer òg i `.zip`, `.tar`, `.tar.gz`, `.tgz` og `.tar.bz2`, og kan erstatte i dei. |
| **Office** | Søkjer òg i Word-, Excel-, PowerPoint- og LibreOffice-dokument. **Berre søk.** |
| **PDF** | Søkjer òg i PDF-filer. **Berre søk.** |

*Office*- og *PDF*-dokument vert gjennomsøkte sjølv om dei ikkje er med i filmaska, men dei **vert aldri
endra**: erstatningar hoppar over dei, og programmet seier frå.

<a name="s5"></a>

## 5. Velje filer

**Filmasker** (*Filer*). Eitt eller fleire mønster skilde med `;`, som gjeld filnamnet:

| Maske | Filer det vert søkt i |
|---|---|
| *(tomt)* | alle filer |
| `*.py` | Python-filer |
| `*.html;*.css;*.js` | nettsider, stilar og skript |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` er eitt teikn) |

**Utelat.** Namn på mapper som vert hoppa over, skilde med `;`, med `*` og `?` tillatne. Som standard vert
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` og `.vs` hoppa over.

Knappen **Filter**:

- **Endra dei siste (dagane)**: berre nye filer;
- **Minste storleik / Største storleik**: berre filer av ein viss storleik;
- **Hopp over det .gitignore utelèt**: for programmerarar, følgjer `.gitignore`-filene i prosjektet.
- **Fila inneheld også / Fila inneheld ikkje**: søkjer berre i filer som også inneheld, eller ikkje inneheld, ein annan tekst; i arkiv gjeld det kvar fil i arkivet.

Filtera er aktive til du fjernar dei (*Tilbakestill*). Medan dei utelukkar filer, er knappen *Filter* utheva, så du
alltid veit at dei er på.

<a name="s6"></a>

## 6. Lese resultata

Kvar fil i lista viser kor mange treff ho har; opne henne for å sjå linjene. Samandraget over lista gjev totalane.

**Førehandsvisinga** viser heile fila med linjenummer, teiknkoding og type linjeskift, og kvart treff er utheva. Når
*Byt ut* er fylt ut, viser ein boks under førehandsvisinga den valde linja før (−) og etter (+) endringa, så du
kan kontrollere resultatet før nokon fil vert rørt.

**Filtrer resultat** (feltet over lista, **Ctrl+Skift+F**). Medan du skriv, er berre filene og linjene som
inneheld teksten synlege:

- det ser på stigen til fila og på teksten i resultatlinjene;
- det skil ikkje mellom store og små bokstavar og tek teksten bokstavleg (ingen regex: `.py` tyder ".py");
- når eit filnamn stemmer, er alle linjene i fila synlege;
- **×** i feltet, eller å slette teksten, viser alt igjen.

Døme: med tusenvis av resultat skriv du `\test\` for berre å sjå filer i *test*-mapper, eller `import` for berre å sjå
linjer som inneheld "import".

> **Viktig.** Filteret endrar berre **det du ser**. Det endrar ikkje kva som vert erstatta: *Byt ut alle*
> erstattar i alle filer som er funne, og *Byt ut i avmerkte* i alle avkryssa filer, òg dei filteret gøymer.
> Vil du utelate ei fil, fjernar du avkryssinga og brukar *Byt ut i avmerkte*.

**Høgreklikkmenyen** i lista: *Opna i redigeringsprogram*, *Kopier linjer*, *Kopier filstig*, *Merk av valde*,
*Fjern avmerking av valde*, *Merk av alle*, *Fjern all avmerking*, *Utvid alle*, *Fald saman alle*.

**Svært store resultat.** Høgst 300 linjer per fil og 100 000 linjer totalt vert viste; utover det vert treffa berre
talde (samandraget seier frå). Erstatningar og rapportar omfattar alltid alle treff.

<a name="s7"></a>

## 7. Erstatte

Det finst to måtar:

- **Byt ut alle** (Ctrl+Skift+R): søkjer på nytt og erstattar **i alle filer som er funne**, avkryssa eller ikkje.
- **Byt ut i avmerkte**: erstattar berre det som er kryssa av i resultata. Kvar fil og kvar linje har sin eigen
  avkryssingsboks: fjern avkryssinga for det som skal vere uendra. **Mellomrom** kryssar av eller fjernar
  avkryssinga for dei valde linjene.

**Førehandsvising av erstatning.** Før noko blir skrive, viser eit vindauge endringane éi fil om gongen. Det blir brukt av
*Byt ut alle*, *Byt ut i avmerkte* og *Byt ut fleire*; *Byt ut alle* søkjer først. For kvar fil ser
du kvar linje slik ho er no (−, treffet i raudt) og slik ho blir (+, erstatninga i grønt). Overskrifta viser stien,
nummeret på fila av totalen og kor mange filer som alt er stadfesta; vindauget seier òg om det blir laga
tryggingskopiar.

- **Erstatt i denne fila** (Enter): stadfester denne fila og viser den neste;
- **Hopp over denne fila**: lèt denne fila vere uendra;
- **Erstatt i alle filene som er att**: stadfester denne fila og alle dei følgjande;
- **Avbryt**: erstattar ingenting. Viss nokre filer alt er stadfesta, spør programmet først: *Byt ut* (berre
  dei filene), *Ikkje erstatt noko* eller *Avbryt* (tilbake til førehandsvisinga).

Ingenting blir skrive før til slutt. *Office*- og *PDF*-dokument blir ikkje viste, fordi dei aldri blir
endra. Fjern haken ved *Vis denne førehandsvisinga før kvar erstatning* for å slå av førehandsvisinga, og slå ho på att i
*Verktøy → Innstillingar → Generelt → Førehandsvising av erstatning*. Utan førehandsvising ber programmet berre om ei
stadfesting og seier om det blir laga tryggingskopiar.

Tilrådd arbeidsmåte:

1. fyll ut *Finn* og *Byt ut* og klikk **Søk**;
2. sjå på resultata og før/etter-boksen under førehandsvisinga;
3. fjern avkryssinga for det som ikkje skal endrast;
4. klikk på **Byt ut alle** eller **Byt ut i avmerkte** og kontroller kvar fil i førehandsvisingsvindauget.

Viss du endrar *Finn* eller alternativa etter søket, ber *Byt ut i avmerkte* deg om å søkje på nytt, så det
aldri vert erstatta noko anna enn det du kryssa av. Ei fil som eit anna program har endra etter søket, vert ikkje
rørt.

Filer vert lagra i den opphavlege teiknkodinga og med dei opphavlege linjeskifta (Windows eller Unix).

<a name="s8"></a>

## 8. Angre og tryggleikskopiar

- **Angre** (Ctrl+Z, eller *Søk → Angra siste utbyting*) gjenopprettar filene som vart endra av den siste
  erstatninga.
- **Erstatningshistorikk** (Ctrl+Shift+Z): Her blir originalane av filene som vart endra av dei siste erstatningane tekne vare på: dei kan gjenopprettast også etter at programmet er lukka. Om nokre filer er endra etterpå, varslar programmet, og du kan la dei vere som dei er. Talet på erstatningar som blir tekne vare på, vel du i *Verktøy → Innstillingar → Generelt → Erstatningshistorikk*.
- **Tryggleikskopiar**: vel ei mappe i *Verktøy → Innstillingar → Generelt → Mappe for reservekopiar*. Kvar fil vert
  kopiert dit, med mappestrukturen, før ho vert endra. Kopiane vert liggjande etter at programmet er lukka.

Ved viktig arbeid: set opp ei mappe for tryggleikskopiar, eller bruk eit versjonskontrollsystem som Git.

<a name="s9"></a>

## 9. Regulære uttrykk

Slå på **Regex** for å bruke regulære uttrykk (`re`-syntaksen i Python). Nokre døme:

| Uttrykk | Finn |
|---|---|
| `colou?r` | `color` og `colour` |
| `\d+` | eitt eller fleire siffer |
| `\bv\d+\.\d+` | versjonar som `v1.2`, `v10.0` |
| `^\s*#` | linjer som byrjar med `#` (kommentarar) |
| `\w+@\w+\.\w+` | enkle e-postadresser |
| `(\d{2})/(\d{2})/(\d{4})` | datoar som `31/12/2026`, med tre grupper |

**Erstatning med grupper.** I *Byt ut* er `\1` **heile treffet**, og `\2`, `\3`, … er gruppene i parentes i
uttrykket ditt, i rekkjefølgje. Døme: for å gjere `31/12/2026` om til `2026-12-31`:

- Finn: `(\d{2})/(\d{2})/(\d{4})`
- Byt ut: `\4-\3-\2`

`\n` i erstatninga er eit linjeskift. Utan *Regex* vert erstatninga brukt nøyaktig slik ho er skriven.

| Byt ut | |
|---|---|
| `\U` | herifrå til \E: store bokstavar |
| `\L` | herifrå til \E: små bokstavar |
| `\E` | slutt på \U eller \L |
| `\u` | neste bokstav stor |
| `\l` | neste bokstav liten |
| `\i` | teljar: 1, 2, 3… (startar på nytt i kvar fil) |
| `\i{001}` | teljar med nullar framfor: 001, 002 |
| `\i{10,5}` | teljar frå 10, 5 om gongen |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex-hjelp** (**F2** eller knappen *.\*?*). Forklarer uttrykket ditt bit for bit, lèt deg prøve det på din
eigen tekst og viser resultatet av erstatninga før nokon fil vert rørt. Til venstre finst ferdige mønster for
e-postadresser, URL-ar, datoar, tal og meir.

![Regex-hjelpar](screenshots/regex-helper.png)

**Rettleiing i regulære uttrykk** (**F1**, *Hjelp → Rettleiing i regulære uttrykk*). Elleve korte leksjonar, frå det grunnleggjande til
erstatningar med grupper. Kvart døme vert opna i regex-hjelparen med eitt klikk.

<a name="s10"></a>

## 10. Fleire erstatningar samtidig

Knappen **A→B** (eller **Ctrl+M**): *Byt ut fleire*. Ei liste med par søk → erstatt, som vert brukte samla i
éin gjennomgang.

- Kvar rad har eigne alternativ *Regex*, *Ignorer store/små bokstavar* og *Heile ord*.
- Alle radene arbeider på den opphavlege teksten, så `A→B` og `B→A` byter verkeleg om to ord.
- Når to rader finn overlappande tekst, vinn den som byrjar først, deretter den lengste.
- Du kan lime inn rader frå Excel, eller importere og eksportere lista som CSV (*Importer*, *Eksporter*).
- **Søk** viser kva som ville vorte endra; **Byt ut alle** brukar lista.

Døme: omset tre etikettar på ein heil nettstad på ein gong:

| Finn | Byt ut |
|---|---|
| `Home` | `Heim` |
| `Contact us` | `Kontakt oss` |
| `Search` | `Søk` |

<a name="s11"></a>

## 11. Redigere filer

- **Dobbeltklikk på ei resultatlinje**: fila vert opna i redigeringsprogrammet ditt på den linja (Notepad++ hoppar
  rett dit). Vel redigeringsprogram i *Verktøy → Innstillingar → Generelt → Eksternt redigeringsprogram*; utan eit
  vert standard tekstredigeringsprogram brukt.
- **Dobbeltklikk i førehandsvisinga** (eller *Rediger her*): ei snøggredigering vert opna med 30 linjer rundt linja
  du klikka på. **Ctrl+S** lagrar, **Esc** lukkar. Ho held på teiknkodinga og linjeskifta i fila, og lèt fila vere
  urørt viss eit anna program har endra henne i mellomtida.

<a name="s12"></a>

## 12. Lagra søk og historikk

**Lagra søk** (stjerneknappen, **Ctrl+S** for å lagre, **Ctrl+O** for å opne). Dei tek vare på søkjetekst,
erstatning, mappe, masker, alternativ og filter under eit namn du vel. Når du opnar eit, vert felta fylte ut utan at
søket startar, så du kan kontrollere dei først.

**Historikk.** Kvart felt hugsar dei siste oppføringane dine (opptil 100). Klikk på klokkeknappen for å sjå dei,
eller byrj å skrive for å få forslag. I *Verktøy → Historikk* (**Ctrl+H**) kan du redigere, endre rekkjefølgja
på, fjerne eller tømme dei.

<a name="s13"></a>

## 13. Eksportere resultata

*Fil → Eksporter resultat* (**Ctrl+E**). Formatet følgjer filtypen du vel:

- **Excel** (`.xlsx`): treff utheva og med filter, i tillegg ark med filene, søkjeinnstillingane og eventuelle feil;
- **HTML**: éi side for alle nettlesarar, med klikkbare stigar;
- **CSV**, **JSON** eller **tekst** for andre program.

Rapporten inneheld alltid alle treff, òg dei utover dei 300 linjene per fil som vert viste i lista.

<a name="s14"></a>

## 14. Innstillingar

*Verktøy → Innstillingar* (**Ctrl+,**). Kvar endring gjeld med ein gong.

- **Generelt**: *Eksternt redigeringsprogram*, *Mappe for reservekopiar*, *Erstatningshistorikk*, *Tema*, *Språk*, *Søkjebuffer*,
  *Søkjeprosessar*, *Utforskar-meny*, *Oppdateringar*.
- **Teiknkoding**: filer vert først lesne som UTF-8; viss det ikkje går, vert teiknkodinga kjend att automatisk,
  eller programmet prøver dei føretrekte kodingane i rekkjefølgje. Endre dei berre viss nokre filer viser feil teikn.
- **Historikk**: listene over tidlegare oppføringar i kvart felt.

**Tema og språk.** *Vis → Tema* tilbyr over 70 lyse og mørke tema (når du held musa over, kjem det ei
førehandsvising); *Vis → Språk* tilbyr 47 språk. Begge kan følgje Windows (*Same som Windows*).

**Oppdateringar.** Ved oppstart spør programmet høgst éin gong om dagen GitHub kva Release som er den nyaste; det
sender berre namnet og versjonen til programmet, ingen personopplysningar. Viss Release er nyare, tilbyr ei melding
*Last ned* (opnar Release-sida i nettlesaren: ingenting blir lasta ned eller installert automatisk),
*Hopp over denne versjonen* (ingen fleire automatiske varsel for den versjonen) og *Seinare*.
*Hjelp → Sjå etter oppdateringar* sjekkar med ein gong og seier alltid resultatet. I
*Verktøy → Innstillingar → Generelt → Oppdateringar* slår *Sjå etter oppdateringar ved oppstart* den automatiske
sjekken på eller av, og *Sjå etter no* sjekkar med ein gong.

**Flytte til ein annan PC.** *Verktøy → Eksporter innstillingar* lagrar alt (historikk, lagra søk, alternativ) i ei
fil; *Verktøy → Importer innstillingar* lastar henne inn på den andre PC-en.

**Kvar innstillingane ligg:** `%APPDATA%\RegexReplacePro` (Windows med installasjonsprogram), ved sida av programmet
(berbar versjon), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Verktøy → Opna innstillingsmappa* opnar mappa.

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
| Enter (i felta) / Ctrl+Enter | Søk |
| Esc | Stopp |
| F3 / Skift+F3 | Neste treff / Førre treff |
| Ctrl+F | Søkjefeltet |
| Ctrl+Skift+F | Filtrer resultat |
| Ctrl+Skift+R | Byt ut alle |
| Ctrl+Z | Angra siste utbyting |
| Ctrl+Shift+Z | Erstatningshistorikk |
| Ctrl+M | Byt ut fleire |
| Ctrl+S / Ctrl+O | Lagre dette søket / Lagra søk |
| Ctrl+E | Eksporter resultat |
| Ctrl+H | Historikk |
| Ctrl+, | Innstillingar |
| F1 | Rettleiing i regulære uttrykk |
| F2 | Regex-hjelp |
| F4 | Førehandsvising |
| Enter (Førehandsvising av erstatning) | Erstatt i denne fila |
| Mellomrom | Merk av valde / Fjern avmerking av valde |
| Ctrl+Q | Avslutt |

<a name="s17"></a>

## 17. Spørsmål og problem

**Ei fil eg venta meg, er ikkje i resultata.** Kontroller filmaska, feltet *Utelat*, alternativet
*Undermapper* og knappen *Filter* (utheva når han er aktiv). Kontroller òg at *Filtrer resultat* er tomt.

**Word-, Excel- eller PDF-filer vart ikkje endra.** Det vert berre søkt i dei: programmet endrar dei aldri.

**Rare teikn i førehandsvisinga.** Fila brukar ei uvanleg teiknkoding: set henne i
*Verktøy → Innstillingar → Teiknkoding*.

**«Ugyldig uttrykk».** Med *Regex* slått på har teikn som `( ) [ ] . * + ? \ |` ei særskild tyding. Vil du søkje
etter dei bokstavleg, set du `\` framfor (`\.` finn eit punktum) eller slår av *Regex*.

**Det første søket er tregt.** Som regel kontrollerer antivirusprogrammet kvar fil når ho vert opna. Seinare søk i
same mappe går mykje raskare takka vere søkjebufferen.

**Eg erstatta noko ved ein feil.** Trykk **Ctrl+Z** (*Erstatningshistorikk*: Ctrl+Shift+Z), eller hent filene frå mappa med tryggleikskopiar.

**Ein ny versjon har kome, men programmet seier ikkje frå.** Kontroller at *Sjå etter oppdateringar ved oppstart* er på
(*Verktøy → Innstillingar → Generelt → Oppdateringar*), eller bruk *Hjelp → Sjå etter oppdateringar*. Sjekken
treng internettilgang til github.com.

**Melde frå om eit problem eller ein idé:** opne eit [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
på GitHub.

---

RegexReplace Pro er fri programvare (GNU GPL 3.0). Viss du har nytte av det, kan du støtte utviklinga med ei
[gåve](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
