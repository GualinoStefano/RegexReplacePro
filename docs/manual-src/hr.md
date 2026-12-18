# RegexReplace Pro: korisnički priručnik

{{LANGUAGES}}

Ovaj priručnik korak po korak objašnjava kako se koristi program. Gumbi i izbornici nose nazive koje program
prikazuje na ovom jeziku. Popis značajki, preuzimanja i izradu iz izvornog koda opisuje [README](../README.md).

## Sadržaj

1. [Instalacija i pokretanje](#s1)
2. [Glavni prozor](#s2)
3. [Prvo pretraživanje](#s3)
4. [Mogućnosti pretraživanja](#s4)
5. [Odabir datoteka](#s5)
6. [Čitanje rezultata](#s6)
7. [Zamjena](#s7)
8. [Poništavanje i sigurnosne kopije](#s8)
9. [Regularni izrazi](#s9)
10. [Višestruka zamjena](#s10)
11. [Uređivanje datoteka](#s11)
12. [Spremljena pretraživanja i povijest](#s12)
13. [Izvoz rezultata](#s13)
14. [Postavke](#s14)
15. [Naredbeni redak](#s15)
16. [Tipkovni prečaci](#s16)
17. [Pitanja i problemi](#s17)

---

<a name="s1"></a>

## 1. Instalacija i pokretanje

Preuzmite datoteku za svoj sustav sa stranice
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, instalacijski program** (`…-setup.exe`): pokrenite ga, odaberite jezik i instalirate li samo za sebe
  (bez administratorske lozinke) ili za sve korisnike. Možete dodati ikonu na radnu površinu.
- **Windows, prijenosna verzija** (`…-windows-x64.zip`): raspakirajte je gdje želite, čak i na USB stick, i pokrenite
  `RegexReplacePro.exe`. Postavke se čuvaju u `settings.dat`, pokraj programa.
- **Linux**: učinite datoteku `.AppImage` izvršnom (`chmod +x`) i dvaput kliknite na nju.
- **macOS**: otvorite `.dmg` i povucite aplikaciju u *Aplikacije*. Prvi put kliknite desnom tipkom i odaberite
  *Otvori*.

Na Windowsu je program potpisan osobnim certifikatom, pa Windows može prijaviti *nepoznatog izdavača*. Ako se pojavi
SmartScreen, kliknite *Više informacija → Ipak pokreni*.

Jezik programa možete promijeniti u bilo kojem trenutku u *{{&View}} → {{Language}}*.

**Pretraživanje iz Eksplorera za datoteke (Windows).** U *{{&Tools}} → {{Settings…}} → {{General}}* označite
*{{Explorer menu}}*. Zatim možete desnom tipkom kliknuti bilo koju mapu i odabrati
*{{Search here with RegexReplace Pro}}*.

**Ažuriranja.** Program vam javlja kad izađe nova verzija: pogledajte [poglavlje 14](#s14).

<a name="s2"></a>

## 2. Glavni prozor

![Glavni prozor](screenshots/main.png)

Odozgo prema dolje:

| Dio | Čemu služi |
|---|---|
| **{{Find}}** | Tekst ili regularni izraz koji se traži. |
| **{{Replace}}** | Zamjenski tekst. Ostavite prazno da biste izbrisali pronađeno. |
| **{{In folder}}** | Mapa u kojoj se traži. Upišite je, odaberite gumbom *{{Browse…}}* ili na nju povucite mapu iz Eksplorera. |
| **{{Files}}** | Maske datoteka: koje se datoteke pretražuju, npr. `*.py;*.js`. Prazno znači sve datoteke. |
| **{{Exclude}}** | Mape koje se preskaču, npr. `.git;node_modules`. |
| Gumbi mogućnosti | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (vidi [poglavlje 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Tri glavne naredbe. |
| Popis rezultata (lijevo) | Svaka pronađena datoteka, s pronađenim retcima ispod. |
| **{{Filter results…}}** | Okvir iznad popisa koji skriva rezultate koji vas ne zanimaju. |
| Pregled (desno) | Odabrana datoteka s brojevima redaka i istaknutim podudaranjima. |
| Traka stanja (dolje) | Napredak, proteklo vrijeme, broj datoteka i podudaranja, gumb *{{Stop}}*. |

Pokraj polja nalaze se mali gumbi:

- **sat**: posljednji unosi u tom polju;
- **zvjezdica**: *{{Saved searches}}* ([poglavlje 12](#s12));
- **.\*?**: *{{Regex helper}}* ([poglavlje 9](#s9));
- **A→B**: *{{Multiple replace}}* ([poglavlje 10](#s10));
- **{{Filters}}**: samo datoteke određenog datuma ili veličine ([poglavlje 5](#s5)).

Crtu između rezultata i pregleda možete povlačiti da biste promijenili njihovu veličinu. **F4** skriva ili prikazuje
pregled (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Prvo pretraživanje

1. U **{{Find}}** upišite riječ koju tražite, npr. `TODO`.
2. U **{{In folder}}** odaberite mapu svog projekta.
3. U **{{Files}}** upišite `*.txt` (ili ostavite prazno za pretraživanje svih datoteka).
4. Pritisnite **Enter** ili kliknite **{{Search}}**.

Rezultati se pojavljuju već tijekom pretraživanja. **Esc** (ili *{{Stop}}*) ga zaustavlja. Kliknite redak lijevo i
pregled desno prikazat će ga u datoteci; **F3** i **Shift+F3** prelaze na sljedeće i prethodno podudaranje.

*{{Search}}* nikad ništa ne mijenja: možete pretraživati koliko god želite bez rizika.

<a name="s4"></a>

## 4. Mogućnosti pretraživanja

| Mogućnost | Značenje |
|---|---|
| **{{Ignore case}}** | `Ime`, `ime` i `IME` su isti. |
| **{{Whole word}}** | Pronalazi `cat`, ali ne `category`. Samo pri pretraživanju običnog teksta; u regularnom izrazu koristite `\b`. |
| **{{Regex}}** | *{{Find}}* je regularni izraz (sintaksa Pythona) umjesto običnog teksta. |
| **{{Dot all}}** | Uz *{{Regex}}* točka `.` odgovara i prijelomu retka, pa podudaranje može obuhvatiti više redaka. |
| **{{Subfolders}}** | Pretražuje i mape unutar odabrane mape. |
| **{{Archives}}** | Pretražuje i unutar `.zip`, `.tar`, `.tar.gz`, `.tgz` i `.tar.bz2` te može u njima zamjenjivati. |
| **{{Office}}** | Pretražuje i dokumente Word, Excel, PowerPoint i LibreOffice. **Samo pretraživanje.** |
| **{{PDF}}** | Pretražuje i PDF datoteke. **Samo pretraživanje.** |

Dokumenti *{{Office}}* i *{{PDF}}* pretražuju se i kad nisu u maski datoteka, ali se **nikad ne mijenjaju**: zamjene
ih preskaču, a program to javlja.

<a name="s5"></a>

## 5. Odabir datoteka

**Maske datoteka** (*{{Files}}*). Jedan ili više uzoraka odvojenih znakom `;`, primijenjenih na naziv datoteke:

| Maska | Pretražene datoteke |
|---|---|
| *(prazno)* | sve datoteke |
| `*.py` | Python datoteke |
| `*.html;*.css;*.js` | web-stranice, stilovi i skripte |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` je jedan znak) |

**{{Exclude}}.** Nazivi mapa koje se preskaču, odvojeni znakom `;`, uz dopuštene `*` i `?`. Zadano se preskaču
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` i `.vs`.

Gumb **{{Filters}}**:

- **{{Modified in the last (days)}}**: samo novije datoteke;
- **{{Size at least}} / {{Size at most}}**: samo datoteke određene veličine;
- **{{Skip what .gitignore excludes}}**: za programere, prati datoteke `.gitignore` projekta.
- **{{File also contains}} / {{File does not contain}}**: traži samo u datotekama koje sadrže i drugi tekst ili ga ne sadrže; u arhivama to vrijedi za svaku datoteku u njima.

Filtri ostaju aktivni dok ih ne poništite (*{{Reset}}*). Dok isključuju datoteke, gumb *{{Filters}}* je istaknut,
pa uvijek znate da su uključeni.

<a name="s6"></a>

## 6. Čitanje rezultata

Svaka datoteka na popisu pokazuje koliko podudaranja ima; otvorite je da biste vidjeli retke. Sažetak iznad popisa
daje ukupne brojeve.

**Pregled** prikazuje cijelu datoteku s brojevima redaka, kodiranjem i vrstom prijeloma redaka, a svako podudaranje
je istaknuto. Kad je *{{Replace}}* ispunjeno, okvir ispod pregleda prikazuje odabrani redak prije (−) i poslije (+)
promjene, pa provjerite rezultat prije nego što se dira ijedna datoteka.

**{{Filter results…}}** (okvir iznad popisa, **Ctrl+Shift+F**). Dok tipkate, vidljive ostaju samo datoteke i retci
koji sadrže taj tekst:

- gleda putanju datoteke i tekst redaka rezultata;
- ne razlikuje velika i mala slova i uzima tekst doslovno (bez regularnih izraza: `.py` znači ".py");
- kad se podudara naziv datoteke, svi njezini retci ostaju vidljivi;
- **×** u okviru ili brisanje teksta ponovno prikazuje sve.

Primjeri: s tisućama rezultata upišite `\test\` da vidite samo datoteke u mapama *test*, ili `import` da vidite samo
retke koji sadrže "import".

> **Važno.** Filtar mijenja samo ono **što vidite**. Ne mijenja ono što se zamjenjuje: *{{Replace all}}* zamjenjuje
> u svim pronađenim datotekama, a *{{Replace in checked}}* u svim označenim datotekama, uključujući one koje filtar
> skriva. Da biste izostavili datoteku, uklonite oznaku i koristite *{{Replace in checked}}*.

**Izbornik desnog klika** na popisu: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*,
*{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*,
*{{Collapse all}}*.

**Vrlo veliki rezultati.** Navodi se najviše 300 redaka po datoteci i ukupno 100.000 redaka; iznad toga podudaranja
se samo broje (sažetak to javlja). Zamjene i izvješća uvijek obuhvaćaju sva podudaranja.

<a name="s7"></a>

## 7. Zamjena

Postoje dva načina:

- **{{Replace all}}** (Ctrl+Shift+R): ponovno pretražuje i zamjenjuje **u svim pronađenim datotekama**, označenim ili ne.
- **{{Replace in checked}}**: zamjenjuje samo ono što je označeno u rezultatima. Svaka datoteka i svaki redak imaju
  svoj potvrdni okvir: uklonite oznaku s onoga što treba ostati isto. **Razmaknica** označava ili uklanja oznaku s
  odabranih redaka.

**{{Replace preview}}.** Prije nego što se išta zapiše, prozor prikazuje promjene datoteku po datoteku. Koriste ga
*{{Replace all}}*, *{{Replace in checked}}* i *{{Multiple replace}}*; *{{Replace all}}* najprije pretražuje. Za svaku
datoteku vidite svaki redak kakav je sada (−, podudaranje crveno) i kakav će biti (+, zamjena zeleno). Zaglavlje
prikazuje putanju, broj datoteke od ukupnog broja i koliko je datoteka već potvrđeno; prozor također kaže hoće li se
napraviti sigurnosne kopije.

- **{{Replace in this file}}** (Enter): potvrđuje ovu datoteku i prikazuje sljedeću;
- **{{Skip this file}}**: ostavlja ovu datoteku nepromijenjenom;
- **{{Replace in all remaining files}}**: potvrđuje ovu datoteku i sve sljedeće;
- **{{Cancel}}**: ne zamjenjuje ništa. Ako su neke datoteke već potvrđene, program najprije pita: *{{Replace}}* (samo
  u tim datotekama), *{{Replace nothing}}* ili *{{Cancel}}* (natrag na pregled).

Ništa se ne zapisuje do kraja. Dokumenti *{{Office}}* i *{{PDF}}* ne prikazuju se, jer se nikad ne mijenjaju. Uklonite
kvačicu s *{{Show this preview before every replace}}* da biste isključili pregled; ponovno ga uključite u
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Bez pregleda program samo traži potvrdu i kaže hoće
li se napraviti sigurnosne kopije.

Preporučeni način rada:

1. ispunite *{{Find}}* i *{{Replace}}* i kliknite **{{Search}}**;
2. pogledajte rezultate i okvir prije/poslije ispod pregleda;
3. uklonite oznaku s onoga što se ne smije mijenjati;
4. kliknite **{{Replace all}}** ili **{{Replace in checked}}** i provjerite svaku datoteku u prozoru pregleda.

Ako nakon pretraživanja promijenite *{{Find}}* ili mogućnosti, *{{Replace in checked}}* traži novo pretraživanje, pa
nikad ne zamijeni nešto drugo od onoga što ste označili. Datoteka koju je drugi program promijenio nakon
pretraživanja ostaje netaknuta.

Datoteke se spremaju u izvornom kodiranju i s izvornim prijelomima redaka (Windows ili Unix).

<a name="s8"></a>

## 8. Poništavanje i sigurnosne kopije

- **Poništi** (Ctrl+Z ili *{{&Search}} → {{&Undo last replace}}*) vraća datoteke promijenjene posljednjom zamjenom.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Ako su neke datoteke naknadno promijenjene, program vas upozorava i možete ih ostaviti kakve jesu. Broj zamjena koje se čuvaju odabire se u *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Sigurnosne kopije**: u *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* odaberite mapu. Svaka
  datoteka kopira se onamo, sa strukturom mapa, prije nego što se promijeni. Te kopije ostaju i nakon zatvaranja
  programa.

Za važan posao postavite mapu za sigurnosne kopije ili koristite sustav za upravljanje verzijama kao što je Git.

<a name="s9"></a>

## 9. Regularni izrazi

Uključite **{{Regex}}** da biste koristili regularne izraze (sintaksa `re` Pythona). Nekoliko primjera:

| Izraz | Pronalazi |
|---|---|
| `colou?r` | `color` i `colour` |
| `\d+` | jednu ili više znamenki |
| `\bv\d+\.\d+` | verzije poput `v1.2`, `v10.0` |
| `^\s*#` | retke koji počinju s `#` (komentari) |
| `\w+@\w+\.\w+` | jednostavne adrese e-pošte |
| `(\d{2})/(\d{2})/(\d{4})` | datume poput `31/12/2026`, s tri grupe |

**Zamjena s grupama.** U *{{Replace}}* `\1` je **cijelo podudaranje**, a `\2`, `\3`, … su grupe u zagradama vašeg
izraza, redom. Primjer: da biste `31/12/2026` pretvorili u `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` u zamjeni je prijelom retka. Bez *{{Regex}}* zamjena se koristi točno onako kako je upisana.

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

**{{Regex helper}}** (**F2** ili gumb *.\*?*). Objašnjava vaš izraz dio po dio, omogućuje da ga isprobate na svom
tekstu i prikazuje rezultat zamjene prije nego što se dira ijedna datoteka. Lijevo su gotovi uzorci za adrese
e-pošte, URL-ove, datume, brojeve i drugo.

![Pomoćnik za regularne izraze](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Jedanaest kratkih lekcija, od osnova do zamjena s
grupama. Svaki se primjer jednim klikom otvara u pomoćniku.

<a name="s10"></a>

## 10. Višestruka zamjena

Gumb **A→B** (ili **Ctrl+M**): *{{Multiple replace}}*. Popis parova traži → zamijeni, primijenjenih zajedno u jednom
prolazu.

- Svaki redak ima svoje mogućnosti *{{Regex}}*, *{{Ignore case}}* i *{{Whole word}}*.
- Svi retci rade na izvornom tekstu, pa `A→B` i `B→A` doista zamjenjuju mjesta dviju riječi.
- Kad dva retka pronađu tekst koji se preklapa, pobjeđuje onaj koji počinje ranije, zatim duži.
- Možete zalijepiti retke iz Excela ili uvesti i izvesti popis kao CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** prikazuje što bi se promijenilo; **{{Replace all}}** primjenjuje popis.

Primjer: prijevod triju natpisa na cijelom web-mjestu odjednom:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Početna` |
| `Contact us` | `Kontakt` |
| `Search` | `Traži` |

<a name="s11"></a>

## 11. Uređivanje datoteka

- **Dvoklik na redak rezultata**: datoteka se otvara u vašem uređivaču na tom retku (Notepad++ ide izravno na njega).
  Uređivač odaberite u *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; bez njega se koristi zadani
  uređivač teksta.
- **Dvoklik u pregledu** (ili *{{Edit here}}*): otvara se brzi uređivač s 30 redaka oko kliknutog retka. **Ctrl+S**
  sprema, **Esc** zatvara. Zadržava kodiranje i prijelome redaka datoteke i ne dira datoteku ako ju je u međuvremenu
  promijenio drugi program.

<a name="s12"></a>

## 12. Spremljena pretraživanja i povijest

**{{Saved searches}}** (gumb zvjezdica, **Ctrl+S** za spremanje, **Ctrl+O** za otvaranje). Čuvaju traženi tekst,
zamjenu, mapu, maske, mogućnosti i filtre pod nazivom po vašem izboru. Otvaranje ispunjava polja bez pokretanja
pretraživanja, pa ih prvo možete provjeriti.

**{{History}}.** Svako polje pamti posljednje unose (do 100). Kliknite gumb sa satom da ih vidite ili počnite tipkati
za prijedloge. U *{{&Tools}} → {{History…}}* (**Ctrl+H**) možete ih uređivati, preslagivati, uklanjati ili brisati.

<a name="s13"></a>

## 13. Izvoz rezultata

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Format prati odabrani nastavak:

- **Excel** (`.xlsx`): podudaranja istaknuta i s filtrima, plus listovi s datotekama, postavkama pretraživanja i
  eventualnim pogreškama;
- **HTML**: jedna stranica za svaki preglednik, s putanjama na koje se može kliknuti;
- **CSV**, **JSON** ili **tekst**, za druge programe.

Izvješće uvijek sadrži sva podudaranja, čak i ona iznad 300 redaka po datoteci prikazanih na popisu.

<a name="s14"></a>

## 14. Postavke

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Svaka promjena vrijedi odmah.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: datoteke se najprije čitaju kao UTF-8; ako to ne uspije, kodiranje se prepoznaje automatski ili
  program redom isprobava željena kodiranja. Mijenjajte ih samo ako neke datoteke prikazuju pogrešne znakove.
- **{{History}}**: popisi prijašnjih unosa svakog polja.

**Teme i jezici.** *{{&View}} → {{Theme}}* nudi više od 70 svijetlih i tamnih tema (prelazak mišem prikazuje pregled);
*{{&View}} → {{Language}}* nudi 47 jezika. Oboje može pratiti Windows (*{{Same as Windows}}*).

**Ažuriranja.** Pri pokretanju program najviše jednom dnevno pita GitHub koje je izdanje (Release) najnovije; šalje
samo naziv i verziju programa, nikakve osobne podatke. Ako je izdanje novije, poruka nudi *{{Download}}* (otvara
stranicu izdanja u pregledniku: ništa se ne preuzima ni instalira automatski), *{{Skip this version}}* (nema više
automatskih obavijesti za tu verziju) i *{{Later}}*. *{{&Help}} → {{Check for updates…}}* odmah provjerava i uvijek
kaže rezultat. U *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* *{{Check for updates at startup}}* uključuje
ili isključuje automatsku provjeru, a *{{Check now}}* odmah provjerava.

**Prelazak na drugo računalo.** *{{&Tools}} → {{Export settings…}}* sprema sve (povijest, spremljena pretraživanja,
mogućnosti) u datoteku; *{{&Tools}} → {{Import settings…}}* je učitava na drugom računalu.

**Gdje su postavke:** `%APPDATA%\RegexReplacePro` (Windows s instalacijskim programom), pokraj programa (prijenosna
verzija), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* otvara tu mapu.

<a name="s15"></a>

## 15. Naredbeni redak

`rdr` koristi isti mehanizam kao prozor, za skripte i zakazane zadatke. `rdr --help` navodi sve mogućnosti.

    rdr "TODO" C:\project -m "*.py;*.js"                pretraživanje
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             pretraživanje regularnim izrazom, s Excel izvješćem
    rdr "old" . -r "new"                                prikazuje što bi se promijenilo
    rdr "old" . -r "new" --apply --backup D:\copies     zamjenjuje, uz kopije izvornika
    rdr --saved "Naziv" -o report.csv                   pokreće pretraživanje spremljeno u programu

**Bez `--apply` ništa se ne mijenja.** Zamjene iz naredbenog retka ne mogu se poništiti iz prozora, zato koristite
`--backup`. Izlazni kodovi: 0 pronađeno, 1 ništa nije pronađeno, 2 pogreške.

<a name="s16"></a>

## 16. Tipkovni prečaci

| Tipka | Radnja |
|---|---|
| Enter (u poljima) / Ctrl+Enter | {{Search}} |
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
| Razmaknica | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Pitanja i problemi

**Očekivane datoteke nema u rezultatima.** Provjerite masku datoteka, polje *{{Exclude}}*, mogućnost *{{Subfolders}}*
i gumb *{{Filters}}* (istaknut kad je aktivan). Provjerite i je li *{{Filter results…}}* prazno.

**Word, Excel ili PDF datoteke nisu promijenjene.** One se samo pretražuju: program ih nikad ne mijenja.

**Čudni znakovi u pregledu.** Datoteka koristi neuobičajeno kodiranje: postavite ga u
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**„Nevažeći izraz”.** Uz uključen *{{Regex}}* znakovi poput `( ) [ ] . * + ? \ |` imaju posebno značenje. Da biste ih
tražili doslovno, stavite `\` ispred (`\.` pronalazi točku) ili isključite *{{Regex}}*.

**Prvo pretraživanje je sporo.** Obično antivirusni program provjerava svaku datoteku pri otvaranju. Kasnija
pretraživanja u istoj mapi mnogo su brža zahvaljujući priručnoj memoriji pretraživanja.

**Greškom sam nešto zamijenio.** Pritisnite **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z) ili uzmite datoteke iz mape za sigurnosne kopije.

**Izašla je nova verzija, ali program to ne javlja.** Provjerite je li uključeno *{{Check for updates at startup}}*
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*) ili upotrijebite *{{&Help}} → {{Check for updates…}}*.
Za provjeru je potreban pristup internetu prema github.com.

**Prijava problema ili ideje:** otvorite [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) na GitHubu.

---

RegexReplace Pro je slobodan softver (GNU GPL 3.0). Ako vam je koristan, možete podržati njegov razvoj
[donacijom](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
