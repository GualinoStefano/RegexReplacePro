# RegexReplace Pro: používateľská príručka

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · **Slovenčina** · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Táto príručka krok za krokom vysvetľuje, ako program používať. Tlačidlá a ponuky majú názvy, ktoré program zobrazuje
v tomto jazyku. Zoznam funkcií, súbory na stiahnutie a zostavenie zo zdrojového kódu opisuje [README](../README.md).

## Obsah

1. [Inštalácia a spustenie](#s1)
2. [Hlavné okno](#s2)
3. [Prvé hľadanie](#s3)
4. [Možnosti hľadania](#s4)
5. [Výber súborov](#s5)
6. [Čítanie výsledkov](#s6)
7. [Nahrádzanie](#s7)
8. [Vrátenie späť a záložné kópie](#s8)
9. [Regulárne výrazy](#s9)
10. [Viacnásobné nahradenie](#s10)
11. [Úprava súborov](#s11)
12. [Uložené hľadania a história](#s12)
13. [Export výsledkov](#s13)
14. [Nastavenia](#s14)
15. [Príkazový riadok](#s15)
16. [Klávesové skratky](#s16)
17. [Otázky a problémy](#s17)

---

<a name="s1"></a>

## 1. Inštalácia a spustenie

Stiahnite súbor pre svoj systém zo stránky
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, inštalátor** (`…-setup.exe`): spustite ho, zvoľte jazyk a či inštalovať len pre seba (bez hesla
  správcu), alebo pre všetkých používateľov. Môžete pridať ikonu na pracovnú plochu.
- **Windows, prenosná verzia** (`…-windows-x64.zip`): rozbaľte ju kamkoľvek, aj na USB kľúč, a spustite
  `RegexReplacePro.exe`. Nastavenia sa ukladajú do `settings.dat` vedľa programu.
- **Linux**: nastavte súboru `.AppImage` právo spúšťania (`chmod +x`) a dvakrát naň kliknite.
- **macOS**: otvorte `.dmg` a presuňte aplikáciu do *Aplikácií*. Prvýkrát kliknite pravým tlačidlom a zvoľte
  *Otvoriť*.

Vo Windows je program podpísaný osobným certifikátom, preto môže Windows hlásiť *neznámeho vydavateľa*. Ak sa
zobrazí SmartScreen, kliknite na *Ďalšie informácie → Napriek tomu spustiť*.

Jazyk programu môžete kedykoľvek zmeniť v *Zobraziť → Jazyk*.

**Hľadanie z Prieskumníka (Windows).** V *Nástroje → Nastavenia → Všeobecné* začiarknite *Ponuka Prieskumníka*.
Potom môžete kliknúť pravým tlačidlom na ľubovoľný priečinok a zvoliť *Hľadať tu pomocou RegexReplace Pro*.

**Aktualizácie.** Program vám povie, keď vyjde nová verzia: pozri [kapitola 14](#s14).

<a name="s2"></a>

## 2. Hlavné okno

![Hlavné okno](screenshots/main.png)

Zhora nadol:

| Časť | Na čo slúži |
|---|---|
| **Nájsť** | Hľadaný text alebo regulárny výraz. |
| **Nahradiť** | Náhradný text. Nechajte prázdne, ak chcete nájdené odstrániť. |
| **V priečinku** | Priečinok, v ktorom sa hľadá. Napíšte ho, vyberte tlačidlom *Prehľadávať* alebo naň presuňte priečinok z Prieskumníka. |
| **Súbory** | Masky súborov: ktoré súbory prehľadať, napr. `*.py;*.js`. Prázdne znamená všetky súbory. |
| **Vynechať** | Priečinky, ktoré sa preskočia, napr. `.git;node_modules`. |
| Tlačidlá možností | *Ignorovať veľkosť písmen*, *Celé slovo*, *Regex*, *Bodka = všetko*, *Podpriečinky*, *Archívy*, *Office*, *PDF* (pozri [kapitolu 4](#s4)). |
| **Hľadať**, **Nahradiť všetko**, **Nahradiť v začiarknutých** | Tri hlavné príkazy. |
| Zoznam výsledkov (vľavo) | Každý nájdený súbor a pod ním nájdené riadky. |
| **Filtrovať výsledky** | Pole nad zoznamom, ktoré skryje výsledky, ktoré vás nezaujímajú. |
| Náhľad (vpravo) | Vybraný súbor s číslami riadkov a zvýraznenými zhodami. |
| Stavový riadok (dole) | Priebeh, uplynutý čas, počet súborov a zhôd, tlačidlo *Zastaviť*. |

Vedľa polí sú malé tlačidlá:

- **hodiny**: posledné zadania v tomto poli;
- **hviezdička**: *Uložené hľadania* ([kapitola 12](#s12));
- **.\*?**: *Pomocník pre regex* ([kapitola 9](#s9));
- **A→B**: *Hromadné nahradenie* ([kapitola 10](#s10));
- **Filtre**: len súbory určitého dátumu alebo veľkosti ([kapitola 5](#s5)).

Čiaru medzi výsledkami a náhľadom môžete potiahnuť a zmeniť tak ich veľkosť. **F4** skryje alebo zobrazí náhľad
(*Zobraziť → Panel ukážky*).

<a name="s3"></a>

## 3. Prvé hľadanie

1. Do **Nájsť** napíšte hľadané slovo, napr. `TODO`.
2. V **V priečinku** vyberte priečinok svojho projektu.
3. Do **Súbory** napíšte `*.txt` (alebo nechajte prázdne na hľadanie vo všetkých súboroch).
4. Stlačte **Enter** alebo kliknite na **Hľadať**.

Výsledky sa zobrazujú už počas hľadania. **Esc** (alebo *Zastaviť*) ho zastaví. Kliknite na riadok vľavo a náhľad
vpravo ho ukáže v súbore; **F3** a **Shift+F3** prejdú na ďalšiu a predchádzajúcu zhodu.

*Hľadať* nikdy nič nemení: hľadať môžete koľkokrát chcete bez rizika.

<a name="s4"></a>

## 4. Možnosti hľadania

| Možnosť | Význam |
|---|---|
| **Ignorovať veľkosť písmen** | `Meno`, `meno` a `MENO` sú rovnaké. |
| **Celé slovo** | Nájde `cat`, ale nie `category`. Len pri hľadaní obyčajného textu; v regulárnom výraze použite `\b`. |
| **Regex** | *Nájsť* je regulárny výraz (syntax Pythonu) namiesto obyčajného textu. |
| **Bodka = všetko** | S *Regex* zodpovedá bodka `.` aj koncu riadka, takže zhoda môže zaberať viac riadkov. |
| **Podpriečinky** | Prehľadá aj priečinky vo vnútri zvoleného priečinka. |
| **Archívy** | Prehľadá aj `.zip`, `.tar`, `.tar.gz`, `.tgz` a `.tar.bz2` a dokáže v nich nahrádzať. |
| **Office** | Prehľadá aj dokumenty Word, Excel, PowerPoint a LibreOffice. **Len hľadanie.** |
| **PDF** | Prehľadá aj súbory PDF. **Len hľadanie.** |

Dokumenty *Office* a *PDF* sa prehľadávajú, aj keď nie sú v maske súborov, ale **nikdy sa nemenia**:
nahrádzanie ich preskočí a program na to upozorní.

<a name="s5"></a>

## 5. Výber súborov

**Masky súborov** (*Súbory*). Jeden alebo viac vzorov oddelených `;`, použitých na názov súboru:

| Maska | Prehľadávané súbory |
|---|---|
| *(prázdne)* | všetky súbory |
| `*.py` | súbory Pythonu |
| `*.html;*.css;*.js` | webové stránky, štýly a skripty |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` je jeden znak) |

**Vynechať.** Názvy priečinkov, ktoré sa preskočia, oddelené `;`, povolené sú `*` a `?`. Predvolene sa
preskakujú `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` a `.vs`.

Tlačidlo **Filtre**:

- **Zmenené za posledných (dní)**: len nedávne súbory;
- **Najmenšia veľkosť / Najväčšia veľkosť**: len súbory určitej veľkosti;
- **Preskočiť, čo vylučuje .gitignore**: pre programátorov, riadi sa súbormi `.gitignore` projektu.
- **Súbor obsahuje aj / Súbor neobsahuje**: hľadá len v súboroch, ktoré obsahujú aj iný text, alebo ho neobsahujú; v archívoch to platí pre každý súbor vnútri.

Filtre zostávajú aktívne, kým ich nevymažete (*Obnoviť*). Keď vylučujú súbory, tlačidlo *Filtre* je
zvýraznené, takže vždy viete, že sú zapnuté.

<a name="s6"></a>

## 6. Čítanie výsledkov

Každý súbor v zozname ukazuje počet zhôd; rozbaľte ho a uvidíte riadky. Súhrn nad zoznamom uvádza celkové počty.

**Náhľad** zobrazuje celý súbor s číslami riadkov, kódovaním a typom koncov riadkov a každú zhodu zvýrazní. Keď je
pole *Nahradiť* vyplnené, rámček pod náhľadom ukáže vybraný riadok pred (−) a po (+) zmene, takže výsledok
skontrolujete skôr, než sa zmení akýkoľvek súbor.

**Filtrovať výsledky** (pole nad zoznamom, **Ctrl+Shift+F**). Počas písania zostanú viditeľné len súbory a riadky,
ktoré obsahujú daný text:

- prezerá cestu k súboru a text riadkov výsledkov;
- nerozlišuje veľké a malé písmená a berie text doslova (bez regulárnych výrazov: `.py` znamená „.py“);
- keď zodpovedá názov súboru, zostanú viditeľné všetky jeho riadky;
- **×** v poli alebo vymazanie textu opäť zobrazí všetko.

Príklady: pri tisíckach výsledkov napíšte `\test\`, ak chcete vidieť len súbory v priečinkoch *test*, alebo `import`,
ak chcete vidieť len riadky obsahujúce „import“.

> **Dôležité.** Filter mení len to, **čo vidíte**. Nemení to, čo sa nahradí: *Nahradiť všetko* nahrádza vo všetkých
> nájdených súboroch a *Nahradiť v začiarknutých* vo všetkých začiarknutých súboroch, vrátane tých, ktoré filter
> skrýva. Ak chcete súbor vynechať, zrušte jeho začiarknutie a použite *Nahradiť v začiarknutých*.

**Kontextová ponuka** zoznamu: *Otvoriť v editore*, *Kopírovať riadky*, *Kopírovať cestu k súboru*, *Začiarknuť vybrané*,
*Zrušiť začiarknutie vybraných*, *Začiarknuť všetko*, *Zrušiť všetky začiarknutia*, *Rozbaliť všetko*, *Zbaliť všetko*.

**Veľmi veľké výsledky.** Vypíše sa najviac 300 riadkov na súbor a spolu 100 000 riadkov; nad tento počet sa zhody
len počítajú (súhrn to uvedie). Nahradenia a zostavy vždy zahŕňajú všetky zhody.

<a name="s7"></a>

## 7. Nahrádzanie

Existujú dva spôsoby:

- **Nahradiť všetko** (Ctrl+Shift+R): znova vyhľadá a nahradí **vo všetkých nájdených súboroch**, začiarknutých aj
  nezačiarknutých.
- **Nahradiť v začiarknutých**: nahradí len to, čo je vo výsledkoch začiarknuté. Každý súbor a každý riadok má vlastné
  začiarkavacie políčko: zrušte začiarknutie pri tom, čo má zostať bez zmeny. **Medzerník** začiarkne alebo zruší
  začiarknutie vybraných riadkov.

**Ukážka nahradenia.** Skôr ako sa čokoľvek zapíše, okno ukáže zmeny súbor po súbore. Používajú ho
*Nahradiť všetko*, *Nahradiť v začiarknutých* a *Hromadné nahradenie*; *Nahradiť všetko* najprv vyhľadáva. Pri každom
súbore vidíte každý riadok, ako vyzerá teraz (−, zhoda červenou), a ako bude vyzerať (+, náhrada zelenou). Hlavička
ukazuje cestu, číslo súboru z celkového počtu a koľko súborov je už potvrdených; okno tiež hovorí, či sa vytvoria
záložné kópie.

- **Nahradiť v tomto súbore** (Enter): potvrdí tento súbor a ukáže ďalší;
- **Preskočiť tento súbor**: ponechá tento súbor bez zmeny;
- **Nahradiť vo všetkých zostávajúcich súboroch**: potvrdí tento súbor a všetky nasledujúce;
- **Zrušiť**: nič nenahradí. Ak sú už niektoré súbory potvrdené, program sa najprv opýta: *Nahradiť* (len v
  týchto súboroch), *Nič nenahrádzať* alebo *Zrušiť* (späť k náhľadu).

Až do konca sa nič nezapisuje. Dokumenty *Office* a *PDF* sa nezobrazujú, pretože sa nikdy nemenia. Zrušte
začiarknutie *Zobraziť túto ukážku pred každým nahradením*, ak chcete náhľad vypnúť; znova ho zapnete v
*Nástroje → Nastavenia → Všeobecné → Ukážka nahradenia*. Bez náhľadu program len požiada o potvrdenie a
povie, či sa vytvoria záložné kópie.

Odporúčaný postup:

1. vyplňte *Nájsť* a *Nahradiť* a kliknite na **Hľadať**;
2. pozrite si výsledky a rámček pred/po pod náhľadom;
3. zrušte začiarknutie pri tom, čo sa nemá zmeniť;
4. kliknite na **Nahradiť všetko** alebo **Nahradiť v začiarknutých** a skontrolujte každý súbor v okne náhľadu.

Ak po hľadaní zmeníte *Nájsť* alebo možnosti, *Nahradiť v začiarknutých* vás požiada o nové hľadanie, aby nikdy
nenahradil niečo iné, než ste začiarkli. Súbor, ktorý po hľadaní zmenil iný program, zostane nedotknutý.

Súbory sa ukladajú v pôvodnom kódovaní a s pôvodnými koncami riadkov (Windows alebo Unix).

<a name="s8"></a>

## 8. Vrátenie späť a záložné kópie

- **Späť** (Ctrl+Z alebo *Hľadať → Vrátiť posledné nahradenie*) obnoví súbory zmenené posledným nahradením.
- **História nahradení** (Ctrl+Shift+Z): Tu sa uchovávajú originály súborov zmenených poslednými nahradeniami: možno ich obnoviť aj po zatvorení programu. Ak boli niektoré súbory neskôr zmenené, program vás upozorní a môžete ich nechať, ako sú. Počet uchovávaných nahradení sa nastavuje v *Nástroje → Nastavenia → Všeobecné → História nahradení*.
- **Záložné kópie**: v *Nástroje → Nastavenia → Všeobecné → Priečinok záloh* zvoľte priečinok. Každý súbor
  sa tam pred zmenou skopíruje aj so štruktúrou priečinkov. Tieto kópie zostanú aj po zatvorení programu.

Pri dôležitej práci nastavte priečinok záloh alebo používajte systém správy verzií, napríklad Git.

<a name="s9"></a>

## 9. Regulárne výrazy

Zapnite **Regex**, ak chcete používať regulárne výrazy (syntax `re` Pythonu). Niekoľko príkladov:

| Výraz | Nájde |
|---|---|
| `colou?r` | `color` a `colour` |
| `\d+` | jednu alebo viac číslic |
| `\bv\d+\.\d+` | verzie ako `v1.2`, `v10.0` |
| `^\s*#` | riadky začínajúce `#` (komentáre) |
| `\w+@\w+\.\w+` | jednoduché e-mailové adresy |
| `(\d{2})/(\d{2})/(\d{4})` | dátumy ako `31/12/2026`, s tromi skupinami |

**Nahradenie so skupinami.** V poli *Nahradiť* je `\1` **celá zhoda** a `\2`, `\3`, … sú skupiny v zátvorkách
vášho výrazu, v poradí. Príklad: ak chcete zmeniť `31/12/2026` na `2026-12-31`:

- Nájsť: `(\d{2})/(\d{2})/(\d{4})`
- Nahradiť: `\4-\3-\2`

`\n` v nahradení je nový riadok. Bez *Regex* sa náhradný text použije presne tak, ako bol napísaný.

| Nahradiť | |
|---|---|
| `\U` | odtiaľto po \E: veľké písmená |
| `\L` | odtiaľto po \E: malé písmená |
| `\E` | koniec \U alebo \L |
| `\u` | ďalšie písmeno veľké |
| `\l` | ďalšie písmeno malé |
| `\i` | počítadlo: 1, 2, 3… (v každom súbore od začiatku) |
| `\i{001}` | počítadlo s nulami na začiatku: 001, 002 |
| `\i{10,5}` | počítadlo od 10, po 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Pomocník pre regex** (**F2** alebo tlačidlo *.\*?*). Vysvetlí váš výraz po častiach, nechá vás ho vyskúšať na vlastnom
texte a ukáže výsledok nahradenia skôr, než sa zmení akýkoľvek súbor. Vľavo sú hotové vzory pre e-mailové adresy,
URL, dátumy, čísla a ďalšie.

![Pomocník pre regulárne výrazy](screenshots/regex-helper.png)

**Návod na regulárne výrazy** (**F1**, *Pomocník → Návod na regulárne výrazy*). Jedenásť krátkych lekcií, od základov po
nahrádzanie so skupinami. Každý príklad sa jedným kliknutím otvorí v pomocníkovi.

<a name="s10"></a>

## 10. Viacnásobné nahradenie

Tlačidlo **A→B** (alebo **Ctrl+M**): *Hromadné nahradenie*. Zoznam dvojíc nájsť → nahradiť, použitých spoločne v
jedinom prechode.

- Každý riadok má vlastné možnosti *Regex*, *Ignorovať veľkosť písmen* a *Celé slovo*.
- Všetky riadky pracujú s pôvodným textom, takže `A→B` a `B→A` naozaj vymenia dve slová.
- Keď dva riadky nájdu prekrývajúci sa text, vyhrá ten, ktorý začína skôr, potom dlhší.
- Riadky môžete vložiť z Excelu alebo zoznam importovať a exportovať ako CSV (*Importovať*, *Exportovať*).
- **Hľadať** ukáže, čo by sa zmenilo; **Nahradiť všetko** zoznam použije.

Príklad: preklad troch popisov na celom webe naraz:

| Nájsť | Nahradiť |
|---|---|
| `Home` | `Domov` |
| `Contact us` | `Kontakt` |
| `Search` | `Hľadať` |

<a name="s11"></a>

## 11. Úprava súborov

- **Dvojklik na riadok výsledkov**: súbor sa otvorí vo vašom editore na tomto riadku (Notepad++ naň skočí priamo).
  Editor zvolíte v *Nástroje → Nastavenia → Všeobecné → Externý editor*; bez neho sa použije predvolený
  textový editor.
- **Dvojklik v náhľade** (alebo *Upraviť tu*): otvorí sa rýchly editor s 30 riadkami okolo kliknutého riadka.
  **Ctrl+S** uloží, **Esc** zatvorí. Zachová kódovanie a konce riadkov súboru a súbor nezmení, ak ho medzitým zmenil
  iný program.

<a name="s12"></a>

## 12. Uložené hľadania a história

**Uložené hľadania** (tlačidlo s hviezdičkou, **Ctrl+S** na uloženie, **Ctrl+O** na otvorenie). Uchovávajú hľadaný
text, nahradenie, priečinok, masky, možnosti a filtre pod zvoleným názvom. Otvorenie vyplní polia bez spustenia
hľadania, takže ich môžete najprv skontrolovať.

**História.** Každé pole si pamätá posledné zadania (až 100). Kliknite na tlačidlo s hodinami a uvidíte ich, alebo
začnite písať a dostanete návrhy. V *Nástroje → História* (**Ctrl+H**) ich môžete upravovať, preusporiadať,
odstraňovať alebo vymazať.

<a name="s13"></a>

## 13. Export výsledkov

*Súbor → Exportovať výsledky* (**Ctrl+E**). Formát sa riadi zvolenou príponou:

- **Excel** (`.xlsx`): zhody zvýraznené a s filtrami, navyše hárky so súbormi, nastaveniami hľadania a prípadnými
  chybami;
- **HTML**: jediná stránka pre ľubovoľný prehliadač, s klikateľnými cestami;
- **CSV**, **JSON** alebo **text** pre iné programy.

Zostava vždy obsahuje všetky zhody, aj tie nad 300 riadkov na súbor zobrazených v zozname.

<a name="s14"></a>

## 14. Nastavenia

*Nástroje → Nastavenia* (**Ctrl+,**). Každá zmena platí okamžite.

- **Všeobecné**: *Externý editor*, *Priečinok záloh*, *História nahradení*, *Motív*, *Jazyk*, *Vyrovnávacia pamäť hľadania*,
  *Procesy hľadania*, *Ponuka Prieskumníka*, *Aktualizácie*.
- **Kódovanie**: súbory sa najprv čítajú ako UTF-8; ak to zlyhá, kódovanie sa rozpozná automaticky alebo program
  postupne skúša uprednostňované kódovania. Meňte ich len vtedy, keď niektoré súbory ukazujú nesprávne znaky.
- **História**: zoznamy predchádzajúcich zadaní každého poľa.

**Motívy a jazyky.** *Zobraziť → Motív* ponúka viac ako 70 svetlých a tmavých motívov (prejdenie myšou ukáže
náhľad); *Zobraziť → Jazyk* ponúka 47 jazykov. Oboje sa môže riadiť systémom Windows (*Rovnaký ako Windows*).

**Aktualizácie.** Pri spustení sa program najviac raz denne opýta GitHubu, ktoré vydanie (Release) je najnovšie;
posiela len názov a verziu programu, žiadne osobné údaje. Ak je Release novší, správa ponúkne *Stiahnuť* (otvorí
stránku Release v prehliadači: nič sa automaticky nesťahuje ani neinštaluje), *Preskočiť túto verziu* (pre túto
verziu už žiadne automatické upozornenia) a *Neskôr*. *Pomocník → Skontrolovať aktualizácie* skontroluje hneď a vždy
oznámi výsledok. V *Nástroje → Nastavenia → Všeobecné → Aktualizácie* zapína alebo vypína
*Kontrolovať aktualizácie pri spustení* automatickú kontrolu a *Skontrolovať teraz* skontroluje hneď.

**Prechod na iný počítač.** *Nástroje → Exportovať nastavenia* uloží všetko (históriu, uložené hľadania, možnosti)
do súboru; *Nástroje → Importovať nastavenia* ho načíta na druhom počítači.

**Kde sú nastavenia uložené:** `%APPDATA%\RegexReplacePro` (Windows s inštalátorom), vedľa programu (prenosná
verzia), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Nástroje → Otvoriť priečinok nastavení* tento priečinok otvorí.

<a name="s15"></a>

## 15. Príkazový riadok

`rdr` používa rovnaký mechanizmus ako okno, pre skripty a naplánované úlohy. `rdr --help` vypíše všetky možnosti.

    rdr "TODO" C:\project -m "*.py;*.js"                hľadanie
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             hľadanie regulárnym výrazom so zostavou Excel
    rdr "old" . -r "new"                                ukáže, čo by sa zmenilo
    rdr "old" . -r "new" --apply --backup D:\copies     nahradí a ponechá kópie originálov
    rdr --saved "Názov" -o report.csv                   spustí hľadanie uložené v programe

**Bez `--apply` sa nič nezmení.** Nahradenia z príkazového riadka nemožno v okne vrátiť späť, preto použite
`--backup`. Návratové kódy: 0 nájdené, 1 nič nenájdené, 2 chyby.

<a name="s16"></a>

## 16. Klávesové skratky

| Kláves | Akcia |
|---|---|
| Enter (v poliach) / Ctrl+Enter | Hľadať |
| Esc | Zastaviť |
| F3 / Shift+F3 | Ďalšia zhoda / Predchádzajúca zhoda |
| Ctrl+F | Pole hľadania |
| Ctrl+Shift+F | Filtrovať výsledky |
| Ctrl+Shift+R | Nahradiť všetko |
| Ctrl+Z | Vrátiť posledné nahradenie |
| Ctrl+Shift+Z | História nahradení |
| Ctrl+M | Hromadné nahradenie |
| Ctrl+S / Ctrl+O | Uložiť toto hľadanie / Uložené hľadania |
| Ctrl+E | Exportovať výsledky |
| Ctrl+H | História |
| Ctrl+, | Nastavenia |
| F1 | Návod na regulárne výrazy |
| F2 | Pomocník pre regex |
| F4 | Panel ukážky |
| Enter (Ukážka nahradenia) | Nahradiť v tomto súbore |
| Medzerník | Začiarknuť vybrané / Zrušiť začiarknutie vybraných |
| Ctrl+Q | Koniec |

<a name="s17"></a>

## 17. Otázky a problémy

**Očakávaný súbor nie je vo výsledkoch.** Skontrolujte masku súborov, pole *Vynechať*, možnosť *Podpriečinky* a
tlačidlo *Filtre* (zvýraznené, keď je aktívne). Skontrolujte tiež, či je *Filtrovať výsledky* prázdne.

**Súbory Word, Excel alebo PDF sa nezmenili.** Tie sa len prehľadávajú: program ich nikdy nemení.

**Čudné znaky v náhľade.** Súbor používa nezvyčajné kódovanie: nastavte ho v
*Nástroje → Nastavenia → Kódovanie*.

**„Neplatný výraz“.** So zapnutým *Regex* majú znaky ako `( ) [ ] . * + ? \ |` osobitný význam. Ak ich chcete
hľadať doslova, dajte pred ne `\` (`\.` nájde bodku) alebo vypnite *Regex*.

**Prvé hľadanie je pomalé.** Zvyčajne antivírus kontroluje každý súbor pri otvorení. Ďalšie hľadania v tom istom
priečinku sú vďaka vyrovnávacej pamäti hľadania oveľa rýchlejšie.

**Omylom som niečo nahradil.** Stlačte **Ctrl+Z** (*História nahradení*: Ctrl+Shift+Z) alebo vezmite súbory z priečinka záloh.

**Vyšla nová verzia, ale program to neoznámil.** Skontrolujte, či je zapnuté *Kontrolovať aktualizácie pri spustení*
(*Nástroje → Nastavenia → Všeobecné → Aktualizácie*), alebo použite *Pomocník → Skontrolovať aktualizácie*.
Kontrola potrebuje prístup na internet k github.com.

**Nahlásenie problému alebo nápadu:** otvorte [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) na
GitHube.

---

RegexReplace Pro je slobodný softvér (GNU GPL 3.0). Ak je pre vás užitočný, môžete jeho vývoj podporiť
[darom](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
