# RegexReplace Pro: manuale d'uso

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · **Italiano** · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Questo manuale spiega passo per passo come usare il programma. Pulsanti e menu hanno i nomi che il programma
mostra in questa lingua. Per l'elenco delle funzioni, i download e la compilazione dai sorgenti, vedi il
[README](../README.md).

## Indice

1. [Installazione e avvio](#s1)
2. [La finestra principale](#s2)
3. [La prima ricerca](#s3)
4. [Opzioni di ricerca](#s4)
5. [Scegliere i file](#s5)
6. [Leggere i risultati](#s6)
7. [Sostituire](#s7)
8. [Annullare e copie di backup](#s8)
9. [Espressioni regolari](#s9)
10. [Sostituzione multipla](#s10)
11. [Modificare i file](#s11)
12. [Ricerche salvate e cronologia](#s12)
13. [Esportare i risultati](#s13)
14. [Impostazioni](#s14)
15. [Riga di comando](#s15)
16. [Scorciatoie da tastiera](#s16)
17. [Domande e problemi](#s17)

---

<a name="s1"></a>

## 1. Installazione e avvio

Scarica il file per il tuo sistema dalla pagina
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, installazione** (`…-setup.exe`): avvialo, scegli la lingua e se installare solo per te (senza
  password di amministratore) o per tutti gli utenti. Puoi aggiungere un'icona sul desktop.
- **Windows, portatile** (`…-windows-x64.zip`): estrailo dove vuoi, anche su una chiavetta USB, e avvia
  `RegexReplacePro.exe`. Le impostazioni restano in `settings.dat`, accanto al programma.
- **Linux**: rendi eseguibile il file `.AppImage` (`chmod +x`) e fai doppio clic.
- **macOS**: apri il `.dmg` e trascina l'app in *Applicazioni*. La prima volta fai clic destro e scegli *Apri*.

Su Windows il programma è firmato con un certificato personale, quindi Windows può segnalare un *editore
sconosciuto*. Se compare SmartScreen, fai clic su *Ulteriori informazioni → Esegui comunque*.

La lingua del programma si cambia quando vuoi da *Visualizza → Lingua*.

**Cercare da Esplora file (Windows).** In *Strumenti → Impostazioni → Generale* spunta *Menu di Esplora file*.
Poi puoi fare clic destro su qualsiasi cartella e scegliere *Cerca qui con RegexReplace Pro*.

**Aggiornamenti.** Il programma ti avvisa quando esce una nuova versione: vedi il [capitolo 14](#s14).

<a name="s2"></a>

## 2. La finestra principale

![Finestra principale](screenshots/main.png)

Dall'alto in basso:

| Parte | A cosa serve |
|---|---|
| **Trova** | Il testo o l'espressione regolare da cercare. |
| **Sostituisci** | Il testo sostitutivo. Lascialo vuoto per eliminare ciò che viene trovato. |
| **Nella cartella** | La cartella in cui cercare. Scrivila, sceglila con *Sfoglia* o trascinaci sopra una cartella da Esplora file. |
| **File** | Maschere dei file: quali file cercare, per esempio `*.py;*.js`. Vuoto vuol dire tutti i file. |
| **Escludi** | Cartelle da saltare, per esempio `.git;node_modules`. |
| Pulsanti delle opzioni | *Ignora maiuscole*, *Parola intera*, *Regex*, *Punto = tutto*, *Sottocartelle*, *Archivi*, *Office*, *PDF* (vedi il [capitolo 4](#s4)). |
| **Cerca**, **Sostituisci tutto**, **Sostituisci nei selezionati** | I tre comandi principali. |
| Elenco dei risultati (a sinistra) | Ogni file trovato, con le righe trovate sotto. |
| **Filtra risultati** | Una casella sopra l'elenco che nasconde i risultati che non ti interessano. |
| Anteprima (a destra) | Il file selezionato, con i numeri di riga e i risultati evidenziati. |
| Barra di stato (in basso) | Avanzamento, tempo trascorso, numero di file e di risultati, pulsante *Stop*. |

Accanto ai campi ci sono dei piccoli pulsanti:

- **orologio**: le ultime voci scritte in quel campo;
- **stella**: *Ricerche salvate* ([capitolo 12](#s12));
- **.\*?**: *Aiuto per le regex* ([capitolo 9](#s9));
- **A→B**: *Sostituzioni multiple* ([capitolo 10](#s10));
- **Filtri**: solo i file di una certa data o dimensione ([capitolo 5](#s5)).

Puoi trascinare la linea tra risultati e anteprima per ridimensionarli. **F4** nasconde o mostra l'anteprima
(*Visualizza → Pannello anteprima*).

<a name="s3"></a>

## 3. La prima ricerca

1. In **Trova** scrivi la parola da cercare, per esempio `TODO`.
2. In **Nella cartella** scegli la cartella del tuo progetto.
3. In **File** scrivi `*.txt` (o lascialo vuoto per cercare in tutti i file).
4. Premi **Invio** o fai clic su **Cerca**.

I risultati compaiono mentre la ricerca è in corso. **Esc** (o *Stop*) la ferma. Fai clic su una riga a
sinistra e l'anteprima a destra la mostra nel suo file; **F3** e **Maiusc+F3** passano al risultato successivo
e precedente.

*Cerca* non modifica mai nulla: puoi cercare tutte le volte che vuoi senza rischi.

<a name="s4"></a>

## 4. Opzioni di ricerca

| Opzione | Significato |
|---|---|
| **Ignora maiuscole** | `Nome`, `nome` e `NOME` sono uguali. |
| **Parola intera** | Trova `cat` ma non `category`. Solo per la ricerca di testo semplice; in una regex usa `\b`. |
| **Regex** | *Trova* è un'espressione regolare (sintassi Python) invece di testo semplice. |
| **Punto = tutto** | Con *Regex*, il punto `.` trova anche gli a capo, così un risultato può occupare più righe. |
| **Sottocartelle** | Cerca anche nelle cartelle dentro la cartella scelta. |
| **Archivi** | Cerca anche dentro `.zip`, `.tar`, `.tar.gz`, `.tgz` e `.tar.bz2`, e può sostituire al loro interno. |
| **Office** | Cerca anche nei documenti Word, Excel, PowerPoint e LibreOffice. **Solo ricerca.** |
| **PDF** | Cerca anche nei file PDF. **Solo ricerca.** |

I documenti *Office* e *PDF* vengono cercati anche se non sono nella maschera dei file, ma **non vengono
mai modificati**: le sostituzioni li saltano, e il programma lo dice.

<a name="s5"></a>

## 5. Scegliere i file

**Maschere dei file** (*File*). Uno o più modelli separati da `;`, applicati al nome del file:

| Maschera | File cercati |
|---|---|
| *(vuoto)* | tutti i file |
| `*.py` | file Python |
| `*.html;*.css;*.js` | pagine web, stili e script |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` è un carattere) |

**Escludi.** Nomi delle cartelle da saltare, separati da `;`, con `*` e `?` ammessi. Di base vengono saltate
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` e `.vs`.

Pulsante **Filtri**:

- **Modificati negli ultimi (giorni)**: solo i file recenti;
- **Dimensione minima / Dimensione massima**: solo i file di una certa dimensione;
- **Salta ciò che .gitignore esclude**: per chi programma, segue i file `.gitignore` del progetto.
- **Il file contiene anche / Il file non contiene**: cerca solo nei file che contengono anche, o che non contengono, un altro testo; negli archivi vale per ogni file contenuto.

I filtri restano attivi finché non li azzeri (*Ripristina*). Mentre escludono dei file il pulsante *Filtri*
è evidenziato, così sai sempre che sono attivi.

<a name="s6"></a>

## 6. Leggere i risultati

Ogni file dell'elenco mostra quanti risultati contiene; aprilo per vedere le righe. Il riepilogo sopra l'elenco
dà i totali.

**L'anteprima** mostra tutto il file con i numeri di riga, la codifica e il tipo di a capo, e ogni risultato
evidenziato. Quando *Sostituisci* è compilato, un riquadro sotto l'anteprima mostra la riga selezionata prima (−)
e dopo (+) la modifica, così controlli il risultato prima di toccare qualsiasi file.

**Filtra risultati** (la casella sopra l'elenco, **Ctrl+Maiusc+F**). Mentre scrivi, restano visibili solo i
file e le righe che contengono quel testo:

- guarda il percorso del file e il testo delle righe trovate;
- non distingue maiuscole e minuscole e prende il testo alla lettera (niente regex: `.py` vuol dire ".py");
- quando corrisponde il nome di un file, restano visibili tutte le sue righe;
- la **×** nella casella, o cancellare il testo, mostra di nuovo tutto.

Esempi: con migliaia di risultati, scrivi `\test\` per vedere solo i file nelle cartelle *test*, oppure `import`
per vedere solo le righe che contengono "import".

> **Importante.** Il filtro cambia solo **quello che vedi**. Non cambia quello che viene sostituito:
> *Sostituisci tutto* sostituisce in tutti i file trovati, e *Sostituisci nei selezionati* in tutti i file spuntati,
> anche quelli che il filtro nasconde. Per escludere un file, togli la sua spunta e usa *Sostituisci nei selezionati*.

**Menu del clic destro** sull'elenco: *Apri nell'editor*, *Copia righe*, *Copia percorso del file*,
*Spunta i selezionati*, *Togli la spunta ai selezionati*, *Spunta tutti*, *Togli tutte le spunte*, *Espandi tutto*,
*Comprimi tutto*.

**Risultati molto grandi.** Vengono elencate al massimo 300 righe per file e 100.000 righe in totale; oltre, i
risultati vengono solo contati (il riepilogo lo dice). Le sostituzioni e i report comprendono sempre tutti i
risultati.

<a name="s7"></a>

## 7. Sostituire

Ci sono due modi:

- **Sostituisci tutto** (Ctrl+Maiusc+R): cerca di nuovo e sostituisce **in tutti i file trovati**, spuntati o no.
- **Sostituisci nei selezionati**: sostituisce solo ciò che è spuntato nei risultati. Ogni file e ogni singola riga ha
  la sua casella: togli la spunta a quelli da lasciare come sono. La **barra spaziatrice** spunta o toglie la
  spunta alle righe selezionate.

**Anteprima della sostituzione.** Prima di scrivere qualsiasi cosa, una finestra mostra le modifiche un file alla volta. La usano
*Sostituisci tutto*, *Sostituisci nei selezionati* e *Sostituzioni multiple*; *Sostituisci tutto* prima esegue una ricerca. Per
ogni file vedi ogni riga com'è adesso (−, corrispondenza in rosso) e come diventerà (+, sostituzione in verde).
L'intestazione mostra il percorso, il numero del file sul totale e quanti file sono già confermati; la finestra dice
anche se verranno fatte le copie di backup.

- **Sostituisci in questo file** (Invio): conferma questo file e mostra il successivo;
- **Salta questo file**: lascia questo file com'è;
- **Sostituisci in tutti i file rimanenti**: conferma questo file e tutti quelli che seguono;
- **Annulla**: non sostituisce niente. Se alcuni file sono già confermati, il programma prima chiede: *Sostituisci*
  (solo quei file), *Non sostituire niente* o *Annulla* (torna all'anteprima).

Niente viene scritto fino alla fine. I documenti *Office* e *PDF* non sono mostrati, perché non vengono mai
modificati. Togli la spunta a *Mostra questa anteprima prima di ogni sostituzione* per disattivare l'anteprima, e riattivala
in *Strumenti → Impostazioni → Generale → Anteprima della sostituzione*. Con l'anteprima disattivata, il programma chiede
solo una conferma e dice se verranno fatte le copie di backup.

Il modo di lavorare consigliato:

1. compila *Trova* e *Sostituisci* e fai clic su **Cerca**;
2. guarda i risultati e il riquadro prima/dopo sotto l'anteprima;
3. togli la spunta a ciò che non deve cambiare;
4. fai clic su **Sostituisci tutto** o **Sostituisci nei selezionati** e controlla ogni file nella finestra di anteprima.

Se cambi *Trova* o le opzioni dopo la ricerca, *Sostituisci nei selezionati* ti chiede di cercare di nuovo, così non
sostituisce mai qualcosa di diverso da ciò che hai spuntato. Un file modificato da un altro programma dopo la
ricerca non viene toccato.

I file vengono salvati nella loro codifica originale e con i loro a capo originali (Windows o Unix).

<a name="s8"></a>

## 8. Annullare e copie di backup

- **Annulla** (Ctrl+Z, o *Cerca → Annulla l'ultima sostituzione*) ripristina i file modificati dall'ultima
  sostituzione.
- **Cronologia delle sostituzioni** (Ctrl+Shift+Z): Qui si conservano gli originali dei file modificati dalle ultime sostituzioni: puoi ripristinarli anche dopo aver chiuso il programma. Se alcuni file sono stati modificati dopo, il programma avvisa e puoi lasciarli come sono. Quante sostituzioni conservare si sceglie in *Strumenti → Impostazioni → Generale → Cronologia delle sostituzioni*.
- **Copie di backup**: in *Strumenti → Impostazioni → Generale → Cartella di backup* scegli una cartella.
  Ogni file viene copiato lì, con la sua struttura di cartelle, prima di essere modificato. Queste copie restano
  anche dopo la chiusura del programma.

Per i lavori importanti imposta una cartella di backup o usa un sistema di controllo delle versioni come Git.

<a name="s9"></a>

## 9. Espressioni regolari

Attiva **Regex** per usare le espressioni regolari (sintassi `re` di Python). Qualche esempio:

| Espressione | Trova |
|---|---|
| `colou?r` | `color` e `colour` |
| `\d+` | una o più cifre |
| `\bv\d+\.\d+` | versioni come `v1.2`, `v10.0` |
| `^\s*#` | righe che iniziano con `#` (commenti) |
| `\w+@\w+\.\w+` | indirizzi e-mail semplici |
| `(\d{2})/(\d{2})/(\d{4})` | date come `31/12/2026`, con tre gruppi |

**Sostituzione con i gruppi.** In *Sostituisci*, `\1` è **tutto il risultato**, e `\2`, `\3`, … sono i gruppi tra
parentesi della tua espressione, in ordine. Esempio: per trasformare `31/12/2026` in `2026-12-31`:

- Trova: `(\d{2})/(\d{2})/(\d{4})`
- Sostituisci: `\4-\3-\2`

`\n` nella sostituzione è un a capo. Senza *Regex*, la sostituzione viene usata esattamente come è scritta.

| Sostituisci | |
|---|---|
| `\U` | da qui a \E: maiuscolo |
| `\L` | da qui a \E: minuscolo |
| `\E` | fine di \U o \L |
| `\u` | lettera seguente maiuscola |
| `\l` | lettera seguente minuscola |
| `\i` | contatore: 1, 2, 3… (riparte in ogni file) |
| `\i{001}` | contatore con gli zeri davanti: 001, 002 |
| `\i{10,5}` | contatore da 10, di 5 in 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Aiuto per le regex** (**F2** o il pulsante *.\*?*). Spiega la tua espressione pezzo per pezzo, ti fa provarla sul
tuo testo e mostra il risultato della sostituzione prima di toccare qualsiasi file. A sinistra ci sono modelli
pronti per indirizzi e-mail, URL, date, numeri e altro.

![Assistente regex](screenshots/regex-helper.png)

**Tutorial sulle regex** (**F1**, *Aiuto → Tutorial sulle regex*). Undici brevi lezioni, dalle basi alle
sostituzioni con i gruppi. Ogni esempio si apre nell'assistente regex con un clic.

<a name="s10"></a>

## 10. Sostituzione multipla

Pulsante **A→B** (o **Ctrl+M**): *Sostituzioni multiple*. Un elenco di coppie cerca → sostituisci, applicate
insieme in un solo passaggio.

- Ogni riga ha le sue opzioni *Regex*, *Ignora maiuscole* e *Parola intera*.
- Tutte le righe lavorano sul testo originale, quindi `A→B` e `B→A` scambiano davvero due parole.
- Quando due righe trovano testo sovrapposto, vince quella che inizia prima, poi quella più lunga.
- Puoi incollare righe da Excel, o importare ed esportare l'elenco come CSV (*Importa*, *Esporta*).
- **Cerca** mostra cosa cambierebbe; **Sostituisci tutto** applica l'elenco.

Esempio, tradurre tre etichette in tutto un sito web in una volta:

| Trova | Sostituisci |
|---|---|
| `Home` | `Inizio` |
| `Contact us` | `Contatti` |
| `Search` | `Cerca` |

<a name="s11"></a>

## 11. Modificare i file

- **Doppio clic su una riga dei risultati**: il file si apre nel tuo editor a quella riga (Notepad++ ci va
  direttamente). Scegli l'editor in *Strumenti → Impostazioni → Generale → Editor esterno*; se non è
  impostato, si usa l'editor di testo predefinito.
- **Doppio clic nell'anteprima** (o *Modifica qui*): si apre un editor veloce con 30 righe attorno alla riga
  cliccata. **Ctrl+S** salva, **Esc** chiude. Mantiene la codifica e gli a capo del file, e non tocca il file se
  nel frattempo un altro programma lo ha modificato.

<a name="s12"></a>

## 12. Ricerche salvate e cronologia

**Ricerche salvate** (pulsante stella, **Ctrl+S** per salvare, **Ctrl+O** per aprire). Conservano testo da
cercare, sostituzione, cartella, maschere, opzioni e filtri con un nome a tua scelta. Aprirne una compila i campi
senza avviare la ricerca, così puoi prima controllarli.

**Cronologia.** Ogni campo ricorda le ultime voci (fino a 100). Fai clic sul pulsante orologio per vederle, o
inizia a scrivere per avere i suggerimenti. In *Strumenti → Cronologia* (**Ctrl+H**) puoi modificarle,
riordinarle, toglierle o svuotarle.

<a name="s13"></a>

## 13. Esportare i risultati

*File → Esporta risultati* (**Ctrl+E**). Il formato segue l'estensione che scegli:

- **Excel** (`.xlsx`): risultati evidenziati e con i filtri, più i fogli con i file, le impostazioni della
  ricerca ed eventuali errori;
- **HTML**: una sola pagina per qualsiasi browser, con i percorsi cliccabili;
- **CSV**, **JSON** o **testo**, per altri programmi.

Il report contiene sempre tutti i risultati, anche quelli oltre le 300 righe per file mostrate nell'elenco.

<a name="s14"></a>

## 14. Impostazioni

*Strumenti → Impostazioni* (**Ctrl+,**). Ogni modifica vale subito.

- **Generale**: *Editor esterno*, *Cartella di backup*, *Cronologia delle sostituzioni*, *Tema*, *Lingua*, *Cache di ricerca*,
  *Processi di ricerca*, *Menu di Esplora file*, *Aggiornamenti*.
- **Codifica**: i file vengono letti prima come UTF-8; se non va, la codifica viene riconosciuta in
  automatico, oppure il programma prova in ordine le codifiche preferite. Cambiale solo se alcuni file mostrano
  caratteri sbagliati.
- **Cronologia**: gli elenchi delle voci passate di ogni campo.

**Temi e lingue.** *Visualizza → Tema* offre più di 70 temi chiari e scuri (passandoci sopra si vede
l'anteprima); *Visualizza → Lingua* offre 47 lingue. Entrambi possono seguire Windows (*Come Windows*).

**Aggiornamenti.** All'avvio, al massimo una volta al giorno, il programma chiede a GitHub qual è l'ultima Release;
invia solo il nome e la versione del programma, nessun dato personale. Se la Release è più recente, un messaggio
propone *Scarica* (apre la pagina della Release nel browser: niente viene scaricato o installato da solo),
*Salta questa versione* (niente più avvisi automatici per quella versione) e *Più tardi*.
*Aiuto → Controlla aggiornamenti* controlla subito e dice sempre il risultato. In
*Strumenti → Impostazioni → Generale → Aggiornamenti*, *Controlla gli aggiornamenti all'avvio* attiva o disattiva il
controllo automatico, e *Controlla ora* controlla subito.

**Passare a un altro PC.** *Strumenti → Esporta impostazioni* salva tutto (cronologia, ricerche salvate,
opzioni) in un file; *Strumenti → Importa impostazioni* lo carica sull'altro PC.

**Dove sono le impostazioni:** `%APPDATA%\RegexReplacePro` (Windows con installazione), accanto al programma
(versione portatile), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro`
(macOS). *Strumenti → Apri la cartella delle impostazioni* la apre.

<a name="s15"></a>

## 15. Riga di comando

`rdr` usa lo stesso motore della finestra, per script e operazioni pianificate. `rdr --help` elenca tutte le
opzioni.

    rdr "TODO" C:\progetto -m "*.py;*.js"             ricerca
    rdr -E "\bv\d+\.\d+" . -o versioni.xlsx           ricerca regex, con un report Excel
    rdr "vecchio" . -r "nuovo"                        mostra cosa cambierebbe
    rdr "vecchio" . -r "nuovo" --apply --backup D:\copie   sostituisce, tenendo copie degli originali
    rdr --saved "Nome" -o report.csv                  esegue una ricerca salvata nel programma

**Senza `--apply` non viene modificato nulla.** Le sostituzioni fatte dalla riga di comando non si possono
annullare dalla finestra, quindi usa `--backup`. Codici di uscita: 0 trovato, 1 nulla trovato, 2 errori.

<a name="s16"></a>

## 16. Scorciatoie da tastiera

| Tasto | Azione |
|---|---|
| Invio (nei campi) / Ctrl+Invio | Cerca |
| Esc | Stop |
| F3 / Maiusc+F3 | Risultato successivo / Risultato precedente |
| Ctrl+F | Campo Trova |
| Ctrl+Maiusc+F | Filtra risultati |
| Ctrl+Maiusc+R | Sostituisci tutto |
| Ctrl+Z | Annulla l'ultima sostituzione |
| Ctrl+Shift+Z | Cronologia delle sostituzioni |
| Ctrl+M | Sostituzioni multiple |
| Ctrl+S / Ctrl+O | Salva questa ricerca / Ricerche salvate |
| Ctrl+E | Esporta risultati |
| Ctrl+H | Cronologia |
| Ctrl+, | Impostazioni |
| F1 | Tutorial sulle regex |
| F2 | Aiuto per le regex |
| F4 | Pannello anteprima |
| Invio (Anteprima della sostituzione) | Sostituisci in questo file |
| Barra spaziatrice | Spunta i selezionati / Togli la spunta ai selezionati |
| Ctrl+Q | Esci |

<a name="s17"></a>

## 17. Domande e problemi

**Un file che mi aspettavo non è nei risultati.** Controlla la maschera dei file, il campo *Escludi*,
l'opzione *Sottocartelle* e il pulsante *Filtri* (evidenziato quando è attivo). Controlla anche che
*Filtra risultati* sia vuoto.

**I file Word, Excel o PDF non sono stati modificati.** Sono di sola ricerca: il programma non li modifica mai.

**Caratteri strani nell'anteprima.** Il file usa una codifica poco comune: impostala in
*Strumenti → Impostazioni → Codifica*.

**"Espressione non valida".** Con *Regex* attivo, caratteri come `( ) [ ] . * + ? \ |` hanno un significato
speciale. Per cercarli alla lettera, mettici davanti `\` (`\.` trova un punto) o disattiva *Regex*.

**La prima ricerca è lenta.** Di solito è l'antivirus che controlla ogni file mentre viene aperto. Le ricerche
successive nella stessa cartella sono molto più veloci, grazie alla cache di ricerca.

**Ho sostituito qualcosa per errore.** Premi **Ctrl+Z** (*Cronologia delle sostituzioni*: Ctrl+Shift+Z), o riprendi i file dalla cartella di backup.

**È uscita una nuova versione ma il programma non lo dice.** Controlla che *Controlla gli aggiornamenti all'avvio* sia
attivo (*Strumenti → Impostazioni → Generale → Aggiornamenti*), oppure usa *Aiuto → Controlla aggiornamenti*. Il
controllo ha bisogno dell'accesso a internet verso github.com.

**Segnalare un problema o un'idea:** apri una [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
su GitHub.

---

RegexReplace Pro è software libero (GNU GPL 3.0). Se ti è utile, puoi sostenerne lo sviluppo con una
[donazione](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
