# RegexReplace Pro: uživatelská příručka

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · **Čeština** · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Tato příručka krok za krokem vysvětluje, jak program používat. Tlačítka a nabídky mají názvy, které program
zobrazuje v tomto jazyce. Seznam funkcí, soubory ke stažení a sestavení ze zdrojového kódu popisuje
[README](../README.md).

## Obsah

1. [Instalace a spuštění](#s1)
2. [Hlavní okno](#s2)
3. [První hledání](#s3)
4. [Možnosti hledání](#s4)
5. [Výběr souborů](#s5)
6. [Čtení výsledků](#s6)
7. [Nahrazování](#s7)
8. [Vrácení zpět a záložní kopie](#s8)
9. [Regulární výrazy](#s9)
10. [Vícenásobné nahrazení](#s10)
11. [Úpravy souborů](#s11)
12. [Uložená hledání a historie](#s12)
13. [Export výsledků](#s13)
14. [Nastavení](#s14)
15. [Příkazový řádek](#s15)
16. [Klávesové zkratky](#s16)
17. [Otázky a problémy](#s17)

---

<a name="s1"></a>

## 1. Instalace a spuštění

Stáhněte soubor pro svůj systém ze stránky
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, instalátor** (`…-setup.exe`): spusťte ho, zvolte jazyk a zda instalovat jen pro sebe (bez hesla
  správce), nebo pro všechny uživatele. Můžete přidat ikonu na plochu.
- **Windows, přenosná verze** (`…-windows-x64.zip`): rozbalte ji kamkoli, i na USB disk, a spusťte
  `RegexReplacePro.exe`. Nastavení se ukládá do `settings.dat` vedle programu.
- **Linux**: nastavte souboru `.AppImage` právo spouštění (`chmod +x`) a poklepejte na něj.
- **macOS**: otevřete `.dmg` a přetáhněte aplikaci do *Aplikací*. Poprvé klikněte pravým tlačítkem a zvolte
  *Otevřít*.

Ve Windows je program podepsán osobním certifikátem, takže Windows může hlásit *neznámého vydavatele*. Pokud se
objeví SmartScreen, klikněte na *Další informace → Přesto spustit*.

Jazyk programu lze kdykoli změnit v *Zobrazit → Jazyk*.

**Hledání z Průzkumníka souborů (Windows).** V *Nástroje → Nastavení → Obecné* zaškrtněte
*Nabídka Průzkumníka*. Pak můžete kliknout pravým tlačítkem na libovolnou složku a zvolit
*Hledat zde pomocí RegexReplace Pro*.

**Aktualizace.** Program vám řekne, když vyjde nová verze: viz [kapitola 14](#s14).

<a name="s2"></a>

## 2. Hlavní okno

![Hlavní okno](screenshots/main.png)

Shora dolů:

| Část | K čemu slouží |
|---|---|
| **Najít** | Hledaný text nebo regulární výraz. |
| **Nahradit** | Náhradní text. Nechte prázdné, chcete-li nalezené smazat. |
| **Ve složce** | Složka, ve které se hledá. Napište ji, vyberte tlačítkem *Procházet* nebo na pole přetáhněte složku z Průzkumníka. |
| **Soubory** | Masky souborů: které soubory prohledat, např. `*.py;*.js`. Prázdné znamená všechny soubory. |
| **Vynechat** | Složky, které se přeskočí, např. `.git;node_modules`. |
| Tlačítka možností | *Ignorovat velikost písmen*, *Celé slovo*, *Regex*, *Tečka = vše*, *Podsložky*, *Archivy*, *Office*, *PDF* (viz [kapitola 4](#s4)). |
| **Hledat**, **Nahradit vše**, **Nahradit v zaškrtnutých** | Tři hlavní příkazy. |
| Seznam výsledků (vlevo) | Každý nalezený soubor a pod ním nalezené řádky. |
| **Filtrovat výsledky** | Pole nad seznamem, které skryje výsledky, jež vás nezajímají. |
| Náhled (vpravo) | Vybraný soubor s čísly řádků a zvýrazněnými shodami. |
| Stavový řádek (dole) | Průběh, uplynulý čas, počet souborů a shod, tlačítko *Zastavit*. |

Vedle polí jsou malá tlačítka:

- **hodiny**: poslední zadání v tomto poli;
- **hvězdička**: *Uložená hledání* ([kapitola 12](#s12));
- **.\*?**: *Pomocník pro regex* ([kapitola 9](#s9));
- **A→B**: *Hromadné nahrazení* ([kapitola 10](#s10));
- **Filtry**: jen soubory určitého data nebo velikosti ([kapitola 5](#s5)).

Čáru mezi výsledky a náhledem lze přetáhnout a změnit tak jejich velikost. **F4** skryje nebo zobrazí náhled
(*Zobrazit → Panel náhledu*).

<a name="s3"></a>

## 3. První hledání

1. Do **Najít** napište hledané slovo, např. `TODO`.
2. V **Ve složce** vyberte složku svého projektu.
3. Do **Soubory** napište `*.txt` (nebo nechte prázdné pro hledání ve všech souborech).
4. Stiskněte **Enter** nebo klikněte na **Hledat**.

Výsledky se objevují už během hledání. **Esc** (nebo *Zastavit*) ho zastaví. Klikněte na řádek vlevo a náhled vpravo
ho ukáže v souboru; **F3** a **Shift+F3** přejdou na další a předchozí shodu.

*Hledat* nikdy nic nemění: hledat můžete kolikrát chcete bez rizika.

<a name="s4"></a>

## 4. Možnosti hledání

| Možnost | Význam |
|---|---|
| **Ignorovat velikost písmen** | `Jméno`, `jméno` a `JMÉNO` jsou stejné. |
| **Celé slovo** | Najde `cat`, ale ne `category`. Jen při hledání prostého textu; v regulárním výrazu použijte `\b`. |
| **Regex** | *Najít* je regulární výraz (syntaxe Pythonu) místo prostého textu. |
| **Tečka = vše** | S *Regex* odpovídá tečka `.` i konci řádku, takže shoda může zabírat více řádků. |
| **Podsložky** | Prohledá i složky uvnitř zvolené složky. |
| **Archivy** | Prohledá i `.zip`, `.tar`, `.tar.gz`, `.tgz` a `.tar.bz2` a umí v nich nahrazovat. |
| **Office** | Prohledá i dokumenty Word, Excel, PowerPoint a LibreOffice. **Jen hledání.** |
| **PDF** | Prohledá i soubory PDF. **Jen hledání.** |

Dokumenty *Office* a *PDF* se prohledávají, i když nejsou v masce souborů, ale **nikdy se nemění**:
nahrazování je přeskočí a program na to upozorní.

<a name="s5"></a>

## 5. Výběr souborů

**Masky souborů** (*Soubory*). Jeden nebo více vzorů oddělených `;`, uplatněných na název souboru:

| Maska | Prohledávané soubory |
|---|---|
| *(prázdné)* | všechny soubory |
| `*.py` | soubory Pythonu |
| `*.html;*.css;*.js` | webové stránky, styly a skripty |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` je jeden znak) |

**Vynechat.** Názvy složek, které se přeskočí, oddělené `;`, povoleny jsou `*` a `?`. Ve výchozím stavu se
přeskakují `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` a `.vs`.

Tlačítko **Filtry**:

- **Změněné za posledních (dní)**: jen nedávné soubory;
- **Nejmenší velikost / Největší velikost**: jen soubory určité velikosti;
- **Přeskočit, co vylučuje .gitignore**: pro programátory, řídí se soubory `.gitignore` projektu.
- **Soubor obsahuje také / Soubor neobsahuje**: hledá jen v souborech, které obsahují také jiný text, nebo ho neobsahují; v archivech to platí pro každý soubor uvnitř.

Filtry zůstávají aktivní, dokud je nevymažete (*Obnovit*). Když vylučují soubory, je tlačítko *Filtry*
zvýrazněné, takže vždy víte, že jsou zapnuté.

<a name="s6"></a>

## 6. Čtení výsledků

Každý soubor v seznamu ukazuje počet shod; rozbalte ho a uvidíte řádky. Souhrn nad seznamem uvádí celkové počty.

**Náhled** zobrazuje celý soubor s čísly řádků, kódováním a typem konců řádků a každou shodu zvýrazní. Když je pole
*Nahradit* vyplněné, rámeček pod náhledem ukáže vybraný řádek před (−) a po (+) změně, takže výsledek zkontrolujete
dřív, než se změní jakýkoli soubor.

**Filtrovat výsledky** (pole nad seznamem, **Ctrl+Shift+F**). Během psaní zůstanou viditelné jen soubory a řádky,
které obsahují daný text:

- prohlíží cestu k souboru a text řádků výsledků;
- nerozlišuje velká a malá písmena a bere text doslova (bez regulárních výrazů: `.py` znamená „.py“);
- když odpovídá název souboru, zůstanou viditelné všechny jeho řádky;
- **×** v poli nebo smazání textu opět zobrazí vše.

Příklady: při tisících výsledků napište `\test\`, chcete-li vidět jen soubory ve složkách *test*, nebo `import`, chcete-li
vidět jen řádky obsahující „import“.

> **Důležité.** Filtr mění jen to, **co vidíte**. Nemění to, co se nahradí: *Nahradit vše* nahrazuje ve všech
> nalezených souborech a *Nahradit v zaškrtnutých* ve všech zaškrtnutých souborech, včetně těch, které filtr skrývá.
> Chcete-li soubor vynechat, zrušte jeho zaškrtnutí a použijte *Nahradit v zaškrtnutých*.

**Místní nabídka** seznamu: *Otevřít v editoru*, *Kopírovat řádky*, *Kopírovat cestu k souboru*, *Zaškrtnout vybrané*,
*Zrušit zaškrtnutí vybraných*, *Zaškrtnout vše*, *Zrušit všechna zaškrtnutí*, *Rozbalit vše*, *Sbalit vše*.

**Velmi velké výsledky.** Vypíše se nejvýše 300 řádků na soubor a celkem 100 000 řádků; nad tento počet se shody jen
počítají (souhrn to uvede). Nahrazení a sestavy vždy zahrnují všechny shody.

<a name="s7"></a>

## 7. Nahrazování

Existují dva způsoby:

- **Nahradit vše** (Ctrl+Shift+R): znovu vyhledá a nahradí **ve všech nalezených souborech**, zaškrtnutých i
  nezaškrtnutých.
- **Nahradit v zaškrtnutých**: nahradí jen to, co je ve výsledcích zaškrtnuté. Každý soubor a každý řádek má vlastní
  zaškrtávací políčko: zrušte zaškrtnutí u toho, co má zůstat beze změny. **Mezerník** zaškrtne nebo zruší
  zaškrtnutí vybraných řádků.

**Náhled nahrazení.** Než se cokoli zapíše, okno ukáže změny soubor po souboru. Používají ho
*Nahradit vše*, *Nahradit v zaškrtnutých* a *Hromadné nahrazení*; *Nahradit vše* nejprve vyhledává. U každého
souboru vidíte každý řádek, jak vypadá teď (−, shoda červeně), a jak bude vypadat (+, náhrada zeleně). Záhlaví
ukazuje cestu, číslo souboru z celkového počtu a kolik souborů už je potvrzeno; okno také říká, zda se vytvoří
záložní kopie.

- **Nahradit v tomto souboru** (Enter): potvrdí tento soubor a ukáže další;
- **Přeskočit tento soubor**: ponechá tento soubor beze změny;
- **Nahradit ve všech zbývajících souborech**: potvrdí tento soubor a všechny následující;
- **Zrušit**: nic nenahradí. Pokud už jsou některé soubory potvrzeny, program se nejprve zeptá: *Nahradit* (jen
  v těchto souborech), *Nic nenahrazovat* nebo *Zrušit* (zpět k náhledu).

Až do konce se nic nezapisuje. Dokumenty *Office* a *PDF* se nezobrazují, protože se nikdy nemění. Zrušte
zaškrtnutí *Zobrazit tento náhled před každým nahrazením*, pokud chcete náhled vypnout; znovu ho zapnete v
*Nástroje → Nastavení → Obecné → Náhled nahrazení*. Bez náhledu program jen požádá o potvrzení a řekne,
zda se vytvoří záložní kopie.

Doporučený postup:

1. vyplňte *Najít* a *Nahradit* a klikněte na **Hledat**;
2. prohlédněte si výsledky a rámeček před/po pod náhledem;
3. zrušte zaškrtnutí u toho, co se nemá změnit;
4. klikněte na **Nahradit vše** nebo **Nahradit v zaškrtnutých** a zkontrolujte každý soubor v okně náhledu.

Pokud po hledání změníte *Najít* nebo možnosti, *Nahradit v zaškrtnutých* vás požádá o nové hledání, aby nikdy
nenahradil něco jiného, než co jste zaškrtli. Soubor, který po hledání změnil jiný program, zůstane nedotčený.

Soubory se ukládají v původním kódování a s původními konci řádků (Windows nebo Unix).

<a name="s8"></a>

## 8. Vrácení zpět a záložní kopie

- **Zpět** (Ctrl+Z nebo *Hledat → Vrátit poslední nahrazení*) obnoví soubory změněné posledním nahrazením.
- **Historie nahrazení** (Ctrl+Shift+Z): Zde se uchovávají originály souborů změněných posledními nahrazeními: lze je obnovit i po zavření programu. Pokud byly některé soubory později změněny, program vás upozorní a můžete je nechat, jak jsou. Počet uchovávaných nahrazení se nastavuje v *Nástroje → Nastavení → Obecné → Historie nahrazení*.
- **Záložní kopie**: v *Nástroje → Nastavení → Obecné → Složka záloh* zvolte složku. Každý soubor se
  tam před změnou zkopíruje i se strukturou složek. Tyto kopie zůstanou i po zavření programu.

Pro důležitou práci nastavte složku záloh nebo používejte systém správy verzí, například Git.

<a name="s9"></a>

## 9. Regulární výrazy

Zapněte **Regex**, chcete-li používat regulární výrazy (syntaxe `re` Pythonu). Několik příkladů:

| Výraz | Najde |
|---|---|
| `colou?r` | `color` a `colour` |
| `\d+` | jednu nebo více číslic |
| `\bv\d+\.\d+` | verze jako `v1.2`, `v10.0` |
| `^\s*#` | řádky začínající `#` (komentáře) |
| `\w+@\w+\.\w+` | jednoduché e-mailové adresy |
| `(\d{2})/(\d{2})/(\d{4})` | data jako `31/12/2026`, se třemi skupinami |

**Nahrazení se skupinami.** V poli *Nahradit* je `\1` **celá shoda** a `\2`, `\3`, … jsou skupiny v závorkách
vašeho výrazu, popořadě. Příklad: chcete-li změnit `31/12/2026` na `2026-12-31`:

- Najít: `(\d{2})/(\d{2})/(\d{4})`
- Nahradit: `\4-\3-\2`

`\n` v nahrazení je nový řádek. Bez *Regex* se náhradní text použije přesně tak, jak byl napsán.

| Nahradit | |
|---|---|
| `\U` | odtud po \E: velká písmena |
| `\L` | odtud po \E: malá písmena |
| `\E` | konec \U nebo \L |
| `\u` | další písmeno velké |
| `\l` | další písmeno malé |
| `\i` | počítadlo: 1, 2, 3… (v každém souboru od začátku) |
| `\i{001}` | počítadlo s nulami na začátku: 001, 002 |
| `\i{10,5}` | počítadlo od 10, po 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Pomocník pro regex** (**F2** nebo tlačítko *.\*?*). Vysvětlí váš výraz po částech, nechá vás ho vyzkoušet na vlastním
textu a ukáže výsledek nahrazení dřív, než se změní jakýkoli soubor. Vlevo jsou hotové vzory pro e-mailové adresy,
URL, data, čísla a další.

![Pomocník pro regulární výrazy](screenshots/regex-helper.png)

**Návod k regulárním výrazům** (**F1**, *Nápověda → Návod k regulárním výrazům*). Jedenáct krátkých lekcí, od základů po nahrazování
se skupinami. Každý příklad se jedním kliknutím otevře v pomocníkovi.

<a name="s10"></a>

## 10. Vícenásobné nahrazení

Tlačítko **A→B** (nebo **Ctrl+M**): *Hromadné nahrazení*. Seznam dvojic najít → nahradit, použitých společně v
jediném průchodu.

- Každý řádek má vlastní možnosti *Regex*, *Ignorovat velikost písmen* a *Celé slovo*.
- Všechny řádky pracují s původním textem, takže `A→B` a `B→A` opravdu prohodí dvě slova.
- Když dva řádky najdou překrývající se text, vyhraje ten, který začíná dřív, potom delší.
- Řádky můžete vložit z Excelu nebo seznam importovat a exportovat jako CSV (*Importovat*, *Exportovat*).
- **Hledat** ukáže, co by se změnilo; **Nahradit vše** seznam použije.

Příklad: překlad tří popisků na celém webu najednou:

| Najít | Nahradit |
|---|---|
| `Home` | `Domů` |
| `Contact us` | `Kontakt` |
| `Search` | `Hledat` |

<a name="s11"></a>

## 11. Úpravy souborů

- **Poklepání na řádek výsledků**: soubor se otevře ve vašem editoru na tomto řádku (Notepad++ na něj skočí rovnou).
  Editor zvolíte v *Nástroje → Nastavení → Obecné → Externí editor*; bez něj se použije výchozí
  textový editor.
- **Poklepání v náhledu** (nebo *Upravit zde*): otevře se rychlý editor s 30 řádky kolem kliknutého řádku.
  **Ctrl+S** uloží, **Esc** zavře. Zachová kódování a konce řádků souboru a soubor nezmění, pokud ho mezitím změnil
  jiný program.

<a name="s12"></a>

## 12. Uložená hledání a historie

**Uložená hledání** (tlačítko s hvězdičkou, **Ctrl+S** pro uložení, **Ctrl+O** pro otevření). Uchovávají hledaný
text, nahrazení, složku, masky, možnosti a filtry pod zvoleným názvem. Otevření vyplní pole bez spuštění hledání,
takže je můžete nejprve zkontrolovat.

**Historie.** Každé pole si pamatuje poslední zadání (až 100). Klikněte na tlačítko s hodinami a uvidíte je, nebo
začněte psát a dostanete návrhy. V *Nástroje → Historie* (**Ctrl+H**) je můžete upravovat, přeřazovat,
odebírat nebo vymazat.

<a name="s13"></a>

## 13. Export výsledků

*Soubor → Exportovat výsledky* (**Ctrl+E**). Formát se řídí zvolenou příponou:

- **Excel** (`.xlsx`): shody zvýrazněné a s filtry, navíc listy se soubory, nastavením hledání a případnými chybami;
- **HTML**: jediná stránka pro libovolný prohlížeč, s klikacími cestami;
- **CSV**, **JSON** nebo **text** pro jiné programy.

Sestava vždy obsahuje všechny shody, i ty nad 300 řádků na soubor zobrazených v seznamu.

<a name="s14"></a>

## 14. Nastavení

*Nástroje → Nastavení* (**Ctrl+,**). Každá změna platí okamžitě.

- **Obecné**: *Externí editor*, *Složka záloh*, *Historie nahrazení*, *Motiv*, *Jazyk*, *Mezipaměť hledání*,
  *Procesy hledání*, *Nabídka Průzkumníka*, *Aktualizace*.
- **Kódování**: soubory se nejprve čtou jako UTF-8; pokud to selže, kódování se rozpozná automaticky, nebo
  program postupně zkouší upřednostňovaná kódování. Měňte je jen tehdy, když některé soubory ukazují špatné znaky.
- **Historie**: seznamy dřívějších zadání každého pole.

**Motivy a jazyky.** *Zobrazit → Motiv* nabízí přes 70 světlých a tmavých motivů (najetí myší ukáže náhled);
*Zobrazit → Jazyk* nabízí 47 jazyků. Obojí se může řídit systémem Windows (*Stejný jako Windows*).

**Aktualizace.** Při spuštění se program nejvýše jednou denně zeptá GitHubu, které vydání (Release) je nejnovější;
posílá jen název a verzi programu, žádné osobní údaje. Je-li Release novější, zpráva nabídne *Stáhnout* (otevře
stránku Release v prohlížeči: nic se automaticky nestahuje ani neinstaluje), *Přeskočit tuto verzi* (pro tuto verzi
už žádná automatická upozornění) a *Později*. *Nápověda → Zkontrolovat aktualizace* zkontroluje hned a vždy oznámí
výsledek. V *Nástroje → Nastavení → Obecné → Aktualizace* zapíná nebo vypíná
*Kontrolovat aktualizace při spuštění* automatickou kontrolu a *Zkontrolovat nyní* zkontroluje hned.

**Přechod na jiný počítač.** *Nástroje → Exportovat nastavení* uloží vše (historii, uložená hledání, možnosti) do
souboru; *Nástroje → Importovat nastavení* ho načte na druhém počítači.

**Kde je nastavení uloženo:** `%APPDATA%\RegexReplacePro` (Windows s instalátorem), vedle programu (přenosná verze),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Nástroje → Otevřít složku nastavení* tuto složku otevře.

<a name="s15"></a>

## 15. Příkazový řádek

`rdr` používá stejný mechanismus jako okno, pro skripty a plánované úlohy. `rdr --help` vypíše všechny možnosti.

    rdr "TODO" C:\project -m "*.py;*.js"                hledání
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             hledání regulárním výrazem se sestavou Excel
    rdr "old" . -r "new"                                ukáže, co by se změnilo
    rdr "old" . -r "new" --apply --backup D:\copies     nahradí a ponechá kopie originálů
    rdr --saved "Název" -o report.csv                   spustí hledání uložené v programu

**Bez `--apply` se nic nezmění.** Nahrazení z příkazového řádku nelze v okně vrátit zpět, proto použijte `--backup`.
Návratové kódy: 0 nalezeno, 1 nic nenalezeno, 2 chyby.

<a name="s16"></a>

## 16. Klávesové zkratky

| Klávesa | Akce |
|---|---|
| Enter (v polích) / Ctrl+Enter | Hledat |
| Esc | Zastavit |
| F3 / Shift+F3 | Další shoda / Předchozí shoda |
| Ctrl+F | Pole hledání |
| Ctrl+Shift+F | Filtrovat výsledky |
| Ctrl+Shift+R | Nahradit vše |
| Ctrl+Z | Vrátit poslední nahrazení |
| Ctrl+Shift+Z | Historie nahrazení |
| Ctrl+M | Hromadné nahrazení |
| Ctrl+S / Ctrl+O | Uložit toto hledání / Uložená hledání |
| Ctrl+E | Exportovat výsledky |
| Ctrl+H | Historie |
| Ctrl+, | Nastavení |
| F1 | Návod k regulárním výrazům |
| F2 | Pomocník pro regex |
| F4 | Panel náhledu |
| Enter (Náhled nahrazení) | Nahradit v tomto souboru |
| Mezerník | Zaškrtnout vybrané / Zrušit zaškrtnutí vybraných |
| Ctrl+Q | Konec |

<a name="s17"></a>

## 17. Otázky a problémy

**Očekávaný soubor není ve výsledcích.** Zkontrolujte masku souborů, pole *Vynechat*, možnost *Podsložky* a
tlačítko *Filtry* (zvýrazněné, když je aktivní). Zkontrolujte také, že *Filtrovat výsledky* je prázdné.

**Soubory Word, Excel nebo PDF se nezměnily.** Ty se jen prohledávají: program je nikdy nemění.

**Divné znaky v náhledu.** Soubor používá neobvyklé kódování: nastavte ho v
*Nástroje → Nastavení → Kódování*.

**„Neplatný výraz“.** Se zapnutým *Regex* mají znaky jako `( ) [ ] . * + ? \ |` zvláštní význam. Chcete-li je
hledat doslova, dejte před ně `\` (`\.` najde tečku) nebo vypněte *Regex*.

**První hledání je pomalé.** Obvykle antivirus kontroluje každý soubor při otevření. Další hledání ve stejné složce
jsou díky mezipaměti hledání mnohem rychlejší.

**Omylem jsem něco nahradil.** Stiskněte **Ctrl+Z** (*Historie nahrazení*: Ctrl+Shift+Z), nebo vezměte soubory ze složky záloh.

**Vyšla nová verze, ale program to neoznámil.** Zkontrolujte, zda je zapnuto *Kontrolovat aktualizace při spuštění*
(*Nástroje → Nastavení → Obecné → Aktualizace*), nebo použijte *Nápověda → Zkontrolovat aktualizace*.
Kontrola potřebuje přístup k internetu na github.com.

**Nahlášení problému nebo nápadu:** otevřete [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) na
GitHubu.

---

RegexReplace Pro je svobodný software (GNU GPL 3.0). Pokud je vám užitečný, můžete jeho vývoj podpořit
[darem](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
