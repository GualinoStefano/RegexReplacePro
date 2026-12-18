# RegexReplace Pro: korisnički priručnik

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · **Hrvatski** · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

Jezik programa možete promijeniti u bilo kojem trenutku u *Prikaz → Jezik*.

**Pretraživanje iz Eksplorera za datoteke (Windows).** U *Alati → Postavke → Općenito* označite
*Izbornik Explorera*. Zatim možete desnom tipkom kliknuti bilo koju mapu i odabrati
*Traži ovdje s RegexReplace Pro*.

**Ažuriranja.** Program vam javlja kad izađe nova verzija: pogledajte [poglavlje 14](#s14).

<a name="s2"></a>

## 2. Glavni prozor

![Glavni prozor](screenshots/main.png)

Odozgo prema dolje:

| Dio | Čemu služi |
|---|---|
| **Pronađi** | Tekst ili regularni izraz koji se traži. |
| **Zamijeni** | Zamjenski tekst. Ostavite prazno da biste izbrisali pronađeno. |
| **U mapi** | Mapa u kojoj se traži. Upišite je, odaberite gumbom *Pregledaj* ili na nju povucite mapu iz Eksplorera. |
| **Datoteke** | Maske datoteka: koje se datoteke pretražuju, npr. `*.py;*.js`. Prazno znači sve datoteke. |
| **Izuzmi** | Mape koje se preskaču, npr. `.git;node_modules`. |
| Gumbi mogućnosti | *Zanemari velika/mala slova*, *Cijela riječ*, *Regex*, *Točka = sve*, *Podmape*, *Arhive*, *Office*, *PDF* (vidi [poglavlje 4](#s4)). |
| **Traži**, **Zamijeni sve**, **Zamijeni u označenima** | Tri glavne naredbe. |
| Popis rezultata (lijevo) | Svaka pronađena datoteka, s pronađenim retcima ispod. |
| **Filtriraj rezultate** | Okvir iznad popisa koji skriva rezultate koji vas ne zanimaju. |
| Pregled (desno) | Odabrana datoteka s brojevima redaka i istaknutim podudaranjima. |
| Traka stanja (dolje) | Napredak, proteklo vrijeme, broj datoteka i podudaranja, gumb *Zaustavi*. |

Pokraj polja nalaze se mali gumbi:

- **sat**: posljednji unosi u tom polju;
- **zvjezdica**: *Spremljena pretraživanja* ([poglavlje 12](#s12));
- **.\*?**: *Pomoć za regex* ([poglavlje 9](#s9));
- **A→B**: *Višestruka zamjena* ([poglavlje 10](#s10));
- **Filtri**: samo datoteke određenog datuma ili veličine ([poglavlje 5](#s5)).

Crtu između rezultata i pregleda možete povlačiti da biste promijenili njihovu veličinu. **F4** skriva ili prikazuje
pregled (*Prikaz → Ploča pregleda*).

<a name="s3"></a>

## 3. Prvo pretraživanje

1. U **Pronađi** upišite riječ koju tražite, npr. `TODO`.
2. U **U mapi** odaberite mapu svog projekta.
3. U **Datoteke** upišite `*.txt` (ili ostavite prazno za pretraživanje svih datoteka).
4. Pritisnite **Enter** ili kliknite **Traži**.

Rezultati se pojavljuju već tijekom pretraživanja. **Esc** (ili *Zaustavi*) ga zaustavlja. Kliknite redak lijevo i
pregled desno prikazat će ga u datoteci; **F3** i **Shift+F3** prelaze na sljedeće i prethodno podudaranje.

*Traži* nikad ništa ne mijenja: možete pretraživati koliko god želite bez rizika.

<a name="s4"></a>

## 4. Mogućnosti pretraživanja

| Mogućnost | Značenje |
|---|---|
| **Zanemari velika/mala slova** | `Ime`, `ime` i `IME` su isti. |
| **Cijela riječ** | Pronalazi `cat`, ali ne `category`. Samo pri pretraživanju običnog teksta; u regularnom izrazu koristite `\b`. |
| **Regex** | *Pronađi* je regularni izraz (sintaksa Pythona) umjesto običnog teksta. |
| **Točka = sve** | Uz *Regex* točka `.` odgovara i prijelomu retka, pa podudaranje može obuhvatiti više redaka. |
| **Podmape** | Pretražuje i mape unutar odabrane mape. |
| **Arhive** | Pretražuje i unutar `.zip`, `.tar`, `.tar.gz`, `.tgz` i `.tar.bz2` te može u njima zamjenjivati. |
| **Office** | Pretražuje i dokumente Word, Excel, PowerPoint i LibreOffice. **Samo pretraživanje.** |
| **PDF** | Pretražuje i PDF datoteke. **Samo pretraživanje.** |

Dokumenti *Office* i *PDF* pretražuju se i kad nisu u maski datoteka, ali se **nikad ne mijenjaju**: zamjene
ih preskaču, a program to javlja.

<a name="s5"></a>

## 5. Odabir datoteka

**Maske datoteka** (*Datoteke*). Jedan ili više uzoraka odvojenih znakom `;`, primijenjenih na naziv datoteke:

| Maska | Pretražene datoteke |
|---|---|
| *(prazno)* | sve datoteke |
| `*.py` | Python datoteke |
| `*.html;*.css;*.js` | web-stranice, stilovi i skripte |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` je jedan znak) |

**Izuzmi.** Nazivi mapa koje se preskaču, odvojeni znakom `;`, uz dopuštene `*` i `?`. Zadano se preskaču
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` i `.vs`.

Gumb **Filtri**:

- **Promijenjene u zadnjih (dana)**: samo novije datoteke;
- **Najmanja veličina / Najveća veličina**: samo datoteke određene veličine;
- **Preskoči ono što .gitignore isključuje**: za programere, prati datoteke `.gitignore` projekta.
- **Datoteka sadrži i / Datoteka ne sadrži**: traži samo u datotekama koje sadrže i drugi tekst ili ga ne sadrže; u arhivama to vrijedi za svaku datoteku u njima.

Filtri ostaju aktivni dok ih ne poništite (*Vrati*). Dok isključuju datoteke, gumb *Filtri* je istaknut,
pa uvijek znate da su uključeni.

<a name="s6"></a>

## 6. Čitanje rezultata

Svaka datoteka na popisu pokazuje koliko podudaranja ima; otvorite je da biste vidjeli retke. Sažetak iznad popisa
daje ukupne brojeve.

**Pregled** prikazuje cijelu datoteku s brojevima redaka, kodiranjem i vrstom prijeloma redaka, a svako podudaranje
je istaknuto. Kad je *Zamijeni* ispunjeno, okvir ispod pregleda prikazuje odabrani redak prije (−) i poslije (+)
promjene, pa provjerite rezultat prije nego što se dira ijedna datoteka.

**Filtriraj rezultate** (okvir iznad popisa, **Ctrl+Shift+F**). Dok tipkate, vidljive ostaju samo datoteke i retci
koji sadrže taj tekst:

- gleda putanju datoteke i tekst redaka rezultata;
- ne razlikuje velika i mala slova i uzima tekst doslovno (bez regularnih izraza: `.py` znači ".py");
- kad se podudara naziv datoteke, svi njezini retci ostaju vidljivi;
- **×** u okviru ili brisanje teksta ponovno prikazuje sve.

Primjeri: s tisućama rezultata upišite `\test\` da vidite samo datoteke u mapama *test*, ili `import` da vidite samo
retke koji sadrže "import".

> **Važno.** Filtar mijenja samo ono **što vidite**. Ne mijenja ono što se zamjenjuje: *Zamijeni sve* zamjenjuje
> u svim pronađenim datotekama, a *Zamijeni u označenima* u svim označenim datotekama, uključujući one koje filtar
> skriva. Da biste izostavili datoteku, uklonite oznaku i koristite *Zamijeni u označenima*.

**Izbornik desnog klika** na popisu: *Otvori u uređivaču*, *Kopiraj retke*, *Kopiraj putanju datoteke*,
*Označi odabrane*, *Odznači odabrane*, *Označi sve*, *Odznači sve*, *Proširi sve*,
*Sažmi sve*.

**Vrlo veliki rezultati.** Navodi se najviše 300 redaka po datoteci i ukupno 100.000 redaka; iznad toga podudaranja
se samo broje (sažetak to javlja). Zamjene i izvješća uvijek obuhvaćaju sva podudaranja.

<a name="s7"></a>

## 7. Zamjena

Postoje dva načina:

- **Zamijeni sve** (Ctrl+Shift+R): ponovno pretražuje i zamjenjuje **u svim pronađenim datotekama**, označenim ili ne.
- **Zamijeni u označenima**: zamjenjuje samo ono što je označeno u rezultatima. Svaka datoteka i svaki redak imaju
  svoj potvrdni okvir: uklonite oznaku s onoga što treba ostati isto. **Razmaknica** označava ili uklanja oznaku s
  odabranih redaka.

**Pregled zamjene.** Prije nego što se išta zapiše, prozor prikazuje promjene datoteku po datoteku. Koriste ga
*Zamijeni sve*, *Zamijeni u označenima* i *Višestruka zamjena*; *Zamijeni sve* najprije pretražuje. Za svaku
datoteku vidite svaki redak kakav je sada (−, podudaranje crveno) i kakav će biti (+, zamjena zeleno). Zaglavlje
prikazuje putanju, broj datoteke od ukupnog broja i koliko je datoteka već potvrđeno; prozor također kaže hoće li se
napraviti sigurnosne kopije.

- **Zamijeni u ovoj datoteci** (Enter): potvrđuje ovu datoteku i prikazuje sljedeću;
- **Preskoči ovu datoteku**: ostavlja ovu datoteku nepromijenjenom;
- **Zamijeni u svim preostalim datotekama**: potvrđuje ovu datoteku i sve sljedeće;
- **Odustani**: ne zamjenjuje ništa. Ako su neke datoteke već potvrđene, program najprije pita: *Zamijeni* (samo
  u tim datotekama), *Ne zamjenjuj ništa* ili *Odustani* (natrag na pregled).

Ništa se ne zapisuje do kraja. Dokumenti *Office* i *PDF* ne prikazuju se, jer se nikad ne mijenjaju. Uklonite
kvačicu s *Prikaži ovaj pregled prije svake zamjene* da biste isključili pregled; ponovno ga uključite u
*Alati → Postavke → Općenito → Pregled zamjene*. Bez pregleda program samo traži potvrdu i kaže hoće
li se napraviti sigurnosne kopije.

Preporučeni način rada:

1. ispunite *Pronađi* i *Zamijeni* i kliknite **Traži**;
2. pogledajte rezultate i okvir prije/poslije ispod pregleda;
3. uklonite oznaku s onoga što se ne smije mijenjati;
4. kliknite **Zamijeni sve** ili **Zamijeni u označenima** i provjerite svaku datoteku u prozoru pregleda.

Ako nakon pretraživanja promijenite *Pronađi* ili mogućnosti, *Zamijeni u označenima* traži novo pretraživanje, pa
nikad ne zamijeni nešto drugo od onoga što ste označili. Datoteka koju je drugi program promijenio nakon
pretraživanja ostaje netaknuta.

Datoteke se spremaju u izvornom kodiranju i s izvornim prijelomima redaka (Windows ili Unix).

<a name="s8"></a>

## 8. Poništavanje i sigurnosne kopije

- **Poništi** (Ctrl+Z ili *Traži → Poništi zadnju zamjenu*) vraća datoteke promijenjene posljednjom zamjenom.
- **Povijest zamjena** (Ctrl+Shift+Z): Ovdje se čuvaju izvornici datoteka promijenjenih posljednjim zamjenama: mogu se vratiti i nakon zatvaranja programa. Ako su neke datoteke naknadno promijenjene, program vas upozorava i možete ih ostaviti kakve jesu. Broj zamjena koje se čuvaju odabire se u *Alati → Postavke → Općenito → Povijest zamjena*.
- **Sigurnosne kopije**: u *Alati → Postavke → Općenito → Mapa sigurnosnih kopija* odaberite mapu. Svaka
  datoteka kopira se onamo, sa strukturom mapa, prije nego što se promijeni. Te kopije ostaju i nakon zatvaranja
  programa.

Za važan posao postavite mapu za sigurnosne kopije ili koristite sustav za upravljanje verzijama kao što je Git.

<a name="s9"></a>

## 9. Regularni izrazi

Uključite **Regex** da biste koristili regularne izraze (sintaksa `re` Pythona). Nekoliko primjera:

| Izraz | Pronalazi |
|---|---|
| `colou?r` | `color` i `colour` |
| `\d+` | jednu ili više znamenki |
| `\bv\d+\.\d+` | verzije poput `v1.2`, `v10.0` |
| `^\s*#` | retke koji počinju s `#` (komentari) |
| `\w+@\w+\.\w+` | jednostavne adrese e-pošte |
| `(\d{2})/(\d{2})/(\d{4})` | datume poput `31/12/2026`, s tri grupe |

**Zamjena s grupama.** U *Zamijeni* `\1` je **cijelo podudaranje**, a `\2`, `\3`, … su grupe u zagradama vašeg
izraza, redom. Primjer: da biste `31/12/2026` pretvorili u `2026-12-31`:

- Pronađi: `(\d{2})/(\d{2})/(\d{4})`
- Zamijeni: `\4-\3-\2`

`\n` u zamjeni je prijelom retka. Bez *Regex* zamjena se koristi točno onako kako je upisana.

| Zamijeni | |
|---|---|
| `\U` | odavde do \E: velika slova |
| `\L` | odavde do \E: mala slova |
| `\E` | kraj \U ili \L |
| `\u` | sljedeće slovo veliko |
| `\l` | sljedeće slovo malo |
| `\i` | brojač: 1, 2, 3… (u svakoj datoteci ispočetka) |
| `\i{001}` | brojač s nulama ispred: 001, 002 |
| `\i{10,5}` | brojač od 10, po 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Pomoć za regex** (**F2** ili gumb *.\*?*). Objašnjava vaš izraz dio po dio, omogućuje da ga isprobate na svom
tekstu i prikazuje rezultat zamjene prije nego što se dira ijedna datoteka. Lijevo su gotovi uzorci za adrese
e-pošte, URL-ove, datume, brojeve i drugo.

![Pomoćnik za regularne izraze](screenshots/regex-helper.png)

**Vodič za regularne izraze** (**F1**, *Pomoć → Vodič za regularne izraze*). Jedanaest kratkih lekcija, od osnova do zamjena s
grupama. Svaki se primjer jednim klikom otvara u pomoćniku.

<a name="s10"></a>

## 10. Višestruka zamjena

Gumb **A→B** (ili **Ctrl+M**): *Višestruka zamjena*. Popis parova traži → zamijeni, primijenjenih zajedno u jednom
prolazu.

- Svaki redak ima svoje mogućnosti *Regex*, *Zanemari velika/mala slova* i *Cijela riječ*.
- Svi retci rade na izvornom tekstu, pa `A→B` i `B→A` doista zamjenjuju mjesta dviju riječi.
- Kad dva retka pronađu tekst koji se preklapa, pobjeđuje onaj koji počinje ranije, zatim duži.
- Možete zalijepiti retke iz Excela ili uvesti i izvesti popis kao CSV (*Uvezi*, *Izvezi*).
- **Traži** prikazuje što bi se promijenilo; **Zamijeni sve** primjenjuje popis.

Primjer: prijevod triju natpisa na cijelom web-mjestu odjednom:

| Pronađi | Zamijeni |
|---|---|
| `Home` | `Početna` |
| `Contact us` | `Kontakt` |
| `Search` | `Traži` |

<a name="s11"></a>

## 11. Uređivanje datoteka

- **Dvoklik na redak rezultata**: datoteka se otvara u vašem uređivaču na tom retku (Notepad++ ide izravno na njega).
  Uređivač odaberite u *Alati → Postavke → Općenito → Vanjski uređivač*; bez njega se koristi zadani
  uređivač teksta.
- **Dvoklik u pregledu** (ili *Uredi ovdje*): otvara se brzi uređivač s 30 redaka oko kliknutog retka. **Ctrl+S**
  sprema, **Esc** zatvara. Zadržava kodiranje i prijelome redaka datoteke i ne dira datoteku ako ju je u međuvremenu
  promijenio drugi program.

<a name="s12"></a>

## 12. Spremljena pretraživanja i povijest

**Spremljena pretraživanja** (gumb zvjezdica, **Ctrl+S** za spremanje, **Ctrl+O** za otvaranje). Čuvaju traženi tekst,
zamjenu, mapu, maske, mogućnosti i filtre pod nazivom po vašem izboru. Otvaranje ispunjava polja bez pokretanja
pretraživanja, pa ih prvo možete provjeriti.

**Povijest.** Svako polje pamti posljednje unose (do 100). Kliknite gumb sa satom da ih vidite ili počnite tipkati
za prijedloge. U *Alati → Povijest* (**Ctrl+H**) možete ih uređivati, preslagivati, uklanjati ili brisati.

<a name="s13"></a>

## 13. Izvoz rezultata

*Datoteka → Izvezi rezultate* (**Ctrl+E**). Format prati odabrani nastavak:

- **Excel** (`.xlsx`): podudaranja istaknuta i s filtrima, plus listovi s datotekama, postavkama pretraživanja i
  eventualnim pogreškama;
- **HTML**: jedna stranica za svaki preglednik, s putanjama na koje se može kliknuti;
- **CSV**, **JSON** ili **tekst**, za druge programe.

Izvješće uvijek sadrži sva podudaranja, čak i ona iznad 300 redaka po datoteci prikazanih na popisu.

<a name="s14"></a>

## 14. Postavke

*Alati → Postavke* (**Ctrl+,**). Svaka promjena vrijedi odmah.

- **Općenito**: *Vanjski uređivač*, *Mapa sigurnosnih kopija*, *Povijest zamjena*, *Tema*, *Jezik*, *Predmemorija pretraživanja*,
  *Procesi pretraživanja*, *Izbornik Explorera*, *Ažuriranja*.
- **Kodiranje**: datoteke se najprije čitaju kao UTF-8; ako to ne uspije, kodiranje se prepoznaje automatski ili
  program redom isprobava željena kodiranja. Mijenjajte ih samo ako neke datoteke prikazuju pogrešne znakove.
- **Povijest**: popisi prijašnjih unosa svakog polja.

**Teme i jezici.** *Prikaz → Tema* nudi više od 70 svijetlih i tamnih tema (prelazak mišem prikazuje pregled);
*Prikaz → Jezik* nudi 47 jezika. Oboje može pratiti Windows (*Kao Windows*).

**Ažuriranja.** Pri pokretanju program najviše jednom dnevno pita GitHub koje je izdanje (Release) najnovije; šalje
samo naziv i verziju programa, nikakve osobne podatke. Ako je izdanje novije, poruka nudi *Preuzmi* (otvara
stranicu izdanja u pregledniku: ništa se ne preuzima ni instalira automatski), *Preskoči ovu verziju* (nema više
automatskih obavijesti za tu verziju) i *Kasnije*. *Pomoć → Provjeri ažuriranja* odmah provjerava i uvijek
kaže rezultat. U *Alati → Postavke → Općenito → Ažuriranja* *Provjeri ažuriranja pri pokretanju* uključuje
ili isključuje automatsku provjeru, a *Provjeri sada* odmah provjerava.

**Prelazak na drugo računalo.** *Alati → Izvezi postavke* sprema sve (povijest, spremljena pretraživanja,
mogućnosti) u datoteku; *Alati → Uvezi postavke* je učitava na drugom računalu.

**Gdje su postavke:** `%APPDATA%\RegexReplacePro` (Windows s instalacijskim programom), pokraj programa (prijenosna
verzija), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Alati → Otvori mapu s postavkama* otvara tu mapu.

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
| Enter (u poljima) / Ctrl+Enter | Traži |
| Esc | Zaustavi |
| F3 / Shift+F3 | Sljedeći pogodak / Prethodni pogodak |
| Ctrl+F | Polje za traženje |
| Ctrl+Shift+F | Filtriraj rezultate |
| Ctrl+Shift+R | Zamijeni sve |
| Ctrl+Z | Poništi zadnju zamjenu |
| Ctrl+Shift+Z | Povijest zamjena |
| Ctrl+M | Višestruka zamjena |
| Ctrl+S / Ctrl+O | Spremi ovo pretraživanje / Spremljena pretraživanja |
| Ctrl+E | Izvezi rezultate |
| Ctrl+H | Povijest |
| Ctrl+, | Postavke |
| F1 | Vodič za regularne izraze |
| F2 | Pomoć za regex |
| F4 | Ploča pregleda |
| Enter (Pregled zamjene) | Zamijeni u ovoj datoteci |
| Razmaknica | Označi odabrane / Odznači odabrane |
| Ctrl+Q | Izlaz |

<a name="s17"></a>

## 17. Pitanja i problemi

**Očekivane datoteke nema u rezultatima.** Provjerite masku datoteka, polje *Izuzmi*, mogućnost *Podmape*
i gumb *Filtri* (istaknut kad je aktivan). Provjerite i je li *Filtriraj rezultate* prazno.

**Word, Excel ili PDF datoteke nisu promijenjene.** One se samo pretražuju: program ih nikad ne mijenja.

**Čudni znakovi u pregledu.** Datoteka koristi neuobičajeno kodiranje: postavite ga u
*Alati → Postavke → Kodiranje*.

**„Nevažeći izraz”.** Uz uključen *Regex* znakovi poput `( ) [ ] . * + ? \ |` imaju posebno značenje. Da biste ih
tražili doslovno, stavite `\` ispred (`\.` pronalazi točku) ili isključite *Regex*.

**Prvo pretraživanje je sporo.** Obično antivirusni program provjerava svaku datoteku pri otvaranju. Kasnija
pretraživanja u istoj mapi mnogo su brža zahvaljujući priručnoj memoriji pretraživanja.

**Greškom sam nešto zamijenio.** Pritisnite **Ctrl+Z** (*Povijest zamjena*: Ctrl+Shift+Z) ili uzmite datoteke iz mape za sigurnosne kopije.

**Izašla je nova verzija, ali program to ne javlja.** Provjerite je li uključeno *Provjeri ažuriranja pri pokretanju*
(*Alati → Postavke → Općenito → Ažuriranja*) ili upotrijebite *Pomoć → Provjeri ažuriranja*.
Za provjeru je potreban pristup internetu prema github.com.

**Prijava problema ili ideje:** otvorite [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) na GitHubu.

---

RegexReplace Pro je slobodan softver (GNU GPL 3.0). Ako vam je koristan, možete podržati njegov razvoj
[donacijom](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
