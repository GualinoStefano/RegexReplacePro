# RegexReplace Pro: používateľská príručka

{{LANGUAGES}}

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

Jazyk programu môžete kedykoľvek zmeniť v *{{&View}} → {{Language}}*.

**Hľadanie z Prieskumníka (Windows).** V *{{&Tools}} → {{Settings…}} → {{General}}* začiarknite *{{Explorer menu}}*.
Potom môžete kliknúť pravým tlačidlom na ľubovoľný priečinok a zvoliť *{{Search here with RegexReplace Pro}}*.

**Aktualizácie.** Program vám povie, keď vyjde nová verzia: pozri [kapitola 14](#s14).

<a name="s2"></a>

## 2. Hlavné okno

![Hlavné okno](screenshots/main.png)

Zhora nadol:

| Časť | Na čo slúži |
|---|---|
| **{{Find}}** | Hľadaný text alebo regulárny výraz. |
| **{{Replace}}** | Náhradný text. Nechajte prázdne, ak chcete nájdené odstrániť. |
| **{{In folder}}** | Priečinok, v ktorom sa hľadá. Napíšte ho, vyberte tlačidlom *{{Browse…}}* alebo naň presuňte priečinok z Prieskumníka. |
| **{{Files}}** | Masky súborov: ktoré súbory prehľadať, napr. `*.py;*.js`. Prázdne znamená všetky súbory. |
| **{{Exclude}}** | Priečinky, ktoré sa preskočia, napr. `.git;node_modules`. |
| Tlačidlá možností | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (pozri [kapitolu 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Tri hlavné príkazy. |
| Zoznam výsledkov (vľavo) | Každý nájdený súbor a pod ním nájdené riadky. |
| **{{Filter results…}}** | Pole nad zoznamom, ktoré skryje výsledky, ktoré vás nezaujímajú. |
| Náhľad (vpravo) | Vybraný súbor s číslami riadkov a zvýraznenými zhodami. |
| Stavový riadok (dole) | Priebeh, uplynutý čas, počet súborov a zhôd, tlačidlo *{{Stop}}*. |

Vedľa polí sú malé tlačidlá:

- **hodiny**: posledné zadania v tomto poli;
- **hviezdička**: *{{Saved searches}}* ([kapitola 12](#s12));
- **.\*?**: *{{Regex helper}}* ([kapitola 9](#s9));
- **A→B**: *{{Multiple replace}}* ([kapitola 10](#s10));
- **{{Filters}}**: len súbory určitého dátumu alebo veľkosti ([kapitola 5](#s5)).

Čiaru medzi výsledkami a náhľadom môžete potiahnuť a zmeniť tak ich veľkosť. **F4** skryje alebo zobrazí náhľad
(*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Prvé hľadanie

1. Do **{{Find}}** napíšte hľadané slovo, napr. `TODO`.
2. V **{{In folder}}** vyberte priečinok svojho projektu.
3. Do **{{Files}}** napíšte `*.txt` (alebo nechajte prázdne na hľadanie vo všetkých súboroch).
4. Stlačte **Enter** alebo kliknite na **{{Search}}**.

Výsledky sa zobrazujú už počas hľadania. **Esc** (alebo *{{Stop}}*) ho zastaví. Kliknite na riadok vľavo a náhľad
vpravo ho ukáže v súbore; **F3** a **Shift+F3** prejdú na ďalšiu a predchádzajúcu zhodu.

*{{Search}}* nikdy nič nemení: hľadať môžete koľkokrát chcete bez rizika.

<a name="s4"></a>

## 4. Možnosti hľadania

| Možnosť | Význam |
|---|---|
| **{{Ignore case}}** | `Meno`, `meno` a `MENO` sú rovnaké. |
| **{{Whole word}}** | Nájde `cat`, ale nie `category`. Len pri hľadaní obyčajného textu; v regulárnom výraze použite `\b`. |
| **{{Regex}}** | *{{Find}}* je regulárny výraz (syntax Pythonu) namiesto obyčajného textu. |
| **{{Dot all}}** | S *{{Regex}}* zodpovedá bodka `.` aj koncu riadka, takže zhoda môže zaberať viac riadkov. |
| **{{Subfolders}}** | Prehľadá aj priečinky vo vnútri zvoleného priečinka. |
| **{{Archives}}** | Prehľadá aj `.zip`, `.tar`, `.tar.gz`, `.tgz` a `.tar.bz2` a dokáže v nich nahrádzať. |
| **{{Office}}** | Prehľadá aj dokumenty Word, Excel, PowerPoint a LibreOffice. **Len hľadanie.** |
| **{{PDF}}** | Prehľadá aj súbory PDF. **Len hľadanie.** |

Dokumenty *{{Office}}* a *{{PDF}}* sa prehľadávajú, aj keď nie sú v maske súborov, ale **nikdy sa nemenia**:
nahrádzanie ich preskočí a program na to upozorní.

<a name="s5"></a>

## 5. Výber súborov

**Masky súborov** (*{{Files}}*). Jeden alebo viac vzorov oddelených `;`, použitých na názov súboru:

| Maska | Prehľadávané súbory |
|---|---|
| *(prázdne)* | všetky súbory |
| `*.py` | súbory Pythonu |
| `*.html;*.css;*.js` | webové stránky, štýly a skripty |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` je jeden znak) |

**{{Exclude}}.** Názvy priečinkov, ktoré sa preskočia, oddelené `;`, povolené sú `*` a `?`. Predvolene sa
preskakujú `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` a `.vs`.

Tlačidlo **{{Filters}}**:

- **{{Modified in the last (days)}}**: len nedávne súbory;
- **{{Size at least}} / {{Size at most}}**: len súbory určitej veľkosti;
- **{{Skip what .gitignore excludes}}**: pre programátorov, riadi sa súbormi `.gitignore` projektu.
- **{{File also contains}} / {{File does not contain}}**: hľadá len v súboroch, ktoré obsahujú aj iný text, alebo ho neobsahujú; v archívoch to platí pre každý súbor vnútri.

Filtre zostávajú aktívne, kým ich nevymažete (*{{Reset}}*). Keď vylučujú súbory, tlačidlo *{{Filters}}* je
zvýraznené, takže vždy viete, že sú zapnuté.

<a name="s6"></a>

## 6. Čítanie výsledkov

Každý súbor v zozname ukazuje počet zhôd; rozbaľte ho a uvidíte riadky. Súhrn nad zoznamom uvádza celkové počty.

**Náhľad** zobrazuje celý súbor s číslami riadkov, kódovaním a typom koncov riadkov a každú zhodu zvýrazní. Keď je
pole *{{Replace}}* vyplnené, rámček pod náhľadom ukáže vybraný riadok pred (−) a po (+) zmene, takže výsledok
skontrolujete skôr, než sa zmení akýkoľvek súbor.

**{{Filter results…}}** (pole nad zoznamom, **Ctrl+Shift+F**). Počas písania zostanú viditeľné len súbory a riadky,
ktoré obsahujú daný text:

- prezerá cestu k súboru a text riadkov výsledkov;
- nerozlišuje veľké a malé písmená a berie text doslova (bez regulárnych výrazov: `.py` znamená „.py“);
- keď zodpovedá názov súboru, zostanú viditeľné všetky jeho riadky;
- **×** v poli alebo vymazanie textu opäť zobrazí všetko.

Príklady: pri tisíckach výsledkov napíšte `\test\`, ak chcete vidieť len súbory v priečinkoch *test*, alebo `import`,
ak chcete vidieť len riadky obsahujúce „import“.

> **Dôležité.** Filter mení len to, **čo vidíte**. Nemení to, čo sa nahradí: *{{Replace all}}* nahrádza vo všetkých
> nájdených súboroch a *{{Replace in checked}}* vo všetkých začiarknutých súboroch, vrátane tých, ktoré filter
> skrýva. Ak chcete súbor vynechať, zrušte jeho začiarknutie a použite *{{Replace in checked}}*.

**Kontextová ponuka** zoznamu: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Veľmi veľké výsledky.** Vypíše sa najviac 300 riadkov na súbor a spolu 100 000 riadkov; nad tento počet sa zhody
len počítajú (súhrn to uvedie). Nahradenia a zostavy vždy zahŕňajú všetky zhody.

<a name="s7"></a>

## 7. Nahrádzanie

Existujú dva spôsoby:

- **{{Replace all}}** (Ctrl+Shift+R): znova vyhľadá a nahradí **vo všetkých nájdených súboroch**, začiarknutých aj
  nezačiarknutých.
- **{{Replace in checked}}**: nahradí len to, čo je vo výsledkoch začiarknuté. Každý súbor a každý riadok má vlastné
  začiarkavacie políčko: zrušte začiarknutie pri tom, čo má zostať bez zmeny. **Medzerník** začiarkne alebo zruší
  začiarknutie vybraných riadkov.

**{{Replace preview}}.** Skôr ako sa čokoľvek zapíše, okno ukáže zmeny súbor po súbore. Používajú ho
*{{Replace all}}*, *{{Replace in checked}}* a *{{Multiple replace}}*; *{{Replace all}}* najprv vyhľadáva. Pri každom
súbore vidíte každý riadok, ako vyzerá teraz (−, zhoda červenou), a ako bude vyzerať (+, náhrada zelenou). Hlavička
ukazuje cestu, číslo súboru z celkového počtu a koľko súborov je už potvrdených; okno tiež hovorí, či sa vytvoria
záložné kópie.

- **{{Replace in this file}}** (Enter): potvrdí tento súbor a ukáže ďalší;
- **{{Skip this file}}**: ponechá tento súbor bez zmeny;
- **{{Replace in all remaining files}}**: potvrdí tento súbor a všetky nasledujúce;
- **{{Cancel}}**: nič nenahradí. Ak sú už niektoré súbory potvrdené, program sa najprv opýta: *{{Replace}}* (len v
  týchto súboroch), *{{Replace nothing}}* alebo *{{Cancel}}* (späť k náhľadu).

Až do konca sa nič nezapisuje. Dokumenty *{{Office}}* a *{{PDF}}* sa nezobrazujú, pretože sa nikdy nemenia. Zrušte
začiarknutie *{{Show this preview before every replace}}*, ak chcete náhľad vypnúť; znova ho zapnete v
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Bez náhľadu program len požiada o potvrdenie a
povie, či sa vytvoria záložné kópie.

Odporúčaný postup:

1. vyplňte *{{Find}}* a *{{Replace}}* a kliknite na **{{Search}}**;
2. pozrite si výsledky a rámček pred/po pod náhľadom;
3. zrušte začiarknutie pri tom, čo sa nemá zmeniť;
4. kliknite na **{{Replace all}}** alebo **{{Replace in checked}}** a skontrolujte každý súbor v okne náhľadu.

Ak po hľadaní zmeníte *{{Find}}* alebo možnosti, *{{Replace in checked}}* vás požiada o nové hľadanie, aby nikdy
nenahradil niečo iné, než ste začiarkli. Súbor, ktorý po hľadaní zmenil iný program, zostane nedotknutý.

Súbory sa ukladajú v pôvodnom kódovaní a s pôvodnými koncami riadkov (Windows alebo Unix).

<a name="s8"></a>

## 8. Vrátenie späť a záložné kópie

- **Späť** (Ctrl+Z alebo *{{&Search}} → {{&Undo last replace}}*) obnoví súbory zmenené posledným nahradením.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Ak boli niektoré súbory neskôr zmenené, program vás upozorní a môžete ich nechať, ako sú. Počet uchovávaných nahradení sa nastavuje v *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Záložné kópie**: v *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* zvoľte priečinok. Každý súbor
  sa tam pred zmenou skopíruje aj so štruktúrou priečinkov. Tieto kópie zostanú aj po zatvorení programu.

Pri dôležitej práci nastavte priečinok záloh alebo používajte systém správy verzií, napríklad Git.

<a name="s9"></a>

## 9. Regulárne výrazy

Zapnite **{{Regex}}**, ak chcete používať regulárne výrazy (syntax `re` Pythonu). Niekoľko príkladov:

| Výraz | Nájde |
|---|---|
| `colou?r` | `color` a `colour` |
| `\d+` | jednu alebo viac číslic |
| `\bv\d+\.\d+` | verzie ako `v1.2`, `v10.0` |
| `^\s*#` | riadky začínajúce `#` (komentáre) |
| `\w+@\w+\.\w+` | jednoduché e-mailové adresy |
| `(\d{2})/(\d{2})/(\d{4})` | dátumy ako `31/12/2026`, s tromi skupinami |

**Nahradenie so skupinami.** V poli *{{Replace}}* je `\1` **celá zhoda** a `\2`, `\3`, … sú skupiny v zátvorkách
vášho výrazu, v poradí. Príklad: ak chcete zmeniť `31/12/2026` na `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` v nahradení je nový riadok. Bez *{{Regex}}* sa náhradný text použije presne tak, ako bol napísaný.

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

**{{Regex helper}}** (**F2** alebo tlačidlo *.\*?*). Vysvetlí váš výraz po častiach, nechá vás ho vyskúšať na vlastnom
texte a ukáže výsledok nahradenia skôr, než sa zmení akýkoľvek súbor. Vľavo sú hotové vzory pre e-mailové adresy,
URL, dátumy, čísla a ďalšie.

![Pomocník pre regulárne výrazy](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Jedenásť krátkych lekcií, od základov po
nahrádzanie so skupinami. Každý príklad sa jedným kliknutím otvorí v pomocníkovi.

<a name="s10"></a>

## 10. Viacnásobné nahradenie

Tlačidlo **A→B** (alebo **Ctrl+M**): *{{Multiple replace}}*. Zoznam dvojíc nájsť → nahradiť, použitých spoločne v
jedinom prechode.

- Každý riadok má vlastné možnosti *{{Regex}}*, *{{Ignore case}}* a *{{Whole word}}*.
- Všetky riadky pracujú s pôvodným textom, takže `A→B` a `B→A` naozaj vymenia dve slová.
- Keď dva riadky nájdu prekrývajúci sa text, vyhrá ten, ktorý začína skôr, potom dlhší.
- Riadky môžete vložiť z Excelu alebo zoznam importovať a exportovať ako CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** ukáže, čo by sa zmenilo; **{{Replace all}}** zoznam použije.

Príklad: preklad troch popisov na celom webe naraz:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Domov` |
| `Contact us` | `Kontakt` |
| `Search` | `Hľadať` |

<a name="s11"></a>

## 11. Úprava súborov

- **Dvojklik na riadok výsledkov**: súbor sa otvorí vo vašom editore na tomto riadku (Notepad++ naň skočí priamo).
  Editor zvolíte v *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; bez neho sa použije predvolený
  textový editor.
- **Dvojklik v náhľade** (alebo *{{Edit here}}*): otvorí sa rýchly editor s 30 riadkami okolo kliknutého riadka.
  **Ctrl+S** uloží, **Esc** zatvorí. Zachová kódovanie a konce riadkov súboru a súbor nezmení, ak ho medzitým zmenil
  iný program.

<a name="s12"></a>

## 12. Uložené hľadania a história

**{{Saved searches}}** (tlačidlo s hviezdičkou, **Ctrl+S** na uloženie, **Ctrl+O** na otvorenie). Uchovávajú hľadaný
text, nahradenie, priečinok, masky, možnosti a filtre pod zvoleným názvom. Otvorenie vyplní polia bez spustenia
hľadania, takže ich môžete najprv skontrolovať.

**{{History}}.** Každé pole si pamätá posledné zadania (až 100). Kliknite na tlačidlo s hodinami a uvidíte ich, alebo
začnite písať a dostanete návrhy. V *{{&Tools}} → {{History…}}* (**Ctrl+H**) ich môžete upravovať, preusporiadať,
odstraňovať alebo vymazať.

<a name="s13"></a>

## 13. Export výsledkov

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Formát sa riadi zvolenou príponou:

- **Excel** (`.xlsx`): zhody zvýraznené a s filtrami, navyše hárky so súbormi, nastaveniami hľadania a prípadnými
  chybami;
- **HTML**: jediná stránka pre ľubovoľný prehliadač, s klikateľnými cestami;
- **CSV**, **JSON** alebo **text** pre iné programy.

Zostava vždy obsahuje všetky zhody, aj tie nad 300 riadkov na súbor zobrazených v zozname.

<a name="s14"></a>

## 14. Nastavenia

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Každá zmena platí okamžite.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: súbory sa najprv čítajú ako UTF-8; ak to zlyhá, kódovanie sa rozpozná automaticky alebo program
  postupne skúša uprednostňované kódovania. Meňte ich len vtedy, keď niektoré súbory ukazujú nesprávne znaky.
- **{{History}}**: zoznamy predchádzajúcich zadaní každého poľa.

**Motívy a jazyky.** *{{&View}} → {{Theme}}* ponúka viac ako 70 svetlých a tmavých motívov (prejdenie myšou ukáže
náhľad); *{{&View}} → {{Language}}* ponúka 47 jazykov. Oboje sa môže riadiť systémom Windows (*{{Same as Windows}}*).

**Aktualizácie.** Pri spustení sa program najviac raz denne opýta GitHubu, ktoré vydanie (Release) je najnovšie;
posiela len názov a verziu programu, žiadne osobné údaje. Ak je Release novší, správa ponúkne *{{Download}}* (otvorí
stránku Release v prehliadači: nič sa automaticky nesťahuje ani neinštaluje), *{{Skip this version}}* (pre túto
verziu už žiadne automatické upozornenia) a *{{Later}}*. *{{&Help}} → {{Check for updates…}}* skontroluje hneď a vždy
oznámi výsledok. V *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* zapína alebo vypína
*{{Check for updates at startup}}* automatickú kontrolu a *{{Check now}}* skontroluje hneď.

**Prechod na iný počítač.** *{{&Tools}} → {{Export settings…}}* uloží všetko (históriu, uložené hľadania, možnosti)
do súboru; *{{&Tools}} → {{Import settings…}}* ho načíta na druhom počítači.

**Kde sú nastavenia uložené:** `%APPDATA%\RegexReplacePro` (Windows s inštalátorom), vedľa programu (prenosná
verzia), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* tento priečinok otvorí.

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
| Enter (v poliach) / Ctrl+Enter | {{Search}} |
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
| Medzerník | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Otázky a problémy

**Očakávaný súbor nie je vo výsledkoch.** Skontrolujte masku súborov, pole *{{Exclude}}*, možnosť *{{Subfolders}}* a
tlačidlo *{{Filters}}* (zvýraznené, keď je aktívne). Skontrolujte tiež, či je *{{Filter results…}}* prázdne.

**Súbory Word, Excel alebo PDF sa nezmenili.** Tie sa len prehľadávajú: program ich nikdy nemení.

**Čudné znaky v náhľade.** Súbor používa nezvyčajné kódovanie: nastavte ho v
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**„Neplatný výraz“.** So zapnutým *{{Regex}}* majú znaky ako `( ) [ ] . * + ? \ |` osobitný význam. Ak ich chcete
hľadať doslova, dajte pred ne `\` (`\.` nájde bodku) alebo vypnite *{{Regex}}*.

**Prvé hľadanie je pomalé.** Zvyčajne antivírus kontroluje každý súbor pri otvorení. Ďalšie hľadania v tom istom
priečinku sú vďaka vyrovnávacej pamäti hľadania oveľa rýchlejšie.

**Omylom som niečo nahradil.** Stlačte **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z) alebo vezmite súbory z priečinka záloh.

**Vyšla nová verzia, ale program to neoznámil.** Skontrolujte, či je zapnuté *{{Check for updates at startup}}*
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), alebo použite *{{&Help}} → {{Check for updates…}}*.
Kontrola potrebuje prístup na internet k github.com.

**Nahlásenie problému alebo nápadu:** otvorte [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) na
GitHube.

---

RegexReplace Pro je slobodný softvér (GNU GPL 3.0). Ak je pre vás užitočný, môžete jeho vývoj podporiť
[darom](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
