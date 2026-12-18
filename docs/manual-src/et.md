# RegexReplace Pro: kasutusjuhend

{{LANGUAGES}}

See juhend selgitab samm-sammult, kuidas programmi kasutada. Nupud ja menüüd on nimetatud nii, nagu programm neid
selles keeles näitab. Funktsioonide loendi, allalaadimised ja lähtekoodist kompileerimise leiate failist
[README](../README.md).

## Sisukord

1. [Paigaldamine ja käivitamine](#s1)
2. [Peaaken](#s2)
3. [Esimene otsing](#s3)
4. [Otsingu valikud](#s4)
5. [Failide valimine](#s5)
6. [Tulemuste lugemine](#s6)
7. [Asendamine](#s7)
8. [Tagasivõtmine ja varukoopiad](#s8)
9. [Regulaaravaldised](#s9)
10. [Mitu asendust korraga](#s10)
11. [Failide muutmine](#s11)
12. [Salvestatud otsingud ja ajalugu](#s12)
13. [Tulemuste eksportimine](#s13)
14. [Sätted](#s14)
15. [Käsurida](#s15)
16. [Kiirklahvid](#s16)
17. [Küsimused ja probleemid](#s17)

---

<a name="s1"></a>

## 1. Paigaldamine ja käivitamine

Laadige oma süsteemi fail alla lehelt
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, paigaldusprogramm** (`…-setup.exe`): käivitage see, valige keel ja kas paigaldate ainult endale (ilma
  administraatori paroolita) või kõigile kasutajatele. Võite lisada töölauale ikooni.
- **Windows, kaasaskantav** (`…-windows-x64.zip`): pakkige see lahti kuhu iganes, ka USB-mälupulgale, ja käivitage
  `RegexReplacePro.exe`. Sätted jäävad programmi kõrvale faili `settings.dat`.
- **Linux**: tehke fail `.AppImage` käivitatavaks (`chmod +x`) ja topeltklõpsake seda.
- **macOS**: avage `.dmg` ja lohistage rakendus kausta *Rakendused*. Esimesel korral paremklõpsake ja valige *Ava*.

Windowsis on programm allkirjastatud isikliku sertifikaadiga, seega võib Windows teatada *tundmatust väljaandjast*.
Kui ilmub SmartScreen, klõpsake *Lisateave → Käivita ikkagi*.

Programmi keelt saab igal ajal muuta menüüs *{{&View}} → {{Language}}*.

**Otsing Failihaldurist (Windows).** Märkige jaotises *{{&Tools}} → {{Settings…}} → {{General}}* valik
*{{Explorer menu}}*. Seejärel saate paremklõpsata mis tahes kaustal ja valida
*{{Search here with RegexReplace Pro}}*.

**Uuendused.** Programm annab teada, kui uus versioon ilmub: vt [peatükk 14](#s14).

<a name="s2"></a>

## 2. Peaaken

![Peaaken](screenshots/main.png)

Ülevalt alla:

| Osa | Milleks see on |
|---|---|
| **{{Find}}** | Otsitav tekst või regulaaravaldis. |
| **{{Replace}}** | Asendustekst. Jätke tühjaks, et leitu kustutada. |
| **{{In folder}}** | Kaust, kust otsitakse. Kirjutage see, valige nupuga *{{Browse…}}* või lohistage kaust Failihaldurist väljale. |
| **{{Files}}** | Failimaskid: millistest failidest otsitakse, nt `*.py;*.js`. Tühi tähendab kõiki faile. |
| **{{Exclude}}** | Vahele jäetavad kaustad, nt `.git;node_modules`. |
| Valikunupud | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (vt [peatükk 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Kolm põhikäsku. |
| Tulemuste loend (vasakul) | Iga leitud fail ja selle all leitud read. |
| **{{Filter results…}}** | Loendi kohal olev väli, mis peidab tulemused, mis teid ei huvita. |
| Eelvaade (paremal) | Valitud fail reanumbrite ja esiletõstetud vastetega. |
| Olekuriba (all) | Edenemine, kulunud aeg, failide ja vastete arv, nupp *{{Stop}}*. |

Väljade kõrval on väikesed nupud:

- **kell**: viimati sellele väljale kirjutatud väärtused;
- **täht**: *{{Saved searches}}* ([peatükk 12](#s12));
- **.\*?**: *{{Regex helper}}* ([peatükk 9](#s9));
- **A→B**: *{{Multiple replace}}* ([peatükk 10](#s10));
- **{{Filters}}**: ainult kindla kuupäeva või suurusega failid ([peatükk 5](#s5)).

Tulemuste ja eelvaate vahelist joont lohistades saate nende suurust muuta. **F4** peidab või näitab eelvaadet
(*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Esimene otsing

1. Kirjutage väljale **{{Find}}** otsitav sõna, nt `TODO`.
2. Valige väljal **{{In folder}}** oma projekti kaust.
3. Kirjutage väljale **{{Files}}** `*.txt` (või jätke tühjaks, et otsida kõigist failidest).
4. Vajutage **Enter** või klõpsake **{{Search}}**.

Tulemused ilmuvad juba otsingu ajal. **Esc** (või *{{Stop}}*) peatab selle. Klõpsake vasakul real ja paremal olev
eelvaade näitab seda failis; **F3** ja **Shift+F3** liiguvad järgmisele ja eelmisele vastele.

*{{Search}}* ei muuda kunagi midagi: võite otsida nii palju kordi, kui soovite, ilma riskita.

<a name="s4"></a>

## 4. Otsingu valikud

| Valik | Tähendus |
|---|---|
| **{{Ignore case}}** | `Nimi`, `nimi` ja `NIMI` on samad. |
| **{{Whole word}}** | Leiab `cat`, kuid mitte `category`. Ainult lihtteksti otsingus; regulaaravaldises kasutage `\b`. |
| **{{Regex}}** | *{{Find}}* on regulaaravaldis (Pythoni süntaks), mitte lihttekst. |
| **{{Dot all}}** | Valikuga *{{Regex}}* sobib punkt `.` ka reavahetusega, nii et vaste võib ulatuda üle mitme rea. |
| **{{Subfolders}}** | Otsib ka valitud kausta sees olevatest kaustadest. |
| **{{Archives}}** | Otsib ka failidest `.zip`, `.tar`, `.tar.gz`, `.tgz` ja `.tar.bz2` ning saab neis asendada. |
| **{{Office}}** | Otsib ka Wordi, Exceli, PowerPointi ja LibreOffice'i dokumentidest. **Ainult otsing.** |
| **{{PDF}}** | Otsib ka PDF-failidest. **Ainult otsing.** |

*{{Office}}*- ja *{{PDF}}*-dokumentidest otsitakse ka siis, kui need ei ole failimaskis, kuid neid **ei muudeta
kunagi**: asendamine jätab need vahele ja programm teatab sellest.

<a name="s5"></a>

## 5. Failide valimine

**Failimaskid** (*{{Files}}*). Üks või mitu mustrit, eraldatud märgiga `;`, rakendatakse faili nimele:

| Mask | Otsitavad failid |
|---|---|
| *(tühi)* | kõik failid |
| `*.py` | Pythoni failid |
| `*.html;*.css;*.js` | veebilehed, stiilid ja skriptid |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` on üks märk) |

**{{Exclude}}.** Vahele jäetavate kaustade nimed, eraldatud märgiga `;`, lubatud on `*` ja `?`. Vaikimisi jäetakse
vahele `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` ja `.vs`.

Nupp **{{Filters}}**:

- **{{Modified in the last (days)}}**: ainult hiljutised failid;
- **{{Size at least}} / {{Size at most}}**: ainult kindla suurusega failid;
- **{{Skip what .gitignore excludes}}**: programmeerijatele, järgib projekti `.gitignore` faile.
- **{{File also contains}} / {{File does not contain}}**: otsib ainult failidest, mis sisaldavad ka teist teksti või ei sisalda seda; arhiivides kehtib see iga sisalduva faili kohta.

Filtrid jäävad kehtima, kuni need tühjendate (*{{Reset}}*). Kui need jätavad faile välja, on nupp *{{Filters}}* esile
tõstetud, nii et teate alati, et need on sees.

<a name="s6"></a>

## 6. Tulemuste lugemine

Iga loendis olev fail näitab, mitu vastet sellel on; ridade nägemiseks avage see. Loendi kohal olev kokkuvõte annab
kogusummad.

**Eelvaade** näitab kogu faili reanumbrite, märgikodeeringu ja reavahetuse tüübiga ning iga vaste on esile tõstetud.
Kui *{{Replace}}* on täidetud, näitab eelvaate all olev kast valitud rida enne (−) ja pärast (+) muudatust, nii et
saate tulemust kontrollida enne, kui ühtegi faili puudutatakse.

**{{Filter results…}}** (loendi kohal olev väli, **Ctrl+Shift+F**). Kirjutamise ajal jäävad nähtavaks ainult failid
ja read, mis seda teksti sisaldavad:

- see vaatab faili teed ja tulemuseridade teksti;
- see ei erista suur- ja väiketähti ning võtab teksti sõna-sõnalt (regulaaravaldisi pole: `.py` tähendab ".py");
- kui faili nimi sobib, jäävad nähtavaks kõik selle read;
- välja **×** või teksti kustutamine näitab jälle kõike.

Näited: tuhandete tulemuste korral kirjutage `\test\`, et näha ainult *test*-kaustade faile, või `import`, et näha
ainult ridu, milles on "import".

> **Tähtis.** Filter muudab ainult seda, **mida näete**. See ei muuda seda, mida asendatakse: *{{Replace all}}*
> asendab kõigis leitud failides ja *{{Replace in checked}}* kõigis märgitud failides, ka neis, mille filter peidab.
> Faili välja jätmiseks eemaldage selle märge ja kasutage *{{Replace in checked}}*.

Loendi **paremklõpsumenüü**: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Väga suured tulemused.** Loendis näidatakse kõige rohkem 300 rida faili kohta ja kokku 100 000 rida; sellest edasi
vasteid ainult loendatakse (kokkuvõte ütleb seda). Asendused ja aruanded hõlmavad alati kõiki vasteid.

<a name="s7"></a>

## 7. Asendamine

On kaks võimalust:

- **{{Replace all}}** (Ctrl+Shift+R): otsib uuesti ja asendab **kõigis leitud failides**, märgitud või mitte.
- **{{Replace in checked}}**: asendab ainult seda, mis on tulemustes märgitud. Igal failil ja igal real on oma
  märkeruut: eemaldage märge sellelt, mis peab jääma muutmata. **Tühik** märgib või eemaldab märke valitud ridadelt.

**{{Replace preview}}.** Enne kui midagi kirjutatakse, näitab aken muudatusi faili kaupa. Seda kasutavad
*{{Replace all}}*, *{{Replace in checked}}* ja *{{Multiple replace}}*; *{{Replace all}}* otsib kõigepealt. Iga faili
puhul näete iga rida sellisena, nagu see praegu on (−, vaste punasega), ja sellisena, nagu see saab olema (+, asendus
rohelisega). Päis näitab teed, faili numbrit koguarvust ja mitu faili on juba kinnitatud; aken ütleb ka, kas tehakse
varukoopiad.

- **{{Replace in this file}}** (Enter): kinnitab selle faili ja näitab järgmist;
- **{{Skip this file}}**: jätab selle faili muutmata;
- **{{Replace in all remaining files}}**: kinnitab selle faili ja kõik järgnevad;
- **{{Cancel}}**: ei asenda midagi. Kui mõned failid on juba kinnitatud, küsib programm kõigepealt: *{{Replace}}*
  (ainult need failid), *{{Replace nothing}}* või *{{Cancel}}* (tagasi eelvaatesse).

Midagi ei kirjutata enne lõppu. *{{Office}}*- ja *{{PDF}}*-dokumente ei näidata, sest neid ei muudeta kunagi. Eelvaate
väljalülitamiseks eemaldage linnuke valikult *{{Show this preview before every replace}}*; uuesti saab selle sisse
lülitada menüüs *{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Ilma eelvaateta küsib programm
ainult kinnitust ja ütleb, kas tehakse varukoopiad.

Soovitatav töövoog:

1. täitke *{{Find}}* ja *{{Replace}}* ning klõpsake **{{Search}}**;
2. vaadake tulemusi ja eelvaate all olevat enne/pärast-kasti;
3. eemaldage märge sellelt, mis ei tohi muutuda;
4. klõpsake **{{Replace all}}** või **{{Replace in checked}}** ja kontrollige iga faili eelvaateaknas.

Kui muudate pärast otsingut välja *{{Find}}* või valikuid, palub *{{Replace in checked}}* uuesti otsida, et see ei
asendaks kunagi midagi muud kui see, mille märkisite. Faili, mida mõni muu programm on pärast otsingut muutnud, ei
puudutata.

Failid salvestatakse algses märgikodeeringus ja algsete reavahetustega (Windows või Unix).

<a name="s8"></a>

## 8. Tagasivõtmine ja varukoopiad

- **Võta tagasi** (Ctrl+Z või *{{&Search}} → {{&Undo last replace}}*) taastab viimase asenduse poolt muudetud failid.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Kui mõnda faili on hiljem muudetud, siis programm hoiatab ja saate need jätta nii, nagu on. Säilitatavate asenduste arvu saab valida: *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Varukoopiad**: valige kaust jaotises *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}*. Iga fail
  kopeeritakse sinna koos kaustastruktuuriga enne muutmist. Need koopiad jäävad alles ka pärast programmi sulgemist.

Tähtsa töö jaoks seadistage varukoopiate kaust või kasutage versioonihaldust, näiteks Giti.

<a name="s9"></a>

## 9. Regulaaravaldised

Lülitage sisse **{{Regex}}**, et kasutada regulaaravaldisi (Pythoni `re` süntaks). Mõned näited:

| Avaldis | Leiab |
|---|---|
| `colou?r` | `color` ja `colour` |
| `\d+` | ühe või mitu numbrit |
| `\bv\d+\.\d+` | versioonid nagu `v1.2`, `v10.0` |
| `^\s*#` | read, mis algavad märgiga `#` (kommentaarid) |
| `\w+@\w+\.\w+` | lihtsad e-posti aadressid |
| `(\d{2})/(\d{2})/(\d{4})` | kuupäevad nagu `31/12/2026`, kolme rühmaga |

**Asendamine rühmadega.** Väljal *{{Replace}}* on `\1` **kogu vaste** ning `\2`, `\3`, … on teie avaldise sulgudes
olevad rühmad järjekorras. Näide: `31/12/2026` muutmiseks kujule `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` asenduses on reavahetus. Ilma valikuta *{{Regex}}* kasutatakse asendust täpselt nii, nagu see on kirjutatud.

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

**{{Regex helper}}** (**F2** või nupp *.\*?*). Selgitab avaldist tükk-tükilt, laseb seda proovida oma tekstil ja
näitab asenduse tulemust enne, kui ühtegi faili puudutatakse. Vasakul on valmis mustrid e-posti aadresside, URL-ide,
kuupäevade, arvude ja muu jaoks.

![Regulaaravaldiste abiline](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Üksteist lühikest õppetundi alustest kuni rühmadega
asendusteni. Iga näide avaneb abilises ühe klõpsuga.

<a name="s10"></a>

## 10. Mitu asendust korraga

Nupp **A→B** (või **Ctrl+M**): *{{Multiple replace}}*. Otsi → asenda paaride loend, mida rakendatakse koos ühe
läbimisega.

- Igal real on oma valikud *{{Regex}}*, *{{Ignore case}}* ja *{{Whole word}}*.
- Kõik read töötavad algse tekstiga, nii et `A→B` ja `B→A` vahetavad tõesti kaks sõna.
- Kui kaks rida leiavad kattuva teksti, võidab varem algav, seejärel pikem.
- Saate ridu kleepida Excelist või importida ja eksportida loendit CSV-na (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** näitab, mis muutuks; **{{Replace all}}** rakendab loendi.

Näide: kolme sildi tõlkimine kogu veebisaidil korraga:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Avaleht` |
| `Contact us` | `Võta ühendust` |
| `Search` | `Otsi` |

<a name="s11"></a>

## 11. Failide muutmine

- **Topeltklõps tulemuse real**: fail avaneb teie redaktoris sellel real (Notepad++ hüppab otse sinna). Valige
  redaktor jaotises *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; kui seda pole, kasutatakse
  vaiketekstiredaktorit.
- **Topeltklõps eelvaates** (või *{{Edit here}}*): avaneb kiirredaktor 30 reaga klõpsatud rea ümber. **Ctrl+S**
  salvestab, **Esc** sulgeb. See säilitab faili kodeeringu ja reavahetused ega puuduta faili, kui mõni muu programm on
  seda vahepeal muutnud.

<a name="s12"></a>

## 12. Salvestatud otsingud ja ajalugu

**{{Saved searches}}** (tähenupp, **Ctrl+S** salvestamiseks, **Ctrl+O** avamiseks). Need säilitavad otsitava teksti,
asenduse, kausta, maskid, valikud ja filtrid teie valitud nime all. Ühe avamine täidab väljad otsingut käivitamata, nii
et saate need enne üle vaadata.

**{{History}}.** Iga väli mäletab teie viimaseid väärtusi (kuni 100). Nende nägemiseks klõpsake kellanuppu või
alustage kirjutamist, et saada soovitusi. Jaotises *{{&Tools}} → {{History…}}* (**Ctrl+H**) saate neid muuta, ümber
järjestada, eemaldada või tühjendada.

<a name="s13"></a>

## 13. Tulemuste eksportimine

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Vorming sõltub valitud laiendist:

- **Excel** (`.xlsx`): esiletõstetud ja filtritega vasted ning lisaks lehed failide, otsingu sätete ja võimalike
  vigadega;
- **HTML**: üks leht igale brauserile, klõpsatavate teedega;
- **CSV**, **JSON** või **tekst** teiste programmide jaoks.

Aruanne sisaldab alati kõiki vasteid, ka neid, mis ületavad loendis faili kohta näidatavat 300 rida.

<a name="s14"></a>

## 14. Sätted

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Iga muudatus kehtib kohe.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: faile loetakse kõigepealt UTF-8-na; kui see ebaõnnestub, tuvastatakse kodeering automaatselt või
  programm proovib eelistatud kodeeringuid järjest. Muutke neid ainult siis, kui mõnes failis on valed märgid.
- **{{History}}**: iga välja varasemate väärtuste loendid.

**Teemad ja keeled.** *{{&View}} → {{Theme}}* pakub üle 70 heleda ja tumeda teema (hiirega peale liikudes näete
eelvaadet); *{{&View}} → {{Language}}* pakub 47 keelt. Mõlemad võivad järgida Windowsi (*{{Same as Windows}}*).

**Uuendused.** Käivitamisel küsib programm kõige rohkem kord päevas GitHubilt, milline Release on uusim; see saadab
ainult programmi nime ja versiooni, mitte isikuandmeid. Kui Release on uuem, pakub teade *{{Download}}* (avab
Release'i lehe brauseris: midagi ei laadita alla ega paigaldata automaatselt), *{{Skip this version}}* (selle
versiooni kohta rohkem automaatseid teateid ei tule) ja *{{Later}}*. *{{&Help}} → {{Check for updates…}}* kontrollib
kohe ja ütleb alati tulemuse. Menüüs *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* lülitab
*{{Check for updates at startup}}* automaatse kontrolli sisse või välja ja *{{Check now}}* kontrollib kohe.

**Teisele arvutile kolimine.** *{{&Tools}} → {{Export settings…}}* salvestab kõik (ajaloo, salvestatud otsingud,
valikud) faili; *{{&Tools}} → {{Import settings…}}* laadib selle teises arvutis.

**Kus sätted asuvad:** `%APPDATA%\RegexReplacePro` (Windows paigaldusprogrammiga), programmi kõrval (kaasaskantav
versioon), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* avab kausta.

<a name="s15"></a>

## 15. Käsurida

`rdr` kasutab sama mootorit kui aken, skriptide ja ajastatud ülesannete jaoks. `rdr --help` loetleb kõik valikud.

    rdr "TODO" C:\project -m "*.py;*.js"                otsing
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             regulaaravaldise otsing Exceli aruandega
    rdr "old" . -r "new"                                näitab, mis muutuks
    rdr "old" . -r "new" --apply --backup D:\copies     asendab ja säilitab originaalide koopiad
    rdr --saved "Nimi" -o report.csv                    käivitab programmis salvestatud otsingu

**Ilma valikuta `--apply` ei muudeta midagi.** Käsurealt tehtud asendusi ei saa aknas tagasi võtta, seega kasutage
valikut `--backup`. Väljumiskoodid: 0 leitud, 1 midagi ei leitud, 2 vead.

<a name="s16"></a>

## 16. Kiirklahvid

| Klahv | Toiming |
|---|---|
| Enter (väljadel) / Ctrl+Enter | {{Search}} |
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
| Tühik | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Küsimused ja probleemid

**Oodatud fail puudub tulemustest.** Kontrollige failimaski, välja *{{Exclude}}*, valikut *{{Subfolders}}* ja nuppu
*{{Filters}}* (sisselülitatuna esile tõstetud). Kontrollige ka, et *{{Filter results…}}* oleks tühi.

**Wordi, Exceli või PDF-failid ei muutunud.** Neist ainult otsitakse: programm ei muuda neid kunagi.

**Kummalised märgid eelvaates.** Fail kasutab ebatavalist kodeeringut: määrake see jaotises
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**„Vigane avaldis“.** Kui *{{Regex}}* on sees, on märkidel nagu `( ) [ ] . * + ? \ |` eriline tähendus. Nende
sõna-sõnaliseks otsimiseks pange nende ette `\` (`\.` leiab punkti) või lülitage *{{Regex}}* välja.

**Esimene otsing on aeglane.** Tavaliselt kontrollib viirusetõrje iga faili selle avamisel. Hilisemad otsingud samas
kaustas on otsingu vahemälu tõttu palju kiiremad.

**Asendasin kogemata midagi.** Vajutage **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z) või võtke failid varukoopiate kaustast.

**Uus versioon on ilmunud, aga programm sellest ei teata.** Kontrollige, et *{{Check for updates at startup}}* oleks
sees (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), või kasutage *{{&Help}} → {{Check for updates…}}*.
Kontroll vajab internetiühendust aadressiga github.com.

**Probleemist või ideest teatamine:** avage GitHubis [issue](https://github.com/GualinoStefano/RegexReplacePro/issues).

---

RegexReplace Pro on vaba tarkvara (GNU GPL 3.0). Kui see on teile kasulik, võite selle arendust toetada
[annetusega](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
