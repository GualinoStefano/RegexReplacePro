# RegexReplace Pro: brugervejledning

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · **Dansk** · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

Programmets sprog kan til enhver tid ændres i *Vis → Sprog*.

**Søg fra Stifinder (Windows).** Sæt flueben ved *Stifinder-menu* i *Værktøjer → Indstillinger → Generelt*.
Derefter kan du højreklikke på en hvilken som helst mappe og vælge *Søg her med RegexReplace Pro*.

**Opdateringer.** Programmet giver besked, når der kommer en ny version: se [kapitel 14](#s14).

<a name="s2"></a>

## 2. Hovedvinduet

![Hovedvindue](screenshots/main.png)

Oppefra og ned:

| Del | Hvad den bruges til |
|---|---|
| **Find** | Teksten eller det regulære udtryk, der søges efter. |
| **Erstat** | Erstatningsteksten. Lad feltet være tomt for at slette det fundne. |
| **I mappe** | Mappen, der søges i. Skriv den, vælg den med *Gennemse*, eller træk en mappe fra Stifinder hen på feltet. |
| **Filer** | Filmasker: hvilke filer der søges i, f.eks. `*.py;*.js`. Tomt betyder alle filer. |
| **Udelad** | Mapper, der springes over, f.eks. `.git;node_modules`. |
| Indstillingsknapper | *Ignorer store/små bogstaver*, *Hele ord*, *Regex*, *Punktum = alt*, *Undermapper*, *Arkiver*, *Office*, *PDF* (se [kapitel 4](#s4)). |
| **Søg**, **Erstat alle**, **Erstat i markerede** | De tre hovedkommandoer. |
| Resultatliste (venstre) | Hver fundet fil med de fundne linjer nedenunder. |
| **Filtrer resultater** | Et felt over listen, der skjuler resultater, du ikke er interesseret i. |
| Forhåndsvisning (højre) | Den valgte fil med linjenumre og fundene fremhævet. |
| Statuslinje (nederst) | Fremskridt, forløbet tid, antal filer og fund, knappen *Stop*. |

Ved siden af felterne er der små knapper:

- **ur**: de seneste indtastninger i feltet;
- **stjerne**: *Gemte søgninger* ([kapitel 12](#s12));
- **.\*?**: *Regex-hjælp* ([kapitel 9](#s9));
- **A→B**: *Erstat flere* ([kapitel 10](#s10));
- **Filtre**: kun filer med en bestemt dato eller størrelse ([kapitel 5](#s5)).

Du kan trække i linjen mellem resultaterne og forhåndsvisningen for at ændre størrelsen. **F4** skjuler eller viser
forhåndsvisningen (*Vis → Eksempelrude*).

<a name="s3"></a>

## 3. Din første søgning

1. Skriv det ord, du søger, i **Find**, f.eks. `TODO`.
2. Vælg mappen med dit projekt i **I mappe**.
3. Skriv `*.txt` i **Filer** (eller lad feltet være tomt for at søge i alle filer).
4. Tryk på **Enter**, eller klik på **Søg**.

Resultaterne vises, mens søgningen kører. **Esc** (eller *Stop*) stopper den. Klik på en linje til venstre, så
viser forhåndsvisningen til højre den i filen; **F3** og **Skift+F3** går til næste og forrige fund.

*Søg* ændrer aldrig noget: du kan søge så mange gange, du vil, uden risiko.

<a name="s4"></a>

## 4. Søgeindstillinger

| Indstilling | Betydning |
|---|---|
| **Ignorer store/små bogstaver** | `Navn`, `navn` og `NAVN` er ens. |
| **Hele ord** | Finder `cat`, men ikke `category`. Kun ved almindelig tekstsøgning; brug `\b` i et regulært udtryk. |
| **Regex** | *Find* er et regulært udtryk (Python-syntaks) i stedet for almindelig tekst. |
| **Punktum = alt** | Med *Regex* matcher punktummet `.` også linjeskift, så et fund kan strække sig over flere linjer. |
| **Undermapper** | Søger også i mapperne inde i den valgte mappe. |
| **Arkiver** | Søger også i `.zip`, `.tar`, `.tar.gz`, `.tgz` og `.tar.bz2` og kan erstatte i dem. |
| **Office** | Søger også i Word-, Excel-, PowerPoint- og LibreOffice-dokumenter. **Kun søgning.** |
| **PDF** | Søger også i PDF-filer. **Kun søgning.** |

*Office*- og *PDF*-dokumenter gennemsøges, selv om de ikke er med i filmasken, men de **ændres aldrig**:
erstatninger springer dem over, og programmet siger det.

<a name="s5"></a>

## 5. Valg af filer

**Filmasker** (*Filer*). Et eller flere mønstre adskilt af `;`, som gælder filnavnet:

| Maske | Filer, der søges i |
|---|---|
| *(tomt)* | alle filer |
| `*.py` | Python-filer |
| `*.html;*.css;*.js` | websider, typografier og scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` er ét tegn) |

**Udelad.** Navne på mapper, der springes over, adskilt af `;`, med `*` og `?` tilladt. Som standard springes
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` og `.vs` over.

Knappen **Filtre**:

- **Ændret inden for de sidste (dage)**: kun nye filer;
- **Mindste størrelse / Største størrelse**: kun filer af en bestemt størrelse;
- **Spring det over, som .gitignore udelukker**: for programmører, følger projektets `.gitignore`-filer.
- **Filen indeholder også / Filen indeholder ikke**: søger kun i filer, der også indeholder, eller ikke indeholder, en anden tekst; i arkiver gælder det for hver fil i arkivet.

Filtrene er aktive, indtil du rydder dem (*Nulstil*). Mens de udelukker filer, er knappen *Filtre* fremhævet,
så du altid ved, at de er slået til.

<a name="s6"></a>

## 6. Læsning af resultaterne

Hver fil i listen viser, hvor mange fund den har; fold den ud for at se linjerne. Oversigten over listen giver
totalerne.

**Forhåndsvisningen** viser hele filen med linjenumre, tegnsæt og type af linjeskift, og hvert fund er fremhævet. Når
*Erstat* er udfyldt, viser en boks under forhåndsvisningen den valgte linje før (−) og efter (+) ændringen, så
du kan kontrollere resultatet, før nogen fil røres.

**Filtrer resultater** (feltet over listen, **Ctrl+Skift+F**). Mens du skriver, er kun de filer og linjer, der
indeholder teksten, synlige:

- det ser på filens sti og på teksten i resultatlinjerne;
- det skelner ikke mellem store og små bogstaver og tager teksten bogstaveligt (ingen regex: `.py` betyder ".py");
- når et filnavn passer, er alle dets linjer synlige;
- **×** i feltet, eller at slette teksten, viser alt igen.

Eksempler: med tusindvis af resultater skriver du `\test\` for kun at se filer i *test*-mapper, eller `import` for
kun at se linjer, der indeholder "import".

> **Vigtigt.** Filteret ændrer kun **det, du ser**. Det ændrer ikke, hvad der erstattes: *Erstat alle*
> erstatter i alle fundne filer, og *Erstat i markerede* i alle markerede filer, også dem filteret skjuler. Vil
> du udelade en fil, fjerner du fluebenet og bruger *Erstat i markerede*.

**Højreklikmenuen** i listen: *Åbn i editor*, *Kopiér linjer*, *Kopiér filsti*, *Markér valgte*,
*Fjern markering af valgte*, *Markér alle*, *Fjern alle markeringer*, *Udvid alle*, *Skjul alle*.

**Meget store resultater.** Højst 300 linjer pr. fil og 100.000 linjer i alt vises; derudover tælles fundene kun
(oversigten siger det). Erstatninger og rapporter omfatter altid alle fund.

<a name="s7"></a>

## 7. Erstatning

Der er to måder:

- **Erstat alle** (Ctrl+Skift+R): søger igen og erstatter **i alle fundne filer**, markerede eller ej.
- **Erstat i markerede**: erstatter kun det, der er markeret i resultaterne. Hver fil og hver linje har sit eget
  afkrydsningsfelt: fjern fluebenet ved det, der skal forblive uændret. **Mellemrum** sætter eller fjerner flueben
  ved de valgte linjer.

**Forhåndsvisning af erstatning.** Før noget bliver skrevet, viser et vindue ændringerne én fil ad gangen. Det bruges af
*Erstat alle*, *Erstat i markerede* og *Erstat flere*; *Erstat alle* søger først. For hver fil ser
du hver linje, som den er nu (−, match i rødt), og som den bliver (+, erstatning i grønt). Overskriften viser stien,
filens nummer ud af det samlede antal og hvor mange filer der allerede er bekræftet; vinduet fortæller også, om der
laves sikkerhedskopier.

- **Erstat i denne fil** (Enter): bekræfter denne fil og viser den næste;
- **Spring denne fil over**: lader denne fil være uændret;
- **Erstat i alle resterende filer**: bekræfter denne fil og alle de følgende;
- **Annuller**: erstatter intet. Hvis nogle filer allerede er bekræftet, spørger programmet først: *Erstat* (kun
  de filer), *Erstat intet* eller *Annuller* (tilbage til eksemplet).

Intet bliver skrevet før til sidst. *Office*- og *PDF*-dokumenter vises ikke, fordi de aldrig ændres. Fjern
fluebenet ved *Vis denne forhåndsvisning før hver erstatning* for at slå eksemplet fra, og slå det til igen i
*Værktøjer → Indstillinger → Generelt → Forhåndsvisning af erstatning*. Uden eksempel beder programmet kun om en
bekræftelse og fortæller, om der laves sikkerhedskopier.

Anbefalet arbejdsgang:

1. udfyld *Find* og *Erstat*, og klik på **Søg**;
2. se resultaterne og før/efter-boksen under forhåndsvisningen;
3. fjern fluebenet ved det, der ikke må ændres;
4. klik på **Erstat alle** eller **Erstat i markerede** og kontroller hver fil i eksempelvinduet.

Hvis du ændrer *Find* eller indstillingerne efter søgningen, beder *Erstat i markerede* dig om at søge igen,
så der aldrig erstattes noget andet end det, du markerede. En fil, som et andet program har ændret efter søgningen,
lades urørt.

Filer gemmes i deres oprindelige tegnsæt og med deres oprindelige linjeskift (Windows eller Unix).

<a name="s8"></a>

## 8. Fortryd og sikkerhedskopier

- **Fortryd** (Ctrl+Z, eller *Søg → Fortryd seneste erstatning*) gendanner de filer, der blev ændret ved den
  seneste erstatning.
- **Erstatningshistorik** (Ctrl+Shift+Z): Her gemmes originalerne af de filer, der blev ændret ved de seneste erstatninger: de kan gendannes, også efter at programmet er lukket. Hvis nogle filer er ændret bagefter, advarer programmet, og du kan lade dem være. Antallet af erstatninger, der gemmes, vælges i *Værktøjer → Indstillinger → Generelt → Erstatningshistorik*.
- **Sikkerhedskopier**: vælg en mappe i *Værktøjer → Indstillinger → Generelt → Backupmappe*. Hver fil
  kopieres dertil, med sin mappestruktur, før den ændres. Kopierne bliver liggende, efter at programmet er lukket.

Ved vigtigt arbejde: angiv en mappe til sikkerhedskopier, eller brug et versionsstyringssystem som Git.

<a name="s9"></a>

## 9. Regulære udtryk

Slå **Regex** til for at bruge regulære udtryk (Pythons `re`-syntaks). Nogle eksempler:

| Udtryk | Finder |
|---|---|
| `colou?r` | `color` og `colour` |
| `\d+` | et eller flere cifre |
| `\bv\d+\.\d+` | versioner som `v1.2`, `v10.0` |
| `^\s*#` | linjer, der begynder med `#` (kommentarer) |
| `\w+@\w+\.\w+` | simple e-mailadresser |
| `(\d{2})/(\d{2})/(\d{4})` | datoer som `31/12/2026`, med tre grupper |

**Erstatning med grupper.** I *Erstat* er `\1` **hele fundet**, og `\2`, `\3`, … er grupperne i parentes i dit
udtryk, i rækkefølge. Eksempel: for at lave `31/12/2026` om til `2026-12-31`:

- Find: `(\d{2})/(\d{2})/(\d{4})`
- Erstat: `\4-\3-\2`

`\n` i erstatningen er et linjeskift. Uden *Regex* bruges erstatningen præcis, som den er skrevet.

| Erstat | |
|---|---|
| `\U` | herfra til \E: store bogstaver |
| `\L` | herfra til \E: små bogstaver |
| `\E` | slut på \U eller \L |
| `\u` | næste bogstav stort |
| `\l` | næste bogstav lille |
| `\i` | tæller: 1, 2, 3… (starter forfra i hver fil) |
| `\i{001}` | tæller med foranstillede nuller: 001, 002 |
| `\i{10,5}` | tæller fra 10, 5 ad gangen |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex-hjælp** (**F2** eller knappen *.\*?*). Forklarer dit udtryk bid for bid, lader dig prøve det på din egen
tekst og viser resultatet af erstatningen, før nogen fil røres. Til venstre er der færdige mønstre til e-mailadresser,
URL'er, datoer, tal og mere.

![Regex-hjælper](screenshots/regex-helper.png)

**Vejledning i regulære udtryk** (**F1**, *Hjælp → Vejledning i regulære udtryk*). Elleve korte lektioner, fra det grundlæggende til
erstatninger med grupper. Hvert eksempel åbnes i regex-hjælperen med ét klik.

<a name="s10"></a>

## 10. Flere erstatninger på én gang

Knappen **A→B** (eller **Ctrl+M**): *Erstat flere*. En liste med par søg → erstat, der anvendes samlet i én
gennemgang.

- Hver række har sine egne indstillinger *Regex*, *Ignorer store/små bogstaver* og *Hele ord*.
- Alle rækker arbejder på den oprindelige tekst, så `A→B` og `B→A` virkelig bytter om på to ord.
- Når to rækker finder overlappende tekst, vinder den, der begynder først, derefter den længste.
- Du kan indsætte rækker fra Excel, eller importere og eksportere listen som CSV (*Importér*, *Eksportér*).
- **Søg** viser, hvad der ville ændre sig; **Erstat alle** anvender listen.

Eksempel: oversæt tre etiketter på et helt websted på én gang:

| Find | Erstat |
|---|---|
| `Home` | `Forside` |
| `Contact us` | `Kontakt` |
| `Search` | `Søg` |

<a name="s11"></a>

## 11. Redigering af filer

- **Dobbeltklik på en resultatlinje**: filen åbnes i din editor på den linje (Notepad++ hopper direkte dertil). Vælg
  editor i *Værktøjer → Indstillinger → Generelt → Ekstern editor*; uden en bruges standardteksteditoren.
- **Dobbeltklik i forhåndsvisningen** (eller *Rediger her*): en hurtig editor åbnes med 30 linjer omkring den
  klikkede linje. **Ctrl+S** gemmer, **Esc** lukker. Den bevarer filens tegnsæt og linjeskift og lader filen være
  urørt, hvis et andet program har ændret den i mellemtiden.

<a name="s12"></a>

## 12. Gemte søgninger og historik

**Gemte søgninger** (stjerneknappen, **Ctrl+S** for at gemme, **Ctrl+O** for at åbne). De gemmer søgetekst,
erstatning, mappe, masker, indstillinger og filtre under et navn efter eget valg. Når du åbner en, udfyldes felterne
uden at søgningen startes, så du kan kontrollere dem først.

**Historik.** Hvert felt husker dine seneste indtastninger (op til 100). Klik på urknappen for at se dem, eller
begynd at skrive for at få forslag. I *Værktøjer → Historik* (**Ctrl+H**) kan du redigere, omarrangere, fjerne
eller rydde dem.

<a name="s13"></a>

## 13. Eksport af resultaterne

*Filer → Eksportér resultater* (**Ctrl+E**). Formatet følger den filtype, du vælger:

- **Excel** (`.xlsx`): fund fremhævet og med filtre, plus ark med filerne, søgeindstillingerne og eventuelle fejl;
- **HTML**: én side til enhver browser, med klikbare stier;
- **CSV**, **JSON** eller **tekst** til andre programmer.

Rapporten indeholder altid alle fund, også dem ud over de 300 linjer pr. fil, som listen viser.

<a name="s14"></a>

## 14. Indstillinger

*Værktøjer → Indstillinger* (**Ctrl+,**). Hver ændring gælder med det samme.

- **Generelt**: *Ekstern editor*, *Backupmappe*, *Erstatningshistorik*, *Tema*, *Sprog*, *Søgecache*,
  *Søgeprocesser*, *Stifinder-menu*, *Opdateringer*.
- **Tegnkodning**: filer læses først som UTF-8; hvis det mislykkes, genkendes tegnsættet automatisk, eller
  programmet prøver de foretrukne tegnsæt i rækkefølge. Ændr dem kun, hvis nogle filer viser forkerte tegn.
- **Historik**: listerne med tidligere indtastninger i hvert felt.

**Temaer og sprog.** *Vis → Tema* tilbyder over 70 lyse og mørke temaer (når du holder musen over, vises
en forhåndsvisning); *Vis → Sprog* tilbyder 47 sprog. Begge kan følge Windows (*Samme som Windows*).

**Opdateringer.** Ved start spørger programmet højst én gang om dagen GitHub, hvilken Release der er den nyeste;
det sender kun programmets navn og version, ingen personlige data. Hvis Release er nyere, tilbyder en meddelelse
*Hent* (åbner Release-siden i browseren: intet hentes eller installeres automatisk), *Spring denne version over*
(ikke flere automatiske beskeder for den version) og *Senere*. *Hjælp → Søg efter opdateringer* tjekker med det
samme og fortæller altid resultatet. I *Værktøjer → Indstillinger → Generelt → Opdateringer* slår
*Søg efter opdateringer ved start* det automatiske tjek til eller fra, og *Søg nu* tjekker med det samme.

**Flytning til en anden pc.** *Værktøjer → Eksportér indstillinger* gemmer alt (historik, gemte søgninger,
indstillinger) i en fil; *Værktøjer → Importér indstillinger* indlæser den på den anden pc.

**Hvor indstillingerne ligger:** `%APPDATA%\RegexReplacePro` (Windows med installationsprogram), ved siden af
programmet (bærbar version), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro`
(macOS). *Værktøjer → Åbn indstillingsmappen* åbner mappen.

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
| Enter (i felterne) / Ctrl+Enter | Søg |
| Esc | Stop |
| F3 / Skift+F3 | Næste fund / Forrige fund |
| Ctrl+F | Søgefeltet |
| Ctrl+Skift+F | Filtrer resultater |
| Ctrl+Skift+R | Erstat alle |
| Ctrl+Z | Fortryd seneste erstatning |
| Ctrl+Shift+Z | Erstatningshistorik |
| Ctrl+M | Erstat flere |
| Ctrl+S / Ctrl+O | Gem denne søgning / Gemte søgninger |
| Ctrl+E | Eksportér resultater |
| Ctrl+H | Historik |
| Ctrl+, | Indstillinger |
| F1 | Vejledning i regulære udtryk |
| F2 | Regex-hjælp |
| F4 | Eksempelrude |
| Enter (Forhåndsvisning af erstatning) | Erstat i denne fil |
| Mellemrum | Markér valgte / Fjern markering af valgte |
| Ctrl+Q | Afslut |

<a name="s17"></a>

## 17. Spørgsmål og problemer

**En fil, jeg forventede, er ikke i resultaterne.** Kontrollér filmasken, feltet *Udelad*, indstillingen
*Undermapper* og knappen *Filtre* (fremhævet, når den er aktiv). Kontrollér også, at *Filtrer resultater*
er tomt.

**Word-, Excel- eller PDF-filer blev ikke ændret.** De gennemsøges kun: programmet ændrer dem aldrig.

**Mærkelige tegn i forhåndsvisningen.** Filen bruger et usædvanligt tegnsæt: angiv det i
*Værktøjer → Indstillinger → Tegnkodning*.

**"Ugyldigt udtryk".** Med *Regex* slået til har tegn som `( ) [ ] . * + ? \ |` en særlig betydning. Vil du søge
efter dem bogstaveligt, sætter du `\` foran (`\.` finder et punktum) eller slår *Regex* fra.

**Den første søgning er langsom.** Som regel kontrollerer antivirusprogrammet hver fil, når den åbnes. Senere
søgninger i samme mappe er meget hurtigere takket være søgecachen.

**Jeg erstattede noget ved en fejl.** Tryk på **Ctrl+Z** (*Erstatningshistorik*: Ctrl+Shift+Z) eller hent filerne fra mappen med sikkerhedskopier.

**Der er kommet en ny version, men programmet siger det ikke.** Kontroller, at *Søg efter opdateringer ved start*
er slået til (*Værktøjer → Indstillinger → Generelt → Opdateringer*), eller brug
*Hjælp → Søg efter opdateringer*. Tjekket kræver internetadgang til github.com.

**Rapportér et problem eller en idé:** åbn et [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) på
GitHub.

---

RegexReplace Pro er fri software (GNU GPL 3.0). Hvis du har glæde af det, kan du støtte udviklingen med en
[donation](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
