# RegexReplace Pro: manual de utilizare

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · **Română** · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Acest manual explică pas cu pas cum se folosește programul. Butoanele și meniurile au numele pe care programul le
afișează în această limbă. Lista de funcții, descărcările și compilarea din codul sursă sunt descrise în
[README](../README.md).

## Cuprins

1. [Instalare și pornire](#s1)
2. [Fereastra principală](#s2)
3. [Prima căutare](#s3)
4. [Opțiuni de căutare](#s4)
5. [Alegerea fișierelor](#s5)
6. [Citirea rezultatelor](#s6)
7. [Înlocuirea](#s7)
8. [Anulare și copii de rezervă](#s8)
9. [Expresii regulate](#s9)
10. [Înlocuire multiplă](#s10)
11. [Editarea fișierelor](#s11)
12. [Căutări salvate și istoric](#s12)
13. [Exportul rezultatelor](#s13)
14. [Setări](#s14)
15. [Linia de comandă](#s15)
16. [Comenzi rapide de la tastatură](#s16)
17. [Întrebări și probleme](#s17)

---

<a name="s1"></a>

## 1. Instalare și pornire

Descărcați fișierul pentru sistemul dvs. de pe pagina
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, program de instalare** (`…-setup.exe`): porniți-l, alegeți limba și dacă instalați doar pentru dvs.
  (fără parolă de administrator) sau pentru toți utilizatorii. Puteți adăuga o pictogramă pe desktop.
- **Windows, portabil** (`…-windows-x64.zip`): dezarhivați-l oriunde, chiar și pe un stick USB, și porniți
  `RegexReplacePro.exe`. Setările sunt păstrate în `settings.dat`, lângă program.
- **Linux**: faceți fișierul `.AppImage` executabil (`chmod +x`) și dați dublu clic pe el.
- **macOS**: deschideți `.dmg` și trageți aplicația în *Aplicații*. Prima dată, dați clic dreapta și alegeți
  *Deschide*.

Pe Windows programul este semnat cu un certificat personal, așa că Windows poate semnala un *editor necunoscut*. Dacă
apare SmartScreen, dați clic pe *Mai multe informații → Rulează oricum*.

Limba programului se poate schimba oricând din *Vizualizare → Limbă*.

**Căutare din Explorer (Windows).** În *Instrumente → Setări → General* bifați *Meniul Explorer*. Apoi
puteți da clic dreapta pe orice folder și alege *Caută aici cu RegexReplace Pro*.

**Actualizări.** Programul vă anunță când apare o versiune nouă: vedeți [capitolul 14](#s14).

<a name="s2"></a>

## 2. Fereastra principală

![Fereastra principală](screenshots/main.png)

De sus în jos:

| Parte | La ce folosește |
|---|---|
| **Caută** | Textul sau expresia regulată căutată. |
| **Înlocuiește** | Textul de înlocuire. Lăsați-l gol pentru a șterge ce s-a găsit. |
| **În dosarul** | Folderul în care se caută. Scrieți-l, alegeți-l cu *Răsfoiește* sau trageți peste el un folder din Explorer. |
| **Fișiere** | Măști de fișiere: ce fișiere se caută, de exemplu `*.py;*.js`. Gol înseamnă toate fișierele. |
| **Exclude** | Foldere care se sar, de exemplu `.git;node_modules`. |
| Butoane de opțiuni | *Ignoră majusculele*, *Cuvânt întreg*, *Regex*, *Punct = tot*, *Subdosare*, *Arhive*, *Office*, *PDF* (vezi [capitolul 4](#s4)). |
| **Caută**, **Înlocuiește tot**, **Înlocuiește în cele bifate** | Cele trei comenzi principale. |
| Lista de rezultate (stânga) | Fiecare fișier găsit, cu liniile găsite dedesubt. |
| **Filtrează rezultatele** | O casetă deasupra listei care ascunde rezultatele care nu vă interesează. |
| Previzualizare (dreapta) | Fișierul selectat, cu numerele liniilor și potrivirile evidențiate. |
| Bara de stare (jos) | Progres, timp scurs, numărul de fișiere și potriviri, butonul *Oprește*. |

Lângă câmpuri sunt butoane mici:

- **ceas**: ultimele valori scrise în acel câmp;
- **stea**: *Căutări salvate* ([capitolul 12](#s12));
- **.\*?**: *Ajutor pentru regex* ([capitolul 9](#s9));
- **A→B**: *Înlocuire multiplă* ([capitolul 10](#s10));
- **Filtre**: doar fișiere cu o anumită dată sau dimensiune ([capitolul 5](#s5)).

Puteți trage linia dintre rezultate și previzualizare pentru a le redimensiona. **F4** ascunde sau afișează
previzualizarea (*Vizualizare → Panoul de previzualizare*).

<a name="s3"></a>

## 3. Prima căutare

1. În **Caută** scrieți cuvântul căutat, de exemplu `TODO`.
2. În **În dosarul** alegeți folderul proiectului dvs.
3. În **Fișiere** scrieți `*.txt` (sau lăsați gol pentru a căuta în toate fișierele).
4. Apăsați **Enter** sau dați clic pe **Caută**.

Rezultatele apar pe măsură ce căutarea avansează. **Esc** (sau *Oprește*) o oprește. Dați clic pe o linie din stânga
și previzualizarea din dreapta o arată în fișierul ei; **F3** și **Shift+F3** trec la potrivirea următoare și
anterioară.

*Caută* nu modifică niciodată nimic: puteți căuta de câte ori vreți fără niciun risc.

<a name="s4"></a>

## 4. Opțiuni de căutare

| Opțiune | Semnificație |
|---|---|
| **Ignoră majusculele** | `Nume`, `nume` și `NUME` sunt la fel. |
| **Cuvânt întreg** | Găsește `cat`, dar nu `category`. Doar la căutarea de text simplu; într-o expresie regulată folosiți `\b`. |
| **Regex** | *Caută* este o expresie regulată (sintaxă Python) în loc de text simplu. |
| **Punct = tot** | Cu *Regex*, punctul `.` se potrivește și cu sfârșitul de linie, deci o potrivire poate cuprinde mai multe linii. |
| **Subdosare** | Caută și în folderele din interiorul folderului ales. |
| **Arhive** | Caută și în `.zip`, `.tar`, `.tar.gz`, `.tgz` și `.tar.bz2` și poate înlocui în ele. |
| **Office** | Caută și în documente Word, Excel, PowerPoint și LibreOffice. **Doar căutare.** |
| **PDF** | Caută și în fișiere PDF. **Doar căutare.** |

Documentele *Office* și *PDF* sunt căutate chiar dacă nu sunt în masca de fișiere, dar **nu sunt modificate
niciodată**: înlocuirile le sar, iar programul anunță acest lucru.

<a name="s5"></a>

## 5. Alegerea fișierelor

**Măști de fișiere** (*Fișiere*). Unul sau mai multe modele separate prin `;`, aplicate numelui fișierului:

| Mască | Fișiere căutate |
|---|---|
| *(gol)* | toate fișierele |
| `*.py` | fișiere Python |
| `*.html;*.css;*.js` | pagini web, stiluri și scripturi |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` este un caracter) |

**Exclude.** Numele folderelor care se sar, separate prin `;`, cu `*` și `?` permise. Implicit se sar `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` și `.vs`.

Butonul **Filtre**:

- **Modificate în ultimele (zile)**: doar fișiere recente;
- **Dimensiune minimă / Dimensiune maximă**: doar fișiere de o anumită dimensiune;
- **Omite ce exclude .gitignore**: pentru programatori, urmează fișierele `.gitignore` ale proiectului.
- **Fișierul conține și / Fișierul nu conține**: caută doar în fișierele care conțin și, sau care nu conțin, un alt text; în arhive se aplică fiecărui fișier conținut.

Filtrele rămân active până le ștergeți (*Resetare*). Cât timp exclud fișiere, butonul *Filtre* este evidențiat,
ca să știți mereu că sunt active.

<a name="s6"></a>

## 6. Citirea rezultatelor

Fiecare fișier din listă arată câte potriviri are; deschideți-l pentru a vedea liniile. Rezumatul de deasupra listei
dă totalurile.

**Previzualizarea** arată tot fișierul cu numerele liniilor, codificarea și tipul de sfârșit de linie, cu fiecare
potrivire evidențiată. Când *Înlocuiește* este completat, o casetă sub previzualizare arată linia selectată înainte (−)
și după (+) modificare, ca să verificați rezultatul înainte de a atinge vreun fișier.

**Filtrează rezultatele** (caseta de deasupra listei, **Ctrl+Shift+F**). În timp ce scrieți, rămân vizibile doar
fișierele și liniile care conțin acel text:

- se uită la calea fișierului și la textul liniilor de rezultat;
- nu face diferența între majuscule și minuscule și ia textul ad litteram (fără regex: `.py` înseamnă ".py");
- când se potrivește numele unui fișier, toate liniile lui rămân vizibile;
- **×** din casetă, sau ștergerea textului, arată din nou totul.

Exemple: cu mii de rezultate, scrieți `\test\` pentru a vedea doar fișierele din folderele *test*, sau `import` pentru
a vedea doar liniile care conțin "import".

> **Important.** Filtrul schimbă doar **ce vedeți**. Nu schimbă ce se înlocuiește: *Înlocuiește tot* înlocuiește în
> toate fișierele găsite, iar *Înlocuiește în cele bifate* în toate fișierele bifate, inclusiv în cele ascunse de filtru.
> Pentru a lăsa un fișier deoparte, debifați-l și folosiți *Înlocuiește în cele bifate*.

**Meniul de clic dreapta** al listei: *Deschide în editor*, *Copiază rândurile*, *Copiază calea fișierului*,
*Bifează selecția*, *Debifează selecția*, *Bifează tot*, *Debifează tot*, *Extinde tot*,
*Restrânge tot*.

**Rezultate foarte mari.** Se listează cel mult 300 de linii pe fișier și 100.000 de linii în total; peste acestea,
potrivirile doar se numără (rezumatul o spune). Înlocuirile și rapoartele includ întotdeauna toate potrivirile.

<a name="s7"></a>

## 7. Înlocuirea

Există două moduri:

- **Înlocuiește tot** (Ctrl+Shift+R): caută din nou și înlocuiește **în toate fișierele găsite**, bifate sau nu.
- **Înlocuiește în cele bifate**: înlocuiește doar ce este bifat în rezultate. Fiecare fișier și fiecare linie are propria
  casetă: debifați ce trebuie să rămână neschimbat. **Bara de spațiu** bifează sau debifează liniile selectate.

**Previzualizarea înlocuirii.** Înainte să se scrie ceva, o fereastră arată modificările fișier cu fișier. O folosesc
*Înlocuiește tot*, *Înlocuiește în cele bifate* și *Înlocuire multiplă*; *Înlocuiește tot* face mai întâi o căutare.
Pentru fiecare fișier vedeți fiecare linie așa cum este acum (−, potrivirea cu roșu) și cum va deveni (+, înlocuirea
cu verde). Antetul arată calea, numărul fișierului din total și câte fișiere sunt deja confirmate; fereastra spune și
dacă se vor face copii de siguranță.

- **Înlocuiește în acest fișier** (Enter): confirmă acest fișier și îl arată pe următorul;
- **Sari peste acest fișier**: lasă acest fișier neschimbat;
- **Înlocuiește în toate fișierele rămase**: confirmă acest fișier și toate cele care urmează;
- **Anulează**: nu înlocuiește nimic. Dacă unele fișiere sunt deja confirmate, programul întreabă mai întâi:
  *Înlocuiește* (doar acele fișiere), *Nu înlocui nimic* sau *Anulează* (înapoi la previzualizare).

Nimic nu se scrie până la sfârșit. Documentele *Office* și *PDF* nu sunt arătate, pentru că nu sunt modificate
niciodată. Debifați *Afișează această previzualizare înainte de fiecare înlocuire* pentru a dezactiva previzualizarea și reactivați-o în
*Instrumente → Setări → General → Previzualizarea înlocuirii*. Fără previzualizare, programul cere doar o
confirmare și spune dacă se vor face copii de siguranță.

Modul de lucru recomandat:

1. completați *Caută* și *Înlocuiește* și dați clic pe **Caută**;
2. uitați-vă la rezultate și la caseta înainte/după de sub previzualizare;
3. debifați ce nu trebuie să se schimbe;
4. faceți clic pe **Înlocuiește tot** sau **Înlocuiește în cele bifate** și verificați fiecare fișier în fereastra de previzualizare.

Dacă schimbați *Caută* sau opțiunile după căutare, *Înlocuiește în cele bifate* vă cere să căutați din nou, ca să nu
înlocuiască niciodată altceva decât ați bifat. Un fișier modificat de alt program după căutare nu este atins.

Fișierele se salvează în codificarea lor originală și cu sfârșiturile de linie originale (Windows sau Unix).

<a name="s8"></a>

## 8. Anulare și copii de rezervă

- **Anulează** (Ctrl+Z sau *Căutare → Anulează ultima înlocuire*) restaurează fișierele modificate de ultima
  înlocuire.
- **Istoricul înlocuirilor** (Ctrl+Shift+Z): Aici se păstrează originalele fișierelor modificate de ultimele înlocuiri: le puteți restaura și după închiderea programului. Dacă unele fișiere au fost modificate ulterior, programul vă avertizează și le puteți lăsa așa cum sunt. Numărul de înlocuiri păstrate se alege în *Instrumente → Setări → General → Istoricul înlocuirilor*.
- **Copii de rezervă**: în *Instrumente → Setări → General → Dosar de rezervă* alegeți un folder. Fiecare
  fișier este copiat acolo, cu structura sa de foldere, înainte de a fi modificat. Aceste copii rămân și după
  închiderea programului.

Pentru lucrări importante, setați un folder de copii de rezervă sau folosiți un sistem de control al versiunilor
precum Git.

<a name="s9"></a>

## 9. Expresii regulate

Activați **Regex** pentru a folosi expresii regulate (sintaxa `re` din Python). Câteva exemple:

| Expresie | Găsește |
|---|---|
| `colou?r` | `color` și `colour` |
| `\d+` | una sau mai multe cifre |
| `\bv\d+\.\d+` | versiuni precum `v1.2`, `v10.0` |
| `^\s*#` | linii care încep cu `#` (comentarii) |
| `\w+@\w+\.\w+` | adrese de e-mail simple |
| `(\d{2})/(\d{2})/(\d{4})` | date precum `31/12/2026`, cu trei grupuri |

**Înlocuire cu grupuri.** În *Înlocuiește*, `\1` este **întreaga potrivire**, iar `\2`, `\3`, … sunt grupurile dintre
paranteze ale expresiei dvs., în ordine. Exemplu: pentru a transforma `31/12/2026` în `2026-12-31`:

- Caută: `(\d{2})/(\d{2})/(\d{4})`
- Înlocuiește: `\4-\3-\2`

`\n` în înlocuire este un sfârșit de linie. Fără *Regex*, înlocuirea este folosită exact cum a fost scrisă.

| Înlocuiește | |
|---|---|
| `\U` | de aici până la \E: majuscule |
| `\L` | de aici până la \E: minuscule |
| `\E` | sfârșitul lui \U sau \L |
| `\u` | litera următoare majusculă |
| `\l` | litera următoare minusculă |
| `\i` | contor: 1, 2, 3… (reîncepe în fiecare fișier) |
| `\i{001}` | contor cu zerouri în față: 001, 002 |
| `\i{10,5}` | contor de la 10, din 5 în 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Ajutor pentru regex** (**F2** sau butonul *.\*?*). Explică expresia bucată cu bucată, vă lasă să o încercați pe propriul
text și arată rezultatul înlocuirii înainte de a atinge vreun fișier. În stânga sunt modele gata făcute pentru adrese
de e-mail, URL-uri, date, numere și altele.

![Asistent regex](screenshots/regex-helper.png)

**Tutorial despre expresii regulate** (**F1**, *Ajutor → Tutorial despre expresii regulate*). Unsprezece lecții scurte, de la noțiunile de bază
până la înlocuiri cu grupuri. Fiecare exemplu se deschide în asistentul regex cu un clic.

<a name="s10"></a>

## 10. Înlocuire multiplă

Butonul **A→B** (sau **Ctrl+M**): *Înlocuire multiplă*. O listă de perechi caută → înlocuiește, aplicate împreună
într-o singură trecere.

- Fiecare rând are propriile opțiuni *Regex*, *Ignoră majusculele* și *Cuvânt întreg*.
- Toate rândurile lucrează pe textul original, așa că `A→B` și `B→A` chiar schimbă între ele două cuvinte.
- Când două rânduri găsesc text suprapus, câștigă cel care începe primul, apoi cel mai lung.
- Puteți lipi rânduri din Excel sau importa și exporta lista ca CSV (*Importă*, *Exportă*).
- **Caută** arată ce s-ar schimba; **Înlocuiește tot** aplică lista.

Exemplu: traducerea a trei etichete pe un întreg site web dintr-odată:

| Caută | Înlocuiește |
|---|---|
| `Home` | `Acasă` |
| `Contact us` | `Contact` |
| `Search` | `Căutare` |

<a name="s11"></a>

## 11. Editarea fișierelor

- **Dublu clic pe o linie de rezultat**: fișierul se deschide în editorul dvs. la acea linie (Notepad++ sare direct la
  ea). Alegeți editorul în *Instrumente → Setări → General → Editor extern*; fără el se folosește
  editorul de text implicit.
- **Dublu clic în previzualizare** (sau *Editează aici*): se deschide un editor rapid cu 30 de linii în jurul liniei
  pe care ați dat clic. **Ctrl+S** salvează, **Esc** închide. Păstrează codificarea și sfârșiturile de linie ale
  fișierului și nu atinge fișierul dacă între timp un alt program l-a modificat.

<a name="s12"></a>

## 12. Căutări salvate și istoric

**Căutări salvate** (butonul stea, **Ctrl+S** pentru salvare, **Ctrl+O** pentru deschidere). Păstrează textul
căutat, înlocuirea, folderul, măștile, opțiunile și filtrele sub un nume ales de dvs. Deschiderea uneia completează
câmpurile fără a porni căutarea, ca să le puteți verifica mai întâi.

**Istoric.** Fiecare câmp își amintește ultimele valori (până la 100). Dați clic pe butonul ceas pentru a le vedea
sau începeți să scrieți pentru sugestii. În *Instrumente → Istoric* (**Ctrl+H**) le puteți edita, reordona,
elimina sau goli.

<a name="s13"></a>

## 13. Exportul rezultatelor

*Fișier → Exportă rezultatele* (**Ctrl+E**). Formatul urmează extensia aleasă:

- **Excel** (`.xlsx`): potriviri evidențiate și cu filtre, plus foi cu fișierele, setările căutării și eventualele
  erori;
- **HTML**: o singură pagină pentru orice browser, cu căi pe care se poate da clic;
- **CSV**, **JSON** sau **text**, pentru alte programe.

Raportul conține întotdeauna toate potrivirile, chiar și pe cele de peste cele 300 de linii pe fișier afișate în
listă.

<a name="s14"></a>

## 14. Setări

*Instrumente → Setări* (**Ctrl+,**). Fiecare modificare se aplică imediat.

- **General**: *Editor extern*, *Dosar de rezervă*, *Istoricul înlocuirilor*, *Temă*, *Limbă*, *Cache de căutare*,
  *Procese de căutare*, *Meniul Explorer*, *Actualizări*.
- **Codificare**: fișierele sunt citite mai întâi ca UTF-8; dacă nu reușește, codificarea este detectată automat
  sau programul încearcă pe rând codificările preferate. Schimbați-le doar dacă unele fișiere arată caractere greșite.
- **Istoric**: listele cu valorile anterioare ale fiecărui câmp.

**Teme și limbi.** *Vizualizare → Temă* oferă peste 70 de teme deschise și închise (trecând cu mouse-ul se vede o
previzualizare); *Vizualizare → Limbă* oferă 47 de limbi. Ambele pot urma Windows (*Ca Windows*).

**Actualizări.** La pornire, cel mult o dată pe zi, programul întreabă GitHub care este cea mai nouă Release;
trimite doar numele și versiunea programului, nicio dată personală. Dacă Release-ul este mai nou, un mesaj oferă
*Descarcă* (deschide pagina Release-ului în browser: nimic nu se descarcă și nu se instalează automat),
*Sari peste această versiune* (fără alte anunțuri automate pentru acea versiune) și *Mai târziu*.
*Ajutor → Caută actualizări* verifică imediat și spune întotdeauna rezultatul. În
*Instrumente → Setări → General → Actualizări*, *Caută actualizări la pornire* pornește sau oprește
verificarea automată, iar *Caută acum* verifică imediat.

**Mutarea pe alt PC.** *Instrumente → Exportă setările* salvează tot (istoric, căutări salvate, opțiuni) într-un
fișier; *Instrumente → Importă setările* îl încarcă pe celălalt PC.

**Unde sunt setările:** `%APPDATA%\RegexReplacePro` (Windows cu program de instalare), lângă program (versiunea
portabilă), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Instrumente → Deschide dosarul setărilor* îl deschide.

<a name="s15"></a>

## 15. Linia de comandă

`rdr` folosește același motor ca fereastra, pentru scripturi și sarcini programate. `rdr --help` listează toate
opțiunile.

    rdr "TODO" C:\project -m "*.py;*.js"                căutare
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             căutare regex, cu raport Excel
    rdr "old" . -r "new"                                arată ce s-ar schimba
    rdr "old" . -r "new" --apply --backup D:\copies     înlocuiește, păstrând copii ale originalelor
    rdr --saved "Nume" -o report.csv                    rulează o căutare salvată în program

**Fără `--apply` nu se modifică nimic.** Înlocuirile făcute din linia de comandă nu pot fi anulate din fereastră, deci
folosiți `--backup`. Coduri de ieșire: 0 găsit, 1 nimic găsit, 2 erori.

<a name="s16"></a>

## 16. Comenzi rapide de la tastatură

| Tastă | Acțiune |
|---|---|
| Enter (în câmpuri) / Ctrl+Enter | Caută |
| Esc | Oprește |
| F3 / Shift+F3 | Potrivirea următoare / Potrivirea anterioară |
| Ctrl+F | Câmpul Caută |
| Ctrl+Shift+F | Filtrează rezultatele |
| Ctrl+Shift+R | Înlocuiește tot |
| Ctrl+Z | Anulează ultima înlocuire |
| Ctrl+Shift+Z | Istoricul înlocuirilor |
| Ctrl+M | Înlocuire multiplă |
| Ctrl+S / Ctrl+O | Salvează această căutare / Căutări salvate |
| Ctrl+E | Exportă rezultatele |
| Ctrl+H | Istoric |
| Ctrl+, | Setări |
| F1 | Tutorial despre expresii regulate |
| F2 | Ajutor pentru regex |
| F4 | Panoul de previzualizare |
| Enter (Previzualizarea înlocuirii) | Înlocuiește în acest fișier |
| Bara de spațiu | Bifează selecția / Debifează selecția |
| Ctrl+Q | Ieșire |

<a name="s17"></a>

## 17. Întrebări și probleme

**Un fișier pe care îl așteptam lipsește din rezultate.** Verificați masca de fișiere, câmpul *Exclude*, opțiunea
*Subdosare* și butonul *Filtre* (evidențiat când este activ). Verificați și că *Filtrează rezultatele* este
gol.

**Fișierele Word, Excel sau PDF nu s-au modificat.** Ele sunt doar căutate: programul nu le modifică niciodată.

**Caractere ciudate în previzualizare.** Fișierul folosește o codificare neobișnuită: setați-o în
*Instrumente → Setări → Codificare*.

**„Expresie nevalidă”.** Cu *Regex* activ, caractere precum `( ) [ ] . * + ? \ |` au o semnificație specială.
Pentru a le căuta ca atare, puneți `\` în fața lor (`\.` găsește un punct) sau dezactivați *Regex*.

**Prima căutare este lentă.** De obicei antivirusul verifică fiecare fișier când este deschis. Căutările următoare în
același folder sunt mult mai rapide datorită memoriei cache de căutare.

**Am înlocuit ceva din greșeală.** Apăsați **Ctrl+Z** (*Istoricul înlocuirilor*: Ctrl+Shift+Z) sau luați fișierele din folderul de copii de rezervă.

**A apărut o versiune nouă, dar programul nu o anunță.** Verificați dacă *Caută actualizări la pornire* este
activat (*Instrumente → Setări → General → Actualizări*) sau folosiți *Ajutor → Caută actualizări*.
Verificarea are nevoie de acces la internet către github.com.

**Raportarea unei probleme sau a unei idei:** deschideți un
[issue](https://github.com/GualinoStefano/RegexReplacePro/issues) pe GitHub.

---

RegexReplace Pro este software liber (GNU GPL 3.0). Dacă vă este util, puteți sprijini dezvoltarea lui printr-o
[donație](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
