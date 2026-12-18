# RegexReplace Pro: felhasználói kézikönyv

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · **Magyar** · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

A program nyelve bármikor módosítható: *Nézet → Nyelv*.

**Keresés a Fájlkezelőből (Windows).** A *Eszközök → Beállítások → Általános* helyen jelölje be a
*Intéző menü* lehetőséget. Ezután bármelyik mappára jobb gombbal kattintva választhatja a
*Keresés itt a RegexReplace Prorel* parancsot.

**Frissítések.** A program szól, ha új verzió jelenik meg: lásd a [14. fejezetet](#s14).

<a name="s2"></a>

## 2. A főablak

![Főablak](screenshots/main.png)

Fentről lefelé:

| Rész | Mire való |
|---|---|
| **Keresett szöveg** | A keresett szöveg vagy reguláris kifejezés. |
| **Csere erre** | A csereszöveg. Hagyja üresen, ha a találatot törölni szeretné. |
| **Mappa** | A mappa, amelyben keres. Írja be, válassza ki a *Tallózás* gombbal, vagy húzzon rá egy mappát a Fájlkezelőből. |
| **Fájlok** | Fájlmaszkok: mely fájlokban keres, például `*.py;*.js`. Üresen az összes fájlt jelenti. |
| **Kizárás** | Kihagyandó mappák, például `.git;node_modules`. |
| Beállítási gombok | *Kis-/nagybetű mindegy*, *Teljes szó*, *Regex*, *Pont = minden*, *Almappák*, *Archívumok*, *Office*, *PDF* (lásd a [4. fejezetet](#s4)). |
| **Keresés**, **Összes cseréje**, **Csere a kijelöltekben** | A három fő parancs. |
| Találati lista (bal oldalt) | Minden megtalált fájl, alatta a megtalált sorokkal. |
| **Eredmények szűrése** | A lista fölötti mező, amely elrejti a nem érdekes találatokat. |
| Előnézet (jobb oldalt) | A kijelölt fájl sorszámokkal és kiemelt találatokkal. |
| Állapotsor (lent) | Előrehaladás, eltelt idő, fájlok és találatok száma, *Leállítás* gomb. |

A mezők mellett kis gombok vannak:

- **óra**: az adott mezőbe legutóbb beírt értékek;
- **csillag**: *Mentett keresések* ([12. fejezet](#s12));
- **.\*?**: *Regex-segéd* ([9. fejezet](#s9));
- **A→B**: *Többszörös csere* ([10. fejezet](#s10));
- **Szűrők**: csak adott dátumú vagy méretű fájlok ([5. fejezet](#s5)).

A találatok és az előnézet közötti vonal húzásával átméretezheti őket. Az **F4** elrejti vagy megjeleníti az
előnézetet (*Nézet → Előnézeti panel*).

<a name="s3"></a>

## 3. Az első keresés

1. A **Keresett szöveg** mezőbe írja be a keresett szót, például `TODO`.
2. Az **Mappa** mezőben válassza ki a projektje mappáját.
3. A **Fájlok** mezőbe írja be: `*.txt` (vagy hagyja üresen, hogy minden fájlban keressen).
4. Nyomja meg az **Enter** billentyűt, vagy kattintson a **Keresés** gombra.

A találatok már keresés közben megjelennek. Az **Esc** (vagy a *Leállítás*) leállítja. Kattintson bal oldalt egy sorra,
és a jobb oldali előnézet megmutatja a fájlban; az **F3** és a **Shift+F3** a következő és az előző találatra ugrik.

A *Keresés* soha nem módosít semmit: kockázat nélkül kereshet, ahányszor csak akar.

<a name="s4"></a>

## 4. Keresési beállítások

| Beállítás | Jelentés |
|---|---|
| **Kis-/nagybetű mindegy** | A `Név`, `név` és `NÉV` egyformának számít. |
| **Teljes szó** | Megtalálja a `cat` szót, de a `category` szót nem. Csak egyszerű szöveges keresésnél; reguláris kifejezésben használja a `\b` jelet. |
| **Regex** | A *Keresett szöveg* mező reguláris kifejezés (Python-szintaxis), nem egyszerű szöveg. |
| **Pont = minden** | *Regex* mellett a pont `.` a sortörésre is illeszkedik, így egy találat több soron is átnyúlhat. |
| **Almappák** | A kiválasztott mappán belüli mappákban is keres. |
| **Archívumok** | A `.zip`, `.tar`, `.tar.gz`, `.tgz` és `.tar.bz2` fájlokban is keres, és bennük is tud cserélni. |
| **Office** | Word-, Excel-, PowerPoint- és LibreOffice-dokumentumokban is keres. **Csak keresés.** |
| **PDF** | PDF-fájlokban is keres. **Csak keresés.** |

Az *Office* és *PDF* dokumentumokban akkor is keres, ha nincsenek a fájlmaszkban, de **soha nem módosítja
őket**: a csere kihagyja őket, és a program ezt jelzi.

<a name="s5"></a>

## 5. A fájlok kiválasztása

**Fájlmaszkok** (*Fájlok*). Egy vagy több minta `;` jellel elválasztva, a fájl nevére alkalmazva:

| Maszk | Átkeresett fájlok |
|---|---|
| *(üres)* | minden fájl |
| `*.py` | Python-fájlok |
| `*.html;*.css;*.js` | weboldalak, stílusok és szkriptek |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (a `?` egy karakter) |

**Kizárás.** A kihagyandó mappák neve `;` jellel elválasztva, a `*` és a `?` megengedett. Alapértelmezés szerint
kimarad a `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` és `.vs`.

A **Szűrők** gomb:

- **Módosítva az utóbbi (napokban)**: csak az újabb fájlok;
- **Legkisebb méret / Legnagyobb méret**: csak adott méretű fájlok;
- **A .gitignore által kizártak kihagyása**: programozóknak, követi a projekt `.gitignore` fájljait.
- **A fájl ezt is tartalmazza / A fájl ezt nem tartalmazza**: csak azokban a fájlokban keres, amelyek egy másik szöveget is tartalmaznak, vagy nem tartalmazzák azt; archívumokban ez minden benne lévő fájlra érvényes.

A szűrők addig aktívak, amíg nem törli őket (*Visszaállítás*). Amíg fájlokat zárnak ki, a *Szűrők* gomb ki van emelve,
így mindig tudja, hogy be vannak kapcsolva.

<a name="s6"></a>

## 6. Az eredmények olvasása

A lista minden fájlja mutatja, hány találata van; nyissa le a sorok megtekintéséhez. A lista fölötti összegzés
megadja a végösszegeket.

**Az előnézet** az egész fájlt mutatja sorszámokkal, a kódolással és a sorvégek típusával, minden találat ki van
emelve. Ha a *Csere erre* mező ki van töltve, az előnézet alatti keret a kijelölt sort a változtatás előtt (−) és után
(+) mutatja, így ellenőrizheti az eredményt, mielőtt bármelyik fájlhoz hozzányúlna.

**Eredmények szűrése** (a lista fölötti mező, **Ctrl+Shift+F**). Gépelés közben csak azok a fájlok és sorok maradnak
láthatók, amelyek tartalmazzák a szöveget:

- a fájl elérési útját és a találati sorok szövegét nézi;
- nem különbözteti meg a kis- és nagybetűket, és szó szerint veszi a szöveget (nincs regex: a `.py` jelentése ".py");
- ha egy fájl neve egyezik, annak minden sora látható marad;
- a mezőben lévő **×**, vagy a szöveg törlése, ismét mindent megjelenít.

Példák: több ezer találatnál írja be a `\test\` szöveget, hogy csak a *test* mappák fájljait lássa, vagy az `import`
szót, hogy csak az "import" szót tartalmazó sorokat lássa.

> **Fontos.** A szűrő csak azt változtatja meg, **amit lát**. Azt nem, hogy mi lesz lecserélve: a *Összes cseréje*
> minden megtalált fájlban cserél, a *Csere a kijelöltekben* pedig minden bejelölt fájlban, a szűrő által elrejtettekben
> is. Ha egy fájlt ki akar hagyni, vegye ki a jelölését, és használja a *Csere a kijelöltekben* parancsot.

A lista **helyi menüje**: *Megnyitás szerkesztőben*, *Sorok másolása*, *Fájl elérési útjának másolása*, *Kiválasztottak bejelölése*,
*Kiválasztottak jelölésének törlése*, *Összes bejelölése*, *Összes jelölés törlése*, *Összes kibontása*, *Összes összecsukása*.

**Nagyon nagy eredmények.** Fájlonként legfeljebb 300 sor és összesen 100 000 sor jelenik meg; ezen felül a
találatokat csak megszámolja (az összegzés jelzi). A cserék és a jelentések mindig minden találatot tartalmaznak.

<a name="s7"></a>

## 7. Csere

Két mód van:

- **Összes cseréje** (Ctrl+Shift+R): újra keres, és **minden megtalált fájlban** cserél, akár be van jelölve, akár
  nem.
- **Csere a kijelöltekben**: csak azt cseréli, ami a találatok között be van jelölve. Minden fájlnak és minden sornak
  saját jelölőnégyzete van: vegye ki a jelölést abból, aminek változatlannak kell maradnia. A **Szóköz** bejelöli vagy
  kiveszi a jelölést a kijelölt sorokból.

**A csere előnézete.** Mielőtt bármi kiírásra kerülne, egy ablak fájlonként mutatja a változásokat. Ezt használja a
*Összes cseréje*, a *Csere a kijelöltekben* és a *Többszörös csere*; a *Összes cseréje* előbb keres. Minden
fájlnál látja az egyes sorokat úgy, ahogy most vannak (−, a találat pirossal), és úgy, ahogy lesznek (+, a csere
zölddel). A fejléc mutatja az elérési utat, a fájl sorszámát az összesből és azt, hány fájl van már jóváhagyva; az
ablak azt is jelzi, készülnek-e biztonsági másolatok.

- **Csere ebben a fájlban** (Enter): jóváhagyja ezt a fájlt, és megmutatja a következőt;
- **Fájl kihagyása**: ezt a fájlt változatlanul hagyja;
- **Csere az összes hátralévő fájlban**: jóváhagyja ezt a fájlt és az összes következőt;
- **Mégse**: semmit nem cserél. Ha már vannak jóváhagyott fájlok, a program előbb megkérdezi: *Csere erre* (csak
  azokban a fájlokban), *Semmit se cseréljen* vagy *Mégse* (vissza az előnézethez).

A végéig semmi nem kerül kiírásra. Az *Office*- és *PDF*-dokumentumok nem jelennek meg, mert soha nem
módosulnak. Az előnézet kikapcsolásához vegye ki a pipát a *Az előnézet megjelenítése minden csere előtt* elől; újra
bekapcsolni a *Eszközök → Beállítások → Általános → A csere előnézete* alatt lehet. Előnézet nélkül a program
csak megerősítést kér, és jelzi, készülnek-e biztonsági másolatok.

Ajánlott munkamenet:

1. töltse ki a *Keresett szöveg* és a *Csere erre* mezőt, és kattintson a **Keresés** gombra;
2. nézze át a találatokat és az előnézet alatti előtte/utána keretet;
3. vegye ki a jelölést abból, aminek nem szabad változnia;
4. kattintson a **Összes cseréje** vagy a **Csere a kijelöltekben** gombra, és ellenőrizzen minden fájlt az előnézeti ablakban.

Ha a keresés után módosítja a *Keresett szöveg* mezőt vagy a beállításokat, a *Csere a kijelöltekben* új keresést kér, hogy
soha ne cseréljen mást, mint amit bejelölt. A keresés után másik program által módosított fájlhoz nem nyúl.

A fájlokat az eredeti kódolásukban és az eredeti sorvégekkel menti (Windows vagy Unix).

<a name="s8"></a>

## 8. Visszavonás és biztonsági másolatok

- **Visszavonás** (Ctrl+Z vagy *Keresés → Utolsó csere visszavonása*): visszaállítja az utolsó csere által módosított
  fájlokat.
- **Cserék előzményei** (Ctrl+Shift+Z): Itt őrzi a program a legutóbbi cserék által módosított fájlok eredetijét: a program bezárása után is visszaállíthatók. Ha egyes fájlok később módosultak, a program figyelmeztet, és változatlanul hagyhatja őket. A megőrzött cserék száma itt állítható be: *Eszközök → Beállítások → Általános → Cserék előzményei*.
- **Biztonsági másolatok**: a *Eszközök → Beállítások → Általános → Biztonsági mentések mappája* helyen válasszon egy
  mappát. Minden fájl módosítás előtt odakerül, a mappaszerkezettel együtt. Ezek a másolatok a program bezárása után
  is megmaradnak.

Fontos munkához állítson be biztonsági mappát, vagy használjon verziókezelő rendszert, például a Gitet.

<a name="s9"></a>

## 9. Reguláris kifejezések

Kapcsolja be a **Regex** beállítást a reguláris kifejezések használatához (a Python `re` szintaxisa). Néhány
példa:

| Kifejezés | Mit talál |
|---|---|
| `colou?r` | `color` és `colour` |
| `\d+` | egy vagy több számjegy |
| `\bv\d+\.\d+` | verziók, például `v1.2`, `v10.0` |
| `^\s*#` | `#` jellel kezdődő sorok (megjegyzések) |
| `\w+@\w+\.\w+` | egyszerű e-mail-címek |
| `(\d{2})/(\d{2})/(\d{4})` | dátumok, például `31/12/2026`, három csoporttal |

**Csere csoportokkal.** A *Csere erre* mezőben a `\1` a **teljes találat**, a `\2`, `\3`, … pedig a kifejezés
zárójeles csoportjai sorrendben. Példa: a `31/12/2026` átalakítása `2026-12-31` formára:

- Keresett szöveg: `(\d{2})/(\d{2})/(\d{4})`
- Csere erre: `\4-\3-\2`

A cserében a `\n` sortörést jelent. *Regex* nélkül a csereszöveget pontosan úgy használja, ahogy beírta.

| Csere erre | |
|---|---|
| `\U` | innen \E-ig: nagybetűk |
| `\L` | innen \E-ig: kisbetűk |
| `\E` | \U vagy \L vége |
| `\u` | a következő betű nagy |
| `\l` | a következő betű kicsi |
| `\i` | számláló: 1, 2, 3… (minden fájlban újraindul) |
| `\i{001}` | számláló vezető nullákkal: 001, 002 |
| `\i{10,5}` | számláló 10-től, ötösével |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex-segéd** (**F2** vagy a *.\*?* gomb). Részenként elmagyarázza a kifejezést, kipróbálhatja a saját
szövegén, és megmutatja a csere eredményét, mielőtt bármelyik fájlhoz hozzányúlna. Bal oldalt kész minták vannak
e-mail-címekhez, URL-ekhez, dátumokhoz, számokhoz és máshoz.

![Regex segéd](screenshots/regex-helper.png)

**Reguláris kifejezések oktatóanyag** (**F1**, *Súgó → Reguláris kifejezések oktatóanyag*). Tizenegy rövid lecke, az alapoktól a csoportos
cserékig. Minden példa egy kattintással megnyílik a segédben.

<a name="s10"></a>

## 10. Többszörös csere

Az **A→B** gomb (vagy **Ctrl+M**): *Többszörös csere*. Keresés → csere párok listája, amelyeket együtt, egyetlen
menetben alkalmaz.

- Minden sornak saját *Regex*, *Kis-/nagybetű mindegy* és *Teljes szó* beállítása van.
- Minden sor az eredeti szövegen dolgozik, így az `A→B` és a `B→A` valóban felcserél két szót.
- Ha két sor átfedő szöveget talál, az nyer, amelyik előbb kezdődik, utána a hosszabb.
- Beilleszthet sorokat az Excelből, vagy importálhatja és exportálhatja a listát CSV-ként (*Importálás*,
  *Exportálás*).
- A **Keresés** megmutatja, mi változna; a **Összes cseréje** alkalmazza a listát.

Példa: három felirat lefordítása egy egész webhelyen egyszerre:

| Keresett szöveg | Csere erre |
|---|---|
| `Home` | `Kezdőlap` |
| `Contact us` | `Kapcsolat` |
| `Search` | `Keresés` |

<a name="s11"></a>

## 11. Fájlok szerkesztése

- **Dupla kattintás egy találati sorra**: a fájl a szerkesztőjében nyílik meg azon a soron (a Notepad++ egyenesen oda
  ugrik). A szerkesztőt a *Eszközök → Beállítások → Általános → Külső szerkesztő* helyen választhatja ki;
  ennek hiányában az alapértelmezett szövegszerkesztő nyílik meg.
- **Dupla kattintás az előnézetben** (vagy *Szerkesztés itt*): gyorsszerkesztő nyílik a kattintott sor körüli 30 sorral.
  A **Ctrl+S** ment, az **Esc** bezár. Megtartja a fájl kódolását és sorvégeit, és nem nyúl a fájlhoz, ha közben egy
  másik program módosította.

<a name="s12"></a>

## 12. Mentett keresések és előzmények

**Mentett keresések** (csillag gomb, **Ctrl+S** a mentéshez, **Ctrl+O** a megnyitáshoz). A keresett szöveget, a
cserét, a mappát, a maszkokat, a beállításokat és a szűrőket egy választott név alatt őrzik meg. Megnyitáskor kitölti a
mezőket, de nem indítja el a keresést, így előbb ellenőrizheti őket.

**Előzmények.** Minden mező megjegyzi a legutóbbi értékeket (legfeljebb 100-at). Kattintson az óra gombra a
megtekintésükhöz, vagy kezdjen el gépelni a javaslatokért. A *Eszközök → Előzmények* (**Ctrl+H**) helyen
szerkesztheti, átrendezheti, eltávolíthatja vagy törölheti őket.

<a name="s13"></a>

## 13. Az eredmények exportálása

*Fájl → Eredmények exportálása* (**Ctrl+E**). A formátumot a választott kiterjesztés határozza meg:

- **Excel** (`.xlsx`): kiemelt találatok szűrőkkel, valamint munkalapok a fájlokkal, a keresési beállításokkal és az
  esetleges hibákkal;
- **HTML**: egyetlen oldal bármely böngészőhöz, kattintható elérési utakkal;
- **CSV**, **JSON** vagy **szöveg** más programokhoz.

A jelentés mindig minden találatot tartalmaz, a listában fájlonként megjelenő 300 soron felülieket is.

<a name="s14"></a>

## 14. Beállítások

*Eszközök → Beállítások* (**Ctrl+,**). Minden változtatás azonnal érvényes.

- **Általános**: *Külső szerkesztő*, *Biztonsági mentések mappája*, *Cserék előzményei*, *Téma*, *Nyelv*, *Keresési gyorsítótár*,
  *Keresési folyamatok*, *Intéző menü*, *Frissítések*.
- **Kódolás**: a fájlokat először UTF-8-ként olvassa; ha ez nem sikerül, automatikusan felismeri a kódolást, vagy
  sorban kipróbálja az előnyben részesített kódolásokat. Csak akkor módosítsa ezeket, ha egyes fájlok hibás
  karaktereket mutatnak.
- **Előzmények**: az egyes mezők korábbi értékeinek listái.

**Témák és nyelvek.** A *Nézet → Téma* több mint 70 világos és sötét témát kínál (fölé víve előnézet
jelenik meg); a *Nézet → Nyelv* 47 nyelvet. Mindkettő követheti a Windowst (*Mint a Windowsban*).

**Frissítések.** Induláskor, legfeljebb naponta egyszer, a program megkérdezi a GitHubot, melyik a legújabb
Release; csak a program nevét és verzióját küldi el, személyes adatot nem. Ha a Release újabb, egy üzenet felkínálja a
*Letöltés* (megnyitja a Release oldalát a böngészőben: semmi nem töltődik le és nem települ magától), a
*Verzió kihagyása* (arról a verzióról nem lesz több automatikus értesítés) és a *Később* lehetőséget. A
*Súgó → Frissítések keresése* azonnal ellenőriz, és mindig közli az eredményt. A
*Eszközök → Beállítások → Általános → Frissítések* alatt a *Frissítések keresése indításkor* be- vagy
kikapcsolja az automatikus ellenőrzést, a *Keresés most* pedig azonnal ellenőriz.

**Átköltözés másik gépre.** A *Eszközök → Beállítások exportálása* mindent (előzmények, mentett keresések,
beállítások) fájlba ment; a *Eszközök → Beállítások importálása* betölti azt a másik gépen.

**Hol vannak a beállítások:** `%APPDATA%\RegexReplacePro` (Windows telepítővel), a program mellett (hordozható
verzió), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
A *Eszközök → A beállítások mappájának megnyitása* megnyitja a mappát.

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
| Enter (a mezőkben) / Ctrl+Enter | Keresés |
| Esc | Leállítás |
| F3 / Shift+F3 | Következő találat / Előző találat |
| Ctrl+F | Keresőmező |
| Ctrl+Shift+F | Eredmények szűrése |
| Ctrl+Shift+R | Összes cseréje |
| Ctrl+Z | Utolsó csere visszavonása |
| Ctrl+Shift+Z | Cserék előzményei |
| Ctrl+M | Többszörös csere |
| Ctrl+S / Ctrl+O | Keresés mentése / Mentett keresések |
| Ctrl+E | Eredmények exportálása |
| Ctrl+H | Előzmények |
| Ctrl+, | Beállítások |
| F1 | Reguláris kifejezések oktatóanyag |
| F2 | Regex-segéd |
| F4 | Előnézeti panel |
| Enter (A csere előnézete) | Csere ebben a fájlban |
| Szóköz | Kiválasztottak bejelölése / Kiválasztottak jelölésének törlése |
| Ctrl+Q | Kilépés |

<a name="s17"></a>

## 17. Kérdések és problémák

**Egy várt fájl nincs a találatok között.** Ellenőrizze a fájlmaszkot, az *Kizárás* mezőt, a *Almappák*
beállítást és a *Szűrők* gombot (aktív állapotban ki van emelve). Ellenőrizze azt is, hogy a
*Eredmények szűrése* mező üres-e.

**A Word-, Excel- vagy PDF-fájlok nem változtak.** Ezekben csak keres: a program soha nem módosítja őket.

**Furcsa karakterek az előnézetben.** A fájl szokatlan kódolást használ: állítsa be a
*Eszközök → Beállítások → Kódolás* helyen.

**„Érvénytelen kifejezés”.** Bekapcsolt *Regex* mellett az olyan karaktereknek, mint `( ) [ ] . * + ? \ |`,
különleges jelentésük van. Ha szó szerint akarja keresni őket, tegyen eléjük `\` jelet (`\.` pontot talál), vagy
kapcsolja ki a *Regex* beállítást.

**Az első keresés lassú.** Általában a víruskereső minden fájlt ellenőriz megnyitáskor. Ugyanabban a mappában a
későbbi keresések a keresési gyorsítótárnak köszönhetően sokkal gyorsabbak.

**Véletlenül lecseréltem valamit.** Nyomja meg a **Ctrl+Z** (*Cserék előzményei*: Ctrl+Shift+Z) billentyűt, vagy vegye vissza a fájlokat a biztonsági mappából.

**Megjelent egy új verzió, de a program nem szól róla.** Ellenőrizze, hogy a *Frissítések keresése indításkor* be
van-e kapcsolva (*Eszközök → Beállítások → Általános → Frissítések*), vagy használja a
*Súgó → Frissítések keresése* menüpontot. Az ellenőrzéshez internet-hozzáférés kell a github.com felé.

**Probléma vagy ötlet bejelentése:** nyisson egy [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
bejegyzést a GitHubon.

---

A RegexReplace Pro szabad szoftver (GNU GPL 3.0). Ha hasznos Önnek, [adománnyal](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6)
támogathatja a fejlesztését.
