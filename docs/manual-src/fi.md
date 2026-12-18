# RegexReplace Pro: käyttöopas

{{LANGUAGES}}

Tämä opas kertoo vaihe vaiheelta, miten ohjelmaa käytetään. Painikkeet ja valikot on nimetty niin kuin ohjelma
näyttää ne tällä kielellä. Ominaisuuksien luettelo, lataukset ja lähdekoodista kääntäminen löytyvät
[README](../README.md)-tiedostosta.

## Sisällys

1. [Asennus ja käynnistys](#s1)
2. [Pääikkuna](#s2)
3. [Ensimmäinen haku](#s3)
4. [Hakuasetukset](#s4)
5. [Tiedostojen valinta](#s5)
6. [Tulosten lukeminen](#s6)
7. [Korvaaminen](#s7)
8. [Kumoaminen ja varmuuskopiot](#s8)
9. [Säännölliset lausekkeet](#s9)
10. [Monikorvaus](#s10)
11. [Tiedostojen muokkaus](#s11)
12. [Tallennetut haut ja historia](#s12)
13. [Tulosten vienti](#s13)
14. [Asetukset](#s14)
15. [Komentorivi](#s15)
16. [Pikanäppäimet](#s16)
17. [Kysymyksiä ja ongelmia](#s17)

---

<a name="s1"></a>

## 1. Asennus ja käynnistys

Lataa järjestelmääsi sopiva tiedosto sivulta
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, asennusohjelma** (`…-setup.exe`): käynnistä se, valitse kieli ja asennetaanko vain itsellesi (ilman
  järjestelmänvalvojan salasanaa) vai kaikille käyttäjille. Voit lisätä kuvakkeen työpöydälle.
- **Windows, siirrettävä versio** (`…-windows-x64.zip`): pura se mihin tahansa, myös USB-muistiin, ja käynnistä
  `RegexReplacePro.exe`. Asetukset tallentuvat ohjelman viereen tiedostoon `settings.dat`.
- **Linux**: tee `.AppImage`-tiedostosta suoritettava (`chmod +x`) ja kaksoisnapsauta sitä.
- **macOS**: avaa `.dmg` ja vedä sovellus *Ohjelmat*-kansioon. Ensimmäisellä kerralla napsauta hiiren oikealla ja
  valitse *Avaa*.

Windowsissa ohjelma on allekirjoitettu henkilökohtaisella varmenteella, joten Windows voi ilmoittaa *tuntemattomasta
julkaisijasta*. Jos SmartScreen tulee näkyviin, valitse *Lisätietoja → Suorita silti*.

Ohjelman kielen voi vaihtaa milloin tahansa kohdassa *{{&View}} → {{Language}}*.

**Haku Resurssienhallinnasta (Windows).** Valitse *{{&Tools}} → {{Settings…}} → {{General}}* -kohdasta
*{{Explorer menu}}*. Sen jälkeen voit napsauttaa mitä tahansa kansiota hiiren oikealla ja valita
*{{Search here with RegexReplace Pro}}*.

**Päivitykset.** Ohjelma kertoo, kun uusi versio ilmestyy: katso [luku 14](#s14).

<a name="s2"></a>

## 2. Pääikkuna

![Pääikkuna](screenshots/main.png)

Ylhäältä alas:

| Osa | Mihin se on |
|---|---|
| **{{Find}}** | Haettava teksti tai säännöllinen lauseke. |
| **{{Replace}}** | Korvaava teksti. Jätä tyhjäksi, jos haluat poistaa löydetyn. |
| **{{In folder}}** | Kansio, josta haetaan. Kirjoita se, valitse se painikkeella *{{Browse…}}* tai vedä kansio Resurssienhallinnasta kenttään. |
| **{{Files}}** | Tiedostomaskit: mistä tiedostoista haetaan, esim. `*.py;*.js`. Tyhjä tarkoittaa kaikkia tiedostoja. |
| **{{Exclude}}** | Ohitettavat kansiot, esim. `.git;node_modules`. |
| Asetuspainikkeet | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (katso [luku 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Kolme pääkomentoa. |
| Tulosluettelo (vasemmalla) | Jokainen löydetty tiedosto ja sen alla löydetyt rivit. |
| **{{Filter results…}}** | Luettelon yläpuolella oleva kenttä, joka piilottaa tulokset, jotka eivät kiinnosta. |
| Esikatselu (oikealla) | Valittu tiedosto rivinumeroineen ja osumat korostettuina. |
| Tilarivi (alhaalla) | Edistyminen, kulunut aika, tiedostojen ja osumien määrä, painike *{{Stop}}*. |

Kenttien vieressä on pieniä painikkeita:

- **kello**: kenttään viimeksi kirjoitetut arvot;
- **tähti**: *{{Saved searches}}* ([luku 12](#s12));
- **.\*?**: *{{Regex helper}}* ([luku 9](#s9));
- **A→B**: *{{Multiple replace}}* ([luku 10](#s10));
- **{{Filters}}**: vain tietyn päivämäärän tai koon tiedostot ([luku 5](#s5)).

Tulosten ja esikatselun välistä viivaa voi vetää koon muuttamiseksi. **F4** piilottaa tai näyttää esikatselun
(*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Ensimmäinen haku

1. Kirjoita kenttään **{{Find}}** haettava sana, esim. `TODO`.
2. Valitse kentässä **{{In folder}}** projektisi kansio.
3. Kirjoita kenttään **{{Files}}** `*.txt` (tai jätä tyhjäksi, niin haetaan kaikista tiedostoista).
4. Paina **Enter** tai napsauta **{{Search}}**.

Tulokset näkyvät jo haun aikana. **Esc** (tai *{{Stop}}*) pysäyttää sen. Napsauta riviä vasemmalla, niin esikatselu
oikealla näyttää sen tiedostossa; **F3** ja **Vaihto+F3** siirtyvät seuraavaan ja edelliseen osumaan.

*{{Search}}* ei koskaan muuta mitään: voit hakea niin monta kertaa kuin haluat ilman riskiä.

<a name="s4"></a>

## 4. Hakuasetukset

| Asetus | Merkitys |
|---|---|
| **{{Ignore case}}** | `Nimi`, `nimi` ja `NIMI` ovat samat. |
| **{{Whole word}}** | Löytää `cat` mutta ei `category`. Vain tavallisessa tekstihaussa; säännöllisessä lausekkeessa käytä `\b`. |
| **{{Regex}}** | *{{Find}}* on säännöllinen lauseke (Pythonin syntaksi) eikä tavallista tekstiä. |
| **{{Dot all}}** | Kun *{{Regex}}* on päällä, piste `.` vastaa myös rivinvaihtoa, joten osuma voi ulottua usealle riville. |
| **{{Subfolders}}** | Hakee myös valitun kansion sisällä olevista kansioista. |
| **{{Archives}}** | Hakee myös tiedostojen `.zip`, `.tar`, `.tar.gz`, `.tgz` ja `.tar.bz2` sisältä ja voi korvata niissä. |
| **{{Office}}** | Hakee myös Word-, Excel-, PowerPoint- ja LibreOffice-asiakirjoista. **Vain haku.** |
| **{{PDF}}** | Hakee myös PDF-tiedostoista. **Vain haku.** |

*{{Office}}*- ja *{{PDF}}*-asiakirjoista haetaan, vaikka ne eivät olisi tiedostomaskissa, mutta niitä **ei koskaan
muuteta**: korvaus ohittaa ne, ja ohjelma kertoo siitä.

<a name="s5"></a>

## 5. Tiedostojen valinta

**Tiedostomaskit** (*{{Files}}*). Yksi tai useampi kuvio puolipisteellä `;` erotettuna, tiedoston nimeen sovellettuna:

| Maski | Haetut tiedostot |
|---|---|
| *(tyhjä)* | kaikki tiedostot |
| `*.py` | Python-tiedostot |
| `*.html;*.css;*.js` | verkkosivut, tyylit ja skriptit |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` on yksi merkki) |

**{{Exclude}}.** Ohitettavien kansioiden nimet `;`-merkillä erotettuina, `*` ja `?` sallittuja. Oletuksena ohitetaan
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` ja `.vs`.

Painike **{{Filters}}**:

- **{{Modified in the last (days)}}**: vain tuoreet tiedostot;
- **{{Size at least}} / {{Size at most}}**: vain tietyn kokoiset tiedostot;
- **{{Skip what .gitignore excludes}}**: ohjelmoijille, noudattaa projektin `.gitignore`-tiedostoja.
- **{{File also contains}} / {{File does not contain}}**: hakee vain tiedostoista, jotka sisältävät myös toisen tekstin tai eivät sisällä sitä; arkistoissa ehto koskee jokaista arkiston tiedostoa.

Suodattimet pysyvät voimassa, kunnes tyhjennät ne (*{{Reset}}*). Kun ne rajaavat tiedostoja pois, painike
*{{Filters}}* on korostettu, joten tiedät aina, että ne ovat päällä.

<a name="s6"></a>

## 6. Tulosten lukeminen

Jokainen luettelon tiedosto näyttää osumiensa määrän; avaa se nähdäksesi rivit. Luettelon yläpuolella oleva yhteenveto
kertoo kokonaismäärät.

**Esikatselu** näyttää koko tiedoston rivinumeroineen, merkistökoodauksen ja rivinvaihtojen tyypin, ja jokainen osuma
on korostettu. Kun *{{Replace}}* on täytetty, esikatselun alla oleva ruutu näyttää valitun rivin ennen (−) ja jälkeen
(+) muutoksen, joten voit tarkistaa tuloksen ennen kuin mihinkään tiedostoon kosketaan.

**{{Filter results…}}** (luettelon yläpuolella oleva kenttä, **Ctrl+Vaihto+F**). Kirjoittaessasi näkyvissä pysyvät
vain ne tiedostot ja rivit, joissa teksti esiintyy:

- se tarkastelee tiedoston polkua ja tulosrivien tekstiä;
- se ei erottele isoja ja pieniä kirjaimia ja käsittelee tekstin kirjaimellisesti (ei säännöllisiä lausekkeita:
  `.py` tarkoittaa ".py");
- kun tiedoston nimi täsmää, kaikki sen rivit pysyvät näkyvissä;
- kentän **×** tai tekstin poistaminen näyttää taas kaiken.

Esimerkkejä: tuhansien tulosten kanssa kirjoita `\test\` nähdäksesi vain *test*-kansioiden tiedostot, tai `import`
nähdäksesi vain rivit, joissa on "import".

> **Tärkeää.** Suodatin muuttaa vain sitä, **mitä näet**. Se ei muuta sitä, mitä korvataan: *{{Replace all}}*
> korvaa kaikissa löydetyissä tiedostoissa ja *{{Replace in checked}}* kaikissa valituissa tiedostoissa, myös niissä,
> jotka suodatin piilottaa. Jos haluat jättää tiedoston pois, poista sen valinta ja käytä *{{Replace in checked}}*.

Luettelon **hiiren oikean painikkeen valikko**: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*,
*{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*,
*{{Collapse all}}*.

**Hyvin suuret tulokset.** Luettelossa näytetään enintään 300 riviä tiedostoa kohden ja yhteensä 100 000 riviä; sen
yli osumat vain lasketaan (yhteenveto kertoo sen). Korvaukset ja raportit sisältävät aina kaikki osumat.

<a name="s7"></a>

## 7. Korvaaminen

On kaksi tapaa:

- **{{Replace all}}** (Ctrl+Vaihto+R): hakee uudelleen ja korvaa **kaikissa löydetyissä tiedostoissa**, valituissa
  tai ei.
- **{{Replace in checked}}**: korvaa vain sen, mikä on valittu tuloksissa. Jokaisella tiedostolla ja jokaisella
  rivillä on oma valintaruutunsa: poista valinta siitä, minkä pitää pysyä ennallaan. **Välilyönti** valitsee tai
  poistaa valinnan valituilta riveiltä.

**{{Replace preview}}.** Ennen kuin mitään kirjoitetaan, ikkuna näyttää muutokset tiedosto kerrallaan. Sitä
käyttävät *{{Replace all}}*, *{{Replace in checked}}* ja *{{Multiple replace}}*; *{{Replace all}}* hakee ensin. Jokaisesta
tiedostosta näet jokaisen rivin sellaisena kuin se on nyt (−, osuma punaisella) ja sellaisena kuin siitä tulee (+,
korvaus vihreällä). Otsikko näyttää polun, tiedoston numeron kokonaismäärästä ja kuinka monta tiedostoa on jo
vahvistettu; ikkuna kertoo myös, tehdäänkö varmuuskopiot.

- **{{Replace in this file}}** (Enter): vahvistaa tämän tiedoston ja näyttää seuraavan;
- **{{Skip this file}}**: jättää tämän tiedoston ennalleen;
- **{{Replace in all remaining files}}**: vahvistaa tämän tiedoston ja kaikki seuraavat;
- **{{Cancel}}**: ei korvaa mitään. Jos joitakin tiedostoja on jo vahvistettu, ohjelma kysyy ensin: *{{Replace}}*
  (vain ne tiedostot), *{{Replace nothing}}* tai *{{Cancel}}* (takaisin esikatseluun).

Mitään ei kirjoiteta ennen loppua. *{{Office}}*- ja *{{PDF}}*-asiakirjoja ei näytetä, koska niitä ei koskaan muuteta.
Poista valinta kohdasta *{{Show this preview before every replace}}*, jos haluat poistaa esikatselun käytöstä; ota se
taas käyttöön kohdassa *{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Ilman esikatselua ohjelma
pyytää vain vahvistuksen ja kertoo, tehdäänkö varmuuskopiot.

Suositeltu työtapa:

1. täytä *{{Find}}* ja *{{Replace}}* ja napsauta **{{Search}}**;
2. katso tulokset ja esikatselun alla oleva ennen/jälkeen-ruutu;
3. poista valinta siitä, mikä ei saa muuttua;
4. napsauta **{{Replace all}}** tai **{{Replace in checked}}** ja tarkista jokainen tiedosto esikatseluikkunassa.

Jos muutat haun jälkeen kenttää *{{Find}}* tai asetuksia, *{{Replace in checked}}* pyytää hakemaan uudelleen, jotta
se ei koskaan korvaa muuta kuin valitsemasi. Tiedostoa, jota toinen ohjelma on muuttanut haun jälkeen, ei kosketa.

Tiedostot tallennetaan alkuperäisessä merkistökoodauksessa ja alkuperäisin rivinvaihdoin (Windows tai Unix).

<a name="s8"></a>

## 8. Kumoaminen ja varmuuskopiot

- **Kumoa** (Ctrl+Z tai *{{&Search}} → {{&Undo last replace}}*) palauttaa viimeisimmän korvauksen muuttamat tiedostot.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Jos joitakin tiedostoja on muutettu jälkeenpäin, ohjelma varoittaa ja voit jättää ne ennalleen. Säilytettävien korvausten määrä valitaan kohdassa *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Varmuuskopiot**: valitse kansio kohdassa *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}*. Jokainen
  tiedosto kopioidaan sinne kansiorakenteineen ennen muuttamista. Kopiot säilyvät ohjelman sulkemisen jälkeenkin.

Tärkeässä työssä aseta varmuuskopiokansio tai käytä versionhallintaa, kuten Gitiä.

<a name="s9"></a>

## 9. Säännölliset lausekkeet

Ota **{{Regex}}** käyttöön, jos haluat käyttää säännöllisiä lausekkeita (Pythonin `re`-syntaksi). Muutama esimerkki:

| Lauseke | Löytää |
|---|---|
| `colou?r` | `color` ja `colour` |
| `\d+` | yhden tai useamman numeron |
| `\bv\d+\.\d+` | versiot kuten `v1.2`, `v10.0` |
| `^\s*#` | rivit, jotka alkavat merkillä `#` (kommentit) |
| `\w+@\w+\.\w+` | yksinkertaiset sähköpostiosoitteet |
| `(\d{2})/(\d{2})/(\d{4})` | päivämäärät kuten `31/12/2026`, kolmella ryhmällä |

**Korvaus ryhmillä.** Kentässä *{{Replace}}* `\1` on **koko osuma**, ja `\2`, `\3`, … ovat lausekkeesi sulkeissa
olevat ryhmät järjestyksessä. Esimerkki: muuttaaksesi `31/12/2026` muotoon `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` korvauksessa on rivinvaihto. Ilman asetusta *{{Regex}}* korvausta käytetään täsmälleen kirjoitetussa muodossa.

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

**{{Regex helper}}** (**F2** tai painike *.\*?*). Selittää lausekkeen pala palalta, antaa kokeilla sitä omaan
tekstiisi ja näyttää korvauksen tuloksen ennen kuin mihinkään tiedostoon kosketaan. Vasemmalla on valmiita kuvioita
sähköpostiosoitteille, URL-osoitteille, päivämäärille, luvuille ja muulle.

![Säännöllisten lausekkeiden apuri](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Yksitoista lyhyttä oppituntia perusteista ryhmiä
käyttäviin korvauksiin. Jokainen esimerkki avautuu apurissa yhdellä napsautuksella.

<a name="s10"></a>

## 10. Monikorvaus

Painike **A→B** (tai **Ctrl+M**): *{{Multiple replace}}*. Luettelo hae → korvaa -pareja, joita käytetään yhdessä yhdellä
läpikäynnillä.

- Jokaisella rivillä on omat asetuksensa *{{Regex}}*, *{{Ignore case}}* ja *{{Whole word}}*.
- Kaikki rivit käsittelevät alkuperäistä tekstiä, joten `A→B` ja `B→A` todella vaihtavat kahden sanan paikkaa.
- Kun kaksi riviä löytää päällekkäistä tekstiä, voittaa aiemmin alkava, sitten pidempi.
- Voit liittää rivejä Excelistä tai tuoda ja viedä luettelon CSV-muodossa (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** näyttää, mikä muuttuisi; **{{Replace all}}** käyttää luetteloa.

Esimerkki: kolmen tekstin kääntäminen koko verkkosivustolla kerralla:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Etusivu` |
| `Contact us` | `Yhteystiedot` |
| `Search` | `Haku` |

<a name="s11"></a>

## 11. Tiedostojen muokkaus

- **Tulosrivin kaksoisnapsautus**: tiedosto avautuu editorissasi kyseisen rivin kohdalta (Notepad++ hyppää suoraan
  sinne). Valitse editori kohdassa *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; ilman sitä
  käytetään oletustekstieditoria.
- **Kaksoisnapsautus esikatselussa** (tai *{{Edit here}}*): avautuu pikaeditori, jossa on 30 riviä napsautetun rivin
  ympäriltä. **Ctrl+S** tallentaa, **Esc** sulkee. Se säilyttää tiedoston merkistökoodauksen ja rivinvaihdot eikä koske
  tiedostoon, jos toinen ohjelma on sillä välin muuttanut sitä.

<a name="s12"></a>

## 12. Tallennetut haut ja historia

**{{Saved searches}}** (tähtipainike, **Ctrl+S** tallentaa, **Ctrl+O** avaa). Ne säilyttävät hakutekstin, korvauksen,
kansion, maskit, asetukset ja suodattimet valitsemallasi nimellä. Avaaminen täyttää kentät käynnistämättä hakua, joten
voit ensin tarkistaa ne.

**{{History}}.** Jokainen kenttä muistaa viimeisimmät arvosi (enintään 100). Napsauta kellopainiketta nähdäksesi ne,
tai ala kirjoittaa saadaksesi ehdotuksia. Kohdassa *{{&Tools}} → {{History…}}* (**Ctrl+H**) voit muokata, järjestää,
poistaa tai tyhjentää niitä.

<a name="s13"></a>

## 13. Tulosten vienti

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Muoto määräytyy valitsemasi tiedostopäätteen mukaan:

- **Excel** (`.xlsx`): osumat korostettuina ja suodattimin, lisäksi taulukot tiedostoista, hakuasetuksista ja
  mahdollisista virheistä;
- **HTML**: yksi sivu mille tahansa selaimelle, napsautettavin poluin;
- **CSV**, **JSON** tai **teksti** muille ohjelmille.

Raportti sisältää aina kaikki osumat, myös luettelossa näytettävien 300 rivin ylittävät.

<a name="s14"></a>

## 14. Asetukset

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Jokainen muutos tulee voimaan heti.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: tiedostot luetaan ensin UTF-8:na; jos se ei onnistu, merkistökoodaus tunnistetaan automaattisesti,
  tai ohjelma kokeilee ensisijaisia koodauksia järjestyksessä. Muuta niitä vain, jos joissakin tiedostoissa näkyy
  vääriä merkkejä.
- **{{History}}**: kunkin kentän aiempien arvojen luettelot.

**Teemat ja kielet.** *{{&View}} → {{Theme}}* tarjoaa yli 70 vaaleaa ja tummaa teemaa (osoittaminen näyttää
esikatselun); *{{&View}} → {{Language}}* tarjoaa 47 kieltä. Molemmat voivat seurata Windowsia (*{{Same as Windows}}*).

**Päivitykset.** Käynnistyessään ohjelma kysyy enintään kerran päivässä GitHubilta, mikä Release on uusin; se
lähettää vain ohjelman nimen ja version, ei henkilötietoja. Jos Release on uudempi, ilmoitus tarjoaa *{{Download}}*
(avaa Release-sivun selaimessa: mitään ei ladata eikä asenneta automaattisesti), *{{Skip this version}}* (ei enää
automaattisia ilmoituksia tästä versiosta) ja *{{Later}}*. *{{&Help}} → {{Check for updates…}}* tarkistaa heti ja
kertoo aina tuloksen. Kohdassa *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*
*{{Check for updates at startup}}* ottaa automaattisen tarkistuksen käyttöön tai pois, ja *{{Check now}}* tarkistaa
heti.

**Siirto toiselle tietokoneelle.** *{{&Tools}} → {{Export settings…}}* tallentaa kaiken (historian, tallennetut haut,
asetukset) tiedostoon; *{{&Tools}} → {{Import settings…}}* lataa sen toisella tietokoneella.

**Missä asetukset ovat:** `%APPDATA%\RegexReplacePro` (Windows asennusohjelmalla), ohjelman vieressä (siirrettävä
versio), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* avaa kansion.

<a name="s15"></a>

## 15. Komentorivi

`rdr` käyttää samaa moottoria kuin ikkuna, skripteihin ja ajastettuihin tehtäviin. `rdr --help` luettelee kaikki
valitsimet.

    rdr "TODO" C:\project -m "*.py;*.js"                haku
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             säännöllisen lausekkeen haku Excel-raportilla
    rdr "old" . -r "new"                                näyttää, mikä muuttuisi
    rdr "old" . -r "new" --apply --backup D:\copies     korvaa ja säilyttää kopiot alkuperäisistä
    rdr --saved "Nimi" -o report.csv                    suorittaa ohjelmaan tallennetun haun

**Ilman valitsinta `--apply` mitään ei muuteta.** Komentoriviltä tehtyjä korvauksia ei voi kumota ikkunassa, joten
käytä valitsinta `--backup`. Paluukoodit: 0 löytyi, 1 ei löytynyt mitään, 2 virheitä.

<a name="s16"></a>

## 16. Pikanäppäimet

| Näppäin | Toiminto |
|---|---|
| Enter (kentissä) / Ctrl+Enter | {{Search}} |
| Esc | {{Stop}} |
| F3 / Vaihto+F3 | {{Next match}} / {{Previous match}} |
| Ctrl+F | {{Find field}} |
| Ctrl+Vaihto+F | {{Filter results}} |
| Ctrl+Vaihto+R | {{Replace &all}} |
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
| Välilyönti | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Kysymyksiä ja ongelmia

**Odotettu tiedosto puuttuu tuloksista.** Tarkista tiedostomaski, kenttä *{{Exclude}}*, asetus *{{Subfolders}}* ja
painike *{{Filters}}* (korostettu, kun se on käytössä). Tarkista myös, että *{{Filter results…}}* on tyhjä.

**Word-, Excel- tai PDF-tiedostot eivät muuttuneet.** Niistä vain haetaan: ohjelma ei koskaan muuta niitä.

**Outoja merkkejä esikatselussa.** Tiedosto käyttää harvinaista merkistökoodausta: aseta se kohdassa
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**”Virheellinen lauseke”.** Kun *{{Regex}}* on päällä, merkeillä kuten `( ) [ ] . * + ? \ |` on erityismerkitys. Jos
haluat hakea niitä kirjaimellisesti, laita niiden eteen `\` (`\.` löytää pisteen) tai poista *{{Regex}}* käytöstä.

**Ensimmäinen haku on hidas.** Yleensä virustorjunta tarkistaa jokaisen tiedoston avattaessa. Myöhemmät haut samassa
kansiossa ovat paljon nopeampia hakuvälimuistin ansiosta.

**Korvasin jotain vahingossa.** Paina **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z) tai hae tiedostot varmuuskopiokansiosta.

**Uusi versio on ilmestynyt, mutta ohjelma ei kerro siitä.** Tarkista, että *{{Check for updates at startup}}* on
käytössä (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), tai käytä *{{&Help}} → {{Check for updates…}}*.
Tarkistus tarvitsee internetyhteyden github.comiin.

**Ongelmasta tai ideasta ilmoittaminen:** avaa [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
GitHubissa.

---

RegexReplace Pro on vapaa ohjelmisto (GNU GPL 3.0). Jos siitä on sinulle hyötyä, voit tukea sen kehitystä
[lahjoituksella](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
