# RegexReplace Pro: uživatelská příručka

{{LANGUAGES}}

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

Jazyk programu lze kdykoli změnit v *{{&View}} → {{Language}}*.

**Hledání z Průzkumníka souborů (Windows).** V *{{&Tools}} → {{Settings…}} → {{General}}* zaškrtněte
*{{Explorer menu}}*. Pak můžete kliknout pravým tlačítkem na libovolnou složku a zvolit
*{{Search here with RegexReplace Pro}}*.

**Aktualizace.** Program vám řekne, když vyjde nová verze: viz [kapitola 14](#s14).

<a name="s2"></a>

## 2. Hlavní okno

![Hlavní okno](screenshots/main.png)

Shora dolů:

| Část | K čemu slouží |
|---|---|
| **{{Find}}** | Hledaný text nebo regulární výraz. |
| **{{Replace}}** | Náhradní text. Nechte prázdné, chcete-li nalezené smazat. |
| **{{In folder}}** | Složka, ve které se hledá. Napište ji, vyberte tlačítkem *{{Browse…}}* nebo na pole přetáhněte složku z Průzkumníka. |
| **{{Files}}** | Masky souborů: které soubory prohledat, např. `*.py;*.js`. Prázdné znamená všechny soubory. |
| **{{Exclude}}** | Složky, které se přeskočí, např. `.git;node_modules`. |
| Tlačítka možností | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (viz [kapitola 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Tři hlavní příkazy. |
| Seznam výsledků (vlevo) | Každý nalezený soubor a pod ním nalezené řádky. |
| **{{Filter results…}}** | Pole nad seznamem, které skryje výsledky, jež vás nezajímají. |
| Náhled (vpravo) | Vybraný soubor s čísly řádků a zvýrazněnými shodami. |
| Stavový řádek (dole) | Průběh, uplynulý čas, počet souborů a shod, tlačítko *{{Stop}}*. |

Vedle polí jsou malá tlačítka:

- **hodiny**: poslední zadání v tomto poli;
- **hvězdička**: *{{Saved searches}}* ([kapitola 12](#s12));
- **.\*?**: *{{Regex helper}}* ([kapitola 9](#s9));
- **A→B**: *{{Multiple replace}}* ([kapitola 10](#s10));
- **{{Filters}}**: jen soubory určitého data nebo velikosti ([kapitola 5](#s5)).

Čáru mezi výsledky a náhledem lze přetáhnout a změnit tak jejich velikost. **F4** skryje nebo zobrazí náhled
(*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. První hledání

1. Do **{{Find}}** napište hledané slovo, např. `TODO`.
2. V **{{In folder}}** vyberte složku svého projektu.
3. Do **{{Files}}** napište `*.txt` (nebo nechte prázdné pro hledání ve všech souborech).
4. Stiskněte **Enter** nebo klikněte na **{{Search}}**.

Výsledky se objevují už během hledání. **Esc** (nebo *{{Stop}}*) ho zastaví. Klikněte na řádek vlevo a náhled vpravo
ho ukáže v souboru; **F3** a **Shift+F3** přejdou na další a předchozí shodu.

*{{Search}}* nikdy nic nemění: hledat můžete kolikrát chcete bez rizika.

<a name="s4"></a>

## 4. Možnosti hledání

| Možnost | Význam |
|---|---|
| **{{Ignore case}}** | `Jméno`, `jméno` a `JMÉNO` jsou stejné. |
| **{{Whole word}}** | Najde `cat`, ale ne `category`. Jen při hledání prostého textu; v regulárním výrazu použijte `\b`. |
| **{{Regex}}** | *{{Find}}* je regulární výraz (syntaxe Pythonu) místo prostého textu. |
| **{{Dot all}}** | S *{{Regex}}* odpovídá tečka `.` i konci řádku, takže shoda může zabírat více řádků. |
| **{{Subfolders}}** | Prohledá i složky uvnitř zvolené složky. |
| **{{Archives}}** | Prohledá i `.zip`, `.tar`, `.tar.gz`, `.tgz` a `.tar.bz2` a umí v nich nahrazovat. |
| **{{Office}}** | Prohledá i dokumenty Word, Excel, PowerPoint a LibreOffice. **Jen hledání.** |
| **{{PDF}}** | Prohledá i soubory PDF. **Jen hledání.** |

Dokumenty *{{Office}}* a *{{PDF}}* se prohledávají, i když nejsou v masce souborů, ale **nikdy se nemění**:
nahrazování je přeskočí a program na to upozorní.

<a name="s5"></a>

## 5. Výběr souborů

**Masky souborů** (*{{Files}}*). Jeden nebo více vzorů oddělených `;`, uplatněných na název souboru:

| Maska | Prohledávané soubory |
|---|---|
| *(prázdné)* | všechny soubory |
| `*.py` | soubory Pythonu |
| `*.html;*.css;*.js` | webové stránky, styly a skripty |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` je jeden znak) |

**{{Exclude}}.** Názvy složek, které se přeskočí, oddělené `;`, povoleny jsou `*` a `?`. Ve výchozím stavu se
přeskakují `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` a `.vs`.

Tlačítko **{{Filters}}**:

- **{{Modified in the last (days)}}**: jen nedávné soubory;
- **{{Size at least}} / {{Size at most}}**: jen soubory určité velikosti;
- **{{Skip what .gitignore excludes}}**: pro programátory, řídí se soubory `.gitignore` projektu.
- **{{File also contains}} / {{File does not contain}}**: hledá jen v souborech, které obsahují také jiný text, nebo ho neobsahují; v archivech to platí pro každý soubor uvnitř.

Filtry zůstávají aktivní, dokud je nevymažete (*{{Reset}}*). Když vylučují soubory, je tlačítko *{{Filters}}*
zvýrazněné, takže vždy víte, že jsou zapnuté.

<a name="s6"></a>

## 6. Čtení výsledků

Každý soubor v seznamu ukazuje počet shod; rozbalte ho a uvidíte řádky. Souhrn nad seznamem uvádí celkové počty.

**Náhled** zobrazuje celý soubor s čísly řádků, kódováním a typem konců řádků a každou shodu zvýrazní. Když je pole
*{{Replace}}* vyplněné, rámeček pod náhledem ukáže vybraný řádek před (−) a po (+) změně, takže výsledek zkontrolujete
dřív, než se změní jakýkoli soubor.

**{{Filter results…}}** (pole nad seznamem, **Ctrl+Shift+F**). Během psaní zůstanou viditelné jen soubory a řádky,
které obsahují daný text:

- prohlíží cestu k souboru a text řádků výsledků;
- nerozlišuje velká a malá písmena a bere text doslova (bez regulárních výrazů: `.py` znamená „.py“);
- když odpovídá název souboru, zůstanou viditelné všechny jeho řádky;
- **×** v poli nebo smazání textu opět zobrazí vše.

Příklady: při tisících výsledků napište `\test\`, chcete-li vidět jen soubory ve složkách *test*, nebo `import`, chcete-li
vidět jen řádky obsahující „import“.

> **Důležité.** Filtr mění jen to, **co vidíte**. Nemění to, co se nahradí: *{{Replace all}}* nahrazuje ve všech
> nalezených souborech a *{{Replace in checked}}* ve všech zaškrtnutých souborech, včetně těch, které filtr skrývá.
> Chcete-li soubor vynechat, zrušte jeho zaškrtnutí a použijte *{{Replace in checked}}*.

**Místní nabídka** seznamu: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Velmi velké výsledky.** Vypíše se nejvýše 300 řádků na soubor a celkem 100 000 řádků; nad tento počet se shody jen
počítají (souhrn to uvede). Nahrazení a sestavy vždy zahrnují všechny shody.

<a name="s7"></a>

## 7. Nahrazování

Existují dva způsoby:

- **{{Replace all}}** (Ctrl+Shift+R): znovu vyhledá a nahradí **ve všech nalezených souborech**, zaškrtnutých i
  nezaškrtnutých.
- **{{Replace in checked}}**: nahradí jen to, co je ve výsledcích zaškrtnuté. Každý soubor a každý řádek má vlastní
  zaškrtávací políčko: zrušte zaškrtnutí u toho, co má zůstat beze změny. **Mezerník** zaškrtne nebo zruší
  zaškrtnutí vybraných řádků.

**{{Replace preview}}.** Než se cokoli zapíše, okno ukáže změny soubor po souboru. Používají ho
*{{Replace all}}*, *{{Replace in checked}}* a *{{Multiple replace}}*; *{{Replace all}}* nejprve vyhledává. U každého
souboru vidíte každý řádek, jak vypadá teď (−, shoda červeně), a jak bude vypadat (+, náhrada zeleně). Záhlaví
ukazuje cestu, číslo souboru z celkového počtu a kolik souborů už je potvrzeno; okno také říká, zda se vytvoří
záložní kopie.

- **{{Replace in this file}}** (Enter): potvrdí tento soubor a ukáže další;
- **{{Skip this file}}**: ponechá tento soubor beze změny;
- **{{Replace in all remaining files}}**: potvrdí tento soubor a všechny následující;
- **{{Cancel}}**: nic nenahradí. Pokud už jsou některé soubory potvrzeny, program se nejprve zeptá: *{{Replace}}* (jen
  v těchto souborech), *{{Replace nothing}}* nebo *{{Cancel}}* (zpět k náhledu).

Až do konce se nic nezapisuje. Dokumenty *{{Office}}* a *{{PDF}}* se nezobrazují, protože se nikdy nemění. Zrušte
zaškrtnutí *{{Show this preview before every replace}}*, pokud chcete náhled vypnout; znovu ho zapnete v
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Bez náhledu program jen požádá o potvrzení a řekne,
zda se vytvoří záložní kopie.

Doporučený postup:

1. vyplňte *{{Find}}* a *{{Replace}}* a klikněte na **{{Search}}**;
2. prohlédněte si výsledky a rámeček před/po pod náhledem;
3. zrušte zaškrtnutí u toho, co se nemá změnit;
4. klikněte na **{{Replace all}}** nebo **{{Replace in checked}}** a zkontrolujte každý soubor v okně náhledu.

Pokud po hledání změníte *{{Find}}* nebo možnosti, *{{Replace in checked}}* vás požádá o nové hledání, aby nikdy
nenahradil něco jiného, než co jste zaškrtli. Soubor, který po hledání změnil jiný program, zůstane nedotčený.

Soubory se ukládají v původním kódování a s původními konci řádků (Windows nebo Unix).

<a name="s8"></a>

## 8. Vrácení zpět a záložní kopie

- **Zpět** (Ctrl+Z nebo *{{&Search}} → {{&Undo last replace}}*) obnoví soubory změněné posledním nahrazením.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Pokud byly některé soubory později změněny, program vás upozorní a můžete je nechat, jak jsou. Počet uchovávaných nahrazení se nastavuje v *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Záložní kopie**: v *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* zvolte složku. Každý soubor se
  tam před změnou zkopíruje i se strukturou složek. Tyto kopie zůstanou i po zavření programu.

Pro důležitou práci nastavte složku záloh nebo používejte systém správy verzí, například Git.

<a name="s9"></a>

## 9. Regulární výrazy

Zapněte **{{Regex}}**, chcete-li používat regulární výrazy (syntaxe `re` Pythonu). Několik příkladů:

| Výraz | Najde |
|---|---|
| `colou?r` | `color` a `colour` |
| `\d+` | jednu nebo více číslic |
| `\bv\d+\.\d+` | verze jako `v1.2`, `v10.0` |
| `^\s*#` | řádky začínající `#` (komentáře) |
| `\w+@\w+\.\w+` | jednoduché e-mailové adresy |
| `(\d{2})/(\d{2})/(\d{4})` | data jako `31/12/2026`, se třemi skupinami |

**Nahrazení se skupinami.** V poli *{{Replace}}* je `\1` **celá shoda** a `\2`, `\3`, … jsou skupiny v závorkách
vašeho výrazu, popořadě. Příklad: chcete-li změnit `31/12/2026` na `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` v nahrazení je nový řádek. Bez *{{Regex}}* se náhradní text použije přesně tak, jak byl napsán.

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

**{{Regex helper}}** (**F2** nebo tlačítko *.\*?*). Vysvětlí váš výraz po částech, nechá vás ho vyzkoušet na vlastním
textu a ukáže výsledek nahrazení dřív, než se změní jakýkoli soubor. Vlevo jsou hotové vzory pro e-mailové adresy,
URL, data, čísla a další.

![Pomocník pro regulární výrazy](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Jedenáct krátkých lekcí, od základů po nahrazování
se skupinami. Každý příklad se jedním kliknutím otevře v pomocníkovi.

<a name="s10"></a>

## 10. Vícenásobné nahrazení

Tlačítko **A→B** (nebo **Ctrl+M**): *{{Multiple replace}}*. Seznam dvojic najít → nahradit, použitých společně v
jediném průchodu.

- Každý řádek má vlastní možnosti *{{Regex}}*, *{{Ignore case}}* a *{{Whole word}}*.
- Všechny řádky pracují s původním textem, takže `A→B` a `B→A` opravdu prohodí dvě slova.
- Když dva řádky najdou překrývající se text, vyhraje ten, který začíná dřív, potom delší.
- Řádky můžete vložit z Excelu nebo seznam importovat a exportovat jako CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** ukáže, co by se změnilo; **{{Replace all}}** seznam použije.

Příklad: překlad tří popisků na celém webu najednou:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Domů` |
| `Contact us` | `Kontakt` |
| `Search` | `Hledat` |

<a name="s11"></a>

## 11. Úpravy souborů

- **Poklepání na řádek výsledků**: soubor se otevře ve vašem editoru na tomto řádku (Notepad++ na něj skočí rovnou).
  Editor zvolíte v *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; bez něj se použije výchozí
  textový editor.
- **Poklepání v náhledu** (nebo *{{Edit here}}*): otevře se rychlý editor s 30 řádky kolem kliknutého řádku.
  **Ctrl+S** uloží, **Esc** zavře. Zachová kódování a konce řádků souboru a soubor nezmění, pokud ho mezitím změnil
  jiný program.

<a name="s12"></a>

## 12. Uložená hledání a historie

**{{Saved searches}}** (tlačítko s hvězdičkou, **Ctrl+S** pro uložení, **Ctrl+O** pro otevření). Uchovávají hledaný
text, nahrazení, složku, masky, možnosti a filtry pod zvoleným názvem. Otevření vyplní pole bez spuštění hledání,
takže je můžete nejprve zkontrolovat.

**{{History}}.** Každé pole si pamatuje poslední zadání (až 100). Klikněte na tlačítko s hodinami a uvidíte je, nebo
začněte psát a dostanete návrhy. V *{{&Tools}} → {{History…}}* (**Ctrl+H**) je můžete upravovat, přeřazovat,
odebírat nebo vymazat.

<a name="s13"></a>

## 13. Export výsledků

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Formát se řídí zvolenou příponou:

- **Excel** (`.xlsx`): shody zvýrazněné a s filtry, navíc listy se soubory, nastavením hledání a případnými chybami;
- **HTML**: jediná stránka pro libovolný prohlížeč, s klikacími cestami;
- **CSV**, **JSON** nebo **text** pro jiné programy.

Sestava vždy obsahuje všechny shody, i ty nad 300 řádků na soubor zobrazených v seznamu.

<a name="s14"></a>

## 14. Nastavení

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Každá změna platí okamžitě.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: soubory se nejprve čtou jako UTF-8; pokud to selže, kódování se rozpozná automaticky, nebo
  program postupně zkouší upřednostňovaná kódování. Měňte je jen tehdy, když některé soubory ukazují špatné znaky.
- **{{History}}**: seznamy dřívějších zadání každého pole.

**Motivy a jazyky.** *{{&View}} → {{Theme}}* nabízí přes 70 světlých a tmavých motivů (najetí myší ukáže náhled);
*{{&View}} → {{Language}}* nabízí 47 jazyků. Obojí se může řídit systémem Windows (*{{Same as Windows}}*).

**Aktualizace.** Při spuštění se program nejvýše jednou denně zeptá GitHubu, které vydání (Release) je nejnovější;
posílá jen název a verzi programu, žádné osobní údaje. Je-li Release novější, zpráva nabídne *{{Download}}* (otevře
stránku Release v prohlížeči: nic se automaticky nestahuje ani neinstaluje), *{{Skip this version}}* (pro tuto verzi
už žádná automatická upozornění) a *{{Later}}*. *{{&Help}} → {{Check for updates…}}* zkontroluje hned a vždy oznámí
výsledek. V *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* zapíná nebo vypíná
*{{Check for updates at startup}}* automatickou kontrolu a *{{Check now}}* zkontroluje hned.

**Přechod na jiný počítač.** *{{&Tools}} → {{Export settings…}}* uloží vše (historii, uložená hledání, možnosti) do
souboru; *{{&Tools}} → {{Import settings…}}* ho načte na druhém počítači.

**Kde je nastavení uloženo:** `%APPDATA%\RegexReplacePro` (Windows s instalátorem), vedle programu (přenosná verze),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* tuto složku otevře.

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
| Enter (v polích) / Ctrl+Enter | {{Search}} |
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
| Mezerník | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Otázky a problémy

**Očekávaný soubor není ve výsledcích.** Zkontrolujte masku souborů, pole *{{Exclude}}*, možnost *{{Subfolders}}* a
tlačítko *{{Filters}}* (zvýrazněné, když je aktivní). Zkontrolujte také, že *{{Filter results…}}* je prázdné.

**Soubory Word, Excel nebo PDF se nezměnily.** Ty se jen prohledávají: program je nikdy nemění.

**Divné znaky v náhledu.** Soubor používá neobvyklé kódování: nastavte ho v
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**„Neplatný výraz“.** Se zapnutým *{{Regex}}* mají znaky jako `( ) [ ] . * + ? \ |` zvláštní význam. Chcete-li je
hledat doslova, dejte před ně `\` (`\.` najde tečku) nebo vypněte *{{Regex}}*.

**První hledání je pomalé.** Obvykle antivirus kontroluje každý soubor při otevření. Další hledání ve stejné složce
jsou díky mezipaměti hledání mnohem rychlejší.

**Omylem jsem něco nahradil.** Stiskněte **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), nebo vezměte soubory ze složky záloh.

**Vyšla nová verze, ale program to neoznámil.** Zkontrolujte, zda je zapnuto *{{Check for updates at startup}}*
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), nebo použijte *{{&Help}} → {{Check for updates…}}*.
Kontrola potřebuje přístup k internetu na github.com.

**Nahlášení problému nebo nápadu:** otevřete [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) na
GitHubu.

---

RegexReplace Pro je svobodný software (GNU GPL 3.0). Pokud je vám užitečný, můžete jeho vývoj podpořit
[darem](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
