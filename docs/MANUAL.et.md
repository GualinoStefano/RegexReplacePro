# RegexReplace Pro: kasutusjuhend

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · **Eesti** · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

Programmi keelt saab igal ajal muuta menüüs *Vaade → Keel*.

**Otsing Failihaldurist (Windows).** Märkige jaotises *Tööriistad → Sätted → Üldine* valik
*Exploreri menüü*. Seejärel saate paremklõpsata mis tahes kaustal ja valida
*Otsi siit RegexReplace Proiga*.

**Uuendused.** Programm annab teada, kui uus versioon ilmub: vt [peatükk 14](#s14).

<a name="s2"></a>

## 2. Peaaken

![Peaaken](screenshots/main.png)

Ülevalt alla:

| Osa | Milleks see on |
|---|---|
| **Otsi** | Otsitav tekst või regulaaravaldis. |
| **Asenda** | Asendustekst. Jätke tühjaks, et leitu kustutada. |
| **Kaustas** | Kaust, kust otsitakse. Kirjutage see, valige nupuga *Sirvi* või lohistage kaust Failihaldurist väljale. |
| **Failid** | Failimaskid: millistest failidest otsitakse, nt `*.py;*.js`. Tühi tähendab kõiki faile. |
| **Välista** | Vahele jäetavad kaustad, nt `.git;node_modules`. |
| Valikunupud | *Eira tõstutundlikkust*, *Terve sõna*, *Regex*, *Punkt = kõik*, *Alamkaustad*, *Arhiivid*, *Office*, *PDF* (vt [peatükk 4](#s4)). |
| **Otsi**, **Asenda kõik**, **Asenda märgitutes** | Kolm põhikäsku. |
| Tulemuste loend (vasakul) | Iga leitud fail ja selle all leitud read. |
| **Filtreeri tulemusi** | Loendi kohal olev väli, mis peidab tulemused, mis teid ei huvita. |
| Eelvaade (paremal) | Valitud fail reanumbrite ja esiletõstetud vastetega. |
| Olekuriba (all) | Edenemine, kulunud aeg, failide ja vastete arv, nupp *Peata*. |

Väljade kõrval on väikesed nupud:

- **kell**: viimati sellele väljale kirjutatud väärtused;
- **täht**: *Salvestatud otsingud* ([peatükk 12](#s12));
- **.\*?**: *Regexi abi* ([peatükk 9](#s9));
- **A→B**: *Mitu asendust* ([peatükk 10](#s10));
- **Filtrid**: ainult kindla kuupäeva või suurusega failid ([peatükk 5](#s5)).

Tulemuste ja eelvaate vahelist joont lohistades saate nende suurust muuta. **F4** peidab või näitab eelvaadet
(*Vaade → Eelvaate paneel*).

<a name="s3"></a>

## 3. Esimene otsing

1. Kirjutage väljale **Otsi** otsitav sõna, nt `TODO`.
2. Valige väljal **Kaustas** oma projekti kaust.
3. Kirjutage väljale **Failid** `*.txt` (või jätke tühjaks, et otsida kõigist failidest).
4. Vajutage **Enter** või klõpsake **Otsi**.

Tulemused ilmuvad juba otsingu ajal. **Esc** (või *Peata*) peatab selle. Klõpsake vasakul real ja paremal olev
eelvaade näitab seda failis; **F3** ja **Shift+F3** liiguvad järgmisele ja eelmisele vastele.

*Otsi* ei muuda kunagi midagi: võite otsida nii palju kordi, kui soovite, ilma riskita.

<a name="s4"></a>

## 4. Otsingu valikud

| Valik | Tähendus |
|---|---|
| **Eira tõstutundlikkust** | `Nimi`, `nimi` ja `NIMI` on samad. |
| **Terve sõna** | Leiab `cat`, kuid mitte `category`. Ainult lihtteksti otsingus; regulaaravaldises kasutage `\b`. |
| **Regex** | *Otsi* on regulaaravaldis (Pythoni süntaks), mitte lihttekst. |
| **Punkt = kõik** | Valikuga *Regex* sobib punkt `.` ka reavahetusega, nii et vaste võib ulatuda üle mitme rea. |
| **Alamkaustad** | Otsib ka valitud kausta sees olevatest kaustadest. |
| **Arhiivid** | Otsib ka failidest `.zip`, `.tar`, `.tar.gz`, `.tgz` ja `.tar.bz2` ning saab neis asendada. |
| **Office** | Otsib ka Wordi, Exceli, PowerPointi ja LibreOffice'i dokumentidest. **Ainult otsing.** |
| **PDF** | Otsib ka PDF-failidest. **Ainult otsing.** |

*Office*- ja *PDF*-dokumentidest otsitakse ka siis, kui need ei ole failimaskis, kuid neid **ei muudeta
kunagi**: asendamine jätab need vahele ja programm teatab sellest.

<a name="s5"></a>

## 5. Failide valimine

**Failimaskid** (*Failid*). Üks või mitu mustrit, eraldatud märgiga `;`, rakendatakse faili nimele:

| Mask | Otsitavad failid |
|---|---|
| *(tühi)* | kõik failid |
| `*.py` | Pythoni failid |
| `*.html;*.css;*.js` | veebilehed, stiilid ja skriptid |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` on üks märk) |

**Välista.** Vahele jäetavate kaustade nimed, eraldatud märgiga `;`, lubatud on `*` ja `?`. Vaikimisi jäetakse
vahele `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` ja `.vs`.

Nupp **Filtrid**:

- **Muudetud viimase (päeva) jooksul**: ainult hiljutised failid;
- **Vähim suurus / Suurim suurus**: ainult kindla suurusega failid;
- **Jäta vahele, mida .gitignore välistab**: programmeerijatele, järgib projekti `.gitignore` faile.
- **Fail sisaldab ka / Fail ei sisalda**: otsib ainult failidest, mis sisaldavad ka teist teksti või ei sisalda seda; arhiivides kehtib see iga sisalduva faili kohta.

Filtrid jäävad kehtima, kuni need tühjendate (*Lähtesta*). Kui need jätavad faile välja, on nupp *Filtrid* esile
tõstetud, nii et teate alati, et need on sees.

<a name="s6"></a>

## 6. Tulemuste lugemine

Iga loendis olev fail näitab, mitu vastet sellel on; ridade nägemiseks avage see. Loendi kohal olev kokkuvõte annab
kogusummad.

**Eelvaade** näitab kogu faili reanumbrite, märgikodeeringu ja reavahetuse tüübiga ning iga vaste on esile tõstetud.
Kui *Asenda* on täidetud, näitab eelvaate all olev kast valitud rida enne (−) ja pärast (+) muudatust, nii et
saate tulemust kontrollida enne, kui ühtegi faili puudutatakse.

**Filtreeri tulemusi** (loendi kohal olev väli, **Ctrl+Shift+F**). Kirjutamise ajal jäävad nähtavaks ainult failid
ja read, mis seda teksti sisaldavad:

- see vaatab faili teed ja tulemuseridade teksti;
- see ei erista suur- ja väiketähti ning võtab teksti sõna-sõnalt (regulaaravaldisi pole: `.py` tähendab ".py");
- kui faili nimi sobib, jäävad nähtavaks kõik selle read;
- välja **×** või teksti kustutamine näitab jälle kõike.

Näited: tuhandete tulemuste korral kirjutage `\test\`, et näha ainult *test*-kaustade faile, või `import`, et näha
ainult ridu, milles on "import".

> **Tähtis.** Filter muudab ainult seda, **mida näete**. See ei muuda seda, mida asendatakse: *Asenda kõik*
> asendab kõigis leitud failides ja *Asenda märgitutes* kõigis märgitud failides, ka neis, mille filter peidab.
> Faili välja jätmiseks eemaldage selle märge ja kasutage *Asenda märgitutes*.

Loendi **paremklõpsumenüü**: *Ava redaktoris*, *Kopeeri read*, *Kopeeri faili tee*, *Märgi valitud*,
*Eemalda valitute märgistus*, *Märgi kõik*, *Eemalda kõik märgistused*, *Laienda kõik*, *Ahenda kõik*.

**Väga suured tulemused.** Loendis näidatakse kõige rohkem 300 rida faili kohta ja kokku 100 000 rida; sellest edasi
vasteid ainult loendatakse (kokkuvõte ütleb seda). Asendused ja aruanded hõlmavad alati kõiki vasteid.

<a name="s7"></a>

## 7. Asendamine

On kaks võimalust:

- **Asenda kõik** (Ctrl+Shift+R): otsib uuesti ja asendab **kõigis leitud failides**, märgitud või mitte.
- **Asenda märgitutes**: asendab ainult seda, mis on tulemustes märgitud. Igal failil ja igal real on oma
  märkeruut: eemaldage märge sellelt, mis peab jääma muutmata. **Tühik** märgib või eemaldab märke valitud ridadelt.

**Asenduse eelvaade.** Enne kui midagi kirjutatakse, näitab aken muudatusi faili kaupa. Seda kasutavad
*Asenda kõik*, *Asenda märgitutes* ja *Mitu asendust*; *Asenda kõik* otsib kõigepealt. Iga faili
puhul näete iga rida sellisena, nagu see praegu on (−, vaste punasega), ja sellisena, nagu see saab olema (+, asendus
rohelisega). Päis näitab teed, faili numbrit koguarvust ja mitu faili on juba kinnitatud; aken ütleb ka, kas tehakse
varukoopiad.

- **Asenda selles failis** (Enter): kinnitab selle faili ja näitab järgmist;
- **Jäta see fail vahele**: jätab selle faili muutmata;
- **Asenda kõigis ülejäänud failides**: kinnitab selle faili ja kõik järgnevad;
- **Loobu**: ei asenda midagi. Kui mõned failid on juba kinnitatud, küsib programm kõigepealt: *Asenda*
  (ainult need failid), *Ära asenda midagi* või *Loobu* (tagasi eelvaatesse).

Midagi ei kirjutata enne lõppu. *Office*- ja *PDF*-dokumente ei näidata, sest neid ei muudeta kunagi. Eelvaate
väljalülitamiseks eemaldage linnuke valikult *Näita seda eelvaadet enne iga asendust*; uuesti saab selle sisse
lülitada menüüs *Tööriistad → Sätted → Üldine → Asenduse eelvaade*. Ilma eelvaateta küsib programm
ainult kinnitust ja ütleb, kas tehakse varukoopiad.

Soovitatav töövoog:

1. täitke *Otsi* ja *Asenda* ning klõpsake **Otsi**;
2. vaadake tulemusi ja eelvaate all olevat enne/pärast-kasti;
3. eemaldage märge sellelt, mis ei tohi muutuda;
4. klõpsake **Asenda kõik** või **Asenda märgitutes** ja kontrollige iga faili eelvaateaknas.

Kui muudate pärast otsingut välja *Otsi* või valikuid, palub *Asenda märgitutes* uuesti otsida, et see ei
asendaks kunagi midagi muud kui see, mille märkisite. Faili, mida mõni muu programm on pärast otsingut muutnud, ei
puudutata.

Failid salvestatakse algses märgikodeeringus ja algsete reavahetustega (Windows või Unix).

<a name="s8"></a>

## 8. Tagasivõtmine ja varukoopiad

- **Võta tagasi** (Ctrl+Z või *Otsing → Võta viimane asendus tagasi*) taastab viimase asenduse poolt muudetud failid.
- **Asenduste ajalugu** (Ctrl+Shift+Z): Siin hoitakse viimaste asendustega muudetud failide originaale: neid saab taastada ka pärast programmi sulgemist. Kui mõnda faili on hiljem muudetud, siis programm hoiatab ja saate need jätta nii, nagu on. Säilitatavate asenduste arvu saab valida: *Tööriistad → Sätted → Üldine → Asenduste ajalugu*.
- **Varukoopiad**: valige kaust jaotises *Tööriistad → Sätted → Üldine → Varukoopiate kaust*. Iga fail
  kopeeritakse sinna koos kaustastruktuuriga enne muutmist. Need koopiad jäävad alles ka pärast programmi sulgemist.

Tähtsa töö jaoks seadistage varukoopiate kaust või kasutage versioonihaldust, näiteks Giti.

<a name="s9"></a>

## 9. Regulaaravaldised

Lülitage sisse **Regex**, et kasutada regulaaravaldisi (Pythoni `re` süntaks). Mõned näited:

| Avaldis | Leiab |
|---|---|
| `colou?r` | `color` ja `colour` |
| `\d+` | ühe või mitu numbrit |
| `\bv\d+\.\d+` | versioonid nagu `v1.2`, `v10.0` |
| `^\s*#` | read, mis algavad märgiga `#` (kommentaarid) |
| `\w+@\w+\.\w+` | lihtsad e-posti aadressid |
| `(\d{2})/(\d{2})/(\d{4})` | kuupäevad nagu `31/12/2026`, kolme rühmaga |

**Asendamine rühmadega.** Väljal *Asenda* on `\1` **kogu vaste** ning `\2`, `\3`, … on teie avaldise sulgudes
olevad rühmad järjekorras. Näide: `31/12/2026` muutmiseks kujule `2026-12-31`:

- Otsi: `(\d{2})/(\d{2})/(\d{4})`
- Asenda: `\4-\3-\2`

`\n` asenduses on reavahetus. Ilma valikuta *Regex* kasutatakse asendust täpselt nii, nagu see on kirjutatud.

| Asenda | |
|---|---|
| `\U` | siit kuni \E: suurtähed |
| `\L` | siit kuni \E: väiketähed |
| `\E` | \U või \L lõpp |
| `\u` | järgmine täht suureks |
| `\l` | järgmine täht väikeseks |
| `\i` | loendur: 1, 2, 3… (algab igas failis uuesti) |
| `\i{001}` | loendur algusnullidega: 001, 002 |
| `\i{10,5}` | loendur alates 10, sammuga 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regexi abi** (**F2** või nupp *.\*?*). Selgitab avaldist tükk-tükilt, laseb seda proovida oma tekstil ja
näitab asenduse tulemust enne, kui ühtegi faili puudutatakse. Vasakul on valmis mustrid e-posti aadresside, URL-ide,
kuupäevade, arvude ja muu jaoks.

![Regulaaravaldiste abiline](screenshots/regex-helper.png)

**Regulaaravaldiste õpetus** (**F1**, *Abi → Regulaaravaldiste õpetus*). Üksteist lühikest õppetundi alustest kuni rühmadega
asendusteni. Iga näide avaneb abilises ühe klõpsuga.

<a name="s10"></a>

## 10. Mitu asendust korraga

Nupp **A→B** (või **Ctrl+M**): *Mitu asendust*. Otsi → asenda paaride loend, mida rakendatakse koos ühe
läbimisega.

- Igal real on oma valikud *Regex*, *Eira tõstutundlikkust* ja *Terve sõna*.
- Kõik read töötavad algse tekstiga, nii et `A→B` ja `B→A` vahetavad tõesti kaks sõna.
- Kui kaks rida leiavad kattuva teksti, võidab varem algav, seejärel pikem.
- Saate ridu kleepida Excelist või importida ja eksportida loendit CSV-na (*Impordi*, *Ekspordi*).
- **Otsi** näitab, mis muutuks; **Asenda kõik** rakendab loendi.

Näide: kolme sildi tõlkimine kogu veebisaidil korraga:

| Otsi | Asenda |
|---|---|
| `Home` | `Avaleht` |
| `Contact us` | `Võta ühendust` |
| `Search` | `Otsi` |

<a name="s11"></a>

## 11. Failide muutmine

- **Topeltklõps tulemuse real**: fail avaneb teie redaktoris sellel real (Notepad++ hüppab otse sinna). Valige
  redaktor jaotises *Tööriistad → Sätted → Üldine → Väline redaktor*; kui seda pole, kasutatakse
  vaiketekstiredaktorit.
- **Topeltklõps eelvaates** (või *Muuda siin*): avaneb kiirredaktor 30 reaga klõpsatud rea ümber. **Ctrl+S**
  salvestab, **Esc** sulgeb. See säilitab faili kodeeringu ja reavahetused ega puuduta faili, kui mõni muu programm on
  seda vahepeal muutnud.

<a name="s12"></a>

## 12. Salvestatud otsingud ja ajalugu

**Salvestatud otsingud** (tähenupp, **Ctrl+S** salvestamiseks, **Ctrl+O** avamiseks). Need säilitavad otsitava teksti,
asenduse, kausta, maskid, valikud ja filtrid teie valitud nime all. Ühe avamine täidab väljad otsingut käivitamata, nii
et saate need enne üle vaadata.

**Ajalugu.** Iga väli mäletab teie viimaseid väärtusi (kuni 100). Nende nägemiseks klõpsake kellanuppu või
alustage kirjutamist, et saada soovitusi. Jaotises *Tööriistad → Ajalugu* (**Ctrl+H**) saate neid muuta, ümber
järjestada, eemaldada või tühjendada.

<a name="s13"></a>

## 13. Tulemuste eksportimine

*Fail → Ekspordi tulemused* (**Ctrl+E**). Vorming sõltub valitud laiendist:

- **Excel** (`.xlsx`): esiletõstetud ja filtritega vasted ning lisaks lehed failide, otsingu sätete ja võimalike
  vigadega;
- **HTML**: üks leht igale brauserile, klõpsatavate teedega;
- **CSV**, **JSON** või **tekst** teiste programmide jaoks.

Aruanne sisaldab alati kõiki vasteid, ka neid, mis ületavad loendis faili kohta näidatavat 300 rida.

<a name="s14"></a>

## 14. Sätted

*Tööriistad → Sätted* (**Ctrl+,**). Iga muudatus kehtib kohe.

- **Üldine**: *Väline redaktor*, *Varukoopiate kaust*, *Asenduste ajalugu*, *Teema*, *Keel*, *Otsingu vahemälu*,
  *Otsinguprotsessid*, *Exploreri menüü*, *Uuendused*.
- **Kodeering**: faile loetakse kõigepealt UTF-8-na; kui see ebaõnnestub, tuvastatakse kodeering automaatselt või
  programm proovib eelistatud kodeeringuid järjest. Muutke neid ainult siis, kui mõnes failis on valed märgid.
- **Ajalugu**: iga välja varasemate väärtuste loendid.

**Teemad ja keeled.** *Vaade → Teema* pakub üle 70 heleda ja tumeda teema (hiirega peale liikudes näete
eelvaadet); *Vaade → Keel* pakub 47 keelt. Mõlemad võivad järgida Windowsi (*Sama mis Windowsis*).

**Uuendused.** Käivitamisel küsib programm kõige rohkem kord päevas GitHubilt, milline Release on uusim; see saadab
ainult programmi nime ja versiooni, mitte isikuandmeid. Kui Release on uuem, pakub teade *Laadi alla* (avab
Release'i lehe brauseris: midagi ei laadita alla ega paigaldata automaatselt), *Jäta see versioon vahele* (selle
versiooni kohta rohkem automaatseid teateid ei tule) ja *Hiljem*. *Abi → Otsi uuendusi* kontrollib
kohe ja ütleb alati tulemuse. Menüüs *Tööriistad → Sätted → Üldine → Uuendused* lülitab
*Otsi uuendusi käivitamisel* automaatse kontrolli sisse või välja ja *Otsi kohe* kontrollib kohe.

**Teisele arvutile kolimine.** *Tööriistad → Ekspordi sätted* salvestab kõik (ajaloo, salvestatud otsingud,
valikud) faili; *Tööriistad → Impordi sätted* laadib selle teises arvutis.

**Kus sätted asuvad:** `%APPDATA%\RegexReplacePro` (Windows paigaldusprogrammiga), programmi kõrval (kaasaskantav
versioon), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Tööriistad → Ava sätete kaust* avab kausta.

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
| Enter (väljadel) / Ctrl+Enter | Otsi |
| Esc | Peata |
| F3 / Shift+F3 | Järgmine vaste / Eelmine vaste |
| Ctrl+F | Otsinguväli |
| Ctrl+Shift+F | Filtreeri tulemusi |
| Ctrl+Shift+R | Asenda kõik |
| Ctrl+Z | Võta viimane asendus tagasi |
| Ctrl+Shift+Z | Asenduste ajalugu |
| Ctrl+M | Mitu asendust |
| Ctrl+S / Ctrl+O | Salvesta see otsing / Salvestatud otsingud |
| Ctrl+E | Ekspordi tulemused |
| Ctrl+H | Ajalugu |
| Ctrl+, | Sätted |
| F1 | Regulaaravaldiste õpetus |
| F2 | Regexi abi |
| F4 | Eelvaate paneel |
| Enter (Asenduse eelvaade) | Asenda selles failis |
| Tühik | Märgi valitud / Eemalda valitute märgistus |
| Ctrl+Q | Välju |

<a name="s17"></a>

## 17. Küsimused ja probleemid

**Oodatud fail puudub tulemustest.** Kontrollige failimaski, välja *Välista*, valikut *Alamkaustad* ja nuppu
*Filtrid* (sisselülitatuna esile tõstetud). Kontrollige ka, et *Filtreeri tulemusi* oleks tühi.

**Wordi, Exceli või PDF-failid ei muutunud.** Neist ainult otsitakse: programm ei muuda neid kunagi.

**Kummalised märgid eelvaates.** Fail kasutab ebatavalist kodeeringut: määrake see jaotises
*Tööriistad → Sätted → Kodeering*.

**„Vigane avaldis“.** Kui *Regex* on sees, on märkidel nagu `( ) [ ] . * + ? \ |` eriline tähendus. Nende
sõna-sõnaliseks otsimiseks pange nende ette `\` (`\.` leiab punkti) või lülitage *Regex* välja.

**Esimene otsing on aeglane.** Tavaliselt kontrollib viirusetõrje iga faili selle avamisel. Hilisemad otsingud samas
kaustas on otsingu vahemälu tõttu palju kiiremad.

**Asendasin kogemata midagi.** Vajutage **Ctrl+Z** (*Asenduste ajalugu*: Ctrl+Shift+Z) või võtke failid varukoopiate kaustast.

**Uus versioon on ilmunud, aga programm sellest ei teata.** Kontrollige, et *Otsi uuendusi käivitamisel* oleks
sees (*Tööriistad → Sätted → Üldine → Uuendused*), või kasutage *Abi → Otsi uuendusi*.
Kontroll vajab internetiühendust aadressiga github.com.

**Probleemist või ideest teatamine:** avage GitHubis [issue](https://github.com/GualinoStefano/RegexReplacePro/issues).

---

RegexReplace Pro on vaba tarkvara (GNU GPL 3.0). Kui see on teile kasulik, võite selle arendust toetada
[annetusega](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
