# RegexReplace Pro: naudotojo vadovas

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · **Lietuvių** · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Šiame vadove žingsnis po žingsnio paaiškinama, kaip naudotis programa. Mygtukai ir meniu vadinami taip, kaip programa
juos rodo šia kalba. Funkcijų sąrašą, atsisiuntimus ir kompiliavimą iš išeities kodo rasite faile
[README](../README.md).

## Turinys

1. [Įdiegimas ir paleidimas](#s1)
2. [Pagrindinis langas](#s2)
3. [Pirmoji paieška](#s3)
4. [Paieškos parinktys](#s4)
5. [Failų pasirinkimas](#s5)
6. [Rezultatų skaitymas](#s6)
7. [Keitimas](#s7)
8. [Atšaukimas ir atsarginės kopijos](#s8)
9. [Reguliarieji reiškiniai](#s9)
10. [Keli keitimai vienu metu](#s10)
11. [Failų redagavimas](#s11)
12. [Įrašytos paieškos ir istorija](#s12)
13. [Rezultatų eksportavimas](#s13)
14. [Nuostatos](#s14)
15. [Komandų eilutė](#s15)
16. [Spartieji klavišai](#s16)
17. [Klausimai ir problemos](#s17)

---

<a name="s1"></a>

## 1. Įdiegimas ir paleidimas

Atsisiųskite savo sistemai skirtą failą iš puslapio
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, diegimo programa** (`…-setup.exe`): paleiskite ją, pasirinkite kalbą ir ar diegsite tik sau (be
  administratoriaus slaptažodžio), ar visiems naudotojams. Galite pridėti piktogramą darbalaukyje.
- **Windows, nešiojamoji versija** (`…-windows-x64.zip`): išskleiskite ją bet kur, net USB atmintinėje, ir paleiskite
  `RegexReplacePro.exe`. Nuostatos saugomos faile `settings.dat` šalia programos.
- **Linux**: padarykite failą `.AppImage` vykdomąjį (`chmod +x`) ir dukart jį spustelėkite.
- **macOS**: atverkite `.dmg` ir nutempkite programą į aplanką *Programos*. Pirmą kartą spustelėkite dešiniuoju
  mygtuku ir pasirinkite *Atverti*.

„Windows“ sistemoje programa pasirašyta asmeniniu sertifikatu, todėl „Windows“ gali pranešti apie *nežinomą
leidėją*. Jei pasirodo „SmartScreen“, spustelėkite *Daugiau informacijos → Vis tiek paleisti*.

Programos kalbą bet kada galima pakeisti meniu *Rodymas → Kalba*.

**Paieška iš failų naršyklės („Windows“).** Skiltyje *Įrankiai → Nustatymai → Bendra* pažymėkite
*Naršyklės meniu*. Tada galėsite dešiniuoju mygtuku spustelėti bet kurį aplanką ir pasirinkti
*Ieškoti čia su RegexReplace Pro*.

**Atnaujinimai.** Programa praneša, kai pasirodo nauja versija: žr. [14 skyrių](#s14).

<a name="s2"></a>

## 2. Pagrindinis langas

![Pagrindinis langas](screenshots/main.png)

Iš viršaus žemyn:

| Dalis | Kam ji skirta |
|---|---|
| **Rasti** | Ieškomas tekstas arba reguliarusis reiškinys. |
| **Pakeisti** | Pakeitimo tekstas. Palikite tuščią, jei norite ištrinti tai, kas rasta. |
| **Aplanke** | Aplankas, kuriame ieškoma. Įrašykite jį, pasirinkite mygtuku *Naršyti* arba nutempkite aplanką iš failų naršyklės. |
| **Failai** | Failų kaukės: kuriuose failuose ieškoma, pvz., `*.py;*.js`. Tuščia reiškia visus failus. |
| **Neįtraukti** | Praleidžiami aplankai, pvz., `.git;node_modules`. |
| Parinkčių mygtukai | *Nepaisyti raidžių dydžio*, *Visas žodis*, *Regex*, *Taškas = viskas*, *Poaplankiai*, *Archyvai*, *Office*, *PDF* (žr. [4 skyrių](#s4)). |
| **Ieškoti**, **Pakeisti viską**, **Pakeisti pažymėtuose** | Trys pagrindinės komandos. |
| Rezultatų sąrašas (kairėje) | Kiekvienas rastas failas, o po juo rastos eilutės. |
| **Filtruoti rezultatus** | Laukelis virš sąrašo, slepiantis jums neįdomius rezultatus. |
| Peržiūra (dešinėje) | Pasirinktas failas su eilučių numeriais ir paryškintais atitikmenimis. |
| Būsenos juosta (apačioje) | Eiga, praėjęs laikas, failų ir atitikmenų skaičius, mygtukas *Stabdyti*. |

Šalia laukelių yra maži mygtukai:

- **laikrodis**: paskutinės į tą laukelį įvestos reikšmės;
- **žvaigždutė**: *Įrašytos paieškos* ([12 skyrius](#s12));
- **.\*?**: *Regex pagalba* ([9 skyrius](#s9));
- **A→B**: *Keli pakeitimai* ([10 skyrius](#s10));
- **Filtrai**: tik tam tikros datos ar dydžio failai ([5 skyrius](#s5)).

Tempdami liniją tarp rezultatų ir peržiūros galite keisti jų dydį. **F4** paslepia arba parodo peržiūrą
(*Rodymas → Peržiūros skydelis*).

<a name="s3"></a>

## 3. Pirmoji paieška

1. Laukelyje **Rasti** įrašykite ieškomą žodį, pvz., `TODO`.
2. Laukelyje **Aplanke** pasirinkite savo projekto aplanką.
3. Laukelyje **Failai** įrašykite `*.txt` (arba palikite tuščią, kad būtų ieškoma visuose failuose).
4. Paspauskite **Enter** arba spustelėkite **Ieškoti**.

Rezultatai rodomi jau paieškos metu. **Esc** (arba *Stabdyti*) ją sustabdo. Spustelėkite eilutę kairėje, ir peržiūra
dešinėje parodys ją faile; **F3** ir **Shift+F3** pereina prie kito ir ankstesnio atitikmens.

*Ieškoti* niekada nieko nekeičia: galite ieškoti kiek norite kartų be jokios rizikos.

<a name="s4"></a>

## 4. Paieškos parinktys

| Parinktis | Reikšmė |
|---|---|
| **Nepaisyti raidžių dydžio** | `Vardas`, `vardas` ir `VARDAS` yra tas pats. |
| **Visas žodis** | Randa `cat`, bet ne `category`. Tik ieškant paprasto teksto; reguliariajame reiškinyje naudokite `\b`. |
| **Regex** | *Rasti* yra reguliarusis reiškinys (Python sintaksė), o ne paprastas tekstas. |
| **Taškas = viskas** | Su *Regex* taškas `.` atitinka ir eilutės pabaigą, todėl atitikmuo gali apimti kelias eilutes. |
| **Poaplankiai** | Ieško ir pasirinkto aplanko viduje esančiuose aplankuose. |
| **Archyvai** | Ieško ir failuose `.zip`, `.tar`, `.tar.gz`, `.tgz` ir `.tar.bz2` bei gali juose keisti. |
| **Office** | Ieško ir „Word“, „Excel“, „PowerPoint“ ir „LibreOffice“ dokumentuose. **Tik paieška.** |
| **PDF** | Ieško ir PDF failuose. **Tik paieška.** |

*Office* ir *PDF* dokumentuose ieškoma, net jei jų nėra failų kaukėje, bet jie **niekada nekeičiami**:
keitimas juos praleidžia, ir programa apie tai praneša.

<a name="s5"></a>

## 5. Failų pasirinkimas

**Failų kaukės** (*Failai*). Vienas ar keli šablonai, atskirti `;`, taikomi failo vardui:

| Kaukė | Failai, kuriuose ieškoma |
|---|---|
| *(tuščia)* | visi failai |
| `*.py` | Python failai |
| `*.html;*.css;*.js` | tinklalapiai, stiliai ir scenarijai |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` yra vienas simbolis) |

**Neįtraukti.** Praleidžiamų aplankų vardai, atskirti `;`, leidžiami `*` ir `?`. Pagal numatytąją nuostatą
praleidžiami `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` ir `.vs`.

Mygtukas **Filtrai**:

- **Pakeisti per paskutines (dienas)**: tik nauji failai;
- **Mažiausias dydis / Didžiausias dydis**: tik tam tikro dydžio failai;
- **Praleisti tai, ką atmeta .gitignore**: programuotojams, laikosi projekto `.gitignore` failų.
- **Faile taip pat yra / Faile nėra**: ieško tik failuose, kuriuose taip pat yra arba nėra kito teksto; archyvuose tai taikoma kiekvienam juose esančiam failui.

Filtrai lieka galioti, kol juos išvalysite (*Atstatyti*). Kol jie atmeta failus, mygtukas *Filtrai* paryškintas,
todėl visada žinote, kad jie įjungti.

<a name="s6"></a>

## 6. Rezultatų skaitymas

Kiekvienas sąrašo failas rodo, kiek jame atitikmenų; išskleiskite jį, kad pamatytumėte eilutes. Suvestinė virš sąrašo
pateikia bendras sumas.

**Peržiūra** rodo visą failą su eilučių numeriais, koduote ir eilučių pabaigų tipu, kiekvienas atitikmuo paryškintas.
Kai laukelis *Pakeisti* užpildytas, langelis po peržiūra rodo pasirinktą eilutę prieš (−) ir po (+) pakeitimo, kad
galėtumėte patikrinti rezultatą prieš paliečiant bet kurį failą.

**Filtruoti rezultatus** (laukelis virš sąrašo, **Ctrl+Shift+F**). Kol rašote, matomi lieka tik failai ir eilutės,
kuriuose yra tas tekstas:

- jis žiūri į failo kelią ir rezultatų eilučių tekstą;
- neskiria didžiųjų ir mažųjų raidžių ir tekstą supranta pažodžiui (be reguliariųjų reiškinių: `.py` reiškia ".py");
- kai sutampa failo vardas, matomos visos jo eilutės;
- laukelio **×** arba teksto ištrynimas vėl parodo viską.

Pavyzdžiai: turėdami tūkstančius rezultatų, įrašykite `\test\`, kad matytumėte tik *test* aplankų failus, arba
`import`, kad matytumėte tik eilutes su "import".

> **Svarbu.** Filtras keičia tik tai, **ką matote**. Jis nekeičia to, kas keičiama: *Pakeisti viską* keičia visuose
> rastuose failuose, o *Pakeisti pažymėtuose* visuose pažymėtuose failuose, net ir tuose, kuriuos filtras slepia.
> Norėdami failą praleisti, nuimkite jo žymę ir naudokite *Pakeisti pažymėtuose*.

Sąrašo **kontekstinis meniu**: *Atverti redaktoriuje*, *Kopijuoti eilutes*, *Kopijuoti failo kelią*, *Pažymėti pasirinktus*,
*Atžymėti pasirinktus*, *Pažymėti visus*, *Atžymėti visus*, *Išskleisti viską*, *Sutraukti viską*.

**Labai dideli rezultatai.** Rodoma ne daugiau kaip 300 eilučių vienam failui ir iš viso 100 000 eilučių; daugiau
atitikmenų tik suskaičiuojama (suvestinė tai nurodo). Keitimai ir ataskaitos visada apima visus atitikmenis.

<a name="s7"></a>

## 7. Keitimas

Yra du būdai:

- **Pakeisti viską** (Ctrl+Shift+R): ieško iš naujo ir keičia **visuose rastuose failuose**, pažymėtuose ar ne.
- **Pakeisti pažymėtuose**: keičia tik tai, kas pažymėta rezultatuose. Kiekvienas failas ir kiekviena eilutė turi
  savo žymimąjį langelį: nuimkite žymę nuo to, kas turi likti nepakeista. **Tarpo** klavišas pažymi arba nuima žymę
  nuo pasirinktų eilučių.

**Pakeitimo peržiūra.** Prieš ką nors įrašant, langas rodo pakeitimus po vieną failą. Jį naudoja
*Pakeisti viską*, *Pakeisti pažymėtuose* ir *Keli pakeitimai*; *Pakeisti viską* pirmiausia atlieka paiešką.
Kiekviename faile matote kiekvieną eilutę tokią, kokia ji yra dabar (−, atitikmuo raudonai), ir tokią, kokia ji bus
(+, pakeitimas žaliai). Antraštėje rodomas kelias, failo numeris iš bendro skaičiaus ir kiek failų jau patvirtinta;
langas taip pat nurodo, ar bus daromos atsarginės kopijos.

- **Pakeisti šiame faile** (Enter): patvirtina šį failą ir rodo kitą;
- **Praleisti šį failą**: palieka šį failą nepakeistą;
- **Pakeisti visuose likusiuose failuose**: patvirtina šį failą ir visus kitus;
- **Atšaukti**: nieko nekeičia. Jei kai kurie failai jau patvirtinti, programa pirmiausia paklausia: *Pakeisti*
  (tik tuos failus), *Nieko nekeisti* arba *Atšaukti* (grįžti į peržiūrą).

Niekas neįrašoma iki pabaigos. *Office* ir *PDF* dokumentai nerodomi, nes jie niekada nekeičiami. Norėdami
išjungti peržiūrą, nuimkite žymę nuo *Rodyti šią peržiūrą prieš kiekvieną pakeitimą*; vėl ją įjungti galite
*Įrankiai → Nustatymai → Bendra → Pakeitimo peržiūra*. Išjungus peržiūrą, programa tik paprašo
patvirtinimo ir nurodo, ar bus daromos atsarginės kopijos.

Rekomenduojama darbo eiga:

1. užpildykite *Rasti* ir *Pakeisti* ir spustelėkite **Ieškoti**;
2. peržiūrėkite rezultatus ir langelį prieš/po po peržiūra;
3. nuimkite žymę nuo to, kas neturi pasikeisti;
4. spustelėkite **Pakeisti viską** arba **Pakeisti pažymėtuose** ir patikrinkite kiekvieną failą peržiūros lange.

Jei po paieškos pakeisite *Rasti* ar parinktis, *Pakeisti pažymėtuose* paprašys ieškoti iš naujo, kad niekada
nepakeistų nieko kito, tik tai, ką pažymėjote. Failas, kurį po paieškos pakeitė kita programa, neliečiamas.

Failai įrašomi originalia koduote ir su originaliomis eilučių pabaigomis („Windows“ arba „Unix“).

<a name="s8"></a>

## 8. Atšaukimas ir atsarginės kopijos

- **Atšaukti** (Ctrl+Z arba *Paieška → Anuliuoti paskutinį pakeitimą*) atkuria failus, pakeistus paskutinio keitimo.
- **Keitimų istorija** (Ctrl+Shift+Z): Čia saugomi paskutinių keitimų pakeistų failų originalai: juos galima atkurti ir uždarius programą. Jei kai kurie failai vėliau buvo pakeisti, programa įspėja ir galite juos palikti tokius, kokie yra. Saugomų keitimų skaičius pasirenkamas čia: *Įrankiai → Nustatymai → Bendra → Keitimų istorija*.
- **Atsarginės kopijos**: skiltyje *Įrankiai → Nustatymai → Bendra → Atsarginių kopijų aplankas* pasirinkite aplanką.
  Kiekvienas failas prieš keičiant nukopijuojamas ten su visa aplankų struktūra. Šios kopijos lieka ir uždarius
  programą.

Svarbiems darbams nustatykite atsarginių kopijų aplanką arba naudokite versijų valdymo sistemą, pvz., „Git“.

<a name="s9"></a>

## 9. Reguliarieji reiškiniai

Įjunkite **Regex**, kad galėtumėte naudoti reguliariuosius reiškinius (Python `re` sintaksė). Keli pavyzdžiai:

| Reiškinys | Randa |
|---|---|
| `colou?r` | `color` ir `colour` |
| `\d+` | vieną ar daugiau skaitmenų |
| `\bv\d+\.\d+` | versijas, pvz., `v1.2`, `v10.0` |
| `^\s*#` | eilutes, prasidedančias `#` (komentarus) |
| `\w+@\w+\.\w+` | paprastus el. pašto adresus |
| `(\d{2})/(\d{2})/(\d{4})` | datas, pvz., `31/12/2026`, su trimis grupėmis |

**Keitimas su grupėmis.** Laukelyje *Pakeisti* `\1` yra **visas atitikmuo**, o `\2`, `\3`, … yra jūsų reiškinio
skliaustuose esančios grupės iš eilės. Pavyzdys: norėdami `31/12/2026` paversti `2026-12-31`:

- Rasti: `(\d{2})/(\d{2})/(\d{4})`
- Pakeisti: `\4-\3-\2`

Pakeitime `\n` reiškia eilutės pabaigą. Be *Regex* pakeitimas naudojamas tiksliai taip, kaip parašytas.

| Pakeisti | |
|---|---|
| `\U` | nuo čia iki \E: didžiosios raidės |
| `\L` | nuo čia iki \E: mažosios raidės |
| `\E` | \U arba \L pabaiga |
| `\u` | kita raidė didžioji |
| `\l` | kita raidė mažoji |
| `\i` | skaitiklis: 1, 2, 3… (kiekviename faile iš naujo) |
| `\i{001}` | skaitiklis su nuliais priekyje: 001, 002 |
| `\i{10,5}` | skaitiklis nuo 10, kas 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex pagalba** (**F2** arba mygtukas *.\*?*). Paaiškina reiškinį dalimis, leidžia jį išbandyti su savo tekstu ir
parodo keitimo rezultatą prieš paliečiant bet kurį failą. Kairėje yra paruošti šablonai el. pašto adresams, URL,
datoms, skaičiams ir kt.

![Reguliariųjų reiškinių pagelbiklis](screenshots/regex-helper.png)

**Reguliariųjų reiškinių pamoka** (**F1**, *Žinynas → Reguliariųjų reiškinių pamoka*). Vienuolika trumpų pamokų nuo pagrindų iki keitimų
su grupėmis. Kiekvienas pavyzdys vienu spustelėjimu atveriamas pagelbiklyje.

<a name="s10"></a>

## 10. Keli keitimai vienu metu

Mygtukas **A→B** (arba **Ctrl+M**): *Keli pakeitimai*. Porų ieškoti → pakeisti sąrašas, taikomas kartu vienu
perėjimu.

- Kiekviena eilutė turi savo parinktis *Regex*, *Nepaisyti raidžių dydžio* ir *Visas žodis*.
- Visos eilutės dirba su originaliu tekstu, todėl `A→B` ir `B→A` iš tikrųjų sukeičia du žodžius vietomis.
- Kai dvi eilutės randa persidengiantį tekstą, laimi anksčiau prasidedanti, paskui ilgesnė.
- Galite įklijuoti eilutes iš „Excel“ arba importuoti ir eksportuoti sąrašą kaip CSV (*Importuoti*, *Eksportuoti*).
- **Ieškoti** parodo, kas pasikeistų; **Pakeisti viską** pritaiko sąrašą.

Pavyzdys: išversti tris užrašus visoje svetainėje iš karto:

| Rasti | Pakeisti |
|---|---|
| `Home` | `Pradžia` |
| `Contact us` | `Susisiekite` |
| `Search` | `Paieška` |

<a name="s11"></a>

## 11. Failų redagavimas

- **Dukart spustelėjus rezultato eilutę**: failas atsiveria jūsų redaktoriuje toje eilutėje („Notepad++“ peršoka
  tiesiai ten). Redaktorių pasirinkite skiltyje *Įrankiai → Nustatymai → Bendra → Išorinis redaktorius*; jei
  nepasirinktas, naudojamas numatytasis teksto redaktorius.
- **Dukart spustelėjus peržiūroje** (arba *Redaguoti čia*): atsiveria greitasis redaktorius su 30 eilučių aplink
  spustelėtą eilutę. **Ctrl+S** įrašo, **Esc** uždaro. Jis išsaugo failo koduotę ir eilučių pabaigas ir neliečia
  failo, jei kita programa jį tuo metu pakeitė.

<a name="s12"></a>

## 12. Įrašytos paieškos ir istorija

**Įrašytos paieškos** (žvaigždutės mygtukas, **Ctrl+S** įrašyti, **Ctrl+O** atverti). Jos išsaugo ieškomą tekstą,
pakeitimą, aplanką, kaukes, parinktis ir filtrus jūsų pasirinktu pavadinimu. Atvėrus vieną, laukeliai užpildomi
nepradedant paieškos, todėl galite juos pirmiausia patikrinti.

**Istorija.** Kiekvienas laukelis įsimena paskutines jūsų reikšmes (iki 100). Spustelėkite laikrodžio mygtuką, kad
jas pamatytumėte, arba pradėkite rašyti ir gausite pasiūlymų. Skiltyje *Įrankiai → Istorija* (**Ctrl+H**)
galite jas redaguoti, pertvarkyti, pašalinti arba išvalyti.

<a name="s13"></a>

## 13. Rezultatų eksportavimas

*Failas → Eksportuoti rezultatus* (**Ctrl+E**). Formatas priklauso nuo pasirinkto plėtinio:

- **Excel** (`.xlsx`): paryškinti atitikmenys su filtrais, taip pat lapai su failais, paieškos nuostatomis ir
  galimomis klaidomis;
- **HTML**: vienas puslapis bet kuriai naršyklei, su spustelimais keliais;
- **CSV**, **JSON** arba **tekstas** kitoms programoms.

Ataskaitoje visada yra visi atitikmenys, net ir viršijantys sąraše rodomas 300 eilučių vienam failui.

<a name="s14"></a>

## 14. Nuostatos

*Įrankiai → Nustatymai* (**Ctrl+,**). Kiekvienas pakeitimas įsigalioja iš karto.

- **Bendra**: *Išorinis redaktorius*, *Atsarginių kopijų aplankas*, *Keitimų istorija*, *Tema*, *Kalba*, *Paieškos podėlis*,
  *Paieškos procesai*, *Naršyklės meniu*, *Naujinimai*.
- **Koduotė**: failai pirmiausia skaitomi kaip UTF-8; jei nepavyksta, koduotė nustatoma automatiškai arba programa
  iš eilės bando pageidaujamas koduotes. Keiskite jas tik tada, jei kai kuriuose failuose matomi neteisingi simboliai.
- **Istorija**: kiekvieno laukelio ankstesnių reikšmių sąrašai.

**Temos ir kalbos.** *Rodymas → Tema* siūlo daugiau nei 70 šviesių ir tamsių temų (užvedus pelę rodoma
peržiūra); *Rodymas → Kalba* siūlo 47 kalbas. Abi gali sekti „Windows“ (*Kaip Windows*).

**Atnaujinimai.** Paleidžiama programa ne dažniau kaip kartą per dieną paklausia GitHub, kuris Release yra
naujausias; ji siunčia tik programos pavadinimą ir versiją, jokių asmens duomenų. Jei Release naujesnis, pranešimas
siūlo *Atsisiųsti* (atidaro Release puslapį naršyklėje: niekas neatsisiunčiama ir neįdiegiama automatiškai),
*Praleisti šią versiją* (daugiau automatinių pranešimų apie tą versiją nebus) ir *Vėliau*.
*Žinynas → Ieškoti naujinimų* patikrina iš karto ir visada praneša rezultatą. Skiltyje
*Įrankiai → Nustatymai → Bendra → Naujinimai* *Ieškoti naujinimų paleidžiant* įjungia arba išjungia
automatinį tikrinimą, o *Ieškoti dabar* patikrina iš karto.

**Perkėlimas į kitą kompiuterį.** *Įrankiai → Eksportuoti nustatymus* įrašo viską (istoriją, įrašytas paieškas,
parinktis) į failą; *Įrankiai → Importuoti nustatymus* įkelia jį kitame kompiuteryje.

**Kur saugomos nuostatos:** `%APPDATA%\RegexReplacePro` („Windows“ su diegimo programa), šalia programos (nešiojamoji
versija), `~/.config/RegexReplacePro` („Linux“), `~/Library/Application Support/RegexReplacePro` („macOS“).
*Įrankiai → Atverti nustatymų aplanką* atveria aplanką.

<a name="s15"></a>

## 15. Komandų eilutė

`rdr` naudoja tą patį variklį kaip ir langas, scenarijams ir suplanuotoms užduotims. `rdr --help` išvardija visas
parinktis.

    rdr "TODO" C:\project -m "*.py;*.js"                paieška
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             reguliariojo reiškinio paieška su „Excel“ ataskaita
    rdr "old" . -r "new"                                parodo, kas pasikeistų
    rdr "old" . -r "new" --apply --backup D:\copies     keičia ir išsaugo originalų kopijas
    rdr --saved "Pavadinimas" -o report.csv             vykdo programoje įrašytą paiešką

**Be `--apply` niekas nekeičiama.** Komandų eilutėje atliktų keitimų negalima atšaukti lange, todėl naudokite
`--backup`. Išėjimo kodai: 0 rasta, 1 nieko nerasta, 2 klaidos.

<a name="s16"></a>

## 16. Spartieji klavišai

| Klavišas | Veiksmas |
|---|---|
| Enter (laukeliuose) / Ctrl+Enter | Ieškoti |
| Esc | Stabdyti |
| F3 / Shift+F3 | Kita atitiktis / Ankstesnė atitiktis |
| Ctrl+F | Paieškos laukas |
| Ctrl+Shift+F | Filtruoti rezultatus |
| Ctrl+Shift+R | Pakeisti viską |
| Ctrl+Z | Anuliuoti paskutinį pakeitimą |
| Ctrl+Shift+Z | Keitimų istorija |
| Ctrl+M | Keli pakeitimai |
| Ctrl+S / Ctrl+O | Įrašyti šią paiešką / Įrašytos paieškos |
| Ctrl+E | Eksportuoti rezultatus |
| Ctrl+H | Istorija |
| Ctrl+, | Nustatymai |
| F1 | Reguliariųjų reiškinių pamoka |
| F2 | Regex pagalba |
| F4 | Peržiūros skydelis |
| Enter (Pakeitimo peržiūra) | Pakeisti šiame faile |
| Tarpas | Pažymėti pasirinktus / Atžymėti pasirinktus |
| Ctrl+Q | Išeiti |

<a name="s17"></a>

## 17. Klausimai ir problemos

**Laukto failo nėra rezultatuose.** Patikrinkite failų kaukę, laukelį *Neįtraukti*, parinktį *Poaplankiai* ir
mygtuką *Filtrai* (paryškintas, kai įjungtas). Taip pat patikrinkite, ar *Filtruoti rezultatus* tuščias.

**„Word“, „Excel“ ar PDF failai nepasikeitė.** Juose tik ieškoma: programa jų niekada nekeičia.

**Keisti simboliai peržiūroje.** Failas naudoja neįprastą koduotę: nustatykite ją skiltyje
*Įrankiai → Nustatymai → Koduotė*.

**„Neteisingas reiškinys“.** Įjungus *Regex*, simboliai, tokie kaip `( ) [ ] . * + ? \ |`, turi ypatingą reikšmę.
Norėdami jų ieškoti pažodžiui, prieš juos rašykite `\` (`\.` randa tašką) arba išjunkite *Regex*.

**Pirmoji paieška lėta.** Paprastai antivirusinė programa tikrina kiekvieną failą jį atveriant. Vėlesnės paieškos tame
pačiame aplanke dėl paieškos podėlio yra daug greitesnės.

**Per klaidą kažką pakeičiau.** Paspauskite **Ctrl+Z** (*Keitimų istorija*: Ctrl+Shift+Z) arba paimkite failus iš atsarginių kopijų aplanko.

**Pasirodė nauja versija, bet programa apie tai nepraneša.** Patikrinkite, ar *Ieškoti naujinimų paleidžiant*
įjungtas (*Įrankiai → Nustatymai → Bendra → Naujinimai*), arba naudokite
*Žinynas → Ieškoti naujinimų*. Tikrinimui reikia interneto ryšio su github.com.

**Pranešti apie problemą ar idėją:** sukurkite [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
„GitHub“ svetainėje.

---

RegexReplace Pro yra laisvoji programinė įranga (GNU GPL 3.0). Jei ji jums naudinga, galite paremti jos kūrimą
[auka](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
