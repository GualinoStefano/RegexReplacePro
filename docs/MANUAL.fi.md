# RegexReplace Pro: käyttöopas

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · **Suomi** · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

Ohjelman kielen voi vaihtaa milloin tahansa kohdassa *Näytä → Kieli*.

**Haku Resurssienhallinnasta (Windows).** Valitse *Työkalut → Asetukset → Yleiset* -kohdasta
*Resurssienhallinnan valikko*. Sen jälkeen voit napsauttaa mitä tahansa kansiota hiiren oikealla ja valita
*Hae täältä RegexReplace Proilla*.

**Päivitykset.** Ohjelma kertoo, kun uusi versio ilmestyy: katso [luku 14](#s14).

<a name="s2"></a>

## 2. Pääikkuna

![Pääikkuna](screenshots/main.png)

Ylhäältä alas:

| Osa | Mihin se on |
|---|---|
| **Etsi** | Haettava teksti tai säännöllinen lauseke. |
| **Korvaa** | Korvaava teksti. Jätä tyhjäksi, jos haluat poistaa löydetyn. |
| **Kansiossa** | Kansio, josta haetaan. Kirjoita se, valitse se painikkeella *Selaa* tai vedä kansio Resurssienhallinnasta kenttään. |
| **Tiedostot** | Tiedostomaskit: mistä tiedostoista haetaan, esim. `*.py;*.js`. Tyhjä tarkoittaa kaikkia tiedostoja. |
| **Ohita** | Ohitettavat kansiot, esim. `.git;node_modules`. |
| Asetuspainikkeet | *Ohita kirjainkoko*, *Koko sana*, *Regex*, *Piste = kaikki*, *Alikansiot*, *Arkistot*, *Office*, *PDF* (katso [luku 4](#s4)). |
| **Etsi**, **Korvaa kaikki**, **Korvaa valituissa** | Kolme pääkomentoa. |
| Tulosluettelo (vasemmalla) | Jokainen löydetty tiedosto ja sen alla löydetyt rivit. |
| **Suodata tuloksia** | Luettelon yläpuolella oleva kenttä, joka piilottaa tulokset, jotka eivät kiinnosta. |
| Esikatselu (oikealla) | Valittu tiedosto rivinumeroineen ja osumat korostettuina. |
| Tilarivi (alhaalla) | Edistyminen, kulunut aika, tiedostojen ja osumien määrä, painike *Pysäytä*. |

Kenttien vieressä on pieniä painikkeita:

- **kello**: kenttään viimeksi kirjoitetut arvot;
- **tähti**: *Tallennetut haut* ([luku 12](#s12));
- **.\*?**: *Regex-apuri* ([luku 9](#s9));
- **A→B**: *Monta korvausta* ([luku 10](#s10));
- **Suodattimet**: vain tietyn päivämäärän tai koon tiedostot ([luku 5](#s5)).

Tulosten ja esikatselun välistä viivaa voi vetää koon muuttamiseksi. **F4** piilottaa tai näyttää esikatselun
(*Näytä → Esikatselu*).

<a name="s3"></a>

## 3. Ensimmäinen haku

1. Kirjoita kenttään **Etsi** haettava sana, esim. `TODO`.
2. Valitse kentässä **Kansiossa** projektisi kansio.
3. Kirjoita kenttään **Tiedostot** `*.txt` (tai jätä tyhjäksi, niin haetaan kaikista tiedostoista).
4. Paina **Enter** tai napsauta **Etsi**.

Tulokset näkyvät jo haun aikana. **Esc** (tai *Pysäytä*) pysäyttää sen. Napsauta riviä vasemmalla, niin esikatselu
oikealla näyttää sen tiedostossa; **F3** ja **Vaihto+F3** siirtyvät seuraavaan ja edelliseen osumaan.

*Etsi* ei koskaan muuta mitään: voit hakea niin monta kertaa kuin haluat ilman riskiä.

<a name="s4"></a>

## 4. Hakuasetukset

| Asetus | Merkitys |
|---|---|
| **Ohita kirjainkoko** | `Nimi`, `nimi` ja `NIMI` ovat samat. |
| **Koko sana** | Löytää `cat` mutta ei `category`. Vain tavallisessa tekstihaussa; säännöllisessä lausekkeessa käytä `\b`. |
| **Regex** | *Etsi* on säännöllinen lauseke (Pythonin syntaksi) eikä tavallista tekstiä. |
| **Piste = kaikki** | Kun *Regex* on päällä, piste `.` vastaa myös rivinvaihtoa, joten osuma voi ulottua usealle riville. |
| **Alikansiot** | Hakee myös valitun kansion sisällä olevista kansioista. |
| **Arkistot** | Hakee myös tiedostojen `.zip`, `.tar`, `.tar.gz`, `.tgz` ja `.tar.bz2` sisältä ja voi korvata niissä. |
| **Office** | Hakee myös Word-, Excel-, PowerPoint- ja LibreOffice-asiakirjoista. **Vain haku.** |
| **PDF** | Hakee myös PDF-tiedostoista. **Vain haku.** |

*Office*- ja *PDF*-asiakirjoista haetaan, vaikka ne eivät olisi tiedostomaskissa, mutta niitä **ei koskaan
muuteta**: korvaus ohittaa ne, ja ohjelma kertoo siitä.

<a name="s5"></a>

## 5. Tiedostojen valinta

**Tiedostomaskit** (*Tiedostot*). Yksi tai useampi kuvio puolipisteellä `;` erotettuna, tiedoston nimeen sovellettuna:

| Maski | Haetut tiedostot |
|---|---|
| *(tyhjä)* | kaikki tiedostot |
| `*.py` | Python-tiedostot |
| `*.html;*.css;*.js` | verkkosivut, tyylit ja skriptit |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` on yksi merkki) |

**Ohita.** Ohitettavien kansioiden nimet `;`-merkillä erotettuina, `*` ja `?` sallittuja. Oletuksena ohitetaan
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` ja `.vs`.

Painike **Suodattimet**:

- **Muutettu viimeisten (päivien) aikana**: vain tuoreet tiedostot;
- **Vähimmäiskoko / Enimmäiskoko**: vain tietyn kokoiset tiedostot;
- **Ohita .gitignoren poissulkemat**: ohjelmoijille, noudattaa projektin `.gitignore`-tiedostoja.
- **Tiedosto sisältää myös / Tiedosto ei sisällä**: hakee vain tiedostoista, jotka sisältävät myös toisen tekstin tai eivät sisällä sitä; arkistoissa ehto koskee jokaista arkiston tiedostoa.

Suodattimet pysyvät voimassa, kunnes tyhjennät ne (*Palauta*). Kun ne rajaavat tiedostoja pois, painike
*Suodattimet* on korostettu, joten tiedät aina, että ne ovat päällä.

<a name="s6"></a>

## 6. Tulosten lukeminen

Jokainen luettelon tiedosto näyttää osumiensa määrän; avaa se nähdäksesi rivit. Luettelon yläpuolella oleva yhteenveto
kertoo kokonaismäärät.

**Esikatselu** näyttää koko tiedoston rivinumeroineen, merkistökoodauksen ja rivinvaihtojen tyypin, ja jokainen osuma
on korostettu. Kun *Korvaa* on täytetty, esikatselun alla oleva ruutu näyttää valitun rivin ennen (−) ja jälkeen
(+) muutoksen, joten voit tarkistaa tuloksen ennen kuin mihinkään tiedostoon kosketaan.

**Suodata tuloksia** (luettelon yläpuolella oleva kenttä, **Ctrl+Vaihto+F**). Kirjoittaessasi näkyvissä pysyvät
vain ne tiedostot ja rivit, joissa teksti esiintyy:

- se tarkastelee tiedoston polkua ja tulosrivien tekstiä;
- se ei erottele isoja ja pieniä kirjaimia ja käsittelee tekstin kirjaimellisesti (ei säännöllisiä lausekkeita:
  `.py` tarkoittaa ".py");
- kun tiedoston nimi täsmää, kaikki sen rivit pysyvät näkyvissä;
- kentän **×** tai tekstin poistaminen näyttää taas kaiken.

Esimerkkejä: tuhansien tulosten kanssa kirjoita `\test\` nähdäksesi vain *test*-kansioiden tiedostot, tai `import`
nähdäksesi vain rivit, joissa on "import".

> **Tärkeää.** Suodatin muuttaa vain sitä, **mitä näet**. Se ei muuta sitä, mitä korvataan: *Korvaa kaikki*
> korvaa kaikissa löydetyissä tiedostoissa ja *Korvaa valituissa* kaikissa valituissa tiedostoissa, myös niissä,
> jotka suodatin piilottaa. Jos haluat jättää tiedoston pois, poista sen valinta ja käytä *Korvaa valituissa*.

Luettelon **hiiren oikean painikkeen valikko**: *Avaa muokkaimessa*, *Kopioi rivit*, *Kopioi tiedostopolku*,
*Merkitse valitut*, *Poista valittujen merkintä*, *Valitse kaikki*, *Poista kaikki valinnat*, *Laajenna kaikki*,
*Tiivistä kaikki*.

**Hyvin suuret tulokset.** Luettelossa näytetään enintään 300 riviä tiedostoa kohden ja yhteensä 100 000 riviä; sen
yli osumat vain lasketaan (yhteenveto kertoo sen). Korvaukset ja raportit sisältävät aina kaikki osumat.

<a name="s7"></a>

## 7. Korvaaminen

On kaksi tapaa:

- **Korvaa kaikki** (Ctrl+Vaihto+R): hakee uudelleen ja korvaa **kaikissa löydetyissä tiedostoissa**, valituissa
  tai ei.
- **Korvaa valituissa**: korvaa vain sen, mikä on valittu tuloksissa. Jokaisella tiedostolla ja jokaisella
  rivillä on oma valintaruutunsa: poista valinta siitä, minkä pitää pysyä ennallaan. **Välilyönti** valitsee tai
  poistaa valinnan valituilta riveiltä.

**Korvauksen esikatselu.** Ennen kuin mitään kirjoitetaan, ikkuna näyttää muutokset tiedosto kerrallaan. Sitä
käyttävät *Korvaa kaikki*, *Korvaa valituissa* ja *Monta korvausta*; *Korvaa kaikki* hakee ensin. Jokaisesta
tiedostosta näet jokaisen rivin sellaisena kuin se on nyt (−, osuma punaisella) ja sellaisena kuin siitä tulee (+,
korvaus vihreällä). Otsikko näyttää polun, tiedoston numeron kokonaismäärästä ja kuinka monta tiedostoa on jo
vahvistettu; ikkuna kertoo myös, tehdäänkö varmuuskopiot.

- **Korvaa tässä tiedostossa** (Enter): vahvistaa tämän tiedoston ja näyttää seuraavan;
- **Ohita tämä tiedosto**: jättää tämän tiedoston ennalleen;
- **Korvaa kaikissa jäljellä olevissa tiedostoissa**: vahvistaa tämän tiedoston ja kaikki seuraavat;
- **Peruuta**: ei korvaa mitään. Jos joitakin tiedostoja on jo vahvistettu, ohjelma kysyy ensin: *Korvaa*
  (vain ne tiedostot), *Älä korvaa mitään* tai *Peruuta* (takaisin esikatseluun).

Mitään ei kirjoiteta ennen loppua. *Office*- ja *PDF*-asiakirjoja ei näytetä, koska niitä ei koskaan muuteta.
Poista valinta kohdasta *Näytä tämä esikatselu ennen jokaista korvausta*, jos haluat poistaa esikatselun käytöstä; ota se
taas käyttöön kohdassa *Työkalut → Asetukset → Yleiset → Korvauksen esikatselu*. Ilman esikatselua ohjelma
pyytää vain vahvistuksen ja kertoo, tehdäänkö varmuuskopiot.

Suositeltu työtapa:

1. täytä *Etsi* ja *Korvaa* ja napsauta **Etsi**;
2. katso tulokset ja esikatselun alla oleva ennen/jälkeen-ruutu;
3. poista valinta siitä, mikä ei saa muuttua;
4. napsauta **Korvaa kaikki** tai **Korvaa valituissa** ja tarkista jokainen tiedosto esikatseluikkunassa.

Jos muutat haun jälkeen kenttää *Etsi* tai asetuksia, *Korvaa valituissa* pyytää hakemaan uudelleen, jotta
se ei koskaan korvaa muuta kuin valitsemasi. Tiedostoa, jota toinen ohjelma on muuttanut haun jälkeen, ei kosketa.

Tiedostot tallennetaan alkuperäisessä merkistökoodauksessa ja alkuperäisin rivinvaihdoin (Windows tai Unix).

<a name="s8"></a>

## 8. Kumoaminen ja varmuuskopiot

- **Kumoa** (Ctrl+Z tai *Haku → Kumoa viimeisin korvaus*) palauttaa viimeisimmän korvauksen muuttamat tiedostot.
- **Korvaushistoria** (Ctrl+Shift+Z): Tässä säilytetään viimeisimpien korvausten muuttamien tiedostojen alkuperäiset versiot: ne voi palauttaa myös ohjelman sulkemisen jälkeen. Jos joitakin tiedostoja on muutettu jälkeenpäin, ohjelma varoittaa ja voit jättää ne ennalleen. Säilytettävien korvausten määrä valitaan kohdassa *Työkalut → Asetukset → Yleiset → Korvaushistoria*.
- **Varmuuskopiot**: valitse kansio kohdassa *Työkalut → Asetukset → Yleiset → Varmuuskopiokansio*. Jokainen
  tiedosto kopioidaan sinne kansiorakenteineen ennen muuttamista. Kopiot säilyvät ohjelman sulkemisen jälkeenkin.

Tärkeässä työssä aseta varmuuskopiokansio tai käytä versionhallintaa, kuten Gitiä.

<a name="s9"></a>

## 9. Säännölliset lausekkeet

Ota **Regex** käyttöön, jos haluat käyttää säännöllisiä lausekkeita (Pythonin `re`-syntaksi). Muutama esimerkki:

| Lauseke | Löytää |
|---|---|
| `colou?r` | `color` ja `colour` |
| `\d+` | yhden tai useamman numeron |
| `\bv\d+\.\d+` | versiot kuten `v1.2`, `v10.0` |
| `^\s*#` | rivit, jotka alkavat merkillä `#` (kommentit) |
| `\w+@\w+\.\w+` | yksinkertaiset sähköpostiosoitteet |
| `(\d{2})/(\d{2})/(\d{4})` | päivämäärät kuten `31/12/2026`, kolmella ryhmällä |

**Korvaus ryhmillä.** Kentässä *Korvaa* `\1` on **koko osuma**, ja `\2`, `\3`, … ovat lausekkeesi sulkeissa
olevat ryhmät järjestyksessä. Esimerkki: muuttaaksesi `31/12/2026` muotoon `2026-12-31`:

- Etsi: `(\d{2})/(\d{2})/(\d{4})`
- Korvaa: `\4-\3-\2`

`\n` korvauksessa on rivinvaihto. Ilman asetusta *Regex* korvausta käytetään täsmälleen kirjoitetussa muodossa.

| Korvaa | |
|---|---|
| `\U` | tästä kohtaan \E: isot kirjaimet |
| `\L` | tästä kohtaan \E: pienet kirjaimet |
| `\E` | \U:n tai \L:n loppu |
| `\u` | seuraava kirjain isoksi |
| `\l` | seuraava kirjain pieneksi |
| `\i` | laskuri: 1, 2, 3… (alkaa alusta joka tiedostossa) |
| `\i{001}` | laskuri etunollilla: 001, 002 |
| `\i{10,5}` | laskuri luvusta 10, viiden välein |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex-apuri** (**F2** tai painike *.\*?*). Selittää lausekkeen pala palalta, antaa kokeilla sitä omaan
tekstiisi ja näyttää korvauksen tuloksen ennen kuin mihinkään tiedostoon kosketaan. Vasemmalla on valmiita kuvioita
sähköpostiosoitteille, URL-osoitteille, päivämäärille, luvuille ja muulle.

![Säännöllisten lausekkeiden apuri](screenshots/regex-helper.png)

**Säännöllisten lausekkeiden opas** (**F1**, *Ohje → Säännöllisten lausekkeiden opas*). Yksitoista lyhyttä oppituntia perusteista ryhmiä
käyttäviin korvauksiin. Jokainen esimerkki avautuu apurissa yhdellä napsautuksella.

<a name="s10"></a>

## 10. Monikorvaus

Painike **A→B** (tai **Ctrl+M**): *Monta korvausta*. Luettelo hae → korvaa -pareja, joita käytetään yhdessä yhdellä
läpikäynnillä.

- Jokaisella rivillä on omat asetuksensa *Regex*, *Ohita kirjainkoko* ja *Koko sana*.
- Kaikki rivit käsittelevät alkuperäistä tekstiä, joten `A→B` ja `B→A` todella vaihtavat kahden sanan paikkaa.
- Kun kaksi riviä löytää päällekkäistä tekstiä, voittaa aiemmin alkava, sitten pidempi.
- Voit liittää rivejä Excelistä tai tuoda ja viedä luettelon CSV-muodossa (*Tuo*, *Vie*).
- **Etsi** näyttää, mikä muuttuisi; **Korvaa kaikki** käyttää luetteloa.

Esimerkki: kolmen tekstin kääntäminen koko verkkosivustolla kerralla:

| Etsi | Korvaa |
|---|---|
| `Home` | `Etusivu` |
| `Contact us` | `Yhteystiedot` |
| `Search` | `Haku` |

<a name="s11"></a>

## 11. Tiedostojen muokkaus

- **Tulosrivin kaksoisnapsautus**: tiedosto avautuu editorissasi kyseisen rivin kohdalta (Notepad++ hyppää suoraan
  sinne). Valitse editori kohdassa *Työkalut → Asetukset → Yleiset → Ulkoinen muokkain*; ilman sitä
  käytetään oletustekstieditoria.
- **Kaksoisnapsautus esikatselussa** (tai *Muokkaa tässä*): avautuu pikaeditori, jossa on 30 riviä napsautetun rivin
  ympäriltä. **Ctrl+S** tallentaa, **Esc** sulkee. Se säilyttää tiedoston merkistökoodauksen ja rivinvaihdot eikä koske
  tiedostoon, jos toinen ohjelma on sillä välin muuttanut sitä.

<a name="s12"></a>

## 12. Tallennetut haut ja historia

**Tallennetut haut** (tähtipainike, **Ctrl+S** tallentaa, **Ctrl+O** avaa). Ne säilyttävät hakutekstin, korvauksen,
kansion, maskit, asetukset ja suodattimet valitsemallasi nimellä. Avaaminen täyttää kentät käynnistämättä hakua, joten
voit ensin tarkistaa ne.

**Historia.** Jokainen kenttä muistaa viimeisimmät arvosi (enintään 100). Napsauta kellopainiketta nähdäksesi ne,
tai ala kirjoittaa saadaksesi ehdotuksia. Kohdassa *Työkalut → Historia* (**Ctrl+H**) voit muokata, järjestää,
poistaa tai tyhjentää niitä.

<a name="s13"></a>

## 13. Tulosten vienti

*Tiedosto → Vie tulokset* (**Ctrl+E**). Muoto määräytyy valitsemasi tiedostopäätteen mukaan:

- **Excel** (`.xlsx`): osumat korostettuina ja suodattimin, lisäksi taulukot tiedostoista, hakuasetuksista ja
  mahdollisista virheistä;
- **HTML**: yksi sivu mille tahansa selaimelle, napsautettavin poluin;
- **CSV**, **JSON** tai **teksti** muille ohjelmille.

Raportti sisältää aina kaikki osumat, myös luettelossa näytettävien 300 rivin ylittävät.

<a name="s14"></a>

## 14. Asetukset

*Työkalut → Asetukset* (**Ctrl+,**). Jokainen muutos tulee voimaan heti.

- **Yleiset**: *Ulkoinen muokkain*, *Varmuuskopiokansio*, *Korvaushistoria*, *Teema*, *Kieli*, *Haun välimuisti*,
  *Hakuprosessit*, *Resurssienhallinnan valikko*, *Päivitykset*.
- **Merkistö**: tiedostot luetaan ensin UTF-8:na; jos se ei onnistu, merkistökoodaus tunnistetaan automaattisesti,
  tai ohjelma kokeilee ensisijaisia koodauksia järjestyksessä. Muuta niitä vain, jos joissakin tiedostoissa näkyy
  vääriä merkkejä.
- **Historia**: kunkin kentän aiempien arvojen luettelot.

**Teemat ja kielet.** *Näytä → Teema* tarjoaa yli 70 vaaleaa ja tummaa teemaa (osoittaminen näyttää
esikatselun); *Näytä → Kieli* tarjoaa 47 kieltä. Molemmat voivat seurata Windowsia (*Sama kuin Windowsissa*).

**Päivitykset.** Käynnistyessään ohjelma kysyy enintään kerran päivässä GitHubilta, mikä Release on uusin; se
lähettää vain ohjelman nimen ja version, ei henkilötietoja. Jos Release on uudempi, ilmoitus tarjoaa *Lataa*
(avaa Release-sivun selaimessa: mitään ei ladata eikä asenneta automaattisesti), *Ohita tämä versio* (ei enää
automaattisia ilmoituksia tästä versiosta) ja *Myöhemmin*. *Ohje → Tarkista päivitykset* tarkistaa heti ja
kertoo aina tuloksen. Kohdassa *Työkalut → Asetukset → Yleiset → Päivitykset*
*Tarkista päivitykset käynnistettäessä* ottaa automaattisen tarkistuksen käyttöön tai pois, ja *Tarkista nyt* tarkistaa
heti.

**Siirto toiselle tietokoneelle.** *Työkalut → Vie asetukset* tallentaa kaiken (historian, tallennetut haut,
asetukset) tiedostoon; *Työkalut → Tuo asetukset* lataa sen toisella tietokoneella.

**Missä asetukset ovat:** `%APPDATA%\RegexReplacePro` (Windows asennusohjelmalla), ohjelman vieressä (siirrettävä
versio), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Työkalut → Avaa asetuskansio* avaa kansion.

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
| Enter (kentissä) / Ctrl+Enter | Etsi |
| Esc | Pysäytä |
| F3 / Vaihto+F3 | Seuraava osuma / Edellinen osuma |
| Ctrl+F | Hakukenttä |
| Ctrl+Vaihto+F | Suodata tuloksia |
| Ctrl+Vaihto+R | Korvaa kaikki |
| Ctrl+Z | Kumoa viimeisin korvaus |
| Ctrl+Shift+Z | Korvaushistoria |
| Ctrl+M | Monta korvausta |
| Ctrl+S / Ctrl+O | Tallenna tämä haku / Tallennetut haut |
| Ctrl+E | Vie tulokset |
| Ctrl+H | Historia |
| Ctrl+, | Asetukset |
| F1 | Säännöllisten lausekkeiden opas |
| F2 | Regex-apuri |
| F4 | Esikatselu |
| Enter (Korvauksen esikatselu) | Korvaa tässä tiedostossa |
| Välilyönti | Merkitse valitut / Poista valittujen merkintä |
| Ctrl+Q | Lopeta |

<a name="s17"></a>

## 17. Kysymyksiä ja ongelmia

**Odotettu tiedosto puuttuu tuloksista.** Tarkista tiedostomaski, kenttä *Ohita*, asetus *Alikansiot* ja
painike *Suodattimet* (korostettu, kun se on käytössä). Tarkista myös, että *Suodata tuloksia* on tyhjä.

**Word-, Excel- tai PDF-tiedostot eivät muuttuneet.** Niistä vain haetaan: ohjelma ei koskaan muuta niitä.

**Outoja merkkejä esikatselussa.** Tiedosto käyttää harvinaista merkistökoodausta: aseta se kohdassa
*Työkalut → Asetukset → Merkistö*.

**”Virheellinen lauseke”.** Kun *Regex* on päällä, merkeillä kuten `( ) [ ] . * + ? \ |` on erityismerkitys. Jos
haluat hakea niitä kirjaimellisesti, laita niiden eteen `\` (`\.` löytää pisteen) tai poista *Regex* käytöstä.

**Ensimmäinen haku on hidas.** Yleensä virustorjunta tarkistaa jokaisen tiedoston avattaessa. Myöhemmät haut samassa
kansiossa ovat paljon nopeampia hakuvälimuistin ansiosta.

**Korvasin jotain vahingossa.** Paina **Ctrl+Z** (*Korvaushistoria*: Ctrl+Shift+Z) tai hae tiedostot varmuuskopiokansiosta.

**Uusi versio on ilmestynyt, mutta ohjelma ei kerro siitä.** Tarkista, että *Tarkista päivitykset käynnistettäessä* on
käytössä (*Työkalut → Asetukset → Yleiset → Päivitykset*), tai käytä *Ohje → Tarkista päivitykset*.
Tarkistus tarvitsee internetyhteyden github.comiin.

**Ongelmasta tai ideasta ilmoittaminen:** avaa [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
GitHubissa.

---

RegexReplace Pro on vapaa ohjelmisto (GNU GPL 3.0). Jos siitä on sinulle hyötyä, voit tukea sen kehitystä
[lahjoituksella](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
