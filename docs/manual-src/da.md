# RegexReplace Pro: brugervejledning

{{LANGUAGES}}

Denne vejledning forklarer trin for trin, hvordan du bruger programmet. Knapper og menuer hedder det, som programmet
viser på dette sprog. Listen over funktioner, downloads og bygning fra kildekoden findes i [README](../README.md).

## Indhold

1. [Installation og start](#s1)
2. [Hovedvinduet](#s2)
3. [Din første søgning](#s3)
4. [Søgeindstillinger](#s4)
5. [Valg af filer](#s5)
6. [Læsning af resultaterne](#s6)
7. [Erstatning](#s7)
8. [Fortryd og sikkerhedskopier](#s8)
9. [Regulære udtryk](#s9)
10. [Flere erstatninger på én gang](#s10)
11. [Redigering af filer](#s11)
12. [Gemte søgninger og historik](#s12)
13. [Eksport af resultaterne](#s13)
14. [Indstillinger](#s14)
15. [Kommandolinje](#s15)
16. [Tastaturgenveje](#s16)
17. [Spørgsmål og problemer](#s17)

---

<a name="s1"></a>

## 1. Installation og start

Download filen til dit system fra siden
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, installationsprogram** (`…-setup.exe`): kør det, vælg sprog, og om du vil installere kun for dig selv
  (ingen administratoradgangskode) eller for alle brugere. Du kan tilføje et ikon på skrivebordet.
- **Windows, bærbar** (`…-windows-x64.zip`): pak den ud, hvor du vil, også på et USB-stik, og start
  `RegexReplacePro.exe`. Indstillingerne gemmes i `settings.dat` ved siden af programmet.
- **Linux**: gør filen `.AppImage` eksekverbar (`chmod +x`), og dobbeltklik på den.
- **macOS**: åbn `.dmg`, og træk appen til *Programmer*. Første gang højreklikker du og vælger *Åbn*.

I Windows er programmet signeret med et personligt certifikat, så Windows kan melde om en *ukendt udgiver*. Hvis
SmartScreen vises, klikker du på *Flere oplysninger → Kør alligevel*.

Programmets sprog kan til enhver tid ændres i *{{&View}} → {{Language}}*.

**Søg fra Stifinder (Windows).** Sæt flueben ved *{{Explorer menu}}* i *{{&Tools}} → {{Settings…}} → {{General}}*.
Derefter kan du højreklikke på en hvilken som helst mappe og vælge *{{Search here with RegexReplace Pro}}*.

**Opdateringer.** Programmet giver besked, når der kommer en ny version: se [kapitel 14](#s14).

<a name="s2"></a>

## 2. Hovedvinduet

![Hovedvindue](screenshots/main.png)

Oppefra og ned:

| Del | Hvad den bruges til |
|---|---|
| **{{Find}}** | Teksten eller det regulære udtryk, der søges efter. |
| **{{Replace}}** | Erstatningsteksten. Lad feltet være tomt for at slette det fundne. |
| **{{In folder}}** | Mappen, der søges i. Skriv den, vælg den med *{{Browse…}}*, eller træk en mappe fra Stifinder hen på feltet. |
| **{{Files}}** | Filmasker: hvilke filer der søges i, f.eks. `*.py;*.js`. Tomt betyder alle filer. |
| **{{Exclude}}** | Mapper, der springes over, f.eks. `.git;node_modules`. |
| Indstillingsknapper | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (se [kapitel 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | De tre hovedkommandoer. |
| Resultatliste (venstre) | Hver fundet fil med de fundne linjer nedenunder. |
| **{{Filter results…}}** | Et felt over listen, der skjuler resultater, du ikke er interesseret i. |
| Forhåndsvisning (højre) | Den valgte fil med linjenumre og fundene fremhævet. |
| Statuslinje (nederst) | Fremskridt, forløbet tid, antal filer og fund, knappen *{{Stop}}*. |

Ved siden af felterne er der små knapper:

- **ur**: de seneste indtastninger i feltet;
- **stjerne**: *{{Saved searches}}* ([kapitel 12](#s12));
- **.\*?**: *{{Regex helper}}* ([kapitel 9](#s9));
- **A→B**: *{{Multiple replace}}* ([kapitel 10](#s10));
- **{{Filters}}**: kun filer med en bestemt dato eller størrelse ([kapitel 5](#s5)).

Du kan trække i linjen mellem resultaterne og forhåndsvisningen for at ændre størrelsen. **F4** skjuler eller viser
forhåndsvisningen (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Din første søgning

1. Skriv det ord, du søger, i **{{Find}}**, f.eks. `TODO`.
2. Vælg mappen med dit projekt i **{{In folder}}**.
3. Skriv `*.txt` i **{{Files}}** (eller lad feltet være tomt for at søge i alle filer).
4. Tryk på **Enter**, eller klik på **{{Search}}**.

Resultaterne vises, mens søgningen kører. **Esc** (eller *{{Stop}}*) stopper den. Klik på en linje til venstre, så
viser forhåndsvisningen til højre den i filen; **F3** og **Skift+F3** går til næste og forrige fund.

*{{Search}}* ændrer aldrig noget: du kan søge så mange gange, du vil, uden risiko.

<a name="s4"></a>

## 4. Søgeindstillinger

| Indstilling | Betydning |
|---|---|
| **{{Ignore case}}** | `Navn`, `navn` og `NAVN` er ens. |
| **{{Whole word}}** | Finder `cat`, men ikke `category`. Kun ved almindelig tekstsøgning; brug `\b` i et regulært udtryk. |
| **{{Regex}}** | *{{Find}}* er et regulært udtryk (Python-syntaks) i stedet for almindelig tekst. |
| **{{Dot all}}** | Med *{{Regex}}* matcher punktummet `.` også linjeskift, så et fund kan strække sig over flere linjer. |
| **{{Subfolders}}** | Søger også i mapperne inde i den valgte mappe. |
| **{{Archives}}** | Søger også i `.zip`, `.tar`, `.tar.gz`, `.tgz` og `.tar.bz2` og kan erstatte i dem. |
| **{{Office}}** | Søger også i Word-, Excel-, PowerPoint- og LibreOffice-dokumenter. **Kun søgning.** |
| **{{PDF}}** | Søger også i PDF-filer. **Kun søgning.** |

*{{Office}}*- og *{{PDF}}*-dokumenter gennemsøges, selv om de ikke er med i filmasken, men de **ændres aldrig**:
erstatninger springer dem over, og programmet siger det.

<a name="s5"></a>

## 5. Valg af filer

**Filmasker** (*{{Files}}*). Et eller flere mønstre adskilt af `;`, som gælder filnavnet:

| Maske | Filer, der søges i |
|---|---|
| *(tomt)* | alle filer |
| `*.py` | Python-filer |
| `*.html;*.css;*.js` | websider, typografier og scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` er ét tegn) |

**{{Exclude}}.** Navne på mapper, der springes over, adskilt af `;`, med `*` og `?` tilladt. Som standard springes
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` og `.vs` over.

Knappen **{{Filters}}**:

- **{{Modified in the last (days)}}**: kun nye filer;
- **{{Size at least}} / {{Size at most}}**: kun filer af en bestemt størrelse;
- **{{Skip what .gitignore excludes}}**: for programmører, følger projektets `.gitignore`-filer.
- **{{File also contains}} / {{File does not contain}}**: søger kun i filer, der også indeholder, eller ikke indeholder, en anden tekst; i arkiver gælder det for hver fil i arkivet.

Filtrene er aktive, indtil du rydder dem (*{{Reset}}*). Mens de udelukker filer, er knappen *{{Filters}}* fremhævet,
så du altid ved, at de er slået til.

<a name="s6"></a>

## 6. Læsning af resultaterne

Hver fil i listen viser, hvor mange fund den har; fold den ud for at se linjerne. Oversigten over listen giver
totalerne.

**Forhåndsvisningen** viser hele filen med linjenumre, tegnsæt og type af linjeskift, og hvert fund er fremhævet. Når
*{{Replace}}* er udfyldt, viser en boks under forhåndsvisningen den valgte linje før (−) og efter (+) ændringen, så
du kan kontrollere resultatet, før nogen fil røres.

**{{Filter results…}}** (feltet over listen, **Ctrl+Skift+F**). Mens du skriver, er kun de filer og linjer, der
indeholder teksten, synlige:

- det ser på filens sti og på teksten i resultatlinjerne;
- det skelner ikke mellem store og små bogstaver og tager teksten bogstaveligt (ingen regex: `.py` betyder ".py");
- når et filnavn passer, er alle dets linjer synlige;
- **×** i feltet, eller at slette teksten, viser alt igen.

Eksempler: med tusindvis af resultater skriver du `\test\` for kun at se filer i *test*-mapper, eller `import` for
kun at se linjer, der indeholder "import".

> **Vigtigt.** Filteret ændrer kun **det, du ser**. Det ændrer ikke, hvad der erstattes: *{{Replace all}}*
> erstatter i alle fundne filer, og *{{Replace in checked}}* i alle markerede filer, også dem filteret skjuler. Vil
> du udelade en fil, fjerner du fluebenet og bruger *{{Replace in checked}}*.

**Højreklikmenuen** i listen: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Meget store resultater.** Højst 300 linjer pr. fil og 100.000 linjer i alt vises; derudover tælles fundene kun
(oversigten siger det). Erstatninger og rapporter omfatter altid alle fund.

<a name="s7"></a>

## 7. Erstatning

Der er to måder:

- **{{Replace all}}** (Ctrl+Skift+R): søger igen og erstatter **i alle fundne filer**, markerede eller ej.
- **{{Replace in checked}}**: erstatter kun det, der er markeret i resultaterne. Hver fil og hver linje har sit eget
  afkrydsningsfelt: fjern fluebenet ved det, der skal forblive uændret. **Mellemrum** sætter eller fjerner flueben
  ved de valgte linjer.

**{{Replace preview}}.** Før noget bliver skrevet, viser et vindue ændringerne én fil ad gangen. Det bruges af
*{{Replace all}}*, *{{Replace in checked}}* og *{{Multiple replace}}*; *{{Replace all}}* søger først. For hver fil ser
du hver linje, som den er nu (−, match i rødt), og som den bliver (+, erstatning i grønt). Overskriften viser stien,
filens nummer ud af det samlede antal og hvor mange filer der allerede er bekræftet; vinduet fortæller også, om der
laves sikkerhedskopier.

- **{{Replace in this file}}** (Enter): bekræfter denne fil og viser den næste;
- **{{Skip this file}}**: lader denne fil være uændret;
- **{{Replace in all remaining files}}**: bekræfter denne fil og alle de følgende;
- **{{Cancel}}**: erstatter intet. Hvis nogle filer allerede er bekræftet, spørger programmet først: *{{Replace}}* (kun
  de filer), *{{Replace nothing}}* eller *{{Cancel}}* (tilbage til eksemplet).

Intet bliver skrevet før til sidst. *{{Office}}*- og *{{PDF}}*-dokumenter vises ikke, fordi de aldrig ændres. Fjern
fluebenet ved *{{Show this preview before every replace}}* for at slå eksemplet fra, og slå det til igen i
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Uden eksempel beder programmet kun om en
bekræftelse og fortæller, om der laves sikkerhedskopier.

Anbefalet arbejdsgang:

1. udfyld *{{Find}}* og *{{Replace}}*, og klik på **{{Search}}**;
2. se resultaterne og før/efter-boksen under forhåndsvisningen;
3. fjern fluebenet ved det, der ikke må ændres;
4. klik på **{{Replace all}}** eller **{{Replace in checked}}** og kontroller hver fil i eksempelvinduet.

Hvis du ændrer *{{Find}}* eller indstillingerne efter søgningen, beder *{{Replace in checked}}* dig om at søge igen,
så der aldrig erstattes noget andet end det, du markerede. En fil, som et andet program har ændret efter søgningen,
lades urørt.

Filer gemmes i deres oprindelige tegnsæt og med deres oprindelige linjeskift (Windows eller Unix).

<a name="s8"></a>

## 8. Fortryd og sikkerhedskopier

- **Fortryd** (Ctrl+Z, eller *{{&Search}} → {{&Undo last replace}}*) gendanner de filer, der blev ændret ved den
  seneste erstatning.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Hvis nogle filer er ændret bagefter, advarer programmet, og du kan lade dem være. Antallet af erstatninger, der gemmes, vælges i *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Sikkerhedskopier**: vælg en mappe i *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}*. Hver fil
  kopieres dertil, med sin mappestruktur, før den ændres. Kopierne bliver liggende, efter at programmet er lukket.

Ved vigtigt arbejde: angiv en mappe til sikkerhedskopier, eller brug et versionsstyringssystem som Git.

<a name="s9"></a>

## 9. Regulære udtryk

Slå **{{Regex}}** til for at bruge regulære udtryk (Pythons `re`-syntaks). Nogle eksempler:

| Udtryk | Finder |
|---|---|
| `colou?r` | `color` og `colour` |
| `\d+` | et eller flere cifre |
| `\bv\d+\.\d+` | versioner som `v1.2`, `v10.0` |
| `^\s*#` | linjer, der begynder med `#` (kommentarer) |
| `\w+@\w+\.\w+` | simple e-mailadresser |
| `(\d{2})/(\d{2})/(\d{4})` | datoer som `31/12/2026`, med tre grupper |

**Erstatning med grupper.** I *{{Replace}}* er `\1` **hele fundet**, og `\2`, `\3`, … er grupperne i parentes i dit
udtryk, i rækkefølge. Eksempel: for at lave `31/12/2026` om til `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` i erstatningen er et linjeskift. Uden *{{Regex}}* bruges erstatningen præcis, som den er skrevet.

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

**{{Regex helper}}** (**F2** eller knappen *.\*?*). Forklarer dit udtryk bid for bid, lader dig prøve det på din egen
tekst og viser resultatet af erstatningen, før nogen fil røres. Til venstre er der færdige mønstre til e-mailadresser,
URL'er, datoer, tal og mere.

![Regex-hjælper](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Elleve korte lektioner, fra det grundlæggende til
erstatninger med grupper. Hvert eksempel åbnes i regex-hjælperen med ét klik.

<a name="s10"></a>

## 10. Flere erstatninger på én gang

Knappen **A→B** (eller **Ctrl+M**): *{{Multiple replace}}*. En liste med par søg → erstat, der anvendes samlet i én
gennemgang.

- Hver række har sine egne indstillinger *{{Regex}}*, *{{Ignore case}}* og *{{Whole word}}*.
- Alle rækker arbejder på den oprindelige tekst, så `A→B` og `B→A` virkelig bytter om på to ord.
- Når to rækker finder overlappende tekst, vinder den, der begynder først, derefter den længste.
- Du kan indsætte rækker fra Excel, eller importere og eksportere listen som CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** viser, hvad der ville ændre sig; **{{Replace all}}** anvender listen.

Eksempel: oversæt tre etiketter på et helt websted på én gang:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Forside` |
| `Contact us` | `Kontakt` |
| `Search` | `Søg` |

<a name="s11"></a>

## 11. Redigering af filer

- **Dobbeltklik på en resultatlinje**: filen åbnes i din editor på den linje (Notepad++ hopper direkte dertil). Vælg
  editor i *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; uden en bruges standardteksteditoren.
- **Dobbeltklik i forhåndsvisningen** (eller *{{Edit here}}*): en hurtig editor åbnes med 30 linjer omkring den
  klikkede linje. **Ctrl+S** gemmer, **Esc** lukker. Den bevarer filens tegnsæt og linjeskift og lader filen være
  urørt, hvis et andet program har ændret den i mellemtiden.

<a name="s12"></a>

## 12. Gemte søgninger og historik

**{{Saved searches}}** (stjerneknappen, **Ctrl+S** for at gemme, **Ctrl+O** for at åbne). De gemmer søgetekst,
erstatning, mappe, masker, indstillinger og filtre under et navn efter eget valg. Når du åbner en, udfyldes felterne
uden at søgningen startes, så du kan kontrollere dem først.

**{{History}}.** Hvert felt husker dine seneste indtastninger (op til 100). Klik på urknappen for at se dem, eller
begynd at skrive for at få forslag. I *{{&Tools}} → {{History…}}* (**Ctrl+H**) kan du redigere, omarrangere, fjerne
eller rydde dem.

<a name="s13"></a>

## 13. Eksport af resultaterne

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Formatet følger den filtype, du vælger:

- **Excel** (`.xlsx`): fund fremhævet og med filtre, plus ark med filerne, søgeindstillingerne og eventuelle fejl;
- **HTML**: én side til enhver browser, med klikbare stier;
- **CSV**, **JSON** eller **tekst** til andre programmer.

Rapporten indeholder altid alle fund, også dem ud over de 300 linjer pr. fil, som listen viser.

<a name="s14"></a>

## 14. Indstillinger

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Hver ændring gælder med det samme.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: filer læses først som UTF-8; hvis det mislykkes, genkendes tegnsættet automatisk, eller
  programmet prøver de foretrukne tegnsæt i rækkefølge. Ændr dem kun, hvis nogle filer viser forkerte tegn.
- **{{History}}**: listerne med tidligere indtastninger i hvert felt.

**Temaer og sprog.** *{{&View}} → {{Theme}}* tilbyder over 70 lyse og mørke temaer (når du holder musen over, vises
en forhåndsvisning); *{{&View}} → {{Language}}* tilbyder 47 sprog. Begge kan følge Windows (*{{Same as Windows}}*).

**Opdateringer.** Ved start spørger programmet højst én gang om dagen GitHub, hvilken Release der er den nyeste;
det sender kun programmets navn og version, ingen personlige data. Hvis Release er nyere, tilbyder en meddelelse
*{{Download}}* (åbner Release-siden i browseren: intet hentes eller installeres automatisk), *{{Skip this version}}*
(ikke flere automatiske beskeder for den version) og *{{Later}}*. *{{&Help}} → {{Check for updates…}}* tjekker med det
samme og fortæller altid resultatet. I *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* slår
*{{Check for updates at startup}}* det automatiske tjek til eller fra, og *{{Check now}}* tjekker med det samme.

**Flytning til en anden pc.** *{{&Tools}} → {{Export settings…}}* gemmer alt (historik, gemte søgninger,
indstillinger) i en fil; *{{&Tools}} → {{Import settings…}}* indlæser den på den anden pc.

**Hvor indstillingerne ligger:** `%APPDATA%\RegexReplacePro` (Windows med installationsprogram), ved siden af
programmet (bærbar version), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro`
(macOS). *{{&Tools}} → {{Open settings folder}}* åbner mappen.

<a name="s15"></a>

## 15. Kommandolinje

`rdr` bruger samme motor som vinduet, til scripts og planlagte opgaver. `rdr --help` viser alle indstillinger.

    rdr "TODO" C:\project -m "*.py;*.js"                søgning
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             regex-søgning med en Excel-rapport
    rdr "old" . -r "new"                                viser, hvad der ville ændre sig
    rdr "old" . -r "new" --apply --backup D:\copies     erstatter og beholder kopier af originalerne
    rdr --saved "Navn" -o report.csv                    kører en søgning, der er gemt i programmet

**Uden `--apply` ændres intet.** Erstatninger fra kommandolinjen kan ikke fortrydes i vinduet, så brug `--backup`.
Afslutningskoder: 0 fundet, 1 intet fundet, 2 fejl.

<a name="s16"></a>

## 16. Tastaturgenveje

| Tast | Handling |
|---|---|
| Enter (i felterne) / Ctrl+Enter | {{Search}} |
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
| Mellemrum | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Spørgsmål og problemer

**En fil, jeg forventede, er ikke i resultaterne.** Kontrollér filmasken, feltet *{{Exclude}}*, indstillingen
*{{Subfolders}}* og knappen *{{Filters}}* (fremhævet, når den er aktiv). Kontrollér også, at *{{Filter results…}}*
er tomt.

**Word-, Excel- eller PDF-filer blev ikke ændret.** De gennemsøges kun: programmet ændrer dem aldrig.

**Mærkelige tegn i forhåndsvisningen.** Filen bruger et usædvanligt tegnsæt: angiv det i
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**"Ugyldigt udtryk".** Med *{{Regex}}* slået til har tegn som `( ) [ ] . * + ? \ |` en særlig betydning. Vil du søge
efter dem bogstaveligt, sætter du `\` foran (`\.` finder et punktum) eller slår *{{Regex}}* fra.

**Den første søgning er langsom.** Som regel kontrollerer antivirusprogrammet hver fil, når den åbnes. Senere
søgninger i samme mappe er meget hurtigere takket være søgecachen.

**Jeg erstattede noget ved en fejl.** Tryk på **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z) eller hent filerne fra mappen med sikkerhedskopier.

**Der er kommet en ny version, men programmet siger det ikke.** Kontroller, at *{{Check for updates at startup}}*
er slået til (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), eller brug
*{{&Help}} → {{Check for updates…}}*. Tjekket kræver internetadgang til github.com.

**Rapportér et problem eller en idé:** åbn et [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) på
GitHub.

---

RegexReplace Pro er fri software (GNU GPL 3.0). Hvis du har glæde af det, kan du støtte udviklingen med en
[donation](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
