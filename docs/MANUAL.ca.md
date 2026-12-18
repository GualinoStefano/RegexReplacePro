# RegexReplace Pro: manual d'usuari

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · **Català** · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Aquest manual explica pas a pas com fer servir el programa. Els botons i els menús tenen els noms que el programa
mostra en aquesta llengua. Per a la llista de funcions, les baixades i la compilació des del codi font, vegeu el
[README](../README.md).

## Índex

1. [Instal·lació i inici](#s1)
2. [La finestra principal](#s2)
3. [La primera cerca](#s3)
4. [Opcions de cerca](#s4)
5. [Triar els fitxers](#s5)
6. [Llegir els resultats](#s6)
7. [Substituir](#s7)
8. [Desfer i còpies de seguretat](#s8)
9. [Expressions regulars](#s9)
10. [Substitució múltiple](#s10)
11. [Editar fitxers](#s11)
12. [Cerques desades i historial](#s12)
13. [Exportar els resultats](#s13)
14. [Configuració](#s14)
15. [Línia d'ordres](#s15)
16. [Dreceres de teclat](#s16)
17. [Preguntes i problemes](#s17)

---

<a name="s1"></a>

## 1. Instal·lació i inici

Baixeu el fitxer per al vostre sistema des de la pàgina
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, instal·lador** (`…-setup.exe`): executeu-lo, trieu la llengua i si voleu instal·lar-lo només per a
  vosaltres (sense contrasenya d'administrador) o per a tots els usuaris. Podeu afegir una icona a l'escriptori.
- **Windows, portable** (`…-windows-x64.zip`): descomprimiu-lo on vulgueu, fins i tot en una memòria USB, i inicieu
  `RegexReplacePro.exe`. La configuració es desa a `settings.dat`, al costat del programa.
- **Linux**: feu executable el fitxer `.AppImage` (`chmod +x`) i feu-hi doble clic.
- **macOS**: obriu el `.dmg` i arrossegueu l'aplicació a *Aplicacions*. La primera vegada, feu clic dret i trieu
  *Obre*.

A Windows el programa està signat amb un certificat personal, per això Windows pot indicar un *editor desconegut*. Si
apareix SmartScreen, feu clic a *Més informació → Executa igualment*.

La llengua del programa es pot canviar en qualsevol moment a *Visualitza → Idioma*.

**Cercar des de l'Explorador de fitxers (Windows).** A *Eines → Configuració → General* marqueu
*Menú de l'Explorador*. Després podreu fer clic dret a qualsevol carpeta i triar *Cerca aquí amb RegexReplace Pro*.

**Actualitzacions.** El programa us avisa quan surt una versió nova: vegeu el [capítol 14](#s14).

<a name="s2"></a>

## 2. La finestra principal

![Finestra principal](screenshots/main.png)

De dalt a baix:

| Part | Per a què serveix |
|---|---|
| **Cerca** | El text o l'expressió regular que es cerca. |
| **Substitueix** | El text de substitució. Deixeu-lo buit per esborrar el que es trobi. |
| **A la carpeta** | La carpeta on es cerca. Escriviu-la, trieu-la amb *Navega* o arrossegueu-hi una carpeta de l'Explorador. |
| **Fitxers** | Màscares de fitxer: quins fitxers es cerquen, per exemple `*.py;*.js`. Buit vol dir tots els fitxers. |
| **Exclou** | Carpetes que se salten, per exemple `.git;node_modules`. |
| Botons d'opció | *Ignora majúscules*, *Paraula sencera*, *Regex*, *Punt = tot*, *Subcarpetes*, *Arxius comprimits*, *Office*, *PDF* (vegeu el [capítol 4](#s4)). |
| **Cerca**, **Substitueix-ho tot**, **Substitueix als marcats** | Les tres ordres principals. |
| Llista de resultats (esquerra) | Cada fitxer trobat, amb les línies trobades a sota. |
| **Filtra els resultats** | Un quadre damunt de la llista que amaga els resultats que no us interessen. |
| Previsualització (dreta) | El fitxer seleccionat, amb números de línia i les coincidències ressaltades. |
| Barra d'estat (a baix) | Progrés, temps transcorregut, nombre de fitxers i coincidències, botó *Atura*. |

Al costat dels camps hi ha botons petits:

- **rellotge**: les darreres entrades escrites en aquell camp;
- **estrella**: *Cerques desades* ([capítol 12](#s12));
- **.\*?**: *Ajuda per a regex* ([capítol 9](#s9));
- **A→B**: *Substitució múltiple* ([capítol 10](#s10));
- **Filtres**: només fitxers d'una data o mida determinades ([capítol 5](#s5)).

Podeu arrossegar la línia entre els resultats i la previsualització per canviar-ne la mida. **F4** amaga o mostra la
previsualització (*Visualitza → Tauler de previsualització*).

<a name="s3"></a>

## 3. La primera cerca

1. A **Cerca** escriviu la paraula que cerqueu, per exemple `TODO`.
2. A **A la carpeta** trieu la carpeta del vostre projecte.
3. A **Fitxers** escriviu `*.txt` (o deixeu-lo buit per cercar en tots els fitxers).
4. Premeu **Retorn** o feu clic a **Cerca**.

Els resultats apareixen mentre la cerca avança. **Esc** (o *Atura*) l'atura. Feu clic en una línia a l'esquerra i
la previsualització de la dreta la mostra en el seu fitxer; **F3** i **Maj+F3** van a la coincidència següent i
anterior.

*Cerca* no modifica mai res: podeu cercar tantes vegades com vulgueu sense risc.

<a name="s4"></a>

## 4. Opcions de cerca

| Opció | Significat |
|---|---|
| **Ignora majúscules** | `Nom`, `nom` i `NOM` són iguals. |
| **Paraula sencera** | Troba `cat` però no `category`. Només en cerques de text simple; en una regex feu servir `\b`. |
| **Regex** | *Cerca* és una expressió regular (sintaxi de Python) en lloc de text simple. |
| **Punt = tot** | Amb *Regex*, el punt `.` també coincideix amb els salts de línia, de manera que una coincidència pot ocupar diverses línies. |
| **Subcarpetes** | Cerca també a les carpetes de dins de la carpeta triada. |
| **Arxius comprimits** | Cerca també dins de `.zip`, `.tar`, `.tar.gz`, `.tgz` i `.tar.bz2`, i hi pot substituir. |
| **Office** | Cerca també en documents de Word, Excel, PowerPoint i LibreOffice. **Només cerca.** |
| **PDF** | Cerca també en fitxers PDF. **Només cerca.** |

Els documents *Office* i *PDF* es cerquen encara que no siguin a la màscara de fitxers, però **no es modifiquen
mai**: les substitucions se'ls salten, i el programa ho indica.

<a name="s5"></a>

## 5. Triar els fitxers

**Màscares de fitxer** (*Fitxers*). Un o més patrons separats per `;`, aplicats al nom del fitxer:

| Màscara | Fitxers cercats |
|---|---|
| *(buit)* | tots els fitxers |
| `*.py` | fitxers de Python |
| `*.html;*.css;*.js` | pàgines web, estils i scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` és un caràcter) |

**Exclou.** Noms de les carpetes que se salten, separats per `;`, amb `*` i `?` permesos. Per defecte se salten
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` i `.vs`.

Botó **Filtres**:

- **Modificats en els últims (dies)**: només fitxers recents;
- **Mida mínima / Mida màxima**: només fitxers d'una mida determinada;
- **Omet el que exclou .gitignore**: per a programadors, segueix els fitxers `.gitignore` del projecte.
- **El fitxer també conté / El fitxer no conté**: cerca només als fitxers que també contenen, o que no contenen, un altre text; als arxius comprimits s'aplica a cada fitxer contingut.

Els filtres continuen actius fins que els esborreu (*Restableix*). Mentre exclouen fitxers, el botó *Filtres* apareix
ressaltat, així sempre sabeu que estan actius.

<a name="s6"></a>

## 6. Llegir els resultats

Cada fitxer de la llista mostra quantes coincidències té; obriu-lo per veure les línies. El resum de damunt de la
llista dona els totals.

**La previsualització** mostra tot el fitxer amb números de línia, la codificació i el tipus de salt de línia, i cada
coincidència ressaltada. Quan *Substitueix* està emplenat, un quadre sota la previsualització mostra la línia
seleccionada abans (−) i després (+) del canvi, per comprovar el resultat abans de tocar cap fitxer.

**Filtra els resultats** (el quadre damunt de la llista, **Ctrl+Maj+F**). Mentre escriviu, només queden visibles els
fitxers i les línies que contenen aquell text:

- mira el camí del fitxer i el text de les línies de resultat;
- no distingeix majúscules i minúscules i pren el text literalment (sense regex: `.py` vol dir ".py");
- quan coincideix el nom d'un fitxer, totes les seves línies queden visibles;
- la **×** del quadre, o esborrar el text, ho torna a mostrar tot.

Exemples: amb milers de resultats, escriviu `\test\` per veure només els fitxers de carpetes *test*, o `import` per
veure només les línies que contenen "import".

> **Important.** El filtre només canvia **el que veieu**. No canvia el que se substitueix: *Substitueix-ho tot*
> substitueix en tots els fitxers trobats, i *Substitueix als marcats* en tots els fitxers marcats, inclosos els que
> el filtre amaga. Per deixar fora un fitxer, desmarqueu-lo i feu servir *Substitueix als marcats*.

**Menú del clic dret** de la llista: *Obre a l'editor*, *Copia les línies*, *Copia el camí del fitxer*,
*Marca la selecció*, *Desmarca la selecció*, *Marca-ho tot*, *Desmarca-ho tot*, *Desplega-ho tot*,
*Plega-ho tot*.

**Resultats molt grans.** Es llisten com a màxim 300 línies per fitxer i 100.000 línies en total; més enllà, les
coincidències només es compten (el resum ho indica). Les substitucions i els informes sempre inclouen totes les
coincidències.

<a name="s7"></a>

## 7. Substituir

Hi ha dues maneres:

- **Substitueix-ho tot** (Ctrl+Maj+R): torna a cercar i substitueix **en tots els fitxers trobats**, marcats o no.
- **Substitueix als marcats**: substitueix només el que està marcat als resultats. Cada fitxer i cada línia té la seva
  pròpia casella: desmarqueu el que ha de quedar igual. La **barra d'espai** marca o desmarca les línies
  seleccionades.

**Previsualització de la substitució.** Abans d'escriure res, una finestra mostra els canvis fitxer per fitxer. La fan servir
*Substitueix-ho tot*, *Substitueix als marcats* i *Substitució múltiple*; *Substitueix-ho tot* primer fa una cerca. A cada
fitxer veieu cada línia tal com és ara (−, coincidència en vermell) i com quedarà (+, substitució en verd). La
capçalera mostra el camí, el número del fitxer sobre el total i quants fitxers ja estan confirmats; la finestra també
indica si es faran còpies de seguretat.

- **Substitueix en aquest fitxer** (Retorn): confirma aquest fitxer i mostra el següent;
- **Omet aquest fitxer**: deixa aquest fitxer sense canvis;
- **Substitueix en tots els fitxers restants**: confirma aquest fitxer i tots els següents;
- **Cancel·la**: no substitueix res. Si ja hi ha fitxers confirmats, el programa pregunta abans: *Substitueix* (només
  aquests fitxers), *No substitueixis res* o *Cancel·la* (tornar a la previsualització).

No s'escriu res fins al final. Els documents *Office* i *PDF* no es mostren, perquè no es modifiquen mai.
Desmarqueu *Mostra aquesta previsualització abans de cada substitució* per desactivar la previsualització, i torneu-la a activar a
*Eines → Configuració → General → Previsualització de la substitució*. Sense previsualització, el programa només demana una
confirmació i indica si es faran còpies de seguretat.

Manera de treballar recomanada:

1. empleneu *Cerca* i *Substitueix* i feu clic a **Cerca**;
2. mireu els resultats i el quadre abans/després sota la previsualització;
3. desmarqueu el que no ha de canviar;
4. feu clic a **Substitueix-ho tot** o **Substitueix als marcats** i reviseu cada fitxer a la finestra de previsualització.

Si canvieu *Cerca* o les opcions després de cercar, *Substitueix als marcats* us demana que torneu a cercar, perquè
no substitueixi mai una cosa diferent del que heu marcat. Un fitxer modificat per un altre programa després de la
cerca no es toca.

Els fitxers es desen amb la seva codificació original i els seus salts de línia originals (Windows o Unix).

<a name="s8"></a>

## 8. Desfer i còpies de seguretat

- **Desfés** (Ctrl+Z, o *Cerca → Desfés l'última substitució*) restaura els fitxers canviats per la darrera
  substitució.
- **Historial de substitucions** (Ctrl+Shift+Z): Aquí es conserven els originals dels fitxers modificats per les últimes substitucions: podeu restaurar-los fins i tot després de tancar el programa. Si alguns fitxers s'han modificat després, el programa avisa i els podeu deixar com estan. El nombre de substitucions que es conserven es tria a *Eines → Configuració → General → Historial de substitucions*.
- **Còpies de seguretat**: a *Eines → Configuració → General → Carpeta de còpia de seguretat* trieu una carpeta. Cada
  fitxer s'hi copia, amb la seva estructura de carpetes, abans de modificar-lo. Aquestes còpies es conserven després
  de tancar el programa.

Per a feines importants, configureu una carpeta de còpies o feu servir un sistema de control de versions com Git.

<a name="s9"></a>

## 9. Expressions regulars

Activeu **Regex** per fer servir expressions regulars (sintaxi `re` de Python). Alguns exemples:

| Expressió | Troba |
|---|---|
| `colou?r` | `color` i `colour` |
| `\d+` | un o més dígits |
| `\bv\d+\.\d+` | versions com `v1.2`, `v10.0` |
| `^\s*#` | línies que comencen per `#` (comentaris) |
| `\w+@\w+\.\w+` | adreces electròniques senzilles |
| `(\d{2})/(\d{2})/(\d{4})` | dates com `31/12/2026`, amb tres grups |

**Substitució amb grups.** A *Substitueix*, `\1` és **tota la coincidència**, i `\2`, `\3`, … són els grups entre
parèntesis de la vostra expressió, per ordre. Exemple: per convertir `31/12/2026` en `2026-12-31`:

- Cerca: `(\d{2})/(\d{2})/(\d{4})`
- Substitueix: `\4-\3-\2`

`\n` a la substitució és un salt de línia. Sense *Regex*, la substitució es fa servir exactament tal com s'ha
escrit.

| Substitueix | |
|---|---|
| `\U` | d’aquí a \E: majúscules |
| `\L` | d’aquí a \E: minúscules |
| `\E` | final de \U o \L |
| `\u` | lletra següent en majúscula |
| `\l` | lletra següent en minúscula |
| `\i` | comptador: 1, 2, 3… (torna a començar a cada fitxer) |
| `\i{001}` | comptador amb zeros al davant: 001, 002 |
| `\i{10,5}` | comptador des de 10, de 5 en 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Ajuda per a regex** (**F2** o el botó *.\*?*). Explica la vostra expressió part per part, us deixa provar-la amb el
vostre propi text i mostra el resultat de la substitució abans de tocar cap fitxer. A l'esquerra hi ha patrons
preparats per a adreces electròniques, URL, dates, nombres i més.

![Assistent de regex](screenshots/regex-helper.png)

**Tutorial d'expressions regulars** (**F1**, *Ajuda → Tutorial d'expressions regulars*). Onze lliçons breus, des dels fonaments fins a les
substitucions amb grups. Cada exemple s'obre a l'assistent de regex amb un clic.

<a name="s10"></a>

## 10. Substitució múltiple

Botó **A→B** (o **Ctrl+M**): *Substitució múltiple*. Una llista de parells cerca → substitueix, aplicats junts en una
sola passada.

- Cada fila té les seves pròpies opcions *Regex*, *Ignora majúscules* i *Paraula sencera*.
- Totes les files treballen sobre el text original, així que `A→B` i `B→A` intercanvien de debò dues paraules.
- Quan dues files troben text superposat, guanya la que comença abans, i després la més llarga.
- Podeu enganxar files des d'Excel, o importar i exportar la llista com a CSV (*Importa*, *Exporta*).
- **Cerca** mostra què canviaria; **Substitueix-ho tot** aplica la llista.

Exemple: traduir tres etiquetes de tot un lloc web d'un cop:

| Cerca | Substitueix |
|---|---|
| `Home` | `Inici` |
| `Contact us` | `Contacte` |
| `Search` | `Cerca` |

<a name="s11"></a>

## 11. Editar fitxers

- **Doble clic en una línia de resultats**: el fitxer s'obre al vostre editor en aquella línia (Notepad++ hi va
  directament). Trieu l'editor a *Eines → Configuració → General → Editor extern*; si no n'hi ha
  cap, es fa servir l'editor de text predeterminat.
- **Doble clic a la previsualització** (o *Edita aquí*): s'obre un editor ràpid amb 30 línies al voltant de la
  línia clicada. **Ctrl+S** desa, **Esc** tanca. Conserva la codificació i els salts de línia del fitxer, i no toca
  el fitxer si un altre programa l'ha canviat mentrestant.

<a name="s12"></a>

## 12. Cerques desades i historial

**Cerques desades** (botó d'estrella, **Ctrl+S** per desar, **Ctrl+O** per obrir). Guarden el text cercat, la
substitució, la carpeta, les màscares, les opcions i els filtres amb el nom que vulgueu. En obrir-ne una s'emplenen
els camps sense iniciar la cerca, perquè els pugueu revisar primer.

**Historial.** Cada camp recorda les darreres entrades (fins a 100). Feu clic al botó del rellotge per veure-les, o
comenceu a escriure per obtenir suggeriments. A *Eines → Historial* (**Ctrl+H**) les podeu editar, reordenar,
eliminar o buidar.

<a name="s13"></a>

## 13. Exportar els resultats

*Fitxer → Exporta els resultats* (**Ctrl+E**). El format segueix l'extensió que trieu:

- **Excel** (`.xlsx`): coincidències ressaltades i amb filtres, més fulls amb els fitxers, la configuració de la cerca
  i els possibles errors;
- **HTML**: una sola pàgina per a qualsevol navegador, amb camins clicables;
- **CSV**, **JSON** o **text**, per a altres programes.

L'informe conté sempre totes les coincidències, fins i tot les que passen de les 300 línies per fitxer de la llista.

<a name="s14"></a>

## 14. Configuració

*Eines → Configuració* (**Ctrl+,**). Cada canvi s'aplica de seguida.

- **General**: *Editor extern*, *Carpeta de còpia de seguretat*, *Historial de substitucions*, *Tema*, *Idioma*, *Memòria cau de cerca*,
  *Processos de cerca*, *Menú de l'Explorador*, *Actualitzacions*.
- **Codificació**: els fitxers es llegeixen primer com a UTF-8; si falla, la codificació es detecta automàticament,
  o el programa prova per ordre les codificacions preferides. Canvieu-les només si alguns fitxers mostren caràcters
  incorrectes.
- **Historial**: les llistes d'entrades anteriors de cada camp.

**Temes i llengües.** *Visualitza → Tema* ofereix més de 70 temes clars i foscos (en passar-hi per sobre se'n veu
la previsualització); *Visualitza → Idioma* ofereix 47 llengües. Tots dos poden seguir Windows
(*Com Windows*).

**Actualitzacions.** En iniciar-se, com a molt un cop al dia, el programa pregunta a GitHub quina és l'última
Release; només envia el nom i la versió del programa, cap dada personal. Si la Release és més recent, un missatge
ofereix *Baixa* (obre la pàgina de la Release al navegador: no es baixa ni s'instal·la res automàticament),
*Omet aquesta versió* (cap més avís automàtic per a aquesta versió) i *Més tard*.
*Ajuda → Cerca actualitzacions* comprova al moment i sempre n'indica el resultat. A
*Eines → Configuració → General → Actualitzacions*, *Cerca actualitzacions en iniciar* activa o desactiva la
comprovació automàtica, i *Cerca ara* comprova al moment.

**Passar a un altre PC.** *Eines → Exporta la configuració* desa tot (historial, cerques desades, opcions) en un
fitxer; *Eines → Importa la configuració* el carrega a l'altre PC.

**On es desa la configuració:** `%APPDATA%\RegexReplacePro` (Windows amb instal·lador), al costat del programa
(versió portable), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Eines → Obre la carpeta de configuració* l'obre.

<a name="s15"></a>

## 15. Línia d'ordres

`rdr` fa servir el mateix motor que la finestra, per a scripts i tasques programades. `rdr --help` mostra totes les
opcions.

    rdr "TODO" C:\project -m "*.py;*.js"                cerca
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             cerca regex, amb informe Excel
    rdr "old" . -r "new"                                mostra què canviaria
    rdr "old" . -r "new" --apply --backup D:\copies     substitueix, conservant còpies dels originals
    rdr --saved "Nom" -o report.csv                     executa una cerca desada al programa

**Sense `--apply` no es modifica res.** Les substitucions fetes des de la línia d'ordres no es poden desfer des de la
finestra, així que feu servir `--backup`. Codis de sortida: 0 trobat, 1 res trobat, 2 errors.

<a name="s16"></a>

## 16. Dreceres de teclat

| Tecla | Acció |
|---|---|
| Retorn (als camps) / Ctrl+Retorn | Cerca |
| Esc | Atura |
| F3 / Maj+F3 | Coincidència següent / Coincidència anterior |
| Ctrl+F | Camp Cerca |
| Ctrl+Maj+F | Filtra els resultats |
| Ctrl+Maj+R | Substitueix-ho tot |
| Ctrl+Z | Desfés l'última substitució |
| Ctrl+Shift+Z | Historial de substitucions |
| Ctrl+M | Substitució múltiple |
| Ctrl+S / Ctrl+O | Desa aquesta cerca / Cerques desades |
| Ctrl+E | Exporta els resultats |
| Ctrl+H | Historial |
| Ctrl+, | Configuració |
| F1 | Tutorial d'expressions regulars |
| F2 | Ajuda per a regex |
| F4 | Tauler de previsualització |
| Retorn (Previsualització de la substitució) | Substitueix en aquest fitxer |
| Barra d'espai | Marca la selecció / Desmarca la selecció |
| Ctrl+Q | Surt |

<a name="s17"></a>

## 17. Preguntes i problemes

**Falta un fitxer que esperava als resultats.** Reviseu la màscara de fitxers, el camp *Exclou*, l'opció
*Subcarpetes* i el botó *Filtres* (ressaltat quan és actiu). Comproveu també que *Filtra els resultats* és buit.

**Els fitxers de Word, Excel o PDF no han canviat.** Només s'hi cerca: el programa no els modifica mai.

**Caràcters estranys a la previsualització.** El fitxer fa servir una codificació poc habitual: configureu-la a
*Eines → Configuració → Codificació*.

**«Expressió no vàlida».** Amb *Regex* activat, caràcters com `( ) [ ] . * + ? \ |` tenen un significat especial.
Per cercar-los literalment, poseu-hi `\` al davant (`\.` troba un punt) o desactiveu *Regex*.

**La primera cerca és lenta.** Normalment l'antivirus revisa cada fitxer en obrir-lo. Les cerques següents a la
mateixa carpeta són molt més ràpides gràcies a la memòria cau de cerca.

**He substituït una cosa per error.** Premeu **Ctrl+Z** (*Historial de substitucions*: Ctrl+Shift+Z), o recupereu els fitxers de la carpeta de còpies de seguretat.

**Ha sortit una versió nova però el programa no ho diu.** Comproveu que *Cerca actualitzacions en iniciar* estigui
activat (*Eines → Configuració → General → Actualitzacions*), o feu servir *Ajuda → Cerca actualitzacions*.
La comprovació necessita accés a internet cap a github.com.

**Informar d'un problema o una idea:** obriu un [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) a
GitHub.

---

RegexReplace Pro és programari lliure (GNU GPL 3.0). Si us és útil, podeu donar suport al seu desenvolupament amb un
[donatiu](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
