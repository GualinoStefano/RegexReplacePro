# RegexReplace Pro: manuale d'uso

{{LANGUAGES}}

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

La lingua del programma si cambia quando vuoi da *{{&View}} → {{Language}}*.

**Cercare da Esplora file (Windows).** In *{{&Tools}} → {{Settings…}} → {{General}}* spunta *{{Explorer menu}}*.
Poi puoi fare clic destro su qualsiasi cartella e scegliere *{{Search here with RegexReplace Pro}}*.

**Aggiornamenti.** Il programma ti avvisa quando esce una nuova versione: vedi il [capitolo 14](#s14).

<a name="s2"></a>

## 2. La finestra principale

![Finestra principale](screenshots/main.png)

Dall'alto in basso:

| Parte | A cosa serve |
|---|---|
| **{{Find}}** | Il testo o l'espressione regolare da cercare. |
| **{{Replace}}** | Il testo sostitutivo. Lascialo vuoto per eliminare ciò che viene trovato. |
| **{{In folder}}** | La cartella in cui cercare. Scrivila, sceglila con *{{Browse…}}* o trascinaci sopra una cartella da Esplora file. |
| **{{Files}}** | Maschere dei file: quali file cercare, per esempio `*.py;*.js`. Vuoto vuol dire tutti i file. |
| **{{Exclude}}** | Cartelle da saltare, per esempio `.git;node_modules`. |
| Pulsanti delle opzioni | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (vedi il [capitolo 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | I tre comandi principali. |
| Elenco dei risultati (a sinistra) | Ogni file trovato, con le righe trovate sotto. |
| **{{Filter results…}}** | Una casella sopra l'elenco che nasconde i risultati che non ti interessano. |
| Anteprima (a destra) | Il file selezionato, con i numeri di riga e i risultati evidenziati. |
| Barra di stato (in basso) | Avanzamento, tempo trascorso, numero di file e di risultati, pulsante *{{Stop}}*. |

Accanto ai campi ci sono dei piccoli pulsanti:

- **orologio**: le ultime voci scritte in quel campo;
- **stella**: *{{Saved searches}}* ([capitolo 12](#s12));
- **.\*?**: *{{Regex helper}}* ([capitolo 9](#s9));
- **A→B**: *{{Multiple replace}}* ([capitolo 10](#s10));
- **{{Filters}}**: solo i file di una certa data o dimensione ([capitolo 5](#s5)).

Puoi trascinare la linea tra risultati e anteprima per ridimensionarli. **F4** nasconde o mostra l'anteprima
(*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. La prima ricerca

1. In **{{Find}}** scrivi la parola da cercare, per esempio `TODO`.
2. In **{{In folder}}** scegli la cartella del tuo progetto.
3. In **{{Files}}** scrivi `*.txt` (o lascialo vuoto per cercare in tutti i file).
4. Premi **Invio** o fai clic su **{{Search}}**.

I risultati compaiono mentre la ricerca è in corso. **Esc** (o *{{Stop}}*) la ferma. Fai clic su una riga a
sinistra e l'anteprima a destra la mostra nel suo file; **F3** e **Maiusc+F3** passano al risultato successivo
e precedente.

*{{Search}}* non modifica mai nulla: puoi cercare tutte le volte che vuoi senza rischi.

<a name="s4"></a>

## 4. Opzioni di ricerca

| Opzione | Significato |
|---|---|
| **{{Ignore case}}** | `Nome`, `nome` e `NOME` sono uguali. |
| **{{Whole word}}** | Trova `cat` ma non `category`. Solo per la ricerca di testo semplice; in una regex usa `\b`. |
| **{{Regex}}** | *{{Find}}* è un'espressione regolare (sintassi Python) invece di testo semplice. |
| **{{Dot all}}** | Con *{{Regex}}*, il punto `.` trova anche gli a capo, così un risultato può occupare più righe. |
| **{{Subfolders}}** | Cerca anche nelle cartelle dentro la cartella scelta. |
| **{{Archives}}** | Cerca anche dentro `.zip`, `.tar`, `.tar.gz`, `.tgz` e `.tar.bz2`, e può sostituire al loro interno. |
| **{{Office}}** | Cerca anche nei documenti Word, Excel, PowerPoint e LibreOffice. **Solo ricerca.** |
| **{{PDF}}** | Cerca anche nei file PDF. **Solo ricerca.** |

I documenti *{{Office}}* e *{{PDF}}* vengono cercati anche se non sono nella maschera dei file, ma **non vengono
mai modificati**: le sostituzioni li saltano, e il programma lo dice.

<a name="s5"></a>

## 5. Scegliere i file

**Maschere dei file** (*{{Files}}*). Uno o più modelli separati da `;`, applicati al nome del file:

| Maschera | File cercati |
|---|---|
| *(vuoto)* | tutti i file |
| `*.py` | file Python |
| `*.html;*.css;*.js` | pagine web, stili e script |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` è un carattere) |

**{{Exclude}}.** Nomi delle cartelle da saltare, separati da `;`, con `*` e `?` ammessi. Di base vengono saltate
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` e `.vs`.

Pulsante **{{Filters}}**:

- **{{Modified in the last (days)}}**: solo i file recenti;
- **{{Size at least}} / {{Size at most}}**: solo i file di una certa dimensione;
- **{{Skip what .gitignore excludes}}**: per chi programma, segue i file `.gitignore` del progetto.
- **{{File also contains}} / {{File does not contain}}**: cerca solo nei file che contengono anche, o che non contengono, un altro testo; negli archivi vale per ogni file contenuto.

I filtri restano attivi finché non li azzeri (*{{Reset}}*). Mentre escludono dei file il pulsante *{{Filters}}*
è evidenziato, così sai sempre che sono attivi.

<a name="s6"></a>

## 6. Leggere i risultati

Ogni file dell'elenco mostra quanti risultati contiene; aprilo per vedere le righe. Il riepilogo sopra l'elenco
dà i totali.

**L'anteprima** mostra tutto il file con i numeri di riga, la codifica e il tipo di a capo, e ogni risultato
evidenziato. Quando *{{Replace}}* è compilato, un riquadro sotto l'anteprima mostra la riga selezionata prima (−)
e dopo (+) la modifica, così controlli il risultato prima di toccare qualsiasi file.

**{{Filter results…}}** (la casella sopra l'elenco, **Ctrl+Maiusc+F**). Mentre scrivi, restano visibili solo i
file e le righe che contengono quel testo:

- guarda il percorso del file e il testo delle righe trovate;
- non distingue maiuscole e minuscole e prende il testo alla lettera (niente regex: `.py` vuol dire ".py");
- quando corrisponde il nome di un file, restano visibili tutte le sue righe;
- la **×** nella casella, o cancellare il testo, mostra di nuovo tutto.

Esempi: con migliaia di risultati, scrivi `\test\` per vedere solo i file nelle cartelle *test*, oppure `import`
per vedere solo le righe che contengono "import".

> **Importante.** Il filtro cambia solo **quello che vedi**. Non cambia quello che viene sostituito:
> *{{Replace all}}* sostituisce in tutti i file trovati, e *{{Replace in checked}}* in tutti i file spuntati,
> anche quelli che il filtro nasconde. Per escludere un file, togli la sua spunta e usa *{{Replace in checked}}*.

**Menu del clic destro** sull'elenco: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*,
*{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*,
*{{Collapse all}}*.

**Risultati molto grandi.** Vengono elencate al massimo 300 righe per file e 100.000 righe in totale; oltre, i
risultati vengono solo contati (il riepilogo lo dice). Le sostituzioni e i report comprendono sempre tutti i
risultati.

<a name="s7"></a>

## 7. Sostituire

Ci sono due modi:

- **{{Replace all}}** (Ctrl+Maiusc+R): cerca di nuovo e sostituisce **in tutti i file trovati**, spuntati o no.
- **{{Replace in checked}}**: sostituisce solo ciò che è spuntato nei risultati. Ogni file e ogni singola riga ha
  la sua casella: togli la spunta a quelli da lasciare come sono. La **barra spaziatrice** spunta o toglie la
  spunta alle righe selezionate.

**{{Replace preview}}.** Prima di scrivere qualsiasi cosa, una finestra mostra le modifiche un file alla volta. La usano
*{{Replace all}}*, *{{Replace in checked}}* e *{{Multiple replace}}*; *{{Replace all}}* prima esegue una ricerca. Per
ogni file vedi ogni riga com'è adesso (−, corrispondenza in rosso) e come diventerà (+, sostituzione in verde).
L'intestazione mostra il percorso, il numero del file sul totale e quanti file sono già confermati; la finestra dice
anche se verranno fatte le copie di backup.

- **{{Replace in this file}}** (Invio): conferma questo file e mostra il successivo;
- **{{Skip this file}}**: lascia questo file com'è;
- **{{Replace in all remaining files}}**: conferma questo file e tutti quelli che seguono;
- **{{Cancel}}**: non sostituisce niente. Se alcuni file sono già confermati, il programma prima chiede: *{{Replace}}*
  (solo quei file), *{{Replace nothing}}* o *{{Cancel}}* (torna all'anteprima).

Niente viene scritto fino alla fine. I documenti *{{Office}}* e *{{PDF}}* non sono mostrati, perché non vengono mai
modificati. Togli la spunta a *{{Show this preview before every replace}}* per disattivare l'anteprima, e riattivala
in *{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Con l'anteprima disattivata, il programma chiede
solo una conferma e dice se verranno fatte le copie di backup.

Il modo di lavorare consigliato:

1. compila *{{Find}}* e *{{Replace}}* e fai clic su **{{Search}}**;
2. guarda i risultati e il riquadro prima/dopo sotto l'anteprima;
3. togli la spunta a ciò che non deve cambiare;
4. fai clic su **{{Replace all}}** o **{{Replace in checked}}** e controlla ogni file nella finestra di anteprima.

Se cambi *{{Find}}* o le opzioni dopo la ricerca, *{{Replace in checked}}* ti chiede di cercare di nuovo, così non
sostituisce mai qualcosa di diverso da ciò che hai spuntato. Un file modificato da un altro programma dopo la
ricerca non viene toccato.

I file vengono salvati nella loro codifica originale e con i loro a capo originali (Windows o Unix).

<a name="s8"></a>

## 8. Annullare e copie di backup

- **Annulla** (Ctrl+Z, o *{{&Search}} → {{&Undo last replace}}*) ripristina i file modificati dall'ultima
  sostituzione.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Se alcuni file sono stati modificati dopo, il programma avvisa e puoi lasciarli come sono. Quante sostituzioni conservare si sceglie in *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Copie di backup**: in *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* scegli una cartella.
  Ogni file viene copiato lì, con la sua struttura di cartelle, prima di essere modificato. Queste copie restano
  anche dopo la chiusura del programma.

Per i lavori importanti imposta una cartella di backup o usa un sistema di controllo delle versioni come Git.

<a name="s9"></a>

## 9. Espressioni regolari

Attiva **{{Regex}}** per usare le espressioni regolari (sintassi `re` di Python). Qualche esempio:

| Espressione | Trova |
|---|---|
| `colou?r` | `color` e `colour` |
| `\d+` | una o più cifre |
| `\bv\d+\.\d+` | versioni come `v1.2`, `v10.0` |
| `^\s*#` | righe che iniziano con `#` (commenti) |
| `\w+@\w+\.\w+` | indirizzi e-mail semplici |
| `(\d{2})/(\d{2})/(\d{4})` | date come `31/12/2026`, con tre gruppi |

**Sostituzione con i gruppi.** In *{{Replace}}*, `\1` è **tutto il risultato**, e `\2`, `\3`, … sono i gruppi tra
parentesi della tua espressione, in ordine. Esempio: per trasformare `31/12/2026` in `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` nella sostituzione è un a capo. Senza *{{Regex}}*, la sostituzione viene usata esattamente come è scritta.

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

**{{Regex helper}}** (**F2** o il pulsante *.\*?*). Spiega la tua espressione pezzo per pezzo, ti fa provarla sul
tuo testo e mostra il risultato della sostituzione prima di toccare qualsiasi file. A sinistra ci sono modelli
pronti per indirizzi e-mail, URL, date, numeri e altro.

![Assistente regex](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Undici brevi lezioni, dalle basi alle
sostituzioni con i gruppi. Ogni esempio si apre nell'assistente regex con un clic.

<a name="s10"></a>

## 10. Sostituzione multipla

Pulsante **A→B** (o **Ctrl+M**): *{{Multiple replace}}*. Un elenco di coppie cerca → sostituisci, applicate
insieme in un solo passaggio.

- Ogni riga ha le sue opzioni *{{Regex}}*, *{{Ignore case}}* e *{{Whole word}}*.
- Tutte le righe lavorano sul testo originale, quindi `A→B` e `B→A` scambiano davvero due parole.
- Quando due righe trovano testo sovrapposto, vince quella che inizia prima, poi quella più lunga.
- Puoi incollare righe da Excel, o importare ed esportare l'elenco come CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** mostra cosa cambierebbe; **{{Replace all}}** applica l'elenco.

Esempio, tradurre tre etichette in tutto un sito web in una volta:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Inizio` |
| `Contact us` | `Contatti` |
| `Search` | `Cerca` |

<a name="s11"></a>

## 11. Modificare i file

- **Doppio clic su una riga dei risultati**: il file si apre nel tuo editor a quella riga (Notepad++ ci va
  direttamente). Scegli l'editor in *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; se non è
  impostato, si usa l'editor di testo predefinito.
- **Doppio clic nell'anteprima** (o *{{Edit here}}*): si apre un editor veloce con 30 righe attorno alla riga
  cliccata. **Ctrl+S** salva, **Esc** chiude. Mantiene la codifica e gli a capo del file, e non tocca il file se
  nel frattempo un altro programma lo ha modificato.

<a name="s12"></a>

## 12. Ricerche salvate e cronologia

**{{Saved searches}}** (pulsante stella, **Ctrl+S** per salvare, **Ctrl+O** per aprire). Conservano testo da
cercare, sostituzione, cartella, maschere, opzioni e filtri con un nome a tua scelta. Aprirne una compila i campi
senza avviare la ricerca, così puoi prima controllarli.

**{{History}}.** Ogni campo ricorda le ultime voci (fino a 100). Fai clic sul pulsante orologio per vederle, o
inizia a scrivere per avere i suggerimenti. In *{{&Tools}} → {{History…}}* (**Ctrl+H**) puoi modificarle,
riordinarle, toglierle o svuotarle.

<a name="s13"></a>

## 13. Esportare i risultati

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Il formato segue l'estensione che scegli:

- **Excel** (`.xlsx`): risultati evidenziati e con i filtri, più i fogli con i file, le impostazioni della
  ricerca ed eventuali errori;
- **HTML**: una sola pagina per qualsiasi browser, con i percorsi cliccabili;
- **CSV**, **JSON** o **testo**, per altri programmi.

Il report contiene sempre tutti i risultati, anche quelli oltre le 300 righe per file mostrate nell'elenco.

<a name="s14"></a>

## 14. Impostazioni

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Ogni modifica vale subito.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: i file vengono letti prima come UTF-8; se non va, la codifica viene riconosciuta in
  automatico, oppure il programma prova in ordine le codifiche preferite. Cambiale solo se alcuni file mostrano
  caratteri sbagliati.
- **{{History}}**: gli elenchi delle voci passate di ogni campo.

**Temi e lingue.** *{{&View}} → {{Theme}}* offre più di 70 temi chiari e scuri (passandoci sopra si vede
l'anteprima); *{{&View}} → {{Language}}* offre 47 lingue. Entrambi possono seguire Windows (*{{Same as Windows}}*).

**Aggiornamenti.** All'avvio, al massimo una volta al giorno, il programma chiede a GitHub qual è l'ultima Release;
invia solo il nome e la versione del programma, nessun dato personale. Se la Release è più recente, un messaggio
propone *{{Download}}* (apre la pagina della Release nel browser: niente viene scaricato o installato da solo),
*{{Skip this version}}* (niente più avvisi automatici per quella versione) e *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* controlla subito e dice sempre il risultato. In
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*, *{{Check for updates at startup}}* attiva o disattiva il
controllo automatico, e *{{Check now}}* controlla subito.

**Passare a un altro PC.** *{{&Tools}} → {{Export settings…}}* salva tutto (cronologia, ricerche salvate,
opzioni) in un file; *{{&Tools}} → {{Import settings…}}* lo carica sull'altro PC.

**Dove sono le impostazioni:** `%APPDATA%\RegexReplacePro` (Windows con installazione), accanto al programma
(versione portatile), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro`
(macOS). *{{&Tools}} → {{Open settings folder}}* la apre.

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
| Invio (nei campi) / Ctrl+Invio | {{Search}} |
| Esc | {{Stop}} |
| F3 / Maiusc+F3 | {{Next match}} / {{Previous match}} |
| Ctrl+F | {{Find field}} |
| Ctrl+Maiusc+F | {{Filter results}} |
| Ctrl+Maiusc+R | {{Replace &all}} |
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
| Invio ({{Replace preview}}) | {{Replace in this file}} |
| Barra spaziatrice | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Domande e problemi

**Un file che mi aspettavo non è nei risultati.** Controlla la maschera dei file, il campo *{{Exclude}}*,
l'opzione *{{Subfolders}}* e il pulsante *{{Filters}}* (evidenziato quando è attivo). Controlla anche che
*{{Filter results…}}* sia vuoto.

**I file Word, Excel o PDF non sono stati modificati.** Sono di sola ricerca: il programma non li modifica mai.

**Caratteri strani nell'anteprima.** Il file usa una codifica poco comune: impostala in
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**"Espressione non valida".** Con *{{Regex}}* attivo, caratteri come `( ) [ ] . * + ? \ |` hanno un significato
speciale. Per cercarli alla lettera, mettici davanti `\` (`\.` trova un punto) o disattiva *{{Regex}}*.

**La prima ricerca è lenta.** Di solito è l'antivirus che controlla ogni file mentre viene aperto. Le ricerche
successive nella stessa cartella sono molto più veloci, grazie alla cache di ricerca.

**Ho sostituito qualcosa per errore.** Premi **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), o riprendi i file dalla cartella di backup.

**È uscita una nuova versione ma il programma non lo dice.** Controlla che *{{Check for updates at startup}}* sia
attivo (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), oppure usa *{{&Help}} → {{Check for updates…}}*. Il
controllo ha bisogno dell'accesso a internet verso github.com.

**Segnalare un problema o un'idea:** apri una [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
su GitHub.

---

RegexReplace Pro è software libero (GNU GPL 3.0). Se ti è utile, puoi sostenerne lo sviluppo con una
[donazione](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
