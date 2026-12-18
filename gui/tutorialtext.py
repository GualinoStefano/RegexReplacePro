# -*- coding: utf-8 -*-
"""Testi del tutorial sulle regex (gui/tutorialGui.py), in inglese e italiano.

Le altre lingue mostrano l'inglese. Marcatura nei testi: `codice`, **grassetto**.
Ogni lezione: titolo, paragrafi, tabella facoltativa (simbolo, significato), esempi.
Ogni esempio: (espressione, sostituzione o None, testo di prova, spiegazione).
I risultati e i testi sostituiti non sono scritti qui: li calcola il programma.
Nel programma \\1 e' sempre l'intero risultato: i gruppi partono da \\2.
"""

UI = {
    'en': {'try': 'Try it in the Regex helper', 'find': 'Find', 'replace': 'Replace with',
           'text': 'Text', 'result': 'After the replacement', 'matches': 'Matches',
           'none': 'no match', 'empty': '(empty)', 'prev': '‹ Previous', 'next': 'Next ›', 'lesson': 'Lesson %d of %d'},
    'it': {'try': 'Prova nel Regex helper', 'find': 'Cerca', 'replace': 'Sostituisci con',
           'text': 'Testo', 'result': 'Dopo la sostituzione', 'matches': 'Trovati',
           'none': 'nessun risultato', 'empty': '(vuoto)', 'prev': '‹ Precedente', 'next': 'Successiva ›', 'lesson': 'Lezione %d di %d'},
}

