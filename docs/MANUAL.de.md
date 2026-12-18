# RegexReplace Pro: Benutzerhandbuch

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · **Deutsch** · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Dieses Handbuch erklärt Schritt für Schritt, wie das Programm benutzt wird. Schaltflächen und Menüs heißen so,
wie das Programm sie in dieser Sprache anzeigt. Die Liste der Funktionen, die Downloads und das Erstellen aus dem
Quellcode stehen in der [README](../README.md).

## Inhalt

1. [Installation und Start](#s1)
2. [Das Hauptfenster](#s2)
3. [Die erste Suche](#s3)
4. [Suchoptionen](#s4)
5. [Dateien auswählen](#s5)
6. [Ergebnisse lesen](#s6)
7. [Ersetzen](#s7)
8. [Rückgängig machen und Sicherungskopien](#s8)
9. [Reguläre Ausdrücke](#s9)
10. [Mehrfaches Ersetzen](#s10)
11. [Dateien bearbeiten](#s11)
12. [Gespeicherte Suchen und Verlauf](#s12)
13. [Ergebnisse exportieren](#s13)
14. [Einstellungen](#s14)
15. [Befehlszeile](#s15)
16. [Tastenkürzel](#s16)
17. [Fragen und Probleme](#s17)

---

<a name="s1"></a>

## 1. Installation und Start

Lade die Datei für dein System von der Seite
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases) herunter.

- **Windows, Installationsprogramm** (`…-setup.exe`): starte es, wähle die Sprache und ob nur für dich (ohne
  Administratorkennwort) oder für alle Benutzer installiert wird. Ein Desktopsymbol ist möglich.
- **Windows, portabel** (`…-windows-x64.zip`): entpacke es an einen beliebigen Ort, auch auf einen USB-Stick, und
  starte `RegexReplacePro.exe`. Die Einstellungen liegen in `settings.dat` neben dem Programm.
- **Linux**: mache die `.AppImage`-Datei ausführbar (`chmod +x`) und doppelklicke sie.
- **macOS**: öffne die `.dmg` und ziehe die App in *Programme*. Beim ersten Mal mit Rechtsklick *Öffnen* wählen.

Unter Windows ist das Programm mit einem persönlichen Zertifikat signiert, daher kann Windows einen *unbekannten
Herausgeber* melden. Wenn SmartScreen erscheint, klicke auf *Weitere Informationen → Trotzdem ausführen*.

Die Sprache des Programms lässt sich jederzeit unter *Ansicht → Sprache* ändern.

**Suche aus dem Datei-Explorer (Windows).** Unter *Extras → Einstellungen → Allgemein* das Kästchen
*Explorer-Menü* anhaken. Danach kannst du jeden Ordner mit der rechten Maustaste anklicken und
*Hier mit RegexReplace Pro suchen* wählen.

**Updates.** Das Programm sagt Ihnen, wenn eine neue Version erscheint: siehe [Kapitel 14](#s14).

<a name="s2"></a>

## 2. Das Hauptfenster

![Hauptfenster](screenshots/main.png)

Von oben nach unten:

| Teil | Wofür |
|---|---|
| **Suchen** | Der Text oder reguläre Ausdruck, nach dem gesucht wird. |
| **Ersetzen** | Der Ersatztext. Leer lassen, um das Gefundene zu löschen. |
| **Im Ordner** | Der zu durchsuchende Ordner. Eintippen, mit *Durchsuchen* wählen oder einen Ordner aus dem Explorer darauf ziehen. |
| **Dateien** | Dateimasken: welche Dateien durchsucht werden, zum Beispiel `*.py;*.js`. Leer bedeutet alle Dateien. |
| **Ausschließen** | Zu überspringende Ordner, zum Beispiel `.git;node_modules`. |
| Optionsschaltflächen | *Groß-/Kleinschreibung ignorieren*, *Ganzes Wort*, *Regex*, *Punkt = alles*, *Unterordner*, *Archive*, *Office*, *PDF* (siehe [Kapitel 4](#s4)). |
| **Suchen**, **Alle ersetzen**, **In markierten ersetzen** | Die drei Hauptbefehle. |
| Ergebnisliste (links) | Jede gefundene Datei mit den gefundenen Zeilen darunter. |
| **Ergebnisse filtern** | Ein Feld über der Liste, das uninteressante Ergebnisse ausblendet. |
| Vorschau (rechts) | Die ausgewählte Datei mit Zeilennummern und hervorgehobenen Treffern. |
| Statusleiste (unten) | Fortschritt, verstrichene Zeit, Anzahl der Dateien und Treffer, Schaltfläche *Stopp*. |

Neben den Feldern gibt es kleine Schaltflächen:

- **Uhr**: die letzten Eingaben in diesem Feld;
- **Stern**: *Gespeicherte Suchen* ([Kapitel 12](#s12));
- **.\*?**: *Regex-Hilfe* ([Kapitel 9](#s9));
- **A→B**: *Mehrfach ersetzen* ([Kapitel 10](#s10));
- **Filter**: nur Dateien mit einem bestimmten Datum oder einer bestimmten Größe ([Kapitel 5](#s5)).

Die Linie zwischen Ergebnissen und Vorschau lässt sich ziehen, um die Größe zu ändern. **F4** blendet die
Vorschau aus oder ein (*Ansicht → Vorschaubereich*).

<a name="s3"></a>

## 3. Die erste Suche

1. In **Suchen** das gesuchte Wort eingeben, zum Beispiel `TODO`.
2. In **Im Ordner** den Ordner deines Projekts wählen.
3. In **Dateien** `*.txt` eingeben (oder leer lassen, um alle Dateien zu durchsuchen).
4. **Eingabe** drücken oder auf **Suchen** klicken.

Die Ergebnisse erscheinen schon während der Suche. **Esc** (oder *Stopp*) hält sie an. Klicke links auf eine
Zeile, und die Vorschau rechts zeigt sie in ihrer Datei; **F3** und **Umschalt+F3** springen zum nächsten und
vorherigen Treffer.

*Suchen* verändert nie etwas: Du kannst ohne Risiko beliebig oft suchen.

<a name="s4"></a>

## 4. Suchoptionen

| Option | Bedeutung |
|---|---|
| **Groß-/Kleinschreibung ignorieren** | `Name`, `name` und `NAME` gelten als gleich. |
| **Ganzes Wort** | Findet `cat`, aber nicht `category`. Nur bei einfacher Textsuche; in einem Regex `\b` verwenden. |
| **Regex** | *Suchen* ist ein regulärer Ausdruck (Python-Syntax) statt einfachem Text. |
| **Punkt = alles** | Mit *Regex* passt der Punkt `.` auch auf Zeilenumbrüche, ein Treffer kann also mehrere Zeilen umfassen. |
| **Unterordner** | Durchsucht auch die Ordner innerhalb des gewählten Ordners. |
| **Archive** | Durchsucht auch `.zip`, `.tar`, `.tar.gz`, `.tgz` und `.tar.bz2` und kann darin ersetzen. |
| **Office** | Durchsucht auch Word-, Excel-, PowerPoint- und LibreOffice-Dokumente. **Nur Suche.** |
| **PDF** | Durchsucht auch PDF-Dateien. **Nur Suche.** |

*Office*- und *PDF*-Dokumente werden auch durchsucht, wenn sie nicht in der Dateimaske stehen, aber sie
werden **nie verändert**: Ersetzungen überspringen sie, und das Programm weist darauf hin.

<a name="s5"></a>

## 5. Dateien auswählen

**Dateimasken** (*Dateien*). Ein oder mehrere Muster, getrennt durch `;`, angewendet auf den Dateinamen:

| Maske | Durchsuchte Dateien |
|---|---|
| *(leer)* | alle Dateien |
| `*.py` | Python-Dateien |
| `*.html;*.css;*.js` | Webseiten, Stile und Skripte |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` ist ein Zeichen) |

**Ausschließen.** Namen der zu überspringenden Ordner, getrennt durch `;`, mit `*` und `?`. Standardmäßig werden
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` und `.vs` übersprungen.

Schaltfläche **Filter**:

- **Geändert in den letzten (Tagen)**: nur neuere Dateien;
- **Größe mindestens / Größe höchstens**: nur Dateien einer bestimmten Größe;
- **Überspringen, was .gitignore ausschließt**: für Programmierer, folgt den `.gitignore`-Dateien des Projekts.
- **Datei enthält auch / Datei enthält nicht**: durchsucht nur Dateien, die auch einen anderen Text enthalten oder ihn nicht enthalten; in Archiven gilt das für jede enthaltene Datei.

Die Filter bleiben aktiv, bis du sie zurücksetzt (*Zurücksetzen*). Solange sie Dateien ausschließen, ist die
Schaltfläche *Filter* hervorgehoben, damit du immer weißt, dass sie aktiv sind.

<a name="s6"></a>

## 6. Ergebnisse lesen

Jede Datei in der Liste zeigt, wie viele Treffer sie hat; öffne sie, um die Zeilen zu sehen. Die Zusammenfassung
über der Liste nennt die Summen.

**Die Vorschau** zeigt die ganze Datei mit Zeilennummern, Kodierung und Zeilenende-Art, und jeden Treffer
hervorgehoben. Wenn *Ersetzen* ausgefüllt ist, zeigt ein Feld unter der Vorschau die ausgewählte Zeile vor (−)
und nach (+) der Änderung, so prüfst du das Ergebnis, bevor eine Datei angefasst wird.

**Ergebnisse filtern** (das Feld über der Liste, **Strg+Umschalt+F**). Während du tippst, bleiben nur die Dateien
und Zeilen sichtbar, die diesen Text enthalten:

- es prüft den Dateipfad und den Text der Ergebniszeilen;
- Groß- und Kleinschreibung ist egal, und der Text gilt wörtlich (kein Regex: `.py` bedeutet ".py");
- passt ein Dateiname, bleiben alle seine Zeilen sichtbar;
- das **×** im Feld oder das Löschen des Textes zeigt wieder alles.

Beispiele: Bei Tausenden Ergebnissen `\test\` eingeben, um nur Dateien in *test*-Ordnern zu sehen, oder `import`,
um nur Zeilen mit "import" zu sehen.

> **Wichtig.** Der Filter ändert nur, **was du siehst**. Er ändert nicht, was ersetzt wird:
> *Alle ersetzen* ersetzt in allen gefundenen Dateien und *In markierten ersetzen* in allen angehakten Dateien,
> auch in denen, die der Filter ausblendet. Um eine Datei auszulassen, entferne ihren Haken und verwende
> *In markierten ersetzen*.

**Kontextmenü** der Liste: *Im Editor öffnen*, *Zeilen kopieren*, *Dateipfad kopieren*, *Auswahl markieren*,
*Markierung der Auswahl aufheben*, *Alle markieren*, *Alle Markierungen aufheben*, *Alle aufklappen*, *Alle zuklappen*.

**Sehr große Ergebnisse.** Höchstens 300 Zeilen pro Datei und 100.000 Zeilen insgesamt werden aufgelistet;
darüber hinaus werden die Treffer nur gezählt (die Zusammenfassung sagt es). Ersetzungen und Berichte enthalten
immer alle Treffer.

<a name="s7"></a>

## 7. Ersetzen

Es gibt zwei Wege:

- **Alle ersetzen** (Strg+Umschalt+R): sucht erneut und ersetzt **in allen gefundenen Dateien**, angehakt oder
  nicht.
- **In markierten ersetzen**: ersetzt nur, was in den Ergebnissen angehakt ist. Jede Datei und jede einzelne Zeile
  hat ihr eigenes Kästchen: Entferne den Haken bei allem, was bleiben soll. Die **Leertaste** setzt oder entfernt
  den Haken bei den ausgewählten Zeilen.

**Ersetzungsvorschau.** Bevor etwas geschrieben wird, zeigt ein Fenster die Änderungen Datei für Datei. Es wird von
*Alle ersetzen*, *In markierten ersetzen* und *Mehrfach ersetzen* verwendet; *Alle ersetzen* sucht zuerst. Für
jede Datei sehen Sie jede Zeile, wie sie jetzt ist (−, Treffer in Rot) und wie sie werden wird (+, Ersetzung in
Grün). Die Kopfzeile zeigt den Pfad, die Nummer der Datei von der Gesamtzahl und wie viele Dateien schon bestätigt
sind; das Fenster sagt auch, ob Sicherungskopien angelegt werden.

- **In dieser Datei ersetzen** (Eingabe): bestätigt diese Datei und zeigt die nächste;
- **Diese Datei überspringen**: lässt diese Datei unverändert;
- **In allen übrigen Dateien ersetzen**: bestätigt diese Datei und alle folgenden;
- **Abbrechen**: ersetzt nichts. Wenn schon Dateien bestätigt sind, fragt das Programm zuerst: *Ersetzen* (nur
  diese Dateien), *Nichts ersetzen* oder *Abbrechen* (zurück zur Vorschau).

Erst am Ende wird etwas geschrieben. *Office*- und *PDF*-Dokumente werden nicht gezeigt, weil sie nie geändert
werden. Entfernen Sie das Häkchen bei *Diese Vorschau vor jedem Ersetzen anzeigen*, um die Vorschau auszuschalten;
wieder einschalten können Sie sie unter *Extras → Einstellungen → Allgemein → Ersetzungsvorschau*. Ohne
Vorschau fragt das Programm nur nach einer Bestätigung und sagt, ob Sicherungskopien angelegt werden.

Empfohlene Arbeitsweise:

1. *Suchen* und *Ersetzen* ausfüllen und auf **Suchen** klicken;
2. die Ergebnisse und das Vorher/Nachher-Feld unter der Vorschau ansehen;
3. den Haken bei allem entfernen, was sich nicht ändern soll;
4. klicken Sie auf **Alle ersetzen** oder **In markierten ersetzen** und prüfen Sie jede Datei im Vorschaufenster.

Änderst du *Suchen* oder die Optionen nach der Suche, verlangt *In markierten ersetzen* eine neue Suche, damit
nie etwas anderes ersetzt wird als angehakt. Eine Datei, die nach der Suche von einem anderen Programm geändert
wurde, bleibt unberührt.

Dateien werden in ihrer ursprünglichen Kodierung und mit ihren ursprünglichen Zeilenenden (Windows oder Unix)
gespeichert.

<a name="s8"></a>

## 8. Rückgängig machen und Sicherungskopien

- **Rückgängig** (Strg+Z oder *Suchen → Letzte Ersetzung rückgängig*) stellt die Dateien wieder her, die beim
  letzten Ersetzen geändert wurden.
- **Ersetzungsverlauf** (Strg+Shift+Z): Hier werden die Originale der Dateien aufbewahrt, die bei den letzten Ersetzungen geändert wurden: Sie lassen sich auch nach dem Schließen des Programms wiederherstellen. Wurden einige Dateien danach geändert, warnt das Programm und du kannst sie unverändert lassen. Wie viele Ersetzungen aufbewahrt werden, steht in *Extras → Einstellungen → Allgemein → Ersetzungsverlauf*.
- **Sicherungskopien**: unter *Extras → Einstellungen → Allgemein → Sicherungsordner* einen Ordner wählen.
  Jede Datei wird dorthin kopiert, mit ihrer Ordnerstruktur, bevor sie geändert wird. Diese Kopien bleiben auch
  nach dem Schließen des Programms erhalten.

Für wichtige Arbeiten einen Sicherungsordner einstellen oder eine Versionsverwaltung wie Git verwenden.

<a name="s9"></a>

## 9. Reguläre Ausdrücke

Schalte **Regex** ein, um reguläre Ausdrücke zu verwenden (Python-Syntax `re`). Einige Beispiele:

| Ausdruck | Findet |
|---|---|
| `colou?r` | `color` und `colour` |
| `\d+` | eine oder mehrere Ziffern |
| `\bv\d+\.\d+` | Versionen wie `v1.2`, `v10.0` |
| `^\s*#` | Zeilen, die mit `#` beginnen (Kommentare) |
| `\w+@\w+\.\w+` | einfache E-Mail-Adressen |
| `(\d{2})/(\d{2})/(\d{4})` | Daten wie `31/12/2026`, mit drei Gruppen |

**Ersetzen mit Gruppen.** In *Ersetzen* ist `\1` der **ganze Treffer**, und `\2`, `\3`, … sind die Gruppen in
Klammern deines Ausdrucks, der Reihe nach. Beispiel: um `31/12/2026` in `2026-12-31` umzuwandeln:

- Suchen: `(\d{2})/(\d{2})/(\d{4})`
- Ersetzen: `\4-\3-\2`

`\n` in der Ersetzung ist ein Zeilenumbruch. Ohne *Regex* wird die Ersetzung genau so verwendet, wie sie
eingegeben wurde.

| Ersetzen | |
|---|---|
| `\U` | von hier bis \E: Großbuchstaben |
| `\L` | von hier bis \E: Kleinbuchstaben |
| `\E` | Ende von \U oder \L |
| `\u` | nächster Buchstabe groß |
| `\l` | nächster Buchstabe klein |
| `\i` | Zähler: 1, 2, 3… (beginnt in jeder Datei neu) |
| `\i{001}` | Zähler mit führenden Nullen: 001, 002 |
| `\i{10,5}` | Zähler ab 10, in Fünferschritten |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex-Hilfe** (**F2** oder die Schaltfläche *.\*?*). Erklärt deinen Ausdruck Stück für Stück, lässt ihn an
deinem eigenen Text ausprobieren und zeigt das Ergebnis der Ersetzung, bevor eine Datei angefasst wird. Links gibt
es fertige Muster für E-Mail-Adressen, URLs, Daten, Zahlen und mehr.

![Regex-Helfer](screenshots/regex-helper.png)

**Regex-Tutorial** (**F1**, *Hilfe → Regex-Tutorial*). Elf kurze Lektionen, von den Grundlagen bis zu
Ersetzungen mit Gruppen. Jedes Beispiel lässt sich mit einem Klick im Regex-Helfer öffnen.

<a name="s10"></a>

## 10. Mehrfaches Ersetzen

Schaltfläche **A→B** (oder **Strg+M**): *Mehrfach ersetzen*. Eine Liste von Suchen → Ersetzen-Paaren, die
zusammen in einem einzigen Durchgang angewendet werden.

- Jede Zeile hat ihre eigenen Optionen *Regex*, *Groß-/Kleinschreibung ignorieren* und *Ganzes Wort*.
- Alle Zeilen arbeiten auf dem ursprünglichen Text, deshalb vertauschen `A→B` und `B→A` wirklich zwei Wörter.
- Finden zwei Zeilen überlappenden Text, gewinnt die, die früher beginnt, danach die längere.
- Zeilen lassen sich aus Excel einfügen, oder die Liste als CSV importieren und exportieren (*Importieren*,
  *Exportieren*).
- **Suchen** zeigt, was sich ändern würde; **Alle ersetzen** wendet die Liste an.

Beispiel: drei Beschriftungen auf einer ganzen Website auf einmal übersetzen:

| Suchen | Ersetzen |
|---|---|
| `Home` | `Startseite` |
| `Contact us` | `Kontakt` |
| `Search` | `Suche` |

<a name="s11"></a>

## 11. Dateien bearbeiten

- **Doppelklick auf eine Ergebniszeile**: Die Datei öffnet sich in deinem Editor an dieser Zeile (Notepad++
  springt direkt dorthin). Den Editor wählst du unter *Extras → Einstellungen → Allgemein →
  Externer Editor*; ohne Angabe wird der Standard-Texteditor verwendet.
- **Doppelklick in der Vorschau** (oder *Hier bearbeiten*): Ein Schnelleditor öffnet sich mit 30 Zeilen rund um die
  angeklickte Zeile. **Strg+S** speichert, **Esc** schließt. Kodierung und Zeilenenden bleiben erhalten, und die
  Datei bleibt unberührt, wenn ein anderes Programm sie inzwischen geändert hat.

<a name="s12"></a>

## 12. Gespeicherte Suchen und Verlauf

**Gespeicherte Suchen** (Stern-Schaltfläche, **Strg+S** zum Speichern, **Strg+O** zum Öffnen). Sie bewahren
Suchtext, Ersetzung, Ordner, Masken, Optionen und Filter unter einem Namen deiner Wahl auf. Beim Öffnen werden die
Felder ausgefüllt, ohne die Suche zu starten, so kannst du sie zuerst prüfen.

**Verlauf.** Jedes Feld merkt sich die letzten Eingaben (bis zu 100). Klicke auf die Uhr-Schaltfläche, um sie
zu sehen, oder fang an zu tippen, um Vorschläge zu bekommen. Unter *Extras → Verlauf* (**Strg+H**) kannst
du sie bearbeiten, umsortieren, entfernen oder leeren.

<a name="s13"></a>

## 13. Ergebnisse exportieren

*Datei → Ergebnisse exportieren* (**Strg+E**). Das Format richtet sich nach der gewählten Dateiendung:

- **Excel** (`.xlsx`): Treffer hervorgehoben und mit Filtern, dazu Blätter mit den Dateien, den Sucheinstellungen
  und eventuellen Fehlern;
- **HTML**: eine einzige Seite für jeden Browser, mit anklickbaren Pfaden;
- **CSV**, **JSON** oder **Text** für andere Programme.

Der Bericht enthält immer alle Treffer, auch die über die 300 Zeilen pro Datei hinaus, die die Liste zeigt.

<a name="s14"></a>

## 14. Einstellungen

*Extras → Einstellungen* (**Strg+,**). Jede Änderung gilt sofort.

- **Allgemein**: *Externer Editor*, *Sicherungsordner*, *Ersetzungsverlauf*, *Design*, *Sprache*, *Suchcache*,
  *Suchprozesse*, *Explorer-Menü*, *Updates*.
- **Kodierung**: Dateien werden zuerst als UTF-8 gelesen; klappt das nicht, wird die Kodierung automatisch
  erkannt, oder das Programm probiert die bevorzugten Kodierungen der Reihe nach. Ändere sie nur, wenn manche
  Dateien falsche Zeichen zeigen.
- **Verlauf**: die Listen der früheren Eingaben jedes Feldes.

**Designs und Sprachen.** *Ansicht → Design* bietet über 70 helle und dunkle Designs (beim Darüberfahren
erscheint eine Vorschau); *Ansicht → Sprache* bietet 47 Sprachen. Beides kann Windows folgen
(*Wie Windows*).

**Updates.** Beim Start fragt das Programm höchstens einmal am Tag bei GitHub nach, welches Release das neueste
ist; es sendet nur den Programmnamen und die Version, keine persönlichen Daten. Ist das Release neuer, bietet eine
Meldung *Herunterladen* (öffnet die Release-Seite im Browser: nichts wird automatisch heruntergeladen oder
installiert), *Diese Version überspringen* (keine automatischen Hinweise mehr für diese Version) und *Später*.
*Hilfe → Nach Updates suchen* prüft sofort und meldet immer das Ergebnis. Unter
*Extras → Einstellungen → Allgemein → Updates* schaltet *Beim Start nach Updates suchen* die automatische
Prüfung ein oder aus, und *Jetzt suchen* prüft sofort.

**Umzug auf einen anderen PC.** *Extras → Einstellungen exportieren* speichert alles (Verlauf, gespeicherte Suchen,
Optionen) in einer Datei; *Extras → Einstellungen importieren* lädt sie auf dem anderen PC.

**Wo die Einstellungen liegen:** `%APPDATA%\RegexReplacePro` (Windows mit Installation), neben dem Programm
(portable Version), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Extras → Einstellungsordner öffnen* öffnet den Ordner.

<a name="s15"></a>

## 15. Befehlszeile

`rdr` verwendet dieselbe Suchmaschine wie das Fenster, für Skripte und geplante Aufgaben. `rdr --help` listet
alle Optionen auf.

    rdr "TODO" C:\projekt -m "*.py;*.js"             Suche
    rdr -E "\bv\d+\.\d+" . -o versionen.xlsx          Regex-Suche mit Excel-Bericht
    rdr "alt" . -r "neu"                              zeigt, was sich ändern würde
    rdr "alt" . -r "neu" --apply --backup D:\kopien   ersetzt und behält Kopien der Originale
    rdr --saved "Name" -o bericht.csv                 führt eine im Programm gespeicherte Suche aus

**Ohne `--apply` wird nichts verändert.** Ersetzungen über die Befehlszeile lassen sich im Fenster nicht rückgängig
machen, also `--backup` verwenden. Rückgabewerte: 0 gefunden, 1 nichts gefunden, 2 Fehler.

<a name="s16"></a>

## 16. Tastenkürzel

| Taste | Aktion |
|---|---|
| Eingabe (in den Feldern) / Strg+Eingabe | Suchen |
| Esc | Stopp |
| F3 / Umschalt+F3 | Nächster Treffer / Vorheriger Treffer |
| Strg+F | Suchfeld |
| Strg+Umschalt+F | Ergebnisse filtern |
| Strg+Umschalt+R | Alle ersetzen |
| Strg+Z | Letzte Ersetzung rückgängig |
| Strg+Shift+Z | Ersetzungsverlauf |
| Strg+M | Mehrfach ersetzen |
| Strg+S / Strg+O | Diese Suche speichern / Gespeicherte Suchen |
| Strg+E | Ergebnisse exportieren |
| Strg+H | Verlauf |
| Strg+, | Einstellungen |
| F1 | Regex-Tutorial |
| F2 | Regex-Hilfe |
| F4 | Vorschaubereich |
| Eingabe (Ersetzungsvorschau) | In dieser Datei ersetzen |
| Leertaste | Auswahl markieren / Markierung der Auswahl aufheben |
| Strg+Q | Beenden |

<a name="s17"></a>

## 17. Fragen und Probleme

**Eine erwartete Datei fehlt in den Ergebnissen.** Prüfe die Dateimaske, das Feld *Ausschließen*, die Option
*Unterordner* und die Schaltfläche *Filter* (hervorgehoben, wenn aktiv). Prüfe auch, ob
*Ergebnisse filtern* leer ist.

**Word-, Excel- oder PDF-Dateien wurden nicht geändert.** Sie werden nur durchsucht: Das Programm verändert sie nie.

**Seltsame Zeichen in der Vorschau.** Die Datei hat eine ungewöhnliche Kodierung: Stelle sie unter
*Extras → Einstellungen → Kodierung* ein.

**"Ungültiger Ausdruck".** Mit *Regex* haben Zeichen wie `( ) [ ] . * + ? \ |` eine besondere Bedeutung. Um sie
wörtlich zu suchen, setze `\` davor (`\.` findet einen Punkt) oder schalte *Regex* aus.

**Die erste Suche ist langsam.** Meist prüft der Virenscanner jede Datei beim Öffnen. Spätere Suchen im selben
Ordner sind dank des Suchcaches viel schneller.

**Ich habe versehentlich etwas ersetzt.** Drücke **Strg+Z** (*Ersetzungsverlauf*: Strg+Shift+Z) oder hole die Dateien aus dem Sicherungsordner.

**Eine neue Version ist erschienen, aber das Programm meldet sie nicht.** Prüfen Sie, ob
*Beim Start nach Updates suchen* eingeschaltet ist (*Extras → Einstellungen → Allgemein → Updates*), oder
verwenden Sie *Hilfe → Nach Updates suchen*. Die Prüfung braucht Internetzugang zu github.com.

**Ein Problem oder eine Idee melden:** öffne ein [Issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
auf GitHub.

---

RegexReplace Pro ist freie Software (GNU GPL 3.0). Wenn es dir nützt, kannst du die Entwicklung mit einer
[Spende](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6) unterstützen.
