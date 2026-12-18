# RegexReplace Pro: uporabniški priročnik

{{LANGUAGES}}

Ta priročnik korak za korakom razloži, kako uporabljati program. Gumbi in meniji imajo imena, ki jih program prikaže
v tem jeziku. Seznam funkcij, prenose in gradnjo iz izvorne kode opisuje [README](../README.md).

## Vsebina

1. [Namestitev in zagon](#s1)
2. [Glavno okno](#s2)
3. [Prvo iskanje](#s3)
4. [Možnosti iskanja](#s4)
5. [Izbira datotek](#s5)
6. [Branje rezultatov](#s6)
7. [Zamenjava](#s7)
8. [Razveljavitev in varnostne kopije](#s8)
9. [Regularni izrazi](#s9)
10. [Večkratna zamenjava](#s10)
11. [Urejanje datotek](#s11)
12. [Shranjena iskanja in zgodovina](#s12)
13. [Izvoz rezultatov](#s13)
14. [Nastavitve](#s14)
15. [Ukazna vrstica](#s15)
16. [Bližnjice na tipkovnici](#s16)
17. [Vprašanja in težave](#s17)

---

<a name="s1"></a>

## 1. Namestitev in zagon

Prenesite datoteko za svoj sistem s strani
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, namestitveni program** (`…-setup.exe`): zaženite ga, izberite jezik in ali nameščate samo zase (brez
  skrbniškega gesla) ali za vse uporabnike. Dodate lahko ikono na namizje.
- **Windows, prenosna različica** (`…-windows-x64.zip`): razširite jo kamorkoli, tudi na ključek USB, in zaženite
  `RegexReplacePro.exe`. Nastavitve so shranjene v `settings.dat`, ob programu.
- **Linux**: datoteko `.AppImage` naredite izvršljivo (`chmod +x`) in jo dvokliknite.
- **macOS**: odprite `.dmg` in povlecite aplikacijo v *Aplikacije*. Prvič kliknite z desno tipko in izberite *Odpri*.

V sistemu Windows je program podpisan z osebnim potrdilom, zato lahko Windows sporoči *neznanega izdajatelja*. Če se
prikaže SmartScreen, kliknite *Več informacij → Vseeno zaženi*.

Jezik programa lahko kadarkoli spremenite v *{{&View}} → {{Language}}*.

**Iskanje iz Raziskovalca (Windows).** V *{{&Tools}} → {{Settings…}} → {{General}}* označite *{{Explorer menu}}*.
Nato lahko z desno tipko kliknete katerokoli mapo in izberete *{{Search here with RegexReplace Pro}}*.

**Posodobitve.** Program vas obvesti, ko izide nova različica: glejte [poglavje 14](#s14).

<a name="s2"></a>

## 2. Glavno okno

![Glavno okno](screenshots/main.png)

Od zgoraj navzdol:

| Del | Čemu služi |
|---|---|
| **{{Find}}** | Besedilo ali regularni izraz, ki ga iščete. |
| **{{Replace}}** | Nadomestno besedilo. Pustite prazno, da najdeno izbrišete. |
| **{{In folder}}** | Mapa, v kateri iščete. Vpišite jo, izberite z *{{Browse…}}* ali nanjo povlecite mapo iz Raziskovalca. |
| **{{Files}}** | Maske datotek: katere datoteke se preiščejo, npr. `*.py;*.js`. Prazno pomeni vse datoteke. |
| **{{Exclude}}** | Mape, ki se preskočijo, npr. `.git;node_modules`. |
| Gumbi možnosti | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (glejte [poglavje 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Trije glavni ukazi. |
| Seznam rezultatov (levo) | Vsaka najdena datoteka, pod njo najdene vrstice. |
| **{{Filter results…}}** | Polje nad seznamom, ki skrije rezultate, ki vas ne zanimajo. |
| Predogled (desno) | Izbrana datoteka s številkami vrstic in poudarjenimi zadetki. |
| Vrstica stanja (spodaj) | Napredek, pretečeni čas, število datotek in zadetkov, gumb *{{Stop}}*. |

Ob poljih so majhni gumbi:

- **ura**: zadnji vnosi v tem polju;
- **zvezdica**: *{{Saved searches}}* ([poglavje 12](#s12));
- **.\*?**: *{{Regex helper}}* ([poglavje 9](#s9));
- **A→B**: *{{Multiple replace}}* ([poglavje 10](#s10));
- **{{Filters}}**: samo datoteke z določenim datumom ali velikostjo ([poglavje 5](#s5)).

Črto med rezultati in predogledom lahko povlečete, da spremenite velikost. **F4** skrije ali prikaže predogled
(*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Prvo iskanje

1. V **{{Find}}** vpišite besedo, ki jo iščete, npr. `TODO`.
2. V **{{In folder}}** izberite mapo svojega projekta.
3. V **{{Files}}** vpišite `*.txt` (ali pustite prazno za iskanje po vseh datotekah).
4. Pritisnite **Enter** ali kliknite **{{Search}}**.

Rezultati se prikazujejo že med iskanjem. **Esc** (ali *{{Stop}}*) ga ustavi. Kliknite vrstico levo in predogled
desno jo bo prikazal v datoteki; **F3** in **Shift+F3** skočita na naslednji in prejšnji zadetek.

*{{Search}}* nikoli ničesar ne spremeni: iščete lahko poljubno mnogokrat brez tveganja.

<a name="s4"></a>

## 4. Možnosti iskanja

| Možnost | Pomen |
|---|---|
| **{{Ignore case}}** | `Ime`, `ime` in `IME` so enaki. |
| **{{Whole word}}** | Najde `cat`, ne pa `category`. Samo pri iskanju navadnega besedila; v regularnem izrazu uporabite `\b`. |
| **{{Regex}}** | *{{Find}}* je regularni izraz (skladnja Pythona) namesto navadnega besedila. |
| **{{Dot all}}** | Z *{{Regex}}* se pika `.` ujema tudi s prelomom vrstice, zato zadetek lahko obsega več vrstic. |
| **{{Subfolders}}** | Preišče tudi mape znotraj izbrane mape. |
| **{{Archives}}** | Preišče tudi `.zip`, `.tar`, `.tar.gz`, `.tgz` in `.tar.bz2` ter lahko v njih zamenjuje. |
| **{{Office}}** | Preišče tudi dokumente Word, Excel, PowerPoint in LibreOffice. **Samo iskanje.** |
| **{{PDF}}** | Preišče tudi datoteke PDF. **Samo iskanje.** |

Dokumenti *{{Office}}* in *{{PDF}}* se preiščejo, tudi če niso v maski datotek, vendar se **nikoli ne spremenijo**:
zamenjave jih preskočijo, program pa to sporoči.

<a name="s5"></a>

## 5. Izbira datotek

**Maske datotek** (*{{Files}}*). Eden ali več vzorcev, ločenih z `;`, ki veljajo za ime datoteke:

| Maska | Preiskane datoteke |
|---|---|
| *(prazno)* | vse datoteke |
| `*.py` | datoteke Python |
| `*.html;*.css;*.js` | spletne strani, slogi in skripte |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` je en znak) |

**{{Exclude}}.** Imena map, ki se preskočijo, ločena z `;`, dovoljena sta `*` in `?`. Privzeto se preskočijo `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` in `.vs`.

Gumb **{{Filters}}**:

- **{{Modified in the last (days)}}**: samo novejše datoteke;
- **{{Size at least}} / {{Size at most}}**: samo datoteke določene velikosti;
- **{{Skip what .gitignore excludes}}**: za programerje, upošteva datoteke `.gitignore` projekta.
- **{{File also contains}} / {{File does not contain}}**: išče samo v datotekah, ki vsebujejo tudi drugo besedilo ali ga ne vsebujejo; v arhivih to velja za vsako datoteko v njih.

Filtri ostanejo vklopljeni, dokler jih ne počistite (*{{Reset}}*). Ko izključujejo datoteke, je gumb *{{Filters}}*
poudarjen, tako da vedno veste, da so vklopljeni.

<a name="s6"></a>

## 6. Branje rezultatov

Vsaka datoteka na seznamu pokaže, koliko zadetkov ima; razprite jo, da vidite vrstice. Povzetek nad seznamom poda
skupne številke.

**Predogled** prikaže celotno datoteko s številkami vrstic, kodiranjem in vrsto prelomov vrstic, vsak zadetek pa je
poudarjen. Ko je *{{Replace}}* izpolnjeno, okvir pod predogledom prikaže izbrano vrstico pred (−) in po (+)
spremembi, tako da rezultat preverite, preden se dotaknete katerekoli datoteke.

**{{Filter results…}}** (polje nad seznamom, **Ctrl+Shift+F**). Med tipkanjem ostanejo vidne samo datoteke in
vrstice, ki vsebujejo to besedilo:

- pregleda pot datoteke in besedilo vrstic z rezultati;
- ne loči velikih in malih črk ter besedilo jemlje dobesedno (brez regularnih izrazov: `.py` pomeni ".py");
- ko se ujema ime datoteke, ostanejo vidne vse njene vrstice;
- **×** v polju ali brisanje besedila spet prikaže vse.

Primeri: pri tisočih rezultatih vpišite `\test\`, da vidite samo datoteke v mapah *test*, ali `import`, da vidite
samo vrstice z "import".

> **Pomembno.** Filter spremeni samo to, **kar vidite**. Ne spremeni tega, kar se zamenja: *{{Replace all}}*
> zamenja v vseh najdenih datotekah, *{{Replace in checked}}* pa v vseh označenih, tudi v tistih, ki jih filter
> skriva. Če želite datoteko izpustiti, odstranite oznako in uporabite *{{Replace in checked}}*.

**Meni desnega klika** na seznamu: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*,
*{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*,
*{{Collapse all}}*.

**Zelo veliki rezultati.** Prikaže se največ 300 vrstic na datoteko in skupaj 100.000 vrstic; nad tem se zadetki
samo štejejo (povzetek to sporoči). Zamenjave in poročila vedno vključujejo vse zadetke.

<a name="s7"></a>

## 7. Zamenjava

Na voljo sta dva načina:

- **{{Replace all}}** (Ctrl+Shift+R): ponovno išče in zamenja **v vseh najdenih datotekah**, označenih ali ne.
- **{{Replace in checked}}**: zamenja samo tisto, kar je označeno v rezultatih. Vsaka datoteka in vsaka vrstica ima
  svoje potrditveno polje: odstranite oznako s tistega, kar naj ostane nespremenjeno. **Preslednica** označi ali
  odznači izbrane vrstice.

**{{Replace preview}}.** Preden se karkoli zapiše, okno pokaže spremembe datoteko za datoteko. Uporabljajo ga
*{{Replace all}}*, *{{Replace in checked}}* in *{{Multiple replace}}*; *{{Replace all}}* najprej išče. Pri vsaki
datoteki vidite vsako vrstico, kakršna je zdaj (−, ujemanje rdeče), in kakršna bo (+, zamenjava zeleno). Glava
pokaže pot, številko datoteke od skupnega števila in koliko datotek je že potrjenih; okno pove tudi, ali bodo
narejene varnostne kopije.

- **{{Replace in this file}}** (Enter): potrdi to datoteko in pokaže naslednjo;
- **{{Skip this file}}**: pusti to datoteko nespremenjeno;
- **{{Replace in all remaining files}}**: potrdi to datoteko in vse naslednje;
- **{{Cancel}}**: ne zamenja ničesar. Če so nekatere datoteke že potrjene, program najprej vpraša: *{{Replace}}* (samo
  v teh datotekah), *{{Replace nothing}}* ali *{{Cancel}}* (nazaj na predogled).

Do konca se nič ne zapiše. Dokumenti *{{Office}}* in *{{PDF}}* niso prikazani, ker se nikoli ne spreminjajo. Odstranite
kljukico pri *{{Show this preview before every replace}}*, da izklopite predogled; znova ga vklopite v
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Brez predogleda program le zahteva potrditev in pove,
ali bodo narejene varnostne kopije.

Priporočen način dela:

1. izpolnite *{{Find}}* in *{{Replace}}* ter kliknite **{{Search}}**;
2. preglejte rezultate in okvir pred/po pod predogledom;
3. odstranite oznako s tistega, kar se ne sme spremeniti;
4. kliknite **{{Replace all}}** ali **{{Replace in checked}}** in preverite vsako datoteko v oknu predogleda.

Če po iskanju spremenite *{{Find}}* ali možnosti, *{{Replace in checked}}* zahteva novo iskanje, da nikoli ne
zamenja česa drugega, kot ste označili. Datoteka, ki jo je po iskanju spremenil drug program, ostane nedotaknjena.

Datoteke se shranijo v izvirnem kodiranju in z izvirnimi prelomi vrstic (Windows ali Unix).

<a name="s8"></a>

## 8. Razveljavitev in varnostne kopije

- **Razveljavi** (Ctrl+Z ali *{{&Search}} → {{&Undo last replace}}*) obnovi datoteke, ki jih je spremenila zadnja
  zamenjava.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Če so bile nekatere datoteke pozneje spremenjene, vas program opozori in jih lahko pustite, kakršne so. Število hranjenih zamenjav izberete v *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Varnostne kopije**: v *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* izberite mapo. Vsaka
  datoteka se tja prekopira, s strukturo map, preden se spremeni. Te kopije ostanejo tudi po zaprtju programa.

Za pomembno delo nastavite mapo za varnostne kopije ali uporabljajte sistem za nadzor različic, kot je Git.

<a name="s9"></a>

## 9. Regularni izrazi

Vklopite **{{Regex}}**, če želite uporabljati regularne izraze (skladnja `re` Pythona). Nekaj primerov:

| Izraz | Najde |
|---|---|
| `colou?r` | `color` in `colour` |
| `\d+` | eno ali več števk |
| `\bv\d+\.\d+` | različice, kot sta `v1.2`, `v10.0` |
| `^\s*#` | vrstice, ki se začnejo z `#` (komentarji) |
| `\w+@\w+\.\w+` | preproste e-poštne naslove |
| `(\d{2})/(\d{2})/(\d{4})` | datume, kot je `31/12/2026`, s tremi skupinami |

**Zamenjava s skupinami.** V *{{Replace}}* je `\1` **celoten zadetek**, `\2`, `\3`, … pa so skupine v oklepajih
vašega izraza, po vrsti. Primer: da `31/12/2026` spremenite v `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` v zamenjavi je prelom vrstice. Brez *{{Regex}}* se zamenjava uporabi natanko tako, kot je vpisana.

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

**{{Regex helper}}** (**F2** ali gumb *.\*?*). Razloži vaš izraz del za delom, omogoči preizkus na lastnem besedilu
in prikaže rezultat zamenjave, preden se dotaknete katerekoli datoteke. Na levi so pripravljeni vzorci za e-poštne
naslove, URL-je, datume, števila in drugo.

![Pomočnik za regularne izraze](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Enajst kratkih lekcij, od osnov do zamenjav s
skupinami. Vsak primer se z enim klikom odpre v pomočniku.

<a name="s10"></a>

## 10. Večkratna zamenjava

Gumb **A→B** (ali **Ctrl+M**): *{{Multiple replace}}*. Seznam parov išči → zamenjaj, uporabljenih skupaj v enem
prehodu.

- Vsaka vrstica ima svoje možnosti *{{Regex}}*, *{{Ignore case}}* in *{{Whole word}}*.
- Vse vrstice delajo na izvirnem besedilu, zato `A→B` in `B→A` res zamenjata dve besedi.
- Ko dve vrstici najdeta prekrivajoče se besedilo, zmaga tista, ki se začne prej, nato daljša.
- Vrstice lahko prilepite iz Excela ali seznam uvozite in izvozite kot CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** pokaže, kaj bi se spremenilo; **{{Replace all}}** uporabi seznam.

Primer: prevod treh napisov na celotnem spletnem mestu naenkrat:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Domov` |
| `Contact us` | `Kontakt` |
| `Search` | `Iskanje` |

<a name="s11"></a>

## 11. Urejanje datotek

- **Dvoklik na vrstico rezultata**: datoteka se odpre v vašem urejevalniku na tej vrstici (Notepad++ skoči
  neposredno nanjo). Urejevalnik izberete v *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; brez
  njega se uporabi privzeti urejevalnik besedila.
- **Dvoklik v predogledu** (ali *{{Edit here}}*): odpre se hiter urejevalnik s 30 vrsticami okoli kliknjene vrstice.
  **Ctrl+S** shrani, **Esc** zapre. Ohrani kodiranje in prelome vrstic datoteke in se datoteke ne dotakne, če jo je
  medtem spremenil drug program.

<a name="s12"></a>

## 12. Shranjena iskanja in zgodovina

**{{Saved searches}}** (gumb z zvezdico, **Ctrl+S** za shranjevanje, **Ctrl+O** za odpiranje). Hranijo iskano
besedilo, zamenjavo, mapo, maske, možnosti in filtre pod imenom po vaši izbiri. Odpiranje izpolni polja brez zagona
iskanja, da jih lahko najprej preverite.

**{{History}}.** Vsako polje si zapomni zadnje vnose (do 100). Kliknite gumb z uro, da jih vidite, ali začnite
tipkati za predloge. V *{{&Tools}} → {{History…}}* (**Ctrl+H**) jih lahko urejate, preurejate, odstranjujete ali
počistite.

<a name="s13"></a>

## 13. Izvoz rezultatov

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Oblika sledi izbrani končnici:

- **Excel** (`.xlsx`): zadetki poudarjeni in s filtri, poleg tega listi z datotekami, nastavitvami iskanja in
  morebitnimi napakami;
- **HTML**: ena stran za vsak brskalnik, s potmi, ki jih je mogoče klikniti;
- **CSV**, **JSON** ali **besedilo** za druge programe.

Poročilo vedno vsebuje vse zadetke, tudi tiste nad 300 vrsticami na datoteko, prikazanimi na seznamu.

<a name="s14"></a>

## 14. Nastavitve

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Vsaka sprememba velja takoj.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: datoteke se najprej berejo kot UTF-8; če to ne uspe, se kodiranje prepozna samodejno ali pa
  program po vrsti preizkusi prednostna kodiranja. Spremenite jih samo, če nekatere datoteke kažejo napačne znake.
- **{{History}}**: seznami prejšnjih vnosov vsakega polja.

**Teme in jeziki.** *{{&View}} → {{Theme}}* ponuja več kot 70 svetlih in temnih tem (premik miške prikaže predogled);
*{{&View}} → {{Language}}* ponuja 47 jezikov. Oboje lahko sledi sistemu Windows (*{{Same as Windows}}*).

**Posodobitve.** Ob zagonu program največ enkrat na dan vpraša GitHub, katera izdaja (Release) je najnovejša;
pošlje samo ime in različico programa, nobenih osebnih podatkov. Če je izdaja novejša, sporočilo ponudi
*{{Download}}* (odpre stran izdaje v brskalniku: nič se ne prenese ali namesti samodejno), *{{Skip this version}}*
(nič več samodejnih obvestil za to različico) in *{{Later}}*. *{{&Help}} → {{Check for updates…}}* takoj preveri in
vedno pove rezultat. V *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* *{{Check for updates at startup}}*
vklopi ali izklopi samodejno preverjanje, *{{Check now}}* pa takoj preveri.

**Prenos na drug računalnik.** *{{&Tools}} → {{Export settings…}}* shrani vse (zgodovino, shranjena iskanja,
možnosti) v datoteko; *{{&Tools}} → {{Import settings…}}* jo naloži na drugem računalniku.

**Kje so nastavitve:** `%APPDATA%\RegexReplacePro` (Windows z namestitvenim programom), ob programu (prenosna
različica), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* odpre to mapo.

<a name="s15"></a>

## 15. Ukazna vrstica

`rdr` uporablja isti mehanizem kot okno, za skripte in načrtovana opravila. `rdr --help` izpiše vse možnosti.

    rdr "TODO" C:\project -m "*.py;*.js"                iskanje
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             iskanje z regularnim izrazom in poročilom Excel
    rdr "old" . -r "new"                                pokaže, kaj bi se spremenilo
    rdr "old" . -r "new" --apply --backup D:\copies     zamenja in ohrani kopije izvirnikov
    rdr --saved "Ime" -o report.csv                     zažene iskanje, shranjeno v programu

**Brez `--apply` se nič ne spremeni.** Zamenjav iz ukazne vrstice ni mogoče razveljaviti v oknu, zato uporabite
`--backup`. Izhodne kode: 0 najdeno, 1 nič najdeno, 2 napake.

<a name="s16"></a>

## 16. Bližnjice na tipkovnici

| Tipka | Dejanje |
|---|---|
| Enter (v poljih) / Ctrl+Enter | {{Search}} |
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
| Preslednica | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Vprašanja in težave

**Pričakovane datoteke ni med rezultati.** Preverite masko datotek, polje *{{Exclude}}*, možnost *{{Subfolders}}* in
gumb *{{Filters}}* (poudarjen, ko je vklopljen). Preverite tudi, ali je *{{Filter results…}}* prazno.

**Datoteke Word, Excel ali PDF se niso spremenile.** Te se samo preiščejo: program jih nikoli ne spremeni.

**Čudni znaki v predogledu.** Datoteka uporablja nenavadno kodiranje: nastavite ga v
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**»Neveljaven izraz«.** Z vklopljenim *{{Regex}}* imajo znaki, kot so `( ) [ ] . * + ? \ |`, poseben pomen. Če jih
želite iskati dobesedno, pred njih postavite `\` (`\.` najde piko) ali izklopite *{{Regex}}*.

**Prvo iskanje je počasno.** Navadno protivirusni program pregleda vsako datoteko ob odpiranju. Poznejša iskanja v
isti mapi so zaradi predpomnilnika iskanja veliko hitrejša.

**Pomotoma sem nekaj zamenjal.** Pritisnite **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z) ali vzemite datoteke iz mape za varnostne kopije.

**Izšla je nova različica, a program tega ne pove.** Preverite, ali je *{{Check for updates at startup}}* vklopljeno
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), ali uporabite *{{&Help}} → {{Check for updates…}}*.
Preverjanje potrebuje dostop do interneta in github.com.

**Prijava težave ali zamisli:** odprite [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) na GitHubu.

---

RegexReplace Pro je prosto programje (GNU GPL 3.0). Če vam koristi, lahko njegov razvoj podprete z
[donacijo](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