LESSONS = {'en': [
    ('1. What a regex is', [
        'A **regular expression** (regex) describes a *kind* of text instead of one exact text: '
        '"three digits", "a word followed by a bracket", "a date". Switch on the **Regex** chip next to '
        'the search field to use them; without it the program searches the exact text you type.',
        'Most characters simply stand for themselves: `cat` finds "cat". A few have a special meaning: '
        '`. * + ? ( ) [ ] { } \\ | ^ $`. To look for one of them as a normal character put a backslash '
        'in front of it: `\\.` is a real dot, `\\(` a real bracket.',
    ], None, [
        (r'3.5', None, 'Prices: 3.5 or 3x5 or 345', 'The dot means "any character": it also finds 3x5 and 345.'),
        (r'3\.5', None, 'Prices: 3.5 or 3x5 or 345', 'With the backslash the dot is just a dot.'),
    ]),
    ('2. Character classes', [
        'Square brackets accept **one** character among those listed. A dash gives a range, and `^` '
        'right after the bracket means "any character except these".',
        'Some classes are so common that they have a short name:',
    ], [
        ('.', 'any character except the end of a line'),
        ('[abc]', 'a, b or c'), ('[a-z]', 'a lowercase letter from a to z'), ('[^0-9]', 'anything but a digit'),
        ('\\d', 'a digit (0–9)'), ('\\w', 'a letter, digit or underscore'), ('\\s', 'a space, tab or line end'),
        ('\\D  \\W  \\S', 'the opposite of \\d, \\w, \\s'),
    ], [
        (r'gr[ae]y', None, 'grey gray groy', 'Finds both spellings, but not "groy".'),
        (r'\d\d\d', None, 'Room 12, room 345, code 7', 'Three digits in a row.'),
        (r'[^\w\s]', None, 'Hello, world! (yes)', 'Every character that is neither a letter/digit nor a space: the punctuation.'),
    ]),
    ('3. Repetitions', [
        'A **quantifier** after a character, a class or a group says how many times it may repeat.',
    ], [
        ('?', '0 or 1 time (optional)'), ('*', '0 or more times'), ('+', '1 or more times'),
        ('{3}', 'exactly 3 times'), ('{2,4}', 'from 2 to 4 times'), ('{2,}', '2 or more times'),
    ], [
        (r'colou?r', None, 'color colour colouur', 'The u is optional.'),
        (r'\d+', None, 'Order 7, 42 items, ref 2026', 'Whole numbers, of any length.'),
        (r'\b\d{4}\b', None, 'in 1999, in 2026, not 123 or 12345', 'Exactly four digits (\\b is explained in lesson 5).'),
        (r'\w+@\w+\.\w+', None, 'Write to anna@example.com or bob@test.org', 'A simple e-mail address.'),
    ]),
    ('4. Greedy and lazy', [
        '`*` and `+` are **greedy**: they take as much text as possible and then step back only as much '
        'as needed. Often that is too much: `<.+>` on an HTML line goes from the first `<` to the last `>`.',
        'Add a `?` to make them **lazy** (as little as possible): `+?`, `*?`. Another way, often faster, is '
        'a class that cannot go past the end: `"[^"]*"` = a quote, anything except quotes, a quote.',
    ], None, [
        (r'<.+>', None, '<b>bold</b> and <i>italic</i>', 'Greedy: one single match, the whole line.'),
        (r'<.+?>', None, '<b>bold</b> and <i>italic</i>', 'Lazy: every tag on its own.'),
        (r'"[^"]*"', None, 'say "hello" and "goodbye"', 'Text in quotes, each one separately.'),
    ]),
    ('5. Anchors and word boundaries', [
        'Anchors do not take any character: they say **where** the match must be.',
        'Files are searched as a whole: `^` and `$` mean the start and end of the **file**. Put `(?m)` at the '
        'beginning of the expression to make them mean the start and end of **each line**.',
    ], [
        ('\\b', 'the edge of a word (between a letter/digit and something else)'),
        ('^', 'the start (of the file, or of the line with (?m))'),
        ('$', 'the end (of the file, or of the line with (?m))'),
    ], [
        (r'cat', None, 'cat category concat', 'Without boundaries "cat" is also found inside other words.'),
        (r'\bcat\b', None, 'cat category concat', 'Only the whole word.'),
        (r'(?m)^#.*', None, '# comment\ncode  # not at the start\n# another one', 'Lines starting with #.'),
    ]),
    ('6. Alternatives and groups', [
        'The bar `|` means "or". Round brackets make a **group**: they keep together a piece of the '
        'expression (to repeat it or to limit an alternative) and remember the text it found, '
        'which you can reuse in the replacement (next lesson).',
        '`(?:...)` is a group that only keeps things together, without remembering.',
    ], None, [
        (r'cat|dog', None, 'a cat, a dog, a cow', 'One word or the other.'),
        (r'(?:Mr|Mrs|Ms)\. [A-Z]\w+', None, 'Mr. Smith, Mrs. Jones and Ms. Lee', 'The alternative is limited to the title.'),
        (r'(?:ha)+', None, 'ha haha hahaha!', 'The whole group repeats.'),
    ]),
    ('7. Replacing with groups', [
        'In the **Replace** field you can reuse what was found. **In this program `\\1` is always the whole '
        'match** and your groups are numbered from `\\2`, in the order of their opening brackets.',
        'If a number follows a group, use the form `\\g<2>`. Groups can also have a name: '
        '`(?P<year>\\d{4})` is reused with `\\g<year>`.',
    ], [
        ('\\1', 'the whole text found'), ('\\2, \\3 …', 'your first, second … group'),
        ('\\g<2>', 'group 2, also when a digit follows'), ('\\g<name>', 'the group called name'),
        ('\\U … \\E', 'uppercase (`\\L` = lowercase)'), ('\\u', 'only the next letter uppercase (`\\l` = lowercase)'),
        ('\\i', 'a counter that restarts in each file: 1, 2, 3 …'), ('\\i{001}, \\i{10,5}', '001, 002 … and 10, 15 …'),
    ], [
        (r'(\d{2})/(\d{2})/(\d{4})', r'\4-\3-\2', 'Due 31/12/2026, paid 05/01/2027', 'Day/month/year becomes year-month-day.'),
        (r'(\w+), (\w+)', r'\3 \2', 'Rossi, Anna\nVerdi, Luca', 'Swaps surname and name.'),
        (r'\d+', r'[\1]', 'Items 3 and 12', '\\1 wraps the whole match.'),
        (r'(?P<y>\d{4})-(?P<m>\d\d)', r'\g<m>/\g<y>', 'Since 2026-12', 'Named groups.'),
        (r'\w+', r'\u\L\1', 'anna ROSSI', 'First letter uppercase, the rest lowercase.'),
        (r'(?m)^- ', r'\i. ', '- bread\n- milk\n- eggs', 'A numbered list.'),
    ]),
    ('8. Looking around', [
        '**Lookarounds** check what comes before or after, without including it in the result: '
        'only the part you care about is found (and replaced).',
    ], [
        ('(?=...)', 'followed by ...'), ('(?!...)', 'not followed by ...'),
        ('(?<=...)', 'preceded by ...'), ('(?<!...)', 'not preceded by ...'),
    ], [
        (r'\d+(?= EUR)', None, '100 EUR, 200 USD, 300 EUR', 'Amounts in euro, without " EUR".'),
        (r'(?<=\$)\d+', None, 'cost $25, saved 10, tip $3', 'Numbers after a dollar sign.'),
        (r'\bfile(?!_old)\w*', None, 'file file_new file_old', 'Everything except file_old.'),
    ]),
    ('9. Options and several lines', [
        'Options can be switched on with the chips or written at the beginning of the expression:',
        'The dot does not cross the end of a line: to find something spread over several lines use `(?s)` '
        '(or the **Dot all** chip) and a lazy repetition.',
    ], [
        ('(?i)', 'ignore upper/lower case (the Ignore case chip)'),
        ('(?s)', 'the dot also matches line ends (the Dot all chip)'),
        ('(?m)', '^ and $ at every line'),
        ('(?ms)', 'several options together'),
    ], [
        (r'(?i)error', None, 'Error, ERROR and error', 'Any case.'),
        (r'(?s)/\*.*?\*/', None, 'a = 1; /* first\ncomment */ b = 2; /* second */', 'Comments over several lines.'),
    ]),
    ('10. Recipes for code', [
        'Some ready searches and replacements. Before replacing in many files look at the results and at the '
        'preview; Ctrl+Z undoes the last replacement.',
    ], None, [
        (r'\bfunction\s+(\w+)\s*\(', None, 'function save($a) {}\npublic function load ($b)', 'PHP/JavaScript function definitions.'),
        (r'\$oldName\b', '$newName', '$oldName = 1; $oldNameX = 2; echo $oldName;', 'Renames a variable but not $oldNameX.'),
        (r'(?m)[ \t]+$', '', 'line with spaces   \nclean line\ntab\t', 'Removes spaces at the end of lines.'),
        (r'(?m)^\s*console\.log\(.*\);?\n', '', 'a();\n  console.log(x);\nb();', 'Deletes console.log lines.'),
        (r'(?i)//\s*todo\b.*', None, 'x = 1; // TODO: check\n// todo later', 'TODO comments.'),
    ]),
    ('11. Tips', [
        '**Test first.** The ".*?" button next to the search field opens the Regex helper: it explains each '
        'part of the expression and shows matches and replacement on a text of your choice.',
        '**Faster searches.** An expression that starts with fixed text (`function\\s+\\w+`) is much faster than '
        'one that starts with `.*` or `\\w+`: the program jumps directly to that text. `.*function.*` and '
        '`function` find the same lines.',
        '**Whole lines.** To show the whole line in the results you do not need `.*` around the text: the list '
        'already shows the line of every match.',
        '**Special characters in the replacement.** A backslash must be written `\\\\`; `$` and the other '
        'characters are normal.',
    ], None, []),
], 'it': [
    ('1. Cos\'è una regex', [
        'Un\'**espressione regolare** (regex) descrive un *tipo* di testo invece di un testo preciso: '
        '"tre cifre", "una parola seguita da una parentesi", "una data". Per usarle accendi il pulsante '
        '**Regex** accanto al campo di ricerca; senza, il programma cerca esattamente il testo scritto.',
        'Quasi tutti i caratteri valgono per se stessi: `gatto` trova "gatto". Alcuni hanno un significato '
        'speciale: `. * + ? ( ) [ ] { } \\ | ^ $`. Per cercarne uno come carattere normale mettici davanti '
        'una barra rovesciata: `\\.` è un punto vero, `\\(` una parentesi vera.',
    ], None, [
        (r'3.5', None, 'Prezzi: 3.5 oppure 3x5 oppure 345', 'Il punto vuol dire "un carattere qualsiasi": trova anche 3x5 e 345.'),
        (r'3\.5', None, 'Prezzi: 3.5 oppure 3x5 oppure 345', 'Con la barra il punto è solo un punto.'),
    ]),
    ('2. Classi di caratteri', [
        'Le parentesi quadre accettano **un** carattere fra quelli elencati. Il trattino indica un intervallo, '
        'e `^` subito dopo la parentesi vuol dire "qualsiasi carattere tranne questi".',
        'Alcune classi sono così comuni da avere un nome breve:',
    ], [
        ('.', 'un carattere qualsiasi, tranne la fine riga'),
        ('[abc]', 'a, b oppure c'), ('[a-z]', 'una lettera minuscola dalla a alla z'), ('[^0-9]', 'tutto tranne una cifra'),
        ('\\d', 'una cifra (0–9)'), ('\\w', 'una lettera, una cifra o il trattino basso'), ('\\s', 'uno spazio, una tabulazione o una fine riga'),
        ('\\D  \\W  \\S', 'il contrario di \\d, \\w, \\s'),
    ], [
        (r'gr[ae]y', None, 'grey gray groy', 'Trova tutte e due le grafie, ma non "groy".'),
        (r'\d\d\d', None, 'Stanza 12, stanza 345, codice 7', 'Tre cifre di seguito.'),
        (r'[^\w\s]', None, 'Ciao, mondo! (sì)', 'Ogni carattere che non è né lettera/cifra né spazio: la punteggiatura.'),
    ]),
    ('3. Ripetizioni', [
        'Un **quantificatore** dopo un carattere, una classe o un gruppo dice quante volte può ripetersi.',
    ], [
        ('?', '0 o 1 volta (facoltativo)'), ('*', '0 o più volte'), ('+', '1 o più volte'),
        ('{3}', 'esattamente 3 volte'), ('{2,4}', 'da 2 a 4 volte'), ('{2,}', '2 o più volte'),
    ], [
        (r'colou?r', None, 'color colour colouur', 'La u è facoltativa.'),
        (r'\d+', None, 'Ordine 7, 42 pezzi, rif 2026', 'Numeri interi, di qualsiasi lunghezza.'),
        (r'\b\d{4}\b', None, 'nel 1999, nel 2026, non 123 o 12345', 'Esattamente quattro cifre (\\b è spiegato nella lezione 5).'),
        (r'\w+@\w+\.\w+', None, 'Scrivi ad anna@example.com o a bob@test.org', 'Un indirizzo e-mail semplice.'),
    ]),
    ('4. Avide e pigre', [
        '`*` e `+` sono **avide**: prendono più testo possibile e poi tornano indietro solo quanto serve. Spesso '
        'è troppo: `<.+>` su una riga HTML va dal primo `<` all\'ultimo `>`.',
        'Aggiungi un `?` per renderle **pigre** (meno testo possibile): `+?`, `*?`. Un altro modo, spesso più '
        'veloce, è una classe che non può andare oltre la fine: `"[^"]*"` = virgolette, tutto tranne virgolette, virgolette.',
    ], None, [
        (r'<.+>', None, '<b>grassetto</b> e <i>corsivo</i>', 'Avida: un solo risultato, tutta la riga.'),
        (r'<.+?>', None, '<b>grassetto</b> e <i>corsivo</i>', 'Pigra: ogni tag per conto suo.'),
        (r'"[^"]*"', None, 'dì "ciao" e "arrivederci"', 'Testo fra virgolette, uno per volta.'),
    ]),
    ('5. Ancore e confini di parola', [
        'Le ancore non prendono caratteri: dicono **dove** deve trovarsi il risultato.',
        'I file vengono cercati per intero: `^` e `$` indicano l\'inizio e la fine del **file**. Metti `(?m)` '
        'all\'inizio dell\'espressione perché indichino l\'inizio e la fine di **ogni riga**.',
    ], [
        ('\\b', 'il bordo di una parola (fra una lettera/cifra e qualcos\'altro)'),
        ('^', 'l\'inizio (del file, o della riga con (?m))'),
        ('$', 'la fine (del file, o della riga con (?m))'),
    ], [
        (r're', None, 're regola lettore', 'Senza confini "re" si trova anche dentro altre parole.'),
        (r'\bre\b', None, 're regola lettore', 'Solo la parola intera.'),
        (r'(?m)^#.*', None, '# commento\ncodice  # non all\'inizio\n# un altro', 'Righe che iniziano con #.'),
    ]),
    ('6. Alternative e gruppi', [
        'La barra `|` vuol dire "oppure". Le parentesi tonde formano un **gruppo**: tengono insieme un pezzo '
        'dell\'espressione (per ripeterlo o per limitare un\'alternativa) e ricordano il testo trovato, che '
        'puoi riusare nella sostituzione (lezione seguente).',
        '`(?:...)` è un gruppo che tiene solo insieme, senza ricordare.',
    ], None, [
        (r'gatto|cane', None, 'un gatto, un cane, una mucca', 'Una parola o l\'altra.'),
        (r'(?:Sig|Dott|Avv)\. [A-Z]\w+', None, 'Sig. Rossi, Dott. Bianchi e Prof. Neri', 'L\'alternativa è limitata al titolo.'),
        (r'(?:ah)+', None, 'ah ahah ahahah!', 'Si ripete tutto il gruppo.'),
    ]),
    ('7. Sostituire con i gruppi', [
        'Nel campo **Replace** puoi riusare ciò che è stato trovato. **In questo programma `\\1` è sempre '
        'tutto il risultato** e i tuoi gruppi sono numerati da `\\2`, nell\'ordine delle parentesi aperte.',
        'Se dopo un gruppo viene una cifra, usa la forma `\\g<2>`. I gruppi possono avere anche un nome: '
        '`(?P<anno>\\d{4})` si riusa con `\\g<anno>`.',
    ], [
        ('\\1', 'tutto il testo trovato'), ('\\2, \\3 …', 'il tuo primo, secondo … gruppo'),
        ('\\g<2>', 'il gruppo 2, anche se segue una cifra'), ('\\g<nome>', 'il gruppo chiamato nome'),
        ('\\U … \\E', 'maiuscolo (`\\L` = minuscolo)'), ('\\u', 'maiuscola solo la lettera dopo (`\\l` = minuscola)'),
        ('\\i', 'un contatore che riparte in ogni file: 1, 2, 3 …'), ('\\i{001}, \\i{10,5}', '001, 002 … e 10, 15 …'),
    ], [
        (r'(\d{2})/(\d{2})/(\d{4})', r'\4-\3-\2', 'Scade il 31/12/2026, pagato il 05/01/2027', 'Giorno/mese/anno diventa anno-mese-giorno.'),
        (r'(\w+), (\w+)', r'\3 \2', 'Rossi, Anna\nVerdi, Luca', 'Scambia cognome e nome.'),
        (r'\d+', r'[\1]', 'Pezzi 3 e 12', '\\1 racchiude tutto il risultato.'),
        (r'(?P<a>\d{4})-(?P<m>\d\d)', r'\g<m>/\g<a>', 'Dal 2026-12', 'Gruppi con nome.'),
        (r'\w+', r'\u\L\1', 'anna ROSSI', 'Iniziale maiuscola, il resto minuscolo.'),
        (r'(?m)^- ', r'\i. ', '- pane\n- latte\n- uova', 'Un elenco numerato.'),
    ]),
    ('8. Guardarsi intorno', [
        'I **lookaround** controllano cosa c\'è prima o dopo, senza includerlo nel risultato: si trova (e si '
        'sostituisce) solo la parte che interessa.',
    ], [
        ('(?=...)', 'seguito da ...'), ('(?!...)', 'non seguito da ...'),
        ('(?<=...)', 'preceduto da ...'), ('(?<!...)', 'non preceduto da ...'),
    ], [
        (r'\d+(?= EUR)', None, '100 EUR, 200 USD, 300 EUR', 'Importi in euro, senza " EUR".'),
        (r'(?<=\$)\d+', None, 'costo $25, risparmiati 10, mancia $3', 'Numeri dopo il segno del dollaro.'),
        (r'\bfile(?!_old)\w*', None, 'file file_new file_old', 'Tutto tranne file_old.'),
    ]),
    ('9. Opzioni e più righe', [
        'Le opzioni si accendono con i pulsanti o si scrivono all\'inizio dell\'espressione:',
        'Il punto non attraversa la fine riga: per trovare qualcosa distribuito su più righe usa `(?s)` '
        '(o il pulsante **Dot all**) e una ripetizione pigra.',
    ], [
        ('(?i)', 'ignora maiuscole/minuscole (il pulsante Ignore case)'),
        ('(?s)', 'il punto prende anche le fine riga (il pulsante Dot all)'),
        ('(?m)', '^ e $ a ogni riga'),
        ('(?ms)', 'più opzioni insieme'),
    ], [
        (r'(?i)errore', None, 'Errore, ERRORE ed errore', 'Maiuscole o minuscole.'),
        (r'(?s)/\*.*?\*/', None, 'a = 1; /* primo\ncommento */ b = 2; /* secondo */', 'Commenti su più righe.'),
    ]),
    ('10. Ricette per il codice', [
        'Alcune ricerche e sostituzioni pronte. Prima di sostituire in molti file guarda i risultati e '
        'l\'anteprima; Ctrl+Z annulla l\'ultima sostituzione.',
    ], None, [
        (r'\bfunction\s+(\w+)\s*\(', None, 'function save($a) {}\npublic function load ($b)', 'Definizioni di funzioni PHP/JavaScript.'),
        (r'\$oldName\b', '$newName', '$oldName = 1; $oldNameX = 2; echo $oldName;', 'Rinomina una variabile ma non $oldNameX.'),
        (r'(?m)[ \t]+$', '', 'riga con spazi   \nriga pulita\ntab\t', 'Toglie gli spazi a fine riga.'),
        (r'(?m)^\s*console\.log\(.*\);?\n', '', 'a();\n  console.log(x);\nb();', 'Cancella le righe console.log.'),
        (r'(?i)//\s*todo\b.*', None, 'x = 1; // TODO: verificare\n// todo dopo', 'Commenti TODO.'),
    ]),
    ('11. Consigli', [
        '**Prova prima.** Il pulsante ".*?" accanto al campo di ricerca apre il Regex helper: spiega ogni parte '
        'dell\'espressione e mostra risultati e sostituzione su un testo a tua scelta.',
        '**Ricerche più veloci.** Un\'espressione che inizia con un testo fisso (`function\\s+\\w+`) è molto più '
        'veloce di una che inizia con `.*` o `\\w+`: il programma salta direttamente a quel testo. '
        '`.*function.*` e `function` trovano le stesse righe.',
        '**Righe intere.** Per vedere la riga intera nei risultati non serve `.*` intorno al testo: la lista '
        'mostra già la riga di ogni risultato.',
        '**Caratteri speciali nella sostituzione.** La barra rovesciata va scritta `\\\\`; `$` e gli altri '
        'caratteri sono normali.',
    ], None, []),
]}


def lessons(code):
    """-> (lingua dei testi, testi dell'interfaccia, lezioni): inglese se la lingua non c'e'."""
    lang = code if code in LESSONS else 'en'
    return lang, UI[lang], LESSONS[lang]
