# RegexReplace Pro: brukerveiledning

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · **Norsk bokmål** · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Denne veiledningen forklarer trinn for trinn hvordan du bruker programmet. Knapper og menyer heter det programmet
viser på dette språket. Listen over funksjoner, nedlastinger og bygging fra kildekoden finner du i
[README](../README.md).

## Innhold

1. [Installere og starte](#s1)
2. [Hovedvinduet](#s2)
3. [Ditt første søk](#s3)
4. [Søkealternativer](#s4)
5. [Velge filer](#s5)
6. [Lese resultatene](#s6)
7. [Erstatte](#s7)
8. [Angre og sikkerhetskopier](#s8)
9. [Regulære uttrykk](#s9)
10. [Flere erstatninger samtidig](#s10)
11. [Redigere filer](#s11)
12. [Lagrede søk og historikk](#s12)
13. [Eksportere resultatene](#s13)
14. [Innstillinger](#s14)
15. [Kommandolinjen](#s15)
16. [Hurtigtaster](#s16)
17. [Spørsmål og problemer](#s17)

---

<a name="s1"></a>

## 1. Installere og starte

Last ned filen for systemet ditt fra siden
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, installasjonsprogram** (`…-setup.exe`): kjør det, velg språk og om du vil installere bare for deg selv
  (uten administratorpassord) eller for alle brukere. Du kan legge til et ikon på skrivebordet.
- **Windows, bærbar** (`…-windows-x64.zip`): pakk den ut hvor du vil, også på en minnepinne, og start
  `RegexReplacePro.exe`. Innstillingene lagres i `settings.dat` ved siden av programmet.
- **Linux**: gjør filen `.AppImage` kjørbar (`chmod +x`) og dobbeltklikk på den.
- **macOS**: åpne `.dmg` og dra appen til *Programmer*. Første gang høyreklikker du og velger *Åpne*.

I Windows er programmet signert med et personlig sertifikat, så Windows kan melde om en *ukjent utgiver*. Hvis
SmartScreen vises, klikker du *Mer informasjon → Kjør likevel*.

Språket i programmet kan endres når som helst i *Vis → Språk*.

**Søk fra Filutforsker (Windows).** Kryss av for *Utforsker-meny* i *Verktøy → Innstillinger → Generelt*.
Deretter kan du høyreklikke på en hvilken som helst mappe og velge *Søk her med RegexReplace Pro*.

**Oppdateringer.** Programmet sier fra når en ny versjon kommer: se [kapittel 14](#s14).

<a name="s2"></a>

## 2. Hovedvinduet

![Hovedvindu](screenshots/main.png)

Ovenfra og ned:

| Del | Hva den brukes til |
|---|---|
| **Finn** | Teksten eller det regulære uttrykket det søkes etter. |
| **Erstatt** | Erstatningsteksten. La feltet stå tomt for å slette det som blir funnet. |
| **I mappe** | Mappen det søkes i. Skriv den, velg den med *Bla gjennom* eller dra en mappe fra Filutforsker til feltet. |
| **Filer** | Filmasker: hvilke filer det søkes i, for eksempel `*.py;*.js`. Tomt betyr alle filer. |
| **Utelat** | Mapper som hoppes over, for eksempel `.git;node_modules`. |
| Alternativknapper | *Ignorer store/små bokstaver*, *Hele ord*, *Regex*, *Punktum = alt*, *Undermapper*, *Arkiver*, *Office*, *PDF* (se [kapittel 4](#s4)). |
| **Søk**, **Erstatt alle**, **Erstatt i avmerkede** | De tre hovedkommandoene. |
| Resultatliste (venstre) | Hver fil som er funnet, med de funnede linjene under. |
| **Filtrer resultater** | Et felt over listen som skjuler resultater du ikke er interessert i. |
| Forhåndsvisning (høyre) | Den valgte filen med linjenumre og treffene uthevet. |
| Statuslinje (nederst) | Fremdrift, medgått tid, antall filer og treff, knappen *Stopp*. |

Ved siden av feltene er det små knapper:

- **klokke**: de siste oppføringene i feltet;
- **stjerne**: *Lagrede søk* ([kapittel 12](#s12));
- **.\*?**: *Regex-hjelp* ([kapittel 9](#s9));
- **A→B**: *Erstatt flere* ([kapittel 10](#s10));
- **Filtre**: bare filer med en bestemt dato eller størrelse ([kapittel 5](#s5)).

Du kan dra i linjen mellom resultatene og forhåndsvisningen for å endre størrelsen. **F4** skjuler eller viser
forhåndsvisningen (*Vis → Forhåndsvisning*).

<a name="s3"></a>

## 3. Ditt første søk

1. Skriv ordet du søker etter i **Finn**, for eksempel `TODO`.
2. Velg mappen til prosjektet ditt i **I mappe**.
3. Skriv `*.txt` i **Filer** (eller la feltet stå tomt for å søke i alle filer).
4. Trykk **Enter** eller klikk **Søk**.

Resultatene vises mens søket pågår. **Esc** (eller *Stopp*) stopper det. Klikk på en linje til venstre, så viser
forhåndsvisningen til høyre den i filen; **F3** og **Skift+F3** går til neste og forrige treff.

*Søk* endrer aldri noe: du kan søke så mange ganger du vil uten risiko.

<a name="s4"></a>

## 4. Søkealternativer

| Alternativ | Betydning |
|---|---|
| **Ignorer store/små bokstaver** | `Navn`, `navn` og `NAVN` er like. |
| **Hele ord** | Finner `cat`, men ikke `category`. Bare ved vanlig tekstsøk; bruk `\b` i et regulært uttrykk. |
| **Regex** | *Finn* er et regulært uttrykk (Python-syntaks) i stedet for vanlig tekst. |
| **Punktum = alt** | Med *Regex* treffer punktumet `.` også linjeskift, så et treff kan gå over flere linjer. |
| **Undermapper** | Søker også i mappene inne i den valgte mappen. |
| **Arkiver** | Søker også i `.zip`, `.tar`, `.tar.gz`, `.tgz` og `.tar.bz2`, og kan erstatte i dem. |
| **Office** | Søker også i Word-, Excel-, PowerPoint- og LibreOffice-dokumenter. **Bare søk.** |
| **PDF** | Søker også i PDF-filer. **Bare søk.** |

*Office*- og *PDF*-dokumenter gjennomsøkes selv om de ikke er med i filmasken, men de **endres aldri**:
erstatninger hopper over dem, og programmet sier fra.

<a name="s5"></a>

## 5. Velge filer

**Filmasker** (*Filer*). Ett eller flere mønstre skilt med `;`, som gjelder filnavnet:

| Maske | Filer det søkes i |
|---|---|
| *(tomt)* | alle filer |
| `*.py` | Python-filer |
| `*.html;*.css;*.js` | nettsider, stiler og skript |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` er ett tegn) |

**Utelat.** Navn på mapper som hoppes over, skilt med `;`, med `*` og `?` tillatt. Som standard hoppes `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` og `.vs` over.

Knappen **Filtre**:

- **Endret de siste (dagene)**: bare nye filer;
- **Minste størrelse / Største størrelse**: bare filer av en bestemt størrelse;
- **Hopp over det .gitignore utelater**: for programmerere, følger prosjektets `.gitignore`-filer.
- **Filen inneholder også / Filen inneholder ikke**: søker bare i filer som også inneholder, eller ikke inneholder, en annen tekst; i arkiver gjelder det hver fil i arkivet.

Filtrene er aktive til du fjerner dem (*Tilbakestill*). Mens de utelukker filer, er knappen *Filtre* uthevet, så du
alltid vet at de er på.

<a name="s6"></a>

## 6. Lese resultatene

Hver fil i listen viser hvor mange treff den har; åpne den for å se linjene. Sammendraget over listen gir totalene.

**Forhåndsvisningen** viser hele filen med linjenumre, tegnkoding og type linjeskift, og hvert treff er uthevet. Når
*Erstatt* er fylt ut, viser en boks under forhåndsvisningen den valgte linjen før (−) og etter (+) endringen, så
du kan kontrollere resultatet før noen fil blir rørt.

**Filtrer resultater** (feltet over listen, **Ctrl+Skift+F**). Mens du skriver, er bare filene og linjene som
inneholder teksten synlige:

- det ser på filens bane og på teksten i resultatlinjene;
- det skiller ikke mellom store og små bokstaver og tar teksten bokstavelig (ingen regex: `.py` betyr ".py");
- når et filnavn stemmer, er alle linjene i filen synlige;
- **×** i feltet, eller å slette teksten, viser alt igjen.

Eksempler: med tusenvis av resultater skriver du `\test\` for bare å se filer i *test*-mapper, eller `import` for bare
å se linjer som inneholder "import".

> **Viktig.** Filteret endrer bare **det du ser**. Det endrer ikke hva som erstattes: *Erstatt alle* erstatter i
> alle filer som er funnet, og *Erstatt i avmerkede* i alle avkryssede filer, også dem filteret skjuler. Vil du
> utelate en fil, fjerner du avkryssingen og bruker *Erstatt i avmerkede*.

**Høyreklikkmenyen** i listen: *Åpne i redigeringsprogram*, *Kopier linjer*, *Kopier filbane*, *Merk av valgte*,
*Fjern avmerking av valgte*, *Merk av alle*, *Fjern all avmerking*, *Utvid alle*, *Skjul alle*.

**Svært store resultater.** Høyst 300 linjer per fil og 100 000 linjer totalt vises; utover det telles treffene bare
(sammendraget sier fra). Erstatninger og rapporter omfatter alltid alle treff.

<a name="s7"></a>

## 7. Erstatte

Det finnes to måter:

- **Erstatt alle** (Ctrl+Skift+R): søker på nytt og erstatter **i alle filer som er funnet**, avkrysset eller ikke.
- **Erstatt i avmerkede**: erstatter bare det som er krysset av i resultatene. Hver fil og hver linje har sin egen
  avkrysningsboks: fjern avkryssingen for det som skal forbli uendret. **Mellomrom** krysser av eller fjerner
  avkryssingen for de valgte linjene.

**Forhåndsvisning av erstatning.** Før noe blir skrevet, viser et vindu endringene én fil om gangen. Det brukes av
*Erstatt alle*, *Erstatt i avmerkede* og *Erstatt flere*; *Erstatt alle* søker først. For hver fil ser
du hver linje slik den er nå (−, treffet i rødt) og slik den blir (+, erstatningen i grønt). Overskriften viser
banen, filens nummer av totalen og hvor mange filer som allerede er bekreftet; vinduet sier også om det blir laget
sikkerhetskopier.

- **Erstatt i denne filen** (Enter): bekrefter denne filen og viser den neste;
- **Hopp over denne filen**: lar denne filen være uendret;
- **Erstatt i alle gjenværende filer**: bekrefter denne filen og alle de følgende;
- **Avbryt**: erstatter ingenting. Hvis noen filer allerede er bekreftet, spør programmet først: *Erstatt*
  (bare de filene), *Ikke erstatt noe* eller *Avbryt* (tilbake til forhåndsvisningen).

Ingenting blir skrevet før til slutt. *Office*- og *PDF*-dokumenter vises ikke, fordi de aldri endres. Fjern
haken ved *Vis denne forhåndsvisningen før hver erstatning* for å slå av forhåndsvisningen, og slå den på igjen i
*Verktøy → Innstillinger → Generelt → Forhåndsvisning av erstatning*. Uten forhåndsvisning ber programmet bare om en
bekreftelse og sier om det blir laget sikkerhetskopier.

Anbefalt arbeidsmåte:

1. fyll ut *Finn* og *Erstatt* og klikk **Søk**;
2. se på resultatene og før/etter-boksen under forhåndsvisningen;
3. fjern avkryssingen for det som ikke skal endres;
4. klikk på **Erstatt alle** eller **Erstatt i avmerkede** og kontroller hver fil i forhåndsvisningsvinduet.

Hvis du endrer *Finn* eller alternativene etter søket, ber *Erstatt i avmerkede* deg om å søke på nytt, så det
aldri erstattes noe annet enn det du krysset av. En fil som et annet program har endret etter søket, blir ikke rørt.

Filer lagres i sin opprinnelige tegnkoding og med sine opprinnelige linjeskift (Windows eller Unix).

<a name="s8"></a>

## 8. Angre og sikkerhetskopier

- **Angre** (Ctrl+Z, eller *Søk → Angre siste erstatning*) gjenoppretter filene som ble endret av den siste
  erstatningen.
- **Erstatningshistorikk** (Ctrl+Shift+Z): Her beholdes originalene av filene som ble endret av de siste erstatningene: de kan gjenopprettes også etter at programmet er lukket. Hvis noen filer er endret etterpå, varsler programmet, og du kan la dem være som de er. Antall erstatninger som beholdes, velges i *Verktøy → Innstillinger → Generelt → Erstatningshistorikk*.
- **Sikkerhetskopier**: velg en mappe i *Verktøy → Innstillinger → Generelt → Mappe for sikkerhetskopier*. Hver fil
  kopieres dit, med mappestrukturen, før den endres. Kopiene blir liggende etter at programmet er lukket.

Ved viktig arbeid: angi en mappe for sikkerhetskopier, eller bruk et versjonskontrollsystem som Git.

<a name="s9"></a>

## 9. Regulære uttrykk

Slå på **Regex** for å bruke regulære uttrykk (Pythons `re`-syntaks). Noen eksempler:

| Uttrykk | Finner |
|---|---|
| `colou?r` | `color` og `colour` |
| `\d+` | ett eller flere sifre |
| `\bv\d+\.\d+` | versjoner som `v1.2`, `v10.0` |
| `^\s*#` | linjer som begynner med `#` (kommentarer) |
| `\w+@\w+\.\w+` | enkle e-postadresser |
| `(\d{2})/(\d{2})/(\d{4})` | datoer som `31/12/2026`, med tre grupper |

**Erstatning med grupper.** I *Erstatt* er `\1` **hele treffet**, og `\2`, `\3`, … er gruppene i parentes i
uttrykket ditt, i rekkefølge. Eksempel: for å gjøre `31/12/2026` om til `2026-12-31`:

- Finn: `(\d{2})/(\d{2})/(\d{4})`
- Erstatt: `\4-\3-\2`

`\n` i erstatningen er et linjeskift. Uten *Regex* brukes erstatningen nøyaktig slik den er skrevet.

| Erstatt | |
|---|---|
| `\U` | herfra til \E: store bokstaver |
| `\L` | herfra til \E: små bokstaver |
| `\E` | slutt på \U eller \L |
| `\u` | neste bokstav stor |
| `\l` | neste bokstav liten |
| `\i` | teller: 1, 2, 3… (starter på nytt i hver fil) |
| `\i{001}` | teller med nuller foran: 001, 002 |
| `\i{10,5}` | teller fra 10, 5 om gangen |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex-hjelp** (**F2** eller knappen *.\*?*). Forklarer uttrykket ditt bit for bit, lar deg prøve det på din
egen tekst og viser resultatet av erstatningen før noen fil blir rørt. Til venstre finnes ferdige mønstre for
e-postadresser, URL-er, datoer, tall og mer.

![Regex-hjelper](screenshots/regex-helper.png)

**Veiledning i regulære uttrykk** (**F1**, *Hjelp → Veiledning i regulære uttrykk*). Elleve korte leksjoner, fra det grunnleggende til
erstatninger med grupper. Hvert eksempel åpnes i regex-hjelperen med ett klikk.

<a name="s10"></a>

## 10. Flere erstatninger samtidig

Knappen **A→B** (eller **Ctrl+M**): *Erstatt flere*. En liste med par søk → erstatt, som brukes samlet i én
gjennomgang.

- Hver rad har egne alternativer *Regex*, *Ignorer store/små bokstaver* og *Hele ord*.
- Alle radene arbeider på den opprinnelige teksten, så `A→B` og `B→A` bytter virkelig om to ord.
- Når to rader finner overlappende tekst, vinner den som begynner først, deretter den lengste.
- Du kan lime inn rader fra Excel, eller importere og eksportere listen som CSV (*Importer*, *Eksporter*).
- **Søk** viser hva som ville blitt endret; **Erstatt alle** bruker listen.

Eksempel: oversett tre etiketter på et helt nettsted på én gang:

| Finn | Erstatt |
|---|---|
| `Home` | `Hjem` |
| `Contact us` | `Kontakt oss` |
| `Search` | `Søk` |

<a name="s11"></a>

## 11. Redigere filer

- **Dobbeltklikk på en resultatlinje**: filen åpnes i redigeringsprogrammet ditt på den linjen (Notepad++ hopper rett
  dit). Velg redigeringsprogram i *Verktøy → Innstillinger → Generelt → Eksternt redigeringsprogram*; uten et brukes
  standard tekstredigeringsprogram.
- **Dobbeltklikk i forhåndsvisningen** (eller *Rediger her*): en hurtigredigering åpnes med 30 linjer rundt linjen
  du klikket på. **Ctrl+S** lagrer, **Esc** lukker. Den beholder filens tegnkoding og linjeskift, og lar filen være
  urørt hvis et annet program har endret den i mellomtiden.

<a name="s12"></a>

## 12. Lagrede søk og historikk

**Lagrede søk** (stjerneknappen, **Ctrl+S** for å lagre, **Ctrl+O** for å åpne). De tar vare på søketekst,
erstatning, mappe, masker, alternativer og filtre under et navn du velger. Når du åpner et, fylles feltene ut uten at
søket startes, så du kan kontrollere dem først.

**Historikk.** Hvert felt husker de siste oppføringene dine (opptil 100). Klikk på klokkeknappen for å se dem, eller
begynn å skrive for å få forslag. I *Verktøy → Historikk* (**Ctrl+H**) kan du redigere, endre rekkefølge på,
fjerne eller tømme dem.

<a name="s13"></a>

## 13. Eksportere resultatene

*Fil → Eksporter resultater* (**Ctrl+E**). Formatet følger filtypen du velger:

- **Excel** (`.xlsx`): treff uthevet og med filtre, pluss ark med filene, søkeinnstillingene og eventuelle feil;
- **HTML**: én side for alle nettlesere, med klikkbare baner;
- **CSV**, **JSON** eller **tekst** for andre programmer.

Rapporten inneholder alltid alle treff, også dem utover de 300 linjene per fil som vises i listen.

<a name="s14"></a>

## 14. Innstillinger

*Verktøy → Innstillinger* (**Ctrl+,**). Hver endring gjelder umiddelbart.

- **Generelt**: *Eksternt redigeringsprogram*, *Mappe for sikkerhetskopier*, *Erstatningshistorikk*, *Tema*, *Språk*, *Søkebuffer*,
  *Søkeprosesser*, *Utforsker-meny*, *Oppdateringer*.
- **Tegnkoding**: filer leses først som UTF-8; hvis det mislykkes, gjenkjennes tegnkodingen automatisk, eller
  programmet prøver de foretrukne kodingene i rekkefølge. Endre dem bare hvis noen filer viser feil tegn.
- **Historikk**: listene over tidligere oppføringer i hvert felt.

**Temaer og språk.** *Vis → Tema* tilbyr over 70 lyse og mørke temaer (når du holder musen over, vises en
forhåndsvisning); *Vis → Språk* tilbyr 47 språk. Begge kan følge Windows (*Samme som Windows*).

**Oppdateringer.** Ved oppstart spør programmet høyst én gang om dagen GitHub hvilken Release som er den nyeste;
det sender bare programmets navn og versjon, ingen personopplysninger. Hvis Release er nyere, tilbyr en melding
*Last ned* (åpner Release-siden i nettleseren: ingenting lastes ned eller installeres automatisk),
*Hopp over denne versjonen* (ingen flere automatiske varsler for den versjonen) og *Senere*.
*Hjelp → Se etter oppdateringer* sjekker med en gang og sier alltid resultatet. I
*Verktøy → Innstillinger → Generelt → Oppdateringer* slår *Se etter oppdateringer ved oppstart* den automatiske
sjekken på eller av, og *Se etter nå* sjekker med en gang.

**Flytte til en annen PC.** *Verktøy → Eksporter innstillinger* lagrer alt (historikk, lagrede søk, alternativer) i en
fil; *Verktøy → Importer innstillinger* laster den inn på den andre PC-en.

**Hvor innstillingene ligger:** `%APPDATA%\RegexReplacePro` (Windows med installasjonsprogram), ved siden av programmet
(bærbar versjon), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Verktøy → Åpne innstillingsmappen* åpner mappen.

<a name="s15"></a>

## 15. Kommandolinjen

`rdr` bruker samme motor som vinduet, for skript og planlagte oppgaver. `rdr --help` viser alle alternativer.

    rdr "TODO" C:\project -m "*.py;*.js"                søk
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             regex-søk med Excel-rapport
    rdr "old" . -r "new"                                viser hva som ville blitt endret
    rdr "old" . -r "new" --apply --backup D:\copies     erstatter og beholder kopier av originalene
    rdr --saved "Navn" -o report.csv                    kjører et søk som er lagret i programmet

**Uten `--apply` endres ingenting.** Erstatninger fra kommandolinjen kan ikke angres i vinduet, så bruk `--backup`.
Avslutningskoder: 0 funnet, 1 ingenting funnet, 2 feil.

<a name="s16"></a>

## 16. Hurtigtaster

| Tast | Handling |
|---|---|
| Enter (i feltene) / Ctrl+Enter | Søk |
| Esc | Stopp |
| F3 / Skift+F3 | Neste treff / Forrige treff |
| Ctrl+F | Søkefeltet |
| Ctrl+Skift+F | Filtrer resultater |
| Ctrl+Skift+R | Erstatt alle |
| Ctrl+Z | Angre siste erstatning |
| Ctrl+Shift+Z | Erstatningshistorikk |
| Ctrl+M | Erstatt flere |
| Ctrl+S / Ctrl+O | Lagre dette søket / Lagrede søk |
| Ctrl+E | Eksporter resultater |
| Ctrl+H | Historikk |
| Ctrl+, | Innstillinger |
| F1 | Veiledning i regulære uttrykk |
| F2 | Regex-hjelp |
| F4 | Forhåndsvisning |
| Enter (Forhåndsvisning av erstatning) | Erstatt i denne filen |
| Mellomrom | Merk av valgte / Fjern avmerking av valgte |
| Ctrl+Q | Avslutt |

<a name="s17"></a>

## 17. Spørsmål og problemer

**En fil jeg ventet meg, er ikke i resultatene.** Kontroller filmasken, feltet *Utelat*, alternativet
*Undermapper* og knappen *Filtre* (uthevet når den er aktiv). Kontroller også at *Filtrer resultater* er
tomt.

**Word-, Excel- eller PDF-filer ble ikke endret.** Det søkes bare i dem: programmet endrer dem aldri.

**Rare tegn i forhåndsvisningen.** Filen bruker en uvanlig tegnkoding: angi den i
*Verktøy → Innstillinger → Tegnkoding*.

**«Ugyldig uttrykk».** Med *Regex* slått på har tegn som `( ) [ ] . * + ? \ |` en spesiell betydning. Vil du søke
etter dem bokstavelig, setter du `\` foran (`\.` finner et punktum) eller slår av *Regex*.

**Det første søket er tregt.** Som regel kontrollerer antivirusprogrammet hver fil når den åpnes. Senere søk i samme
mappe går mye raskere takket være søkebufferen.

**Jeg erstattet noe ved en feil.** Trykk **Ctrl+Z** (*Erstatningshistorikk*: Ctrl+Shift+Z), eller hent filene fra mappen med sikkerhetskopier.

**En ny versjon har kommet, men programmet sier ikke fra.** Kontroller at *Se etter oppdateringer ved oppstart* er på
(*Verktøy → Innstillinger → Generelt → Oppdateringer*), eller bruk *Hjelp → Se etter oppdateringer*. Sjekken
trenger internettilgang til github.com.

**Melde et problem eller en idé:** åpne et [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) på
GitHub.

---

RegexReplace Pro er fri programvare (GNU GPL 3.0). Hvis du har nytte av det, kan du støtte utviklingen med en
[donasjon](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
