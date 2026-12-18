# RegexReplace Pro: Benutzerhandbuch

{{LANGUAGES}}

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

Die Sprache des Programms lässt sich jederzeit unter *{{&View}} → {{Language}}* ändern.

**Suche aus dem Datei-Explorer (Windows).** Unter *{{&Tools}} → {{Settings…}} → {{General}}* das Kästchen
*{{Explorer menu}}* anhaken. Danach kannst du jeden Ordner mit der rechten Maustaste anklicken und
*{{Search here with RegexReplace Pro}}* wählen.

**Updates.** Das Programm sagt Ihnen, wenn eine neue Version erscheint: siehe [Kapitel 14](#s14).

<a name="s2"></a>

## 2. Das Hauptfenster

![Hauptfenster](screenshots/main.png)

Von oben nach unten:

| Teil | Wofür |
|---|---|
| **{{Find}}** | Der Text oder reguläre Ausdruck, nach dem gesucht wird. |
| **{{Replace}}** | Der Ersatztext. Leer lassen, um das Gefundene zu löschen. |
| **{{In folder}}** | Der zu durchsuchende Ordner. Eintippen, mit *{{Browse…}}* wählen oder einen Ordner aus dem Explorer darauf ziehen. |
| **{{Files}}** | Dateimasken: welche Dateien durchsucht werden, zum Beispiel `*.py;*.js`. Leer bedeutet alle Dateien. |
| **{{Exclude}}** | Zu überspringende Ordner, zum Beispiel `.git;node_modules`. |
| Optionsschaltflächen | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (siehe [Kapitel 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Die drei Hauptbefehle. |
| Ergebnisliste (links) | Jede gefundene Datei mit den gefundenen Zeilen darunter. |
| **{{Filter results…}}** | Ein Feld über der Liste, das uninteressante Ergebnisse ausblendet. |
| Vorschau (rechts) | Die ausgewählte Datei mit Zeilennummern und hervorgehobenen Treffern. |
| Statusleiste (unten) | Fortschritt, verstrichene Zeit, Anzahl der Dateien und Treffer, Schaltfläche *{{Stop}}*. |

Neben den Feldern gibt es kleine Schaltflächen:

- **Uhr**: die letzten Eingaben in diesem Feld;
- **Stern**: *{{Saved searches}}* ([Kapitel 12](#s12));
- **.\*?**: *{{Regex helper}}* ([Kapitel 9](#s9));
- **A→B**: *{{Multiple replace}}* ([Kapitel 10](#s10));
- **{{Filters}}**: nur Dateien mit einem bestimmten Datum oder einer bestimmten Größe ([Kapitel 5](#s5)).

Die Linie zwischen Ergebnissen und Vorschau lässt sich ziehen, um die Größe zu ändern. **F4** blendet die
Vorschau aus oder ein (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Die erste Suche

1. In **{{Find}}** das gesuchte Wort eingeben, zum Beispiel `TODO`.
2. In **{{In folder}}** den Ordner deines Projekts wählen.
3. In **{{Files}}** `*.txt` eingeben (oder leer lassen, um alle Dateien zu durchsuchen).
4. **Eingabe** drücken oder auf **{{Search}}** klicken.

Die Ergebnisse erscheinen schon während der Suche. **Esc** (oder *{{Stop}}*) hält sie an. Klicke links auf eine
Zeile, und die Vorschau rechts zeigt sie in ihrer Datei; **F3** und **Umschalt+F3** springen zum nächsten und
vorherigen Treffer.

*{{Search}}* verändert nie etwas: Du kannst ohne Risiko beliebig oft suchen.

<a name="s4"></a>

## 4. Suchoptionen

| Option | Bedeutung |
|---|---|
| **{{Ignore case}}** | `Name`, `name` und `NAME` gelten als gleich. |
| **{{Whole word}}** | Findet `cat`, aber nicht `category`. Nur bei einfacher Textsuche; in einem Regex `\b` verwenden. |
| **{{Regex}}** | *{{Find}}* ist ein regulärer Ausdruck (Python-Syntax) statt einfachem Text. |
| **{{Dot all}}** | Mit *{{Regex}}* passt der Punkt `.` auch auf Zeilenumbrüche, ein Treffer kann also mehrere Zeilen umfassen. |
| **{{Subfolders}}** | Durchsucht auch die Ordner innerhalb des gewählten Ordners. |
| **{{Archives}}** | Durchsucht auch `.zip`, `.tar`, `.tar.gz`, `.tgz` und `.tar.bz2` und kann darin ersetzen. |
| **{{Office}}** | Durchsucht auch Word-, Excel-, PowerPoint- und LibreOffice-Dokumente. **Nur Suche.** |
| **{{PDF}}** | Durchsucht auch PDF-Dateien. **Nur Suche.** |

*{{Office}}*- und *{{PDF}}*-Dokumente werden auch durchsucht, wenn sie nicht in der Dateimaske stehen, aber sie
werden **nie verändert**: Ersetzungen überspringen sie, und das Programm weist darauf hin.

<a name="s5"></a>

## 5. Dateien auswählen

**Dateimasken** (*{{Files}}*). Ein oder mehrere Muster, getrennt durch `;`, angewendet auf den Dateinamen:

| Maske | Durchsuchte Dateien |
|---|---|
| *(leer)* | alle Dateien |
| `*.py` | Python-Dateien |
| `*.html;*.css;*.js` | Webseiten, Stile und Skripte |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` ist ein Zeichen) |

**{{Exclude}}.** Namen der zu überspringenden Ordner, getrennt durch `;`, mit `*` und `?`. Standardmäßig werden
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` und `.vs` übersprungen.

Schaltfläche **{{Filters}}**:

- **{{Modified in the last (days)}}**: nur neuere Dateien;
- **{{Size at least}} / {{Size at most}}**: nur Dateien einer bestimmten Größe;
- **{{Skip what .gitignore excludes}}**: für Programmierer, folgt den `.gitignore`-Dateien des Projekts.
- **{{File also contains}} / {{File does not contain}}**: durchsucht nur Dateien, die auch einen anderen Text enthalten oder ihn nicht enthalten; in Archiven gilt das für jede enthaltene Datei.

Die Filter bleiben aktiv, bis du sie zurücksetzt (*{{Reset}}*). Solange sie Dateien ausschließen, ist die
Schaltfläche *{{Filters}}* hervorgehoben, damit du immer weißt, dass sie aktiv sind.

<a name="s6"></a>

## 6. Ergebnisse lesen

Jede Datei in der Liste zeigt, wie viele Treffer sie hat; öffne sie, um die Zeilen zu sehen. Die Zusammenfassung
über der Liste nennt die Summen.

**Die Vorschau** zeigt die ganze Datei mit Zeilennummern, Kodierung und Zeilenende-Art, und jeden Treffer
hervorgehoben. Wenn *{{Replace}}* ausgefüllt ist, zeigt ein Feld unter der Vorschau die ausgewählte Zeile vor (−)
und nach (+) der Änderung, so prüfst du das Ergebnis, bevor eine Datei angefasst wird.

**{{Filter results…}}** (das Feld über der Liste, **Strg+Umschalt+F**). Während du tippst, bleiben nur die Dateien
und Zeilen sichtbar, die diesen Text enthalten:

- es prüft den Dateipfad und den Text der Ergebniszeilen;
- Groß- und Kleinschreibung ist egal, und der Text gilt wörtlich (kein Regex: `.py` bedeutet ".py");
- passt ein Dateiname, bleiben alle seine Zeilen sichtbar;
- das **×** im Feld oder das Löschen des Textes zeigt wieder alles.

Beispiele: Bei Tausenden Ergebnissen `\test\` eingeben, um nur Dateien in *test*-Ordnern zu sehen, oder `import`,
um nur Zeilen mit "import" zu sehen.

> **Wichtig.** Der Filter ändert nur, **was du siehst**. Er ändert nicht, was ersetzt wird:
> *{{Replace all}}* ersetzt in allen gefundenen Dateien und *{{Replace in checked}}* in allen angehakten Dateien,
> auch in denen, die der Filter ausblendet. Um eine Datei auszulassen, entferne ihren Haken und verwende
> *{{Replace in checked}}*.

**Kontextmenü** der Liste: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Sehr große Ergebnisse.** Höchstens 300 Zeilen pro Datei und 100.000 Zeilen insgesamt werden aufgelistet;
darüber hinaus werden die Treffer nur gezählt (die Zusammenfassung sagt es). Ersetzungen und Berichte enthalten
immer alle Treffer.

<a name="s7"></a>

## 7. Ersetzen

Es gibt zwei Wege:

- **{{Replace all}}** (Strg+Umschalt+R): sucht erneut und ersetzt **in allen gefundenen Dateien**, angehakt oder
  nicht.
- **{{Replace in checked}}**: ersetzt nur, was in den Ergebnissen angehakt ist. Jede Datei und jede einzelne Zeile
  hat ihr eigenes Kästchen: Entferne den Haken bei allem, was bleiben soll. Die **Leertaste** setzt oder entfernt
  den Haken bei den ausgewählten Zeilen.

**{{Replace preview}}.** Bevor etwas geschrieben wird, zeigt ein Fenster die Änderungen Datei für Datei. Es wird von
*{{Replace all}}*, *{{Replace in checked}}* und *{{Multiple replace}}* verwendet; *{{Replace all}}* sucht zuerst. Für
jede Datei sehen Sie jede Zeile, wie sie jetzt ist (−, Treffer in Rot) und wie sie werden wird (+, Ersetzung in
Grün). Die Kopfzeile zeigt den Pfad, die Nummer der Datei von der Gesamtzahl und wie viele Dateien schon bestätigt
sind; das Fenster sagt auch, ob Sicherungskopien angelegt werden.

- **{{Replace in this file}}** (Eingabe): bestätigt diese Datei und zeigt die nächste;
- **{{Skip this file}}**: lässt diese Datei unverändert;
- **{{Replace in all remaining files}}**: bestätigt diese Datei und alle folgenden;
- **{{Cancel}}**: ersetzt nichts. Wenn schon Dateien bestätigt sind, fragt das Programm zuerst: *{{Replace}}* (nur
  diese Dateien), *{{Replace nothing}}* oder *{{Cancel}}* (zurück zur Vorschau).

Erst am Ende wird etwas geschrieben. *{{Office}}*- und *{{PDF}}*-Dokumente werden nicht gezeigt, weil sie nie geändert
werden. Entfernen Sie das Häkchen bei *{{Show this preview before every replace}}*, um die Vorschau auszuschalten;
wieder einschalten können Sie sie unter *{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Ohne
Vorschau fragt das Programm nur nach einer Bestätigung und sagt, ob Sicherungskopien angelegt werden.

Empfohlene Arbeitsweise:

1. *{{Find}}* und *{{Replace}}* ausfüllen und auf **{{Search}}** klicken;
2. die Ergebnisse und das Vorher/Nachher-Feld unter der Vorschau ansehen;
3. den Haken bei allem entfernen, was sich nicht ändern soll;
4. klicken Sie auf **{{Replace all}}** oder **{{Replace in checked}}** und prüfen Sie jede Datei im Vorschaufenster.

Änderst du *{{Find}}* oder die Optionen nach der Suche, verlangt *{{Replace in checked}}* eine neue Suche, damit
nie etwas anderes ersetzt wird als angehakt. Eine Datei, die nach der Suche von einem anderen Programm geändert
wurde, bleibt unberührt.

Dateien werden in ihrer ursprünglichen Kodierung und mit ihren ursprünglichen Zeilenenden (Windows oder Unix)
gespeichert.

<a name="s8"></a>

## 8. Rückgängig machen und Sicherungskopien

- **Rückgängig** (Strg+Z oder *{{&Search}} → {{&Undo last replace}}*) stellt die Dateien wieder her, die beim
  letzten Ersetzen geändert wurden.
- **{{Replacement history}}** (Strg+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Wurden einige Dateien danach geändert, warnt das Programm und du kannst sie unverändert lassen. Wie viele Ersetzungen aufbewahrt werden, steht in *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Sicherungskopien**: unter *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* einen Ordner wählen.
  Jede Datei wird dorthin kopiert, mit ihrer Ordnerstruktur, bevor sie geändert wird. Diese Kopien bleiben auch
  nach dem Schließen des Programms erhalten.

Für wichtige Arbeiten einen Sicherungsordner einstellen oder eine Versionsverwaltung wie Git verwenden.

<a name="s9"></a>

## 9. Reguläre Ausdrücke

Schalte **{{Regex}}** ein, um reguläre Ausdrücke zu verwenden (Python-Syntax `re`). Einige Beispiele:

| Ausdruck | Findet |
|---|---|
| `colou?r` | `color` und `colour` |
| `\d+` | eine oder mehrere Ziffern |
| `\bv\d+\.\d+` | Versionen wie `v1.2`, `v10.0` |
| `^\s*#` | Zeilen, die mit `#` beginnen (Kommentare) |
| `\w+@\w+\.\w+` | einfache E-Mail-Adressen |
| `(\d{2})/(\d{2})/(\d{4})` | Daten wie `31/12/2026`, mit drei Gruppen |

**Ersetzen mit Gruppen.** In *{{Replace}}* ist `\1` der **ganze Treffer**, und `\2`, `\3`, … sind die Gruppen in
Klammern deines Ausdrucks, der Reihe nach. Beispiel: um `31/12/2026` in `2026-12-31` umzuwandeln:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` in der Ersetzung ist ein Zeilenumbruch. Ohne *{{Regex}}* wird die Ersetzung genau so verwendet, wie sie
eingegeben wurde.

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

**{{Regex helper}}** (**F2** oder die Schaltfläche *.\*?*). Erklärt deinen Ausdruck Stück für Stück, lässt ihn an
deinem eigenen Text ausprobieren und zeigt das Ergebnis der Ersetzung, bevor eine Datei angefasst wird. Links gibt
es fertige Muster für E-Mail-Adressen, URLs, Daten, Zahlen und mehr.

![Regex-Helfer](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Elf kurze Lektionen, von den Grundlagen bis zu
Ersetzungen mit Gruppen. Jedes Beispiel lässt sich mit einem Klick im Regex-Helfer öffnen.

<a name="s10"></a>

## 10. Mehrfaches Ersetzen

Schaltfläche **A→B** (oder **Strg+M**): *{{Multiple replace}}*. Eine Liste von Suchen → Ersetzen-Paaren, die
zusammen in einem einzigen Durchgang angewendet werden.

- Jede Zeile hat ihre eigenen Optionen *{{Regex}}*, *{{Ignore case}}* und *{{Whole word}}*.
- Alle Zeilen arbeiten auf dem ursprünglichen Text, deshalb vertauschen `A→B` und `B→A` wirklich zwei Wörter.
- Finden zwei Zeilen überlappenden Text, gewinnt die, die früher beginnt, danach die längere.
- Zeilen lassen sich aus Excel einfügen, oder die Liste als CSV importieren und exportieren (*{{Import…}}*,
  *{{Export…}}*).
- **{{Search}}** zeigt, was sich ändern würde; **{{Replace all}}** wendet die Liste an.

Beispiel: drei Beschriftungen auf einer ganzen Website auf einmal übersetzen:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Startseite` |
| `Contact us` | `Kontakt` |
| `Search` | `Suche` |

<a name="s11"></a>

## 11. Dateien bearbeiten

- **Doppelklick auf eine Ergebniszeile**: Die Datei öffnet sich in deinem Editor an dieser Zeile (Notepad++
  springt direkt dorthin). Den Editor wählst du unter *{{&Tools}} → {{Settings…}} → {{General}} →
  {{External editor}}*; ohne Angabe wird der Standard-Texteditor verwendet.
- **Doppelklick in der Vorschau** (oder *{{Edit here}}*): Ein Schnelleditor öffnet sich mit 30 Zeilen rund um die
  angeklickte Zeile. **Strg+S** speichert, **Esc** schließt. Kodierung und Zeilenenden bleiben erhalten, und die
  Datei bleibt unberührt, wenn ein anderes Programm sie inzwischen geändert hat.

<a name="s12"></a>

## 12. Gespeicherte Suchen und Verlauf

**{{Saved searches}}** (Stern-Schaltfläche, **Strg+S** zum Speichern, **Strg+O** zum Öffnen). Sie bewahren
Suchtext, Ersetzung, Ordner, Masken, Optionen und Filter unter einem Namen deiner Wahl auf. Beim Öffnen werden die
Felder ausgefüllt, ohne die Suche zu starten, so kannst du sie zuerst prüfen.

**{{History}}.** Jedes Feld merkt sich die letzten Eingaben (bis zu 100). Klicke auf die Uhr-Schaltfläche, um sie
zu sehen, oder fang an zu tippen, um Vorschläge zu bekommen. Unter *{{&Tools}} → {{History…}}* (**Strg+H**) kannst
du sie bearbeiten, umsortieren, entfernen oder leeren.

<a name="s13"></a>

## 13. Ergebnisse exportieren

*{{&File}} → {{Export results…}}* (**Strg+E**). Das Format richtet sich nach der gewählten Dateiendung:

- **Excel** (`.xlsx`): Treffer hervorgehoben und mit Filtern, dazu Blätter mit den Dateien, den Sucheinstellungen
  und eventuellen Fehlern;
- **HTML**: eine einzige Seite für jeden Browser, mit anklickbaren Pfaden;
- **CSV**, **JSON** oder **Text** für andere Programme.

Der Bericht enthält immer alle Treffer, auch die über die 300 Zeilen pro Datei hinaus, die die Liste zeigt.

<a name="s14"></a>

## 14. Einstellungen

*{{&Tools}} → {{Settings…}}* (**Strg+,**). Jede Änderung gilt sofort.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: Dateien werden zuerst als UTF-8 gelesen; klappt das nicht, wird die Kodierung automatisch
  erkannt, oder das Programm probiert die bevorzugten Kodierungen der Reihe nach. Ändere sie nur, wenn manche
  Dateien falsche Zeichen zeigen.
- **{{History}}**: die Listen der früheren Eingaben jedes Feldes.

**Designs und Sprachen.** *{{&View}} → {{Theme}}* bietet über 70 helle und dunkle Designs (beim Darüberfahren
erscheint eine Vorschau); *{{&View}} → {{Language}}* bietet 47 Sprachen. Beides kann Windows folgen
(*{{Same as Windows}}*).

**Updates.** Beim Start fragt das Programm höchstens einmal am Tag bei GitHub nach, welches Release das neueste
ist; es sendet nur den Programmnamen und die Version, keine persönlichen Daten. Ist das Release neuer, bietet eine
Meldung *{{Download}}* (öffnet die Release-Seite im Browser: nichts wird automatisch heruntergeladen oder
installiert), *{{Skip this version}}* (keine automatischen Hinweise mehr für diese Version) und *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* prüft sofort und meldet immer das Ergebnis. Unter
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* schaltet *{{Check for updates at startup}}* die automatische
Prüfung ein oder aus, und *{{Check now}}* prüft sofort.

**Umzug auf einen anderen PC.** *{{&Tools}} → {{Export settings…}}* speichert alles (Verlauf, gespeicherte Suchen,
Optionen) in einer Datei; *{{&Tools}} → {{Import settings…}}* lädt sie auf dem anderen PC.

**Wo die Einstellungen liegen:** `%APPDATA%\RegexReplacePro` (Windows mit Installation), neben dem Programm
(portable Version), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* öffnet den Ordner.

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
| Eingabe (in den Feldern) / Strg+Eingabe | {{Search}} |
| Esc | {{Stop}} |
| F3 / Umschalt+F3 | {{Next match}} / {{Previous match}} |
| Strg+F | {{Find field}} |
| Strg+Umschalt+F | {{Filter results}} |
| Strg+Umschalt+R | {{Replace &all}} |
| Strg+Z | {{&Undo last replace}} |
| Strg+Shift+Z | {{Replacement history}} |
| Strg+M | {{Multiple replace}} |
| Strg+S / Strg+O | {{Save this search…}} / {{Saved searches}} |
| Strg+E | {{Export results…}} |
| Strg+H | {{History…}} |
| Strg+, | {{Settings…}} |
| F1 | {{Regex tutorial}} |
| F2 | {{Regex helper}} |
| F4 | {{Preview panel}} |
| Eingabe ({{Replace preview}}) | {{Replace in this file}} |
| Leertaste | {{Check selected}} / {{Uncheck selected}} |
| Strg+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Fragen und Probleme

**Eine erwartete Datei fehlt in den Ergebnissen.** Prüfe die Dateimaske, das Feld *{{Exclude}}*, die Option
*{{Subfolders}}* und die Schaltfläche *{{Filters}}* (hervorgehoben, wenn aktiv). Prüfe auch, ob
*{{Filter results…}}* leer ist.

**Word-, Excel- oder PDF-Dateien wurden nicht geändert.** Sie werden nur durchsucht: Das Programm verändert sie nie.

**Seltsame Zeichen in der Vorschau.** Die Datei hat eine ungewöhnliche Kodierung: Stelle sie unter
*{{&Tools}} → {{Settings…}} → {{Encoding}}* ein.

**"Ungültiger Ausdruck".** Mit *{{Regex}}* haben Zeichen wie `( ) [ ] . * + ? \ |` eine besondere Bedeutung. Um sie
wörtlich zu suchen, setze `\` davor (`\.` findet einen Punkt) oder schalte *{{Regex}}* aus.

**Die erste Suche ist langsam.** Meist prüft der Virenscanner jede Datei beim Öffnen. Spätere Suchen im selben
Ordner sind dank des Suchcaches viel schneller.

**Ich habe versehentlich etwas ersetzt.** Drücke **Strg+Z** (*{{Replacement history}}*: Strg+Shift+Z) oder hole die Dateien aus dem Sicherungsordner.

**Eine neue Version ist erschienen, aber das Programm meldet sie nicht.** Prüfen Sie, ob
*{{Check for updates at startup}}* eingeschaltet ist (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), oder
verwenden Sie *{{&Help}} → {{Check for updates…}}*. Die Prüfung braucht Internetzugang zu github.com.

**Ein Problem oder eine Idee melden:** öffne ein [Issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
auf GitHub.

---

RegexReplace Pro ist freie Software (GNU GPL 3.0). Wenn es dir nützt, kannst du die Entwicklung mit einer
[Spende](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6) unterstützen.
