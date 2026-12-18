# RegexReplace Pro: felhasználói kézikönyv

{{LANGUAGES}}

Ez a kézikönyv lépésről lépésre elmagyarázza a program használatát. A gombok és menük neve megegyezik azzal, amit a
program ezen a nyelven mutat. A funkciók listája, a letöltések és a forráskódból való fordítás a
[README](../README.md) fájlban található.

## Tartalom

1. [Telepítés és indítás](#s1)
2. [A főablak](#s2)
3. [Az első keresés](#s3)
4. [Keresési beállítások](#s4)
5. [A fájlok kiválasztása](#s5)
6. [Az eredmények olvasása](#s6)
7. [Csere](#s7)
8. [Visszavonás és biztonsági másolatok](#s8)
9. [Reguláris kifejezések](#s9)
10. [Többszörös csere](#s10)
11. [Fájlok szerkesztése](#s11)
12. [Mentett keresések és előzmények](#s12)
13. [Az eredmények exportálása](#s13)
14. [Beállítások](#s14)
15. [Parancssor](#s15)
16. [Billentyűparancsok](#s16)
17. [Kérdések és problémák](#s17)

---

<a name="s1"></a>

## 1. Telepítés és indítás

Töltse le a rendszerének megfelelő fájlt a
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases) oldalról.

- **Windows, telepítő** (`…-setup.exe`): indítsa el, válassza ki a nyelvet, és hogy csak saját magának telepít
  (rendszergazdai jelszó nélkül) vagy minden felhasználónak. Asztali ikont is hozzáadhat.
- **Windows, hordozható** (`…-windows-x64.zip`): csomagolja ki bárhová, akár pendrive-ra is, és indítsa el a
  `RegexReplacePro.exe` fájlt. A beállítások a program mellett, a `settings.dat` fájlban maradnak.
- **Linux**: tegye futtathatóvá az `.AppImage` fájlt (`chmod +x`), és kattintson rá duplán.
- **macOS**: nyissa meg a `.dmg` fájlt, és húzza az alkalmazást az *Alkalmazások* mappába. Első alkalommal
  kattintson rá a jobb gombbal, és válassza a *Megnyitás* parancsot.

Windowson a program személyes tanúsítvánnyal van aláírva, ezért a Windows *ismeretlen kiadót* jelezhet. Ha megjelenik
a SmartScreen, kattintson a *További információ → Futtatás mindenképp* lehetőségre.

A program nyelve bármikor módosítható: *{{&View}} → {{Language}}*.

**Keresés a Fájlkezelőből (Windows).** A *{{&Tools}} → {{Settings…}} → {{General}}* helyen jelölje be a
*{{Explorer menu}}* lehetőséget. Ezután bármelyik mappára jobb gombbal kattintva választhatja a
*{{Search here with RegexReplace Pro}}* parancsot.

**Frissítések.** A program szól, ha új verzió jelenik meg: lásd a [14. fejezetet](#s14).

<a name="s2"></a>

## 2. A főablak

![Főablak](screenshots/main.png)

Fentről lefelé:

| Rész | Mire való |
|---|---|
| **{{Find}}** | A keresett szöveg vagy reguláris kifejezés. |
| **{{Replace}}** | A csereszöveg. Hagyja üresen, ha a találatot törölni szeretné. |
| **{{In folder}}** | A mappa, amelyben keres. Írja be, válassza ki a *{{Browse…}}* gombbal, vagy húzzon rá egy mappát a Fájlkezelőből. |
| **{{Files}}** | Fájlmaszkok: mely fájlokban keres, például `*.py;*.js`. Üresen az összes fájlt jelenti. |
| **{{Exclude}}** | Kihagyandó mappák, például `.git;node_modules`. |
| Beállítási gombok | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (lásd a [4. fejezetet](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | A három fő parancs. |
| Találati lista (bal oldalt) | Minden megtalált fájl, alatta a megtalált sorokkal. |
| **{{Filter results…}}** | A lista fölötti mező, amely elrejti a nem érdekes találatokat. |
| Előnézet (jobb oldalt) | A kijelölt fájl sorszámokkal és kiemelt találatokkal. |
| Állapotsor (lent) | Előrehaladás, eltelt idő, fájlok és találatok száma, *{{Stop}}* gomb. |

A mezők mellett kis gombok vannak:

- **óra**: az adott mezőbe legutóbb beírt értékek;
- **csillag**: *{{Saved searches}}* ([12. fejezet](#s12));
- **.\*?**: *{{Regex helper}}* ([9. fejezet](#s9));
- **A→B**: *{{Multiple replace}}* ([10. fejezet](#s10));
- **{{Filters}}**: csak adott dátumú vagy méretű fájlok ([5. fejezet](#s5)).

A találatok és az előnézet közötti vonal húzásával átméretezheti őket. Az **F4** elrejti vagy megjeleníti az
előnézetet (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Az első keresés

1. A **{{Find}}** mezőbe írja be a keresett szót, például `TODO`.
2. Az **{{In folder}}** mezőben válassza ki a projektje mappáját.
3. A **{{Files}}** mezőbe írja be: `*.txt` (vagy hagyja üresen, hogy minden fájlban keressen).
4. Nyomja meg az **Enter** billentyűt, vagy kattintson a **{{Search}}** gombra.

A találatok már keresés közben megjelennek. Az **Esc** (vagy a *{{Stop}}*) leállítja. Kattintson bal oldalt egy sorra,
és a jobb oldali előnézet megmutatja a fájlban; az **F3** és a **Shift+F3** a következő és az előző találatra ugrik.

A *{{Search}}* soha nem módosít semmit: kockázat nélkül kereshet, ahányszor csak akar.

<a name="s4"></a>

## 4. Keresési beállítások

| Beállítás | Jelentés |
|---|---|
| **{{Ignore case}}** | A `Név`, `név` és `NÉV` egyformának számít. |
| **{{Whole word}}** | Megtalálja a `cat` szót, de a `category` szót nem. Csak egyszerű szöveges keresésnél; reguláris kifejezésben használja a `\b` jelet. |
| **{{Regex}}** | A *{{Find}}* mező reguláris kifejezés (Python-szintaxis), nem egyszerű szöveg. |
| **{{Dot all}}** | *{{Regex}}* mellett a pont `.` a sortörésre is illeszkedik, így egy találat több soron is átnyúlhat. |
| **{{Subfolders}}** | A kiválasztott mappán belüli mappákban is keres. |
| **{{Archives}}** | A `.zip`, `.tar`, `.tar.gz`, `.tgz` és `.tar.bz2` fájlokban is keres, és bennük is tud cserélni. |
| **{{Office}}** | Word-, Excel-, PowerPoint- és LibreOffice-dokumentumokban is keres. **Csak keresés.** |
| **{{PDF}}** | PDF-fájlokban is keres. **Csak keresés.** |

Az *{{Office}}* és *{{PDF}}* dokumentumokban akkor is keres, ha nincsenek a fájlmaszkban, de **soha nem módosítja
őket**: a csere kihagyja őket, és a program ezt jelzi.

<a name="s5"></a>

## 5. A fájlok kiválasztása

**Fájlmaszkok** (*{{Files}}*). Egy vagy több minta `;` jellel elválasztva, a fájl nevére alkalmazva:

| Maszk | Átkeresett fájlok |
|---|---|
| *(üres)* | minden fájl |
| `*.py` | Python-fájlok |
| `*.html;*.css;*.js` | weboldalak, stílusok és szkriptek |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (a `?` egy karakter) |

**{{Exclude}}.** A kihagyandó mappák neve `;` jellel elválasztva, a `*` és a `?` megengedett. Alapértelmezés szerint
kimarad a `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` és `.vs`.

A **{{Filters}}** gomb:

- **{{Modified in the last (days)}}**: csak az újabb fájlok;
- **{{Size at least}} / {{Size at most}}**: csak adott méretű fájlok;
- **{{Skip what .gitignore excludes}}**: programozóknak, követi a projekt `.gitignore` fájljait.
- **{{File also contains}} / {{File does not contain}}**: csak azokban a fájlokban keres, amelyek egy másik szöveget is tartalmaznak, vagy nem tartalmazzák azt; archívumokban ez minden benne lévő fájlra érvényes.

A szűrők addig aktívak, amíg nem törli őket (*{{Reset}}*). Amíg fájlokat zárnak ki, a *{{Filters}}* gomb ki van emelve,
így mindig tudja, hogy be vannak kapcsolva.

<a name="s6"></a>

## 6. Az eredmények olvasása

A lista minden fájlja mutatja, hány találata van; nyissa le a sorok megtekintéséhez. A lista fölötti összegzés
megadja a végösszegeket.

**Az előnézet** az egész fájlt mutatja sorszámokkal, a kódolással és a sorvégek típusával, minden találat ki van
emelve. Ha a *{{Replace}}* mező ki van töltve, az előnézet alatti keret a kijelölt sort a változtatás előtt (−) és után
(+) mutatja, így ellenőrizheti az eredményt, mielőtt bármelyik fájlhoz hozzányúlna.

**{{Filter results…}}** (a lista fölötti mező, **Ctrl+Shift+F**). Gépelés közben csak azok a fájlok és sorok maradnak
láthatók, amelyek tartalmazzák a szöveget:

- a fájl elérési útját és a találati sorok szövegét nézi;
- nem különbözteti meg a kis- és nagybetűket, és szó szerint veszi a szöveget (nincs regex: a `.py` jelentése ".py");
- ha egy fájl neve egyezik, annak minden sora látható marad;
- a mezőben lévő **×**, vagy a szöveg törlése, ismét mindent megjelenít.

Példák: több ezer találatnál írja be a `\test\` szöveget, hogy csak a *test* mappák fájljait lássa, vagy az `import`
szót, hogy csak az "import" szót tartalmazó sorokat lássa.

> **Fontos.** A szűrő csak azt változtatja meg, **amit lát**. Azt nem, hogy mi lesz lecserélve: a *{{Replace all}}*
> minden megtalált fájlban cserél, a *{{Replace in checked}}* pedig minden bejelölt fájlban, a szűrő által elrejtettekben
> is. Ha egy fájlt ki akar hagyni, vegye ki a jelölését, és használja a *{{Replace in checked}}* parancsot.

A lista **helyi menüje**: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Nagyon nagy eredmények.** Fájlonként legfeljebb 300 sor és összesen 100 000 sor jelenik meg; ezen felül a
találatokat csak megszámolja (az összegzés jelzi). A cserék és a jelentések mindig minden találatot tartalmaznak.

<a name="s7"></a>

## 7. Csere

Két mód van:

- **{{Replace all}}** (Ctrl+Shift+R): újra keres, és **minden megtalált fájlban** cserél, akár be van jelölve, akár
  nem.
- **{{Replace in checked}}**: csak azt cseréli, ami a találatok között be van jelölve. Minden fájlnak és minden sornak
  saját jelölőnégyzete van: vegye ki a jelölést abból, aminek változatlannak kell maradnia. A **Szóköz** bejelöli vagy
  kiveszi a jelölést a kijelölt sorokból.

**{{Replace preview}}.** Mielőtt bármi kiírásra kerülne, egy ablak fájlonként mutatja a változásokat. Ezt használja a
*{{Replace all}}*, a *{{Replace in checked}}* és a *{{Multiple replace}}*; a *{{Replace all}}* előbb keres. Minden
fájlnál látja az egyes sorokat úgy, ahogy most vannak (−, a találat pirossal), és úgy, ahogy lesznek (+, a csere
zölddel). A fejléc mutatja az elérési utat, a fájl sorszámát az összesből és azt, hány fájl van már jóváhagyva; az
ablak azt is jelzi, készülnek-e biztonsági másolatok.

- **{{Replace in this file}}** (Enter): jóváhagyja ezt a fájlt, és megmutatja a következőt;
- **{{Skip this file}}**: ezt a fájlt változatlanul hagyja;
- **{{Replace in all remaining files}}**: jóváhagyja ezt a fájlt és az összes következőt;
- **{{Cancel}}**: semmit nem cserél. Ha már vannak jóváhagyott fájlok, a program előbb megkérdezi: *{{Replace}}* (csak
  azokban a fájlokban), *{{Replace nothing}}* vagy *{{Cancel}}* (vissza az előnézethez).

A végéig semmi nem kerül kiírásra. Az *{{Office}}*- és *{{PDF}}*-dokumentumok nem jelennek meg, mert soha nem
módosulnak. Az előnézet kikapcsolásához vegye ki a pipát a *{{Show this preview before every replace}}* elől; újra
bekapcsolni a *{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}* alatt lehet. Előnézet nélkül a program
csak megerősítést kér, és jelzi, készülnek-e biztonsági másolatok.

Ajánlott munkamenet:

1. töltse ki a *{{Find}}* és a *{{Replace}}* mezőt, és kattintson a **{{Search}}** gombra;
2. nézze át a találatokat és az előnézet alatti előtte/utána keretet;
3. vegye ki a jelölést abból, aminek nem szabad változnia;
4. kattintson a **{{Replace all}}** vagy a **{{Replace in checked}}** gombra, és ellenőrizzen minden fájlt az előnézeti ablakban.

Ha a keresés után módosítja a *{{Find}}* mezőt vagy a beállításokat, a *{{Replace in checked}}* új keresést kér, hogy
soha ne cseréljen mást, mint amit bejelölt. A keresés után másik program által módosított fájlhoz nem nyúl.

A fájlokat az eredeti kódolásukban és az eredeti sorvégekkel menti (Windows vagy Unix).

<a name="s8"></a>

## 8. Visszavonás és biztonsági másolatok

- **Visszavonás** (Ctrl+Z vagy *{{&Search}} → {{&Undo last replace}}*): visszaállítja az utolsó csere által módosított
  fájlokat.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Ha egyes fájlok később módosultak, a program figyelmeztet, és változatlanul hagyhatja őket. A megőrzött cserék száma itt állítható be: *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Biztonsági másolatok**: a *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* helyen válasszon egy
  mappát. Minden fájl módosítás előtt odakerül, a mappaszerkezettel együtt. Ezek a másolatok a program bezárása után
  is megmaradnak.

Fontos munkához állítson be biztonsági mappát, vagy használjon verziókezelő rendszert, például a Gitet.

<a name="s9"></a>

## 9. Reguláris kifejezések

Kapcsolja be a **{{Regex}}** beállítást a reguláris kifejezések használatához (a Python `re` szintaxisa). Néhány
példa:

| Kifejezés | Mit talál |
|---|---|
| `colou?r` | `color` és `colour` |
| `\d+` | egy vagy több számjegy |
| `\bv\d+\.\d+` | verziók, például `v1.2`, `v10.0` |
| `^\s*#` | `#` jellel kezdődő sorok (megjegyzések) |
| `\w+@\w+\.\w+` | egyszerű e-mail-címek |
| `(\d{2})/(\d{2})/(\d{4})` | dátumok, például `31/12/2026`, három csoporttal |

**Csere csoportokkal.** A *{{Replace}}* mezőben a `\1` a **teljes találat**, a `\2`, `\3`, … pedig a kifejezés
zárójeles csoportjai sorrendben. Példa: a `31/12/2026` átalakítása `2026-12-31` formára:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

A cserében a `\n` sortörést jelent. *{{Regex}}* nélkül a csereszöveget pontosan úgy használja, ahogy beírta.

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

**{{Regex helper}}** (**F2** vagy a *.\*?* gomb). Részenként elmagyarázza a kifejezést, kipróbálhatja a saját
szövegén, és megmutatja a csere eredményét, mielőtt bármelyik fájlhoz hozzányúlna. Bal oldalt kész minták vannak
e-mail-címekhez, URL-ekhez, dátumokhoz, számokhoz és máshoz.

![Regex segéd](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Tizenegy rövid lecke, az alapoktól a csoportos
cserékig. Minden példa egy kattintással megnyílik a segédben.

<a name="s10"></a>

## 10. Többszörös csere

Az **A→B** gomb (vagy **Ctrl+M**): *{{Multiple replace}}*. Keresés → csere párok listája, amelyeket együtt, egyetlen
menetben alkalmaz.

- Minden sornak saját *{{Regex}}*, *{{Ignore case}}* és *{{Whole word}}* beállítása van.
- Minden sor az eredeti szövegen dolgozik, így az `A→B` és a `B→A` valóban felcserél két szót.
- Ha két sor átfedő szöveget talál, az nyer, amelyik előbb kezdődik, utána a hosszabb.
- Beilleszthet sorokat az Excelből, vagy importálhatja és exportálhatja a listát CSV-ként (*{{Import…}}*,
  *{{Export…}}*).
- A **{{Search}}** megmutatja, mi változna; a **{{Replace all}}** alkalmazza a listát.

Példa: három felirat lefordítása egy egész webhelyen egyszerre:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Kezdőlap` |
| `Contact us` | `Kapcsolat` |
| `Search` | `Keresés` |

<a name="s11"></a>

## 11. Fájlok szerkesztése

- **Dupla kattintás egy találati sorra**: a fájl a szerkesztőjében nyílik meg azon a soron (a Notepad++ egyenesen oda
  ugrik). A szerkesztőt a *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}* helyen választhatja ki;
  ennek hiányában az alapértelmezett szövegszerkesztő nyílik meg.
- **Dupla kattintás az előnézetben** (vagy *{{Edit here}}*): gyorsszerkesztő nyílik a kattintott sor körüli 30 sorral.
  A **Ctrl+S** ment, az **Esc** bezár. Megtartja a fájl kódolását és sorvégeit, és nem nyúl a fájlhoz, ha közben egy
  másik program módosította.

<a name="s12"></a>

## 12. Mentett keresések és előzmények

**{{Saved searches}}** (csillag gomb, **Ctrl+S** a mentéshez, **Ctrl+O** a megnyitáshoz). A keresett szöveget, a
cserét, a mappát, a maszkokat, a beállításokat és a szűrőket egy választott név alatt őrzik meg. Megnyitáskor kitölti a
mezőket, de nem indítja el a keresést, így előbb ellenőrizheti őket.

**{{History}}.** Minden mező megjegyzi a legutóbbi értékeket (legfeljebb 100-at). Kattintson az óra gombra a
megtekintésükhöz, vagy kezdjen el gépelni a javaslatokért. A *{{&Tools}} → {{History…}}* (**Ctrl+H**) helyen
szerkesztheti, átrendezheti, eltávolíthatja vagy törölheti őket.

<a name="s13"></a>

## 13. Az eredmények exportálása

*{{&File}} → {{Export results…}}* (**Ctrl+E**). A formátumot a választott kiterjesztés határozza meg:

- **Excel** (`.xlsx`): kiemelt találatok szűrőkkel, valamint munkalapok a fájlokkal, a keresési beállításokkal és az
  esetleges hibákkal;
- **HTML**: egyetlen oldal bármely böngészőhöz, kattintható elérési utakkal;
- **CSV**, **JSON** vagy **szöveg** más programokhoz.

A jelentés mindig minden találatot tartalmaz, a listában fájlonként megjelenő 300 soron felülieket is.

<a name="s14"></a>

## 14. Beállítások

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Minden változtatás azonnal érvényes.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: a fájlokat először UTF-8-ként olvassa; ha ez nem sikerül, automatikusan felismeri a kódolást, vagy
  sorban kipróbálja az előnyben részesített kódolásokat. Csak akkor módosítsa ezeket, ha egyes fájlok hibás
  karaktereket mutatnak.
- **{{History}}**: az egyes mezők korábbi értékeinek listái.

**Témák és nyelvek.** A *{{&View}} → {{Theme}}* több mint 70 világos és sötét témát kínál (fölé víve előnézet
jelenik meg); a *{{&View}} → {{Language}}* 47 nyelvet. Mindkettő követheti a Windowst (*{{Same as Windows}}*).

**Frissítések.** Induláskor, legfeljebb naponta egyszer, a program megkérdezi a GitHubot, melyik a legújabb
Release; csak a program nevét és verzióját küldi el, személyes adatot nem. Ha a Release újabb, egy üzenet felkínálja a
*{{Download}}* (megnyitja a Release oldalát a böngészőben: semmi nem töltődik le és nem települ magától), a
*{{Skip this version}}* (arról a verzióról nem lesz több automatikus értesítés) és a *{{Later}}* lehetőséget. A
*{{&Help}} → {{Check for updates…}}* azonnal ellenőriz, és mindig közli az eredményt. A
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* alatt a *{{Check for updates at startup}}* be- vagy
kikapcsolja az automatikus ellenőrzést, a *{{Check now}}* pedig azonnal ellenőriz.

**Átköltözés másik gépre.** A *{{&Tools}} → {{Export settings…}}* mindent (előzmények, mentett keresések,
beállítások) fájlba ment; a *{{&Tools}} → {{Import settings…}}* betölti azt a másik gépen.

**Hol vannak a beállítások:** `%APPDATA%\RegexReplacePro` (Windows telepítővel), a program mellett (hordozható
verzió), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
A *{{&Tools}} → {{Open settings folder}}* megnyitja a mappát.

<a name="s15"></a>

## 15. Parancssor

Az `rdr` ugyanazt a motort használja, mint az ablak, szkriptekhez és ütemezett feladatokhoz. Az `rdr --help`
felsorolja az összes kapcsolót.

    rdr "TODO" C:\project -m "*.py;*.js"                keresés
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             regex keresés Excel-jelentéssel
    rdr "old" . -r "new"                                megmutatja, mi változna
    rdr "old" . -r "new" --apply --backup D:\copies     cserél, és megtartja az eredetiek másolatát
    rdr --saved "Név" -o report.csv                     a programban mentett keresést futtatja

**`--apply` nélkül semmi sem változik.** A parancssorból végzett cserék nem vonhatók vissza az ablakból, ezért
használja a `--backup` kapcsolót. Kilépési kódok: 0 van találat, 1 nincs találat, 2 hiba.

<a name="s16"></a>

## 16. Billentyűparancsok

| Billentyű | Művelet |
|---|---|
| Enter (a mezőkben) / Ctrl+Enter | {{Search}} |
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
| Szóköz | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Kérdések és problémák

**Egy várt fájl nincs a találatok között.** Ellenőrizze a fájlmaszkot, az *{{Exclude}}* mezőt, a *{{Subfolders}}*
beállítást és a *{{Filters}}* gombot (aktív állapotban ki van emelve). Ellenőrizze azt is, hogy a
*{{Filter results…}}* mező üres-e.

**A Word-, Excel- vagy PDF-fájlok nem változtak.** Ezekben csak keres: a program soha nem módosítja őket.

**Furcsa karakterek az előnézetben.** A fájl szokatlan kódolást használ: állítsa be a
*{{&Tools}} → {{Settings…}} → {{Encoding}}* helyen.

**„Érvénytelen kifejezés”.** Bekapcsolt *{{Regex}}* mellett az olyan karaktereknek, mint `( ) [ ] . * + ? \ |`,
különleges jelentésük van. Ha szó szerint akarja keresni őket, tegyen eléjük `\` jelet (`\.` pontot talál), vagy
kapcsolja ki a *{{Regex}}* beállítást.

**Az első keresés lassú.** Általában a víruskereső minden fájlt ellenőriz megnyitáskor. Ugyanabban a mappában a
későbbi keresések a keresési gyorsítótárnak köszönhetően sokkal gyorsabbak.

**Véletlenül lecseréltem valamit.** Nyomja meg a **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z) billentyűt, vagy vegye vissza a fájlokat a biztonsági mappából.

**Megjelent egy új verzió, de a program nem szól róla.** Ellenőrizze, hogy a *{{Check for updates at startup}}* be
van-e kapcsolva (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), vagy használja a
*{{&Help}} → {{Check for updates…}}* menüpontot. Az ellenőrzéshez internet-hozzáférés kell a github.com felé.

**Probléma vagy ötlet bejelentése:** nyisson egy [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
bejegyzést a GitHubon.

---

A RegexReplace Pro szabad szoftver (GNU GPL 3.0). Ha hasznos Önnek, [adománnyal](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6)
támogathatja a fejlesztését.
