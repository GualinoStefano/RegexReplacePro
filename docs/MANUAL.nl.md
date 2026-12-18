# RegexReplace Pro: gebruikershandleiding

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · **Nederlands** · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Deze handleiding legt stap voor stap uit hoe je het programma gebruikt. Knoppen en menu's heten zoals het
programma ze in deze taal toont. Voor de lijst met functies, de downloads en het bouwen vanuit de broncode, zie de
[README](../README.md).

## Inhoud

1. [Installeren en starten](#s1)
2. [Het hoofdvenster](#s2)
3. [Je eerste zoekopdracht](#s3)
4. [Zoekopties](#s4)
5. [Bestanden kiezen](#s5)
6. [De resultaten lezen](#s6)
7. [Vervangen](#s7)
8. [Ongedaan maken en reservekopieën](#s8)
9. [Reguliere expressies](#s9)
10. [Meervoudig vervangen](#s10)
11. [Bestanden bewerken](#s11)
12. [Opgeslagen zoekopdrachten en geschiedenis](#s12)
13. [De resultaten exporteren](#s13)
14. [Instellingen](#s14)
15. [Opdrachtregel](#s15)
16. [Sneltoetsen](#s16)
17. [Vragen en problemen](#s17)

---

<a name="s1"></a>

## 1. Installeren en starten

Download het bestand voor je systeem van de pagina
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, installatieprogramma** (`…-setup.exe`): start het, kies de taal en of je alleen voor jezelf
  installeert (geen beheerderswachtwoord nodig) of voor alle gebruikers. Je kunt een bureaubladpictogram toevoegen.
- **Windows, draagbaar** (`…-windows-x64.zip`): pak het uit waar je wilt, ook op een USB-stick, en start
  `RegexReplacePro.exe`. De instellingen staan in `settings.dat`, naast het programma.
- **Linux**: maak het `.AppImage`-bestand uitvoerbaar (`chmod +x`) en dubbelklik erop.
- **macOS**: open de `.dmg` en sleep de app naar *Programma's*. De eerste keer: rechtsklikken en *Open* kiezen.

Op Windows is het programma ondertekend met een persoonlijk certificaat, dus Windows kan een *onbekende uitgever*
melden. Verschijnt SmartScreen, klik dan op *Meer informatie → Toch uitvoeren*.

De taal van het programma kun je altijd wijzigen via *Beeld → Taal*.

**Zoeken vanuit Verkenner (Windows).** Vink in *Extra → Instellingen → Algemeen* het vakje
*Verkenner-menu* aan. Daarna kun je met de rechtermuisknop op elke map klikken en
*Hier zoeken met RegexReplace Pro* kiezen.

**Updates.** Het programma meldt het wanneer er een nieuwe versie uit is: zie [hoofdstuk 14](#s14).

<a name="s2"></a>

## 2. Het hoofdvenster

![Hoofdvenster](screenshots/main.png)

Van boven naar beneden:

| Onderdeel | Waarvoor |
|---|---|
| **Zoeken** | De tekst of reguliere expressie waarnaar gezocht wordt. |
| **Vervangen** | De vervangende tekst. Laat leeg om het gevondene te verwijderen. |
| **In map** | De map waarin gezocht wordt. Typ hem, kies hem met *Bladeren* of sleep er een map uit Verkenner op. |
| **Bestanden** | Bestandsmaskers: welke bestanden doorzocht worden, bijvoorbeeld `*.py;*.js`. Leeg betekent alle bestanden. |
| **Uitsluiten** | Mappen die overgeslagen worden, bijvoorbeeld `.git;node_modules`. |
| Optieknoppen | *Hoofdletters negeren*, *Heel woord*, *Regex*, *Punt = alles*, *Submappen*, *Archieven*, *Office*, *PDF* (zie [hoofdstuk 4](#s4)). |
| **Zoeken**, **Alles vervangen**, **Vervangen in aangevinkte** | De drie hoofdopdrachten. |
| Resultatenlijst (links) | Elk gevonden bestand, met de gevonden regels eronder. |
| **Resultaten filteren** | Een vak boven de lijst dat de resultaten verbergt die je niet interesseren. |
| Voorbeeld (rechts) | Het geselecteerde bestand, met regelnummers en de overeenkomsten gemarkeerd. |
| Statusbalk (onder) | Voortgang, verstreken tijd, aantal bestanden en overeenkomsten, knop *Stoppen*. |

Naast de velden staan kleine knoppen:

- **klok**: de laatste invoer in dat veld;
- **ster**: *Opgeslagen zoekopdrachten* ([hoofdstuk 12](#s12));
- **.\*?**: *Regex-hulp* ([hoofdstuk 9](#s9));
- **A→B**: *Meervoudig vervangen* ([hoofdstuk 10](#s10));
- **Filters**: alleen bestanden van een bepaalde datum of grootte ([hoofdstuk 5](#s5)).

Je kunt de lijn tussen de resultaten en het voorbeeld verslepen om de grootte te wijzigen. **F4** verbergt of toont
het voorbeeld (*Beeld → Voorbeeldpaneel*).

<a name="s3"></a>

## 3. Je eerste zoekopdracht

1. Typ in **Zoeken** het woord dat je zoekt, bijvoorbeeld `TODO`.
2. Kies in **In map** de map van je project.
3. Typ in **Bestanden** `*.txt` (of laat leeg om alle bestanden te doorzoeken).
4. Druk op **Enter** of klik op **Zoeken**.

De resultaten verschijnen al tijdens het zoeken. **Esc** (of *Stoppen*) stopt het zoeken. Klik links op een regel
en het voorbeeld rechts toont hem in zijn bestand; **F3** en **Shift+F3** gaan naar de volgende en vorige
overeenkomst.

*Zoeken* wijzigt nooit iets: je kunt zonder risico zo vaak zoeken als je wilt.

<a name="s4"></a>

## 4. Zoekopties

| Optie | Betekenis |
|---|---|
| **Hoofdletters negeren** | `Naam`, `naam` en `NAAM` zijn gelijk. |
| **Heel woord** | Vindt `cat` maar niet `category`. Alleen bij gewoon zoeken naar tekst; gebruik in een regex `\b`. |
| **Regex** | *Zoeken* is een reguliere expressie (Python-syntaxis) in plaats van gewone tekst. |
| **Punt = alles** | Met *Regex* past de punt `.` ook op regeleinden, zodat een overeenkomst meerdere regels kan beslaan. |
| **Submappen** | Doorzoekt ook de mappen binnen de gekozen map. |
| **Archieven** | Doorzoekt ook `.zip`, `.tar`, `.tar.gz`, `.tgz` en `.tar.bz2`, en kan daarin vervangen. |
| **Office** | Doorzoekt ook Word-, Excel-, PowerPoint- en LibreOffice-documenten. **Alleen zoeken.** |
| **PDF** | Doorzoekt ook PDF-bestanden. **Alleen zoeken.** |

*Office*- en *PDF*-documenten worden doorzocht ook als ze niet in het bestandsmasker staan, maar ze worden
**nooit gewijzigd**: vervangingen slaan ze over, en het programma meldt dat.

<a name="s5"></a>

## 5. Bestanden kiezen

**Bestandsmaskers** (*Bestanden*). Eén of meer patronen, gescheiden door `;`, toegepast op de bestandsnaam:

| Masker | Doorzochte bestanden |
|---|---|
| *(leeg)* | alle bestanden |
| `*.py` | Python-bestanden |
| `*.html;*.css;*.js` | webpagina's, stijlen en scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` is één teken) |

**Uitsluiten.** Namen van mappen die overgeslagen worden, gescheiden door `;`, met `*` en `?` toegestaan.
Standaard worden `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` en `.vs`
overgeslagen.

Knop **Filters**:

- **Gewijzigd in de laatste (dagen)**: alleen recente bestanden;
- **Minimale grootte / Maximale grootte**: alleen bestanden van een bepaalde grootte;
- **Overslaan wat .gitignore uitsluit**: voor programmeurs, volgt de `.gitignore`-bestanden van het project.
- **Bestand bevat ook / Bestand bevat niet**: zoekt alleen in bestanden die ook een andere tekst bevatten, of die juist niet bevatten; in archieven geldt dit voor elk bestand daarin.

De filters blijven actief tot je ze wist (*Herstellen*). Zolang ze bestanden uitsluiten, is de knop *Filters*
gemarkeerd, zodat je altijd weet dat ze aan staan.

<a name="s6"></a>

## 6. De resultaten lezen

Elk bestand in de lijst toont hoeveel overeenkomsten het heeft; open het om de regels te zien. De samenvatting boven
de lijst geeft de totalen.

**Het voorbeeld** toont het hele bestand met regelnummers, de codering en het soort regeleinden, en elke
overeenkomst gemarkeerd. Is *Vervangen* ingevuld, dan toont een vak onder het voorbeeld de geselecteerde regel vóór
(−) en na (+) de wijziging, zodat je het resultaat controleert voordat er een bestand wordt aangeraakt.

**Resultaten filteren** (het vak boven de lijst, **Ctrl+Shift+F**). Terwijl je typt, blijven alleen de bestanden en
regels zichtbaar die die tekst bevatten:

- het kijkt naar het pad van het bestand en naar de tekst van de resultaatregels;
- hoofdletters en kleine letters maken niet uit, en de tekst geldt letterlijk (geen regex: `.py` betekent ".py");
- komt een bestandsnaam overeen, dan blijven al zijn regels zichtbaar;
- de **×** in het vak, of de tekst wissen, toont alles weer.

Voorbeelden: met duizenden resultaten typ je `\test\` om alleen bestanden in *test*-mappen te zien, of `import` om
alleen regels met "import" te zien.

> **Belangrijk.** Het filter verandert alleen **wat je ziet**. Het verandert niet wat er vervangen wordt:
> *Alles vervangen* vervangt in alle gevonden bestanden, en *Vervangen in aangevinkte* in alle aangevinkte bestanden,
> ook in de bestanden die het filter verbergt. Om een bestand over te slaan, vink het uit en gebruik
> *Vervangen in aangevinkte*.

**Rechtsklikmenu** van de lijst: *Openen in editor*, *Regels kopiëren*, *Bestandspad kopiëren*,
*Selectie aanvinken*, *Selectie uitvinken*, *Alles aanvinken*, *Alles uitvinken*, *Alles uitvouwen*,
*Alles samenvouwen*.

**Zeer grote resultaten.** Er worden hoogstens 300 regels per bestand en 100.000 regels in totaal getoond; daarboven
worden de overeenkomsten alleen geteld (de samenvatting meldt het). Vervangingen en rapporten bevatten altijd alle
overeenkomsten.

<a name="s7"></a>

## 7. Vervangen

Er zijn twee manieren:

- **Alles vervangen** (Ctrl+Shift+R): zoekt opnieuw en vervangt **in alle gevonden bestanden**, aangevinkt of niet.
- **Vervangen in aangevinkte**: vervangt alleen wat in de resultaten is aangevinkt. Elk bestand en elke regel heeft een
  eigen vakje: vink uit wat moet blijven zoals het is. De **spatiebalk** vinkt de geselecteerde regels aan of uit.

**Voorbeeld van vervanging.** Voordat er iets wordt geschreven, toont een venster de wijzigingen bestand voor bestand. Het
wordt gebruikt door *Alles vervangen*, *Vervangen in aangevinkte* en *Meervoudig vervangen*; *Alles vervangen* zoekt
eerst. Per bestand ziet u elke regel zoals hij nu is (−, overeenkomst in rood) en zoals hij wordt (+, vervanging in
groen). De kop toont het pad, het nummer van het bestand op het totaal en hoeveel bestanden al bevestigd zijn; het
venster zegt ook of er reservekopieën worden gemaakt.

- **Vervangen in dit bestand** (Enter): bevestigt dit bestand en toont het volgende;
- **Dit bestand overslaan**: laat dit bestand ongewijzigd;
- **Vervangen in alle overige bestanden**: bevestigt dit bestand en alle volgende;
- **Annuleren**: vervangt niets. Als er al bestanden bevestigd zijn, vraagt het programma eerst: *Vervangen*
  (alleen die bestanden), *Niets vervangen* of *Annuleren* (terug naar het voorbeeld).

Pas aan het eind wordt er geschreven. *Office*- en *PDF*-documenten worden niet getoond, omdat ze nooit worden
gewijzigd. Vink *Dit voorbeeld vóór elke vervanging tonen* uit om het voorbeeld uit te zetten, en zet het weer aan
in *Extra → Instellingen → Algemeen → Voorbeeld van vervanging*. Zonder voorbeeld vraagt het programma alleen om
bevestiging en zegt het of er reservekopieën worden gemaakt.

Aanbevolen werkwijze:

1. vul *Zoeken* en *Vervangen* in en klik op **Zoeken**;
2. bekijk de resultaten en het voor/na-vak onder het voorbeeld;
3. vink uit wat niet mag veranderen;
4. klik op **Alles vervangen** of **Vervangen in aangevinkte** en controleer elk bestand in het voorbeeldvenster.

Wijzig je *Zoeken* of de opties na het zoeken, dan vraagt *Vervangen in aangevinkte* om opnieuw te zoeken, zodat er
nooit iets anders wordt vervangen dan je hebt aangevinkt. Een bestand dat na het zoeken door een ander programma is
gewijzigd, blijft onaangeroerd.

Bestanden worden opgeslagen in hun oorspronkelijke codering en met hun oorspronkelijke regeleinden (Windows of Unix).

<a name="s8"></a>

## 8. Ongedaan maken en reservekopieën

- **Ongedaan maken** (Ctrl+Z, of *Zoeken → Laatste vervanging ongedaan maken*) herstelt de bestanden die bij de laatste
  vervanging zijn gewijzigd.
- **Vervangingsgeschiedenis** (Ctrl+Shift+Z): Hier worden de originelen bewaard van de bestanden die bij de laatste vervangingen zijn gewijzigd: ze zijn ook na het sluiten van het programma te herstellen. Als bestanden daarna zijn gewijzigd, waarschuwt het programma en kun je ze laten zoals ze zijn. Hoeveel vervangingen worden bewaard, stel je in bij *Extra → Instellingen → Algemeen → Vervangingsgeschiedenis*.
- **Reservekopieën**: kies in *Extra → Instellingen → Algemeen → Back-upmap* een map. Elk bestand
  wordt daar, met zijn mappenstructuur, naartoe gekopieerd voordat het wordt gewijzigd. Deze kopieën blijven bestaan
  nadat het programma is gesloten.

Stel voor belangrijk werk een reservemap in of gebruik een versiebeheersysteem zoals Git.

<a name="s9"></a>

## 9. Reguliere expressies

Zet **Regex** aan om reguliere expressies te gebruiken (Python-syntaxis `re`). Enkele voorbeelden:

| Expressie | Vindt |
|---|---|
| `colou?r` | `color` en `colour` |
| `\d+` | een of meer cijfers |
| `\bv\d+\.\d+` | versies zoals `v1.2`, `v10.0` |
| `^\s*#` | regels die met `#` beginnen (commentaar) |
| `\w+@\w+\.\w+` | eenvoudige e-mailadressen |
| `(\d{2})/(\d{2})/(\d{4})` | datums zoals `31/12/2026`, met drie groepen |

**Vervangen met groepen.** In *Vervangen* is `\1` de **hele overeenkomst**, en `\2`, `\3`, … zijn de groepen
tussen haakjes van je expressie, op volgorde. Voorbeeld: om `31/12/2026` in `2026-12-31` te veranderen:

- Zoeken: `(\d{2})/(\d{2})/(\d{4})`
- Vervangen: `\4-\3-\2`

`\n` in de vervanging is een regeleinde. Zonder *Regex* wordt de vervanging precies zo gebruikt als ze getypt is.

| Vervangen | |
|---|---|
| `\U` | van hier tot \E: hoofdletters |
| `\L` | van hier tot \E: kleine letters |
| `\E` | einde van \U of \L |
| `\u` | volgende letter als hoofdletter |
| `\l` | volgende letter als kleine letter |
| `\i` | teller: 1, 2, 3… (begint opnieuw in elk bestand) |
| `\i{001}` | teller met voorloopnullen: 001, 002 |
| `\i{10,5}` | teller vanaf 10, in stappen van 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex-hulp** (**F2** of de knop *.\*?*). Legt je expressie stukje voor stukje uit, laat je haar op je eigen
tekst uitproberen en toont het resultaat van de vervanging voordat er een bestand wordt aangeraakt. Links staan
kant-en-klare patronen voor e-mailadressen, URL's, datums, getallen en meer.

![Regex-hulp](screenshots/regex-helper.png)

**Handleiding reguliere expressies** (**F1**, *Help → Handleiding reguliere expressies*). Elf korte lessen, van de basis tot vervangingen
met groepen. Elk voorbeeld opent met één klik in de regex-hulp.

<a name="s10"></a>

## 10. Meervoudig vervangen

Knop **A→B** (of **Ctrl+M**): *Meervoudig vervangen*. Een lijst van zoek → vervang-paren, samen toegepast in één
doorgang.

- Elke rij heeft eigen opties *Regex*, *Hoofdletters negeren* en *Heel woord*.
- Alle rijen werken op de oorspronkelijke tekst, dus `A→B` en `B→A` verwisselen echt twee woorden.
- Vinden twee rijen overlappende tekst, dan wint de rij die eerder begint, daarna de langere.
- Je kunt rijen uit Excel plakken, of de lijst importeren en exporteren als CSV (*Importeren*, *Exporteren*).
- **Zoeken** toont wat er zou veranderen; **Alles vervangen** past de lijst toe.

Voorbeeld: drie labels op een hele website in één keer vertalen:

| Zoeken | Vervangen |
|---|---|
| `Home` | `Start` |
| `Contact us` | `Contact` |
| `Search` | `Zoeken` |

<a name="s11"></a>

## 11. Bestanden bewerken

- **Dubbelklik op een resultaatregel**: het bestand opent in je editor op die regel (Notepad++ springt er direct
  naartoe). Kies je editor in *Extra → Instellingen → Algemeen → Externe editor*; zonder editor wordt de
  standaard teksteditor gebruikt.
- **Dubbelklik in het voorbeeld** (of *Hier bewerken*): er opent een snelle editor met 30 regels rond de aangeklikte
  regel. **Ctrl+S** slaat op, **Esc** sluit. De codering en regeleinden van het bestand blijven behouden, en het
  bestand blijft onaangeroerd als een ander programma het intussen heeft gewijzigd.

<a name="s12"></a>

## 12. Opgeslagen zoekopdrachten en geschiedenis

**Opgeslagen zoekopdrachten** (sterknop, **Ctrl+S** om op te slaan, **Ctrl+O** om te openen). Ze bewaren zoektekst,
vervanging, map, maskers, opties en filters onder een naam naar keuze. Er een openen vult de velden in zonder het
zoeken te starten, zodat je ze eerst kunt controleren.

**Geschiedenis.** Elk veld onthoudt je laatste invoer (tot 100). Klik op de klokknop om ze te zien, of begin te typen
voor suggesties. In *Extra → Geschiedenis* (**Ctrl+H**) kun je ze bewerken, herordenen, verwijderen of wissen.

<a name="s13"></a>

## 13. De resultaten exporteren

*Bestand → Resultaten exporteren* (**Ctrl+E**). De indeling volgt de extensie die je kiest:

- **Excel** (`.xlsx`): overeenkomsten gemarkeerd en met filters, plus bladen met de bestanden, de zoekinstellingen en
  eventuele fouten;
- **HTML**: één pagina voor elke browser, met klikbare paden;
- **CSV**, **JSON** of **tekst**, voor andere programma's.

Het rapport bevat altijd alle overeenkomsten, ook die voorbij de 300 regels per bestand die de lijst toont.

<a name="s14"></a>

## 14. Instellingen

*Extra → Instellingen* (**Ctrl+,**). Elke wijziging geldt meteen.

- **Algemeen**: *Externe editor*, *Back-upmap*, *Vervangingsgeschiedenis*, *Thema*, *Taal*, *Zoekcache*,
  *Zoekprocessen*, *Verkenner-menu*, *Updates*.
- **Codering**: bestanden worden eerst als UTF-8 gelezen; lukt dat niet, dan wordt de codering automatisch
  herkend, of probeert het programma de voorkeurscoderingen op volgorde. Wijzig ze alleen als sommige bestanden
  verkeerde tekens tonen.
- **Geschiedenis**: de lijsten met eerdere invoer van elk veld.

**Thema's en talen.** *Beeld → Thema* biedt meer dan 70 lichte en donkere thema's (eroverheen bewegen toont
een voorbeeld); *Beeld → Taal* biedt 47 talen. Beide kunnen Windows volgen (*Zoals Windows*).

**Updates.** Bij het starten vraagt het programma hoogstens één keer per dag aan GitHub welke Release de nieuwste
is; het stuurt alleen de programmanaam en de versie, geen persoonlijke gegevens. Is de Release nieuwer, dan biedt een
melding *Downloaden* (opent de Release-pagina in de browser: er wordt niets automatisch gedownload of
geïnstalleerd), *Deze versie overslaan* (geen automatische meldingen meer voor die versie) en *Later*.
*Help → Controleren op updates* controleert meteen en meldt altijd het resultaat. In
*Extra → Instellingen → Algemeen → Updates* zet *Bij het starten controleren op updates* de automatische
controle aan of uit, en *Nu controleren* controleert meteen.

**Naar een andere pc.** *Extra → Instellingen exporteren* slaat alles (geschiedenis, opgeslagen zoekopdrachten,
opties) op in een bestand; *Extra → Instellingen importeren* laadt het op de andere pc.

**Waar de instellingen staan:** `%APPDATA%\RegexReplacePro` (Windows met installatieprogramma), naast het programma
(draagbare versie), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Extra → Map met instellingen openen* opent de map.

<a name="s15"></a>

## 15. Opdrachtregel

`rdr` gebruikt dezelfde zoekmachine als het venster, voor scripts en geplande taken. `rdr --help` toont alle opties.

    rdr "TODO" C:\project -m "*.py;*.js"                zoeken
    rdr -E "\bv\d+\.\d+" . -o versies.xlsx              regex zoeken, met een Excel-rapport
    rdr "oud" . -r "nieuw"                              toont wat er zou veranderen
    rdr "oud" . -r "nieuw" --apply --backup D:\kopieen  vervangt, met kopieën van de originelen
    rdr --saved "Naam" -o rapport.csv                   voert een in het programma opgeslagen zoekopdracht uit

**Zonder `--apply` wordt niets gewijzigd.** Vervangingen via de opdrachtregel kunnen niet in het venster ongedaan
worden gemaakt, dus gebruik `--backup`. Afsluitcodes: 0 gevonden, 1 niets gevonden, 2 fouten.

<a name="s16"></a>

## 16. Sneltoetsen

| Toets | Actie |
|---|---|
| Enter (in de velden) / Ctrl+Enter | Zoeken |
| Esc | Stoppen |
| F3 / Shift+F3 | Volgende overeenkomst / Vorige overeenkomst |
| Ctrl+F | Zoekveld |
| Ctrl+Shift+F | Resultaten filteren |
| Ctrl+Shift+R | Alles vervangen |
| Ctrl+Z | Laatste vervanging ongedaan maken |
| Ctrl+Shift+Z | Vervangingsgeschiedenis |
| Ctrl+M | Meervoudig vervangen |
| Ctrl+S / Ctrl+O | Deze zoekopdracht opslaan / Opgeslagen zoekopdrachten |
| Ctrl+E | Resultaten exporteren |
| Ctrl+H | Geschiedenis |
| Ctrl+, | Instellingen |
| F1 | Handleiding reguliere expressies |
| F2 | Regex-hulp |
| F4 | Voorbeeldpaneel |
| Enter (Voorbeeld van vervanging) | Vervangen in dit bestand |
| Spatiebalk | Selectie aanvinken / Selectie uitvinken |
| Ctrl+Q | Afsluiten |

<a name="s17"></a>

## 17. Vragen en problemen

**Een verwacht bestand staat niet in de resultaten.** Controleer het bestandsmasker, het veld *Uitsluiten*, de
optie *Submappen* en de knop *Filters* (gemarkeerd als hij actief is). Controleer ook of
*Resultaten filteren* leeg is.

**Word-, Excel- of PDF-bestanden zijn niet gewijzigd.** Die worden alleen doorzocht: het programma wijzigt ze nooit.

**Vreemde tekens in het voorbeeld.** Het bestand gebruikt een ongebruikelijke codering: stel die in via
*Extra → Instellingen → Codering*.

**"Ongeldige expressie".** Met *Regex* aan hebben tekens als `( ) [ ] . * + ? \ |` een speciale betekenis. Om ze
letterlijk te zoeken, zet je er `\` voor (`\.` vindt een punt) of zet je *Regex* uit.

**De eerste zoekopdracht is traag.** Meestal controleert de virusscanner elk bestand bij het openen. Latere
zoekopdrachten in dezelfde map zijn veel sneller dankzij de zoekcache.

**Ik heb per ongeluk iets vervangen.** Druk op **Ctrl+Z** (*Vervangingsgeschiedenis*: Ctrl+Shift+Z), of haal de bestanden uit de reservemap.

**Er is een nieuwe versie uit, maar het programma meldt het niet.** Controleer of
*Bij het starten controleren op updates* aan staat (*Extra → Instellingen → Algemeen → Updates*), of gebruik
*Help → Controleren op updates*. De controle heeft internettoegang tot github.com nodig.

**Een probleem of idee melden:** open een [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) op
GitHub.

---

RegexReplace Pro is vrije software (GNU GPL 3.0). Heb je er iets aan, dan kun je de ontwikkeling steunen met een
[donatie](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
