# RegexReplace Pro: brukerveiledning

{{LANGUAGES}}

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

Språket i programmet kan endres når som helst i *{{&View}} → {{Language}}*.

**Søk fra Filutforsker (Windows).** Kryss av for *{{Explorer menu}}* i *{{&Tools}} → {{Settings…}} → {{General}}*.
Deretter kan du høyreklikke på en hvilken som helst mappe og velge *{{Search here with RegexReplace Pro}}*.

**Oppdateringer.** Programmet sier fra når en ny versjon kommer: se [kapittel 14](#s14).

<a name="s2"></a>

## 2. Hovedvinduet

![Hovedvindu](screenshots/main.png)

Ovenfra og ned:

| Del | Hva den brukes til |
|---|---|
| **{{Find}}** | Teksten eller det regulære uttrykket det søkes etter. |
| **{{Replace}}** | Erstatningsteksten. La feltet stå tomt for å slette det som blir funnet. |
| **{{In folder}}** | Mappen det søkes i. Skriv den, velg den med *{{Browse…}}* eller dra en mappe fra Filutforsker til feltet. |
| **{{Files}}** | Filmasker: hvilke filer det søkes i, for eksempel `*.py;*.js`. Tomt betyr alle filer. |
| **{{Exclude}}** | Mapper som hoppes over, for eksempel `.git;node_modules`. |
| Alternativknapper | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (se [kapittel 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | De tre hovedkommandoene. |
| Resultatliste (venstre) | Hver fil som er funnet, med de funnede linjene under. |
| **{{Filter results…}}** | Et felt over listen som skjuler resultater du ikke er interessert i. |
| Forhåndsvisning (høyre) | Den valgte filen med linjenumre og treffene uthevet. |
| Statuslinje (nederst) | Fremdrift, medgått tid, antall filer og treff, knappen *{{Stop}}*. |

Ved siden av feltene er det små knapper:

- **klokke**: de siste oppføringene i feltet;
- **stjerne**: *{{Saved searches}}* ([kapittel 12](#s12));
- **.\*?**: *{{Regex helper}}* ([kapittel 9](#s9));
- **A→B**: *{{Multiple replace}}* ([kapittel 10](#s10));
- **{{Filters}}**: bare filer med en bestemt dato eller størrelse ([kapittel 5](#s5)).

Du kan dra i linjen mellom resultatene og forhåndsvisningen for å endre størrelsen. **F4** skjuler eller viser
forhåndsvisningen (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Ditt første søk

1. Skriv ordet du søker etter i **{{Find}}**, for eksempel `TODO`.
2. Velg mappen til prosjektet ditt i **{{In folder}}**.
3. Skriv `*.txt` i **{{Files}}** (eller la feltet stå tomt for å søke i alle filer).
4. Trykk **Enter** eller klikk **{{Search}}**.

Resultatene vises mens søket pågår. **Esc** (eller *{{Stop}}*) stopper det. Klikk på en linje til venstre, så viser
forhåndsvisningen til høyre den i filen; **F3** og **Skift+F3** går til neste og forrige treff.

*{{Search}}* endrer aldri noe: du kan søke så mange ganger du vil uten risiko.

<a name="s4"></a>

## 4. Søkealternativer

| Alternativ | Betydning |
|---|---|
| **{{Ignore case}}** | `Navn`, `navn` og `NAVN` er like. |
| **{{Whole word}}** | Finner `cat`, men ikke `category`. Bare ved vanlig tekstsøk; bruk `\b` i et regulært uttrykk. |
| **{{Regex}}** | *{{Find}}* er et regulært uttrykk (Python-syntaks) i stedet for vanlig tekst. |
| **{{Dot all}}** | Med *{{Regex}}* treffer punktumet `.` også linjeskift, så et treff kan gå over flere linjer. |
| **{{Subfolders}}** | Søker også i mappene inne i den valgte mappen. |
| **{{Archives}}** | Søker også i `.zip`, `.tar`, `.tar.gz`, `.tgz` og `.tar.bz2`, og kan erstatte i dem. |
| **{{Office}}** | Søker også i Word-, Excel-, PowerPoint- og LibreOffice-dokumenter. **Bare søk.** |
| **{{PDF}}** | Søker også i PDF-filer. **Bare søk.** |

*{{Office}}*- og *{{PDF}}*-dokumenter gjennomsøkes selv om de ikke er med i filmasken, men de **endres aldri**:
erstatninger hopper over dem, og programmet sier fra.

<a name="s5"></a>

## 5. Velge filer

**Filmasker** (*{{Files}}*). Ett eller flere mønstre skilt med `;`, som gjelder filnavnet:

| Maske | Filer det søkes i |
|---|---|
| *(tomt)* | alle filer |
| `*.py` | Python-filer |
| `*.html;*.css;*.js` | nettsider, stiler og skript |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` er ett tegn) |

**{{Exclude}}.** Navn på mapper som hoppes over, skilt med `;`, med `*` og `?` tillatt. Som standard hoppes `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` og `.vs` over.

Knappen **{{Filters}}**:

- **{{Modified in the last (days)}}**: bare nye filer;
- **{{Size at least}} / {{Size at most}}**: bare filer av en bestemt størrelse;
- **{{Skip what .gitignore excludes}}**: for programmerere, følger prosjektets `.gitignore`-filer.
- **{{File also contains}} / {{File does not contain}}**: søker bare i filer som også inneholder, eller ikke inneholder, en annen tekst; i arkiver gjelder det hver fil i arkivet.

Filtrene er aktive til du fjerner dem (*{{Reset}}*). Mens de utelukker filer, er knappen *{{Filters}}* uthevet, så du
alltid vet at de er på.

<a name="s6"></a>

## 6. Lese resultatene

Hver fil i listen viser hvor mange treff den har; åpne den for å se linjene. Sammendraget over listen gir totalene.

**Forhåndsvisningen** viser hele filen med linjenumre, tegnkoding og type linjeskift, og hvert treff er uthevet. Når
*{{Replace}}* er fylt ut, viser en boks under forhåndsvisningen den valgte linjen før (−) og etter (+) endringen, så
du kan kontrollere resultatet før noen fil blir rørt.

**{{Filter results…}}** (feltet over listen, **Ctrl+Skift+F**). Mens du skriver, er bare filene og linjene som
inneholder teksten synlige:

- det ser på filens bane og på teksten i resultatlinjene;
- det skiller ikke mellom store og små bokstaver og tar teksten bokstavelig (ingen regex: `.py` betyr ".py");
- når et filnavn stemmer, er alle linjene i filen synlige;
- **×** i feltet, eller å slette teksten, viser alt igjen.

Eksempler: med tusenvis av resultater skriver du `\test\` for bare å se filer i *test*-mapper, eller `import` for bare
å se linjer som inneholder "import".

> **Viktig.** Filteret endrer bare **det du ser**. Det endrer ikke hva som erstattes: *{{Replace all}}* erstatter i
> alle filer som er funnet, og *{{Replace in checked}}* i alle avkryssede filer, også dem filteret skjuler. Vil du
> utelate en fil, fjerner du avkryssingen og bruker *{{Replace in checked}}*.

**Høyreklikkmenyen** i listen: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Svært store resultater.** Høyst 300 linjer per fil og 100 000 linjer totalt vises; utover det telles treffene bare
(sammendraget sier fra). Erstatninger og rapporter omfatter alltid alle treff.

<a name="s7"></a>

## 7. Erstatte

Det finnes to måter:

- **{{Replace all}}** (Ctrl+Skift+R): søker på nytt og erstatter **i alle filer som er funnet**, avkrysset eller ikke.
- **{{Replace in checked}}**: erstatter bare det som er krysset av i resultatene. Hver fil og hver linje har sin egen
  avkrysningsboks: fjern avkryssingen for det som skal forbli uendret. **Mellomrom** krysser av eller fjerner
  avkryssingen for de valgte linjene.

**{{Replace preview}}.** Før noe blir skrevet, viser et vindu endringene én fil om gangen. Det brukes av
*{{Replace all}}*, *{{Replace in checked}}* og *{{Multiple replace}}*; *{{Replace all}}* søker først. For hver fil ser
du hver linje slik den er nå (−, treffet i rødt) og slik den blir (+, erstatningen i grønt). Overskriften viser
banen, filens nummer av totalen og hvor mange filer som allerede er bekreftet; vinduet sier også om det blir laget
sikkerhetskopier.

- **{{Replace in this file}}** (Enter): bekrefter denne filen og viser den neste;
- **{{Skip this file}}**: lar denne filen være uendret;
- **{{Replace in all remaining files}}**: bekrefter denne filen og alle de følgende;
- **{{Cancel}}**: erstatter ingenting. Hvis noen filer allerede er bekreftet, spør programmet først: *{{Replace}}*
  (bare de filene), *{{Replace nothing}}* eller *{{Cancel}}* (tilbake til forhåndsvisningen).

Ingenting blir skrevet før til slutt. *{{Office}}*- og *{{PDF}}*-dokumenter vises ikke, fordi de aldri endres. Fjern
haken ved *{{Show this preview before every replace}}* for å slå av forhåndsvisningen, og slå den på igjen i
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Uten forhåndsvisning ber programmet bare om en
bekreftelse og sier om det blir laget sikkerhetskopier.

Anbefalt arbeidsmåte:

1. fyll ut *{{Find}}* og *{{Replace}}* og klikk **{{Search}}**;
2. se på resultatene og før/etter-boksen under forhåndsvisningen;
3. fjern avkryssingen for det som ikke skal endres;
4. klikk på **{{Replace all}}** eller **{{Replace in checked}}** og kontroller hver fil i forhåndsvisningsvinduet.

Hvis du endrer *{{Find}}* eller alternativene etter søket, ber *{{Replace in checked}}* deg om å søke på nytt, så det
aldri erstattes noe annet enn det du krysset av. En fil som et annet program har endret etter søket, blir ikke rørt.

Filer lagres i sin opprinnelige tegnkoding og med sine opprinnelige linjeskift (Windows eller Unix).

<a name="s8"></a>

## 8. Angre og sikkerhetskopier

- **Angre** (Ctrl+Z, eller *{{&Search}} → {{&Undo last replace}}*) gjenoppretter filene som ble endret av den siste
  erstatningen.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Hvis noen filer er endret etterpå, varsler programmet, og du kan la dem være som de er. Antall erstatninger som beholdes, velges i *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Sikkerhetskopier**: velg en mappe i *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}*. Hver fil
  kopieres dit, med mappestrukturen, før den endres. Kopiene blir liggende etter at programmet er lukket.

Ved viktig arbeid: angi en mappe for sikkerhetskopier, eller bruk et versjonskontrollsystem som Git.

<a name="s9"></a>

## 9. Regulære uttrykk

Slå på **{{Regex}}** for å bruke regulære uttrykk (Pythons `re`-syntaks). Noen eksempler:

| Uttrykk | Finner |
|---|---|
| `colou?r` | `color` og `colour` |
| `\d+` | ett eller flere sifre |
| `\bv\d+\.\d+` | versjoner som `v1.2`, `v10.0` |
| `^\s*#` | linjer som begynner med `#` (kommentarer) |
| `\w+@\w+\.\w+` | enkle e-postadresser |
| `(\d{2})/(\d{2})/(\d{4})` | datoer som `31/12/2026`, med tre grupper |

**Erstatning med grupper.** I *{{Replace}}* er `\1` **hele treffet**, og `\2`, `\3`, … er gruppene i parentes i
uttrykket ditt, i rekkefølge. Eksempel: for å gjøre `31/12/2026` om til `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` i erstatningen er et linjeskift. Uten *{{Regex}}* brukes erstatningen nøyaktig slik den er skrevet.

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

**{{Regex helper}}** (**F2** eller knappen *.\*?*). Forklarer uttrykket ditt bit for bit, lar deg prøve det på din
egen tekst og viser resultatet av erstatningen før noen fil blir rørt. Til venstre finnes ferdige mønstre for
e-postadresser, URL-er, datoer, tall og mer.

![Regex-hjelper](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Elleve korte leksjoner, fra det grunnleggende til
erstatninger med grupper. Hvert eksempel åpnes i regex-hjelperen med ett klikk.

<a name="s10"></a>

## 10. Flere erstatninger samtidig

Knappen **A→B** (eller **Ctrl+M**): *{{Multiple replace}}*. En liste med par søk → erstatt, som brukes samlet i én
gjennomgang.

- Hver rad har egne alternativer *{{Regex}}*, *{{Ignore case}}* og *{{Whole word}}*.
- Alle radene arbeider på den opprinnelige teksten, så `A→B` og `B→A` bytter virkelig om to ord.
- Når to rader finner overlappende tekst, vinner den som begynner først, deretter den lengste.
- Du kan lime inn rader fra Excel, eller importere og eksportere listen som CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** viser hva som ville blitt endret; **{{Replace all}}** bruker listen.

Eksempel: oversett tre etiketter på et helt nettsted på én gang:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Hjem` |
| `Contact us` | `Kontakt oss` |
| `Search` | `Søk` |

<a name="s11"></a>

## 11. Redigere filer

- **Dobbeltklikk på en resultatlinje**: filen åpnes i redigeringsprogrammet ditt på den linjen (Notepad++ hopper rett
  dit). Velg redigeringsprogram i *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; uten et brukes
  standard tekstredigeringsprogram.
- **Dobbeltklikk i forhåndsvisningen** (eller *{{Edit here}}*): en hurtigredigering åpnes med 30 linjer rundt linjen
  du klikket på. **Ctrl+S** lagrer, **Esc** lukker. Den beholder filens tegnkoding og linjeskift, og lar filen være
  urørt hvis et annet program har endret den i mellomtiden.

<a name="s12"></a>

## 12. Lagrede søk og historikk

**{{Saved searches}}** (stjerneknappen, **Ctrl+S** for å lagre, **Ctrl+O** for å åpne). De tar vare på søketekst,
erstatning, mappe, masker, alternativer og filtre under et navn du velger. Når du åpner et, fylles feltene ut uten at
søket startes, så du kan kontrollere dem først.

**{{History}}.** Hvert felt husker de siste oppføringene dine (opptil 100). Klikk på klokkeknappen for å se dem, eller
begynn å skrive for å få forslag. I *{{&Tools}} → {{History…}}* (**Ctrl+H**) kan du redigere, endre rekkefølge på,
fjerne eller tømme dem.

<a name="s13"></a>

## 13. Eksportere resultatene

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Formatet følger filtypen du velger:

- **Excel** (`.xlsx`): treff uthevet og med filtre, pluss ark med filene, søkeinnstillingene og eventuelle feil;
- **HTML**: én side for alle nettlesere, med klikkbare baner;
- **CSV**, **JSON** eller **tekst** for andre programmer.

Rapporten inneholder alltid alle treff, også dem utover de 300 linjene per fil som vises i listen.

<a name="s14"></a>

## 14. Innstillinger

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Hver endring gjelder umiddelbart.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: filer leses først som UTF-8; hvis det mislykkes, gjenkjennes tegnkodingen automatisk, eller
  programmet prøver de foretrukne kodingene i rekkefølge. Endre dem bare hvis noen filer viser feil tegn.
- **{{History}}**: listene over tidligere oppføringer i hvert felt.

**Temaer og språk.** *{{&View}} → {{Theme}}* tilbyr over 70 lyse og mørke temaer (når du holder musen over, vises en
forhåndsvisning); *{{&View}} → {{Language}}* tilbyr 47 språk. Begge kan følge Windows (*{{Same as Windows}}*).

**Oppdateringer.** Ved oppstart spør programmet høyst én gang om dagen GitHub hvilken Release som er den nyeste;
det sender bare programmets navn og versjon, ingen personopplysninger. Hvis Release er nyere, tilbyr en melding
*{{Download}}* (åpner Release-siden i nettleseren: ingenting lastes ned eller installeres automatisk),
*{{Skip this version}}* (ingen flere automatiske varsler for den versjonen) og *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* sjekker med en gang og sier alltid resultatet. I
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* slår *{{Check for updates at startup}}* den automatiske
sjekken på eller av, og *{{Check now}}* sjekker med en gang.

**Flytte til en annen PC.** *{{&Tools}} → {{Export settings…}}* lagrer alt (historikk, lagrede søk, alternativer) i en
fil; *{{&Tools}} → {{Import settings…}}* laster den inn på den andre PC-en.

**Hvor innstillingene ligger:** `%APPDATA%\RegexReplacePro` (Windows med installasjonsprogram), ved siden av programmet
(bærbar versjon), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* åpner mappen.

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
| Enter (i feltene) / Ctrl+Enter | {{Search}} |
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

## 17. Spørsmål og problemer

**En fil jeg ventet meg, er ikke i resultatene.** Kontroller filmasken, feltet *{{Exclude}}*, alternativet
*{{Subfolders}}* og knappen *{{Filters}}* (uthevet når den er aktiv). Kontroller også at *{{Filter results…}}* er
tomt.

**Word-, Excel- eller PDF-filer ble ikke endret.** Det søkes bare i dem: programmet endrer dem aldri.

**Rare tegn i forhåndsvisningen.** Filen bruker en uvanlig tegnkoding: angi den i
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**«Ugyldig uttrykk».** Med *{{Regex}}* slått på har tegn som `( ) [ ] . * + ? \ |` en spesiell betydning. Vil du søke
etter dem bokstavelig, setter du `\` foran (`\.` finner et punktum) eller slår av *{{Regex}}*.

**Det første søket er tregt.** Som regel kontrollerer antivirusprogrammet hver fil når den åpnes. Senere søk i samme
mappe går mye raskere takket være søkebufferen.

**Jeg erstattet noe ved en feil.** Trykk **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), eller hent filene fra mappen med sikkerhetskopier.

**En ny versjon har kommet, men programmet sier ikke fra.** Kontroller at *{{Check for updates at startup}}* er på
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), eller bruk *{{&Help}} → {{Check for updates…}}*. Sjekken
trenger internettilgang til github.com.

**Melde et problem eller en idé:** åpne et [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) på
GitHub.

---

RegexReplace Pro er fri programvare (GNU GPL 3.0). Hvis du har nytte av det, kan du støtte utviklingen med en
[donasjon](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
