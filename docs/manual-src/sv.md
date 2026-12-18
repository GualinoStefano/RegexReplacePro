# RegexReplace Pro: användarhandbok

{{LANGUAGES}}

Den här handboken förklarar steg för steg hur du använder programmet. Knappar och menyer heter som programmet visar
dem på det här språket. Listan över funktioner, nedladdningar och bygge från källkod finns i [README](../README.md).

## Innehåll

1. [Installera och starta](#s1)
2. [Huvudfönstret](#s2)
3. [Din första sökning](#s3)
4. [Sökalternativ](#s4)
5. [Välja filer](#s5)
6. [Läsa resultaten](#s6)
7. [Ersätta](#s7)
8. [Ångra och säkerhetskopior](#s8)
9. [Reguljära uttryck](#s9)
10. [Flerfaldig ersättning](#s10)
11. [Redigera filer](#s11)
12. [Sparade sökningar och historik](#s12)
13. [Exportera resultaten](#s13)
14. [Inställningar](#s14)
15. [Kommandoraden](#s15)
16. [Kortkommandon](#s16)
17. [Frågor och problem](#s17)

---

<a name="s1"></a>

## 1. Installera och starta

Ladda ner filen för ditt system från sidan
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, installationsprogram** (`…-setup.exe`): kör det, välj språk och om du installerar bara för dig själv
  (inget administratörslösenord behövs) eller för alla användare. Du kan lägga till en ikon på skrivbordet.
- **Windows, portabel** (`…-windows-x64.zip`): packa upp den var du vill, även på ett USB-minne, och starta
  `RegexReplacePro.exe`. Inställningarna sparas i `settings.dat`, bredvid programmet.
- **Linux**: gör filen `.AppImage` körbar (`chmod +x`) och dubbelklicka på den.
- **macOS**: öppna `.dmg` och dra appen till *Program*. Första gången högerklickar du och väljer *Öppna*.

I Windows är programmet signerat med ett personligt certifikat, så Windows kan rapportera en *okänd utgivare*. Om
SmartScreen visas klickar du på *Mer information → Kör ändå*.

Programmets språk kan ändras när som helst i *{{&View}} → {{Language}}*.

**Sök från Utforskaren (Windows).** Markera *{{Explorer menu}}* i *{{&Tools}} → {{Settings…}} → {{General}}*. Sedan
kan du högerklicka på vilken mapp som helst och välja *{{Search here with RegexReplace Pro}}*.

**Uppdateringar.** Programmet säger till när en ny version finns: se [kapitel 14](#s14).

<a name="s2"></a>

## 2. Huvudfönstret

![Huvudfönster](screenshots/main.png)

Uppifrån och ned:

| Del | Vad den är till för |
|---|---|
| **{{Find}}** | Texten eller det reguljära uttrycket att söka efter. |
| **{{Replace}}** | Ersättningstexten. Lämna tomt för att ta bort det som hittas. |
| **{{In folder}}** | Mappen att söka i. Skriv den, välj den med *{{Browse…}}* eller dra dit en mapp från Utforskaren. |
| **{{Files}}** | Filmasker: vilka filer som söks, till exempel `*.py;*.js`. Tomt betyder alla filer. |
| **{{Exclude}}** | Mappar som hoppas över, till exempel `.git;node_modules`. |
| Alternativknappar | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (se [kapitel 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | De tre huvudkommandona. |
| Resultatlista (vänster) | Varje hittad fil, med de hittade raderna under. |
| **{{Filter results…}}** | En ruta ovanför listan som döljer resultat du inte är intresserad av. |
| Förhandsvisning (höger) | Den valda filen med radnummer och träffarna markerade. |
| Statusfält (nederst) | Förlopp, förfluten tid, antal filer och träffar, knappen *{{Stop}}*. |

Bredvid fälten finns små knappar:

- **klocka**: de senaste inmatningarna i fältet;
- **stjärna**: *{{Saved searches}}* ([kapitel 12](#s12));
- **.\*?**: *{{Regex helper}}* ([kapitel 9](#s9));
- **A→B**: *{{Multiple replace}}* ([kapitel 10](#s10));
- **{{Filters}}**: bara filer med ett visst datum eller en viss storlek ([kapitel 5](#s5)).

Du kan dra linjen mellan resultaten och förhandsvisningen för att ändra storleken. **F4** döljer eller visar
förhandsvisningen (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Din första sökning

1. Skriv ordet du söker i **{{Find}}**, till exempel `TODO`.
2. Välj mappen för ditt projekt i **{{In folder}}**.
3. Skriv `*.txt` i **{{Files}}** (eller lämna tomt för att söka i alla filer).
4. Tryck på **Enter** eller klicka på **{{Search}}**.

Resultaten visas medan sökningen pågår. **Esc** (eller *{{Stop}}*) stoppar den. Klicka på en rad till vänster så visar
förhandsvisningen till höger den i sin fil; **F3** och **Skift+F3** går till nästa och föregående träff.

*{{Search}}* ändrar aldrig något: du kan söka hur många gånger du vill utan risk.

<a name="s4"></a>

## 4. Sökalternativ

| Alternativ | Betydelse |
|---|---|
| **{{Ignore case}}** | `Namn`, `namn` och `NAMN` är samma. |
| **{{Whole word}}** | Hittar `cat` men inte `category`. Bara vid vanlig textsökning; använd `\b` i ett reguljärt uttryck. |
| **{{Regex}}** | *{{Find}}* är ett reguljärt uttryck (Python-syntax) i stället för vanlig text. |
| **{{Dot all}}** | Med *{{Regex}}* matchar punkten `.` även radbrytningar, så en träff kan sträcka sig över flera rader. |
| **{{Subfolders}}** | Söker även i mapparna inuti den valda mappen. |
| **{{Archives}}** | Söker även i `.zip`, `.tar`, `.tar.gz`, `.tgz` och `.tar.bz2`, och kan ersätta i dem. |
| **{{Office}}** | Söker även i Word-, Excel-, PowerPoint- och LibreOffice-dokument. **Bara sökning.** |
| **{{PDF}}** | Söker även i PDF-filer. **Bara sökning.** |

*{{Office}}*- och *{{PDF}}*-dokument söks även när de inte finns i filmasken, men de **ändras aldrig**: ersättningar
hoppar över dem, och programmet säger till.

<a name="s5"></a>

## 5. Välja filer

**Filmasker** (*{{Files}}*). Ett eller flera mönster åtskilda med `;`, som gäller filnamnet:

| Mask | Filer som söks |
|---|---|
| *(tomt)* | alla filer |
| `*.py` | Python-filer |
| `*.html;*.css;*.js` | webbsidor, stilar och skript |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` är ett tecken) |

**{{Exclude}}.** Namn på mappar som hoppas över, åtskilda med `;`, med `*` och `?` tillåtna. Som standard hoppas
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` och `.vs` över.

Knappen **{{Filters}}**:

- **{{Modified in the last (days)}}**: bara nya filer;
- **{{Size at least}} / {{Size at most}}**: bara filer av en viss storlek;
- **{{Skip what .gitignore excludes}}**: för programmerare, följer projektets `.gitignore`-filer.
- **{{File also contains}} / {{File does not contain}}**: söker bara i filer som även innehåller, eller inte innehåller, en annan text; i arkiv gäller det varje fil i arkivet.

Filtren är aktiva tills du rensar dem (*{{Reset}}*). Medan de utesluter filer är knappen *{{Filters}}* markerad, så
att du alltid vet att de är på.

<a name="s6"></a>

## 6. Läsa resultaten

Varje fil i listan visar hur många träffar den har; öppna den för att se raderna. Sammanfattningen ovanför listan ger
totalerna.

**Förhandsvisningen** visar hela filen med radnummer, teckenkodning och typ av radslut, och varje träff markerad. När
*{{Replace}}* är ifyllt visar en ruta under förhandsvisningen den valda raden före (−) och efter (+) ändringen, så att
du kan kontrollera resultatet innan någon fil rörs.

**{{Filter results…}}** (rutan ovanför listan, **Ctrl+Skift+F**). Medan du skriver syns bara de filer och rader som
innehåller texten:

- den tittar på filens sökväg och på texten i resultatraderna;
- den bryr sig inte om stora och små bokstäver och tar texten bokstavligt (inget regex: `.py` betyder ".py");
- när ett filnamn matchar syns alla dess rader;
- **×** i rutan, eller att radera texten, visar allt igen.

Exempel: med tusentals resultat skriver du `\test\` för att bara se filer i *test*-mappar, eller `import` för att bara
se rader som innehåller "import".

> **Viktigt.** Filtret ändrar bara **vad du ser**. Det ändrar inte vad som ersätts: *{{Replace all}}* ersätter i
> alla hittade filer och *{{Replace in checked}}* i alla markerade filer, även de som filtret döljer. Om du vill
> utelämna en fil avmarkerar du den och använder *{{Replace in checked}}*.

**Högerklicksmenyn** i listan: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Mycket stora resultat.** Högst 300 rader per fil och 100 000 rader totalt listas; därutöver räknas träffarna bara
(sammanfattningen säger det). Ersättningar och rapporter omfattar alltid alla träffar.

<a name="s7"></a>

## 7. Ersätta

Det finns två sätt:

- **{{Replace all}}** (Ctrl+Skift+R): söker igen och ersätter **i alla hittade filer**, markerade eller inte.
- **{{Replace in checked}}**: ersätter bara det som är markerat i resultaten. Varje fil och varje rad har en egen
  kryssruta: avmarkera det som ska förbli oförändrat. **Mellanslag** markerar eller avmarkerar de valda raderna.

**{{Replace preview}}.** Innan något skrivs visar ett fönster ändringarna en fil i taget. Det används av
*{{Replace all}}*, *{{Replace in checked}}* och *{{Multiple replace}}*; *{{Replace all}}* söker först. För varje fil
ser du varje rad som den är nu (−, träffen i rött) och som den kommer att bli (+, ersättningen i grönt). Rubriken visar
sökvägen, filens nummer av det totala antalet och hur många filer som redan är bekräftade; fönstret säger också om
säkerhetskopior kommer att göras.

- **{{Replace in this file}}** (Enter): bekräftar den här filen och visar nästa;
- **{{Skip this file}}**: lämnar den här filen oförändrad;
- **{{Replace in all remaining files}}**: bekräftar den här filen och alla följande;
- **{{Cancel}}**: ersätter ingenting. Om några filer redan är bekräftade frågar programmet först: *{{Replace}}* (bara
  de filerna), *{{Replace nothing}}* eller *{{Cancel}}* (tillbaka till förhandsvisningen).

Ingenting skrivs förrän i slutet. *{{Office}}*- och *{{PDF}}*-dokument visas inte, eftersom de aldrig ändras. Avmarkera
*{{Show this preview before every replace}}* för att stänga av förhandsvisningen, och slå på den igen i
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Utan förhandsvisning ber programmet bara om en
bekräftelse och säger om säkerhetskopior kommer att göras.

Rekommenderat arbetssätt:

1. fyll i *{{Find}}* och *{{Replace}}* och klicka på **{{Search}}**;
2. titta på resultaten och före/efter-rutan under förhandsvisningen;
3. avmarkera det som inte får ändras;
4. klicka på **{{Replace all}}** eller **{{Replace in checked}}** och granska varje fil i förhandsvisningsfönstret.

Om du ändrar *{{Find}}* eller alternativen efter sökningen ber *{{Replace in checked}}* dig att söka igen, så att den
aldrig ersätter något annat än det du markerade. En fil som ändrats av ett annat program efter sökningen lämnas orörd.

Filer sparas i sin ursprungliga teckenkodning och med sina ursprungliga radslut (Windows eller Unix).

<a name="s8"></a>

## 8. Ångra och säkerhetskopior

- **Ångra** (Ctrl+Z, eller *{{&Search}} → {{&Undo last replace}}*) återställer filerna som ändrades av den senaste
  ersättningen.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Om några filer har ändrats efteråt varnar programmet och du kan lämna dem som de är. Antalet ersättningar som sparas väljs i *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Säkerhetskopior**: välj en mapp i *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}*. Varje fil
  kopieras dit, med sin mappstruktur, innan den ändras. Kopiorna finns kvar efter att programmet stängts.

För viktigt arbete: ange en säkerhetskopiemapp eller använd ett versionshanteringssystem som Git.

<a name="s9"></a>

## 9. Reguljära uttryck

Slå på **{{Regex}}** för att använda reguljära uttryck (Pythons `re`-syntax). Några exempel:

| Uttryck | Hittar |
|---|---|
| `colou?r` | `color` och `colour` |
| `\d+` | en eller flera siffror |
| `\bv\d+\.\d+` | versioner som `v1.2`, `v10.0` |
| `^\s*#` | rader som börjar med `#` (kommentarer) |
| `\w+@\w+\.\w+` | enkla e-postadresser |
| `(\d{2})/(\d{2})/(\d{4})` | datum som `31/12/2026`, med tre grupper |

**Ersättning med grupper.** I *{{Replace}}* är `\1` **hela träffen**, och `\2`, `\3`, … är grupperna inom parentes i
ditt uttryck, i ordning. Exempel: för att göra om `31/12/2026` till `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` i ersättningen är en radbrytning. Utan *{{Regex}}* används ersättningen exakt som den skrevs.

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

**{{Regex helper}}** (**F2** eller knappen *.\*?*). Förklarar ditt uttryck del för del, låter dig prova det på din egen
text och visar resultatet av ersättningen innan någon fil rörs. Till vänster finns färdiga mönster för e-postadresser,
URL:er, datum, tal med mera.

![Regexhjälp](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Elva korta lektioner, från grunderna till
ersättningar med grupper. Varje exempel öppnas i regexhjälpen med ett klick.

<a name="s10"></a>

## 10. Flerfaldig ersättning

Knappen **A→B** (eller **Ctrl+M**): *{{Multiple replace}}*. En lista med par sök → ersätt, som tillämpas tillsammans
i en enda genomgång.

- Varje rad har egna alternativ *{{Regex}}*, *{{Ignore case}}* och *{{Whole word}}*.
- Alla rader arbetar på originaltexten, så `A→B` och `B→A` byter verkligen plats på två ord.
- När två rader hittar överlappande text vinner den som börjar först, därefter den längre.
- Du kan klistra in rader från Excel, eller importera och exportera listan som CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** visar vad som skulle ändras; **{{Replace all}}** tillämpar listan.

Exempel: översätta tre etiketter på en hel webbplats på en gång:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Hem` |
| `Contact us` | `Kontakt` |
| `Search` | `Sök` |

<a name="s11"></a>

## 11. Redigera filer

- **Dubbelklicka på en resultatrad**: filen öppnas i din redigerare på den raden (Notepad++ hoppar direkt dit). Välj
  redigerare i *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; utan en används standardredigeraren
  för text.
- **Dubbelklicka i förhandsvisningen** (eller *{{Edit here}}*): en snabbredigerare öppnas med 30 rader runt den
  klickade raden. **Ctrl+S** sparar, **Esc** stänger. Den behåller filens teckenkodning och radslut, och lämnar filen
  orörd om ett annat program har ändrat den under tiden.

<a name="s12"></a>

## 12. Sparade sökningar och historik

**{{Saved searches}}** (stjärnknappen, **Ctrl+S** för att spara, **Ctrl+O** för att öppna). De sparar söktext,
ersättning, mapp, masker, alternativ och filter under ett namn du väljer. Att öppna en fyller i fälten utan att
starta sökningen, så att du kan kontrollera dem först.

**{{History}}.** Varje fält kommer ihåg dina senaste inmatningar (upp till 100). Klicka på klockknappen för att se dem,
eller börja skriva för att få förslag. I *{{&Tools}} → {{History…}}* (**Ctrl+H**) kan du redigera, ordna om, ta bort
eller rensa dem.

<a name="s13"></a>

## 13. Exportera resultaten

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Formatet följer filändelsen du väljer:

- **Excel** (`.xlsx`): träffar markerade och med filter, plus blad med filerna, sökinställningarna och eventuella fel;
- **HTML**: en enda sida för valfri webbläsare, med klickbara sökvägar;
- **CSV**, **JSON** eller **text**, för andra program.

Rapporten innehåller alltid alla träffar, även de utöver de 300 rader per fil som visas i listan.

<a name="s14"></a>

## 14. Inställningar

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Varje ändring gäller direkt.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: filer läses först som UTF-8; om det misslyckas identifieras teckenkodningen automatiskt, eller så
  provar programmet de föredragna kodningarna i tur och ordning. Ändra dem bara om vissa filer visar fel tecken.
- **{{History}}**: listorna med tidigare inmatningar i varje fält.

**Teman och språk.** *{{&View}} → {{Theme}}* erbjuder mer än 70 ljusa och mörka teman (hovring visar en
förhandsvisning); *{{&View}} → {{Language}}* erbjuder 47 språk. Båda kan följa Windows (*{{Same as Windows}}*).

**Uppdateringar.** Vid start frågar programmet högst en gång om dagen GitHub vilken Release som är den senaste; det
skickar bara programmets namn och version, inga personuppgifter. Om Release är nyare erbjuder ett meddelande
*{{Download}}* (öppnar Release-sidan i webbläsaren: ingenting laddas ner eller installeras automatiskt),
*{{Skip this version}}* (inga fler automatiska meddelanden för den versionen) och *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* kontrollerar direkt och berättar alltid resultatet. I
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* slår *{{Check for updates at startup}}* på eller av den
automatiska kontrollen, och *{{Check now}}* kontrollerar direkt.

**Flytta till en annan dator.** *{{&Tools}} → {{Export settings…}}* sparar allt (historik, sparade sökningar,
alternativ) i en fil; *{{&Tools}} → {{Import settings…}}* läser in den på den andra datorn.

**Var inställningarna finns:** `%APPDATA%\RegexReplacePro` (Windows med installationsprogram), bredvid programmet
(portabel version), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* öppnar mappen.

<a name="s15"></a>

## 15. Kommandoraden

`rdr` använder samma motor som fönstret, för skript och schemalagda uppgifter. `rdr --help` listar alla alternativ.

    rdr "TODO" C:\project -m "*.py;*.js"                sökning
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             regex-sökning, med en Excel-rapport
    rdr "old" . -r "new"                                visar vad som skulle ändras
    rdr "old" . -r "new" --apply --backup D:\copies     ersätter och behåller kopior av originalen
    rdr --saved "Namn" -o report.csv                    kör en sökning som sparats i programmet

**Utan `--apply` ändras ingenting.** Ersättningar från kommandoraden kan inte ångras i fönstret, så använd
`--backup`. Slutkoder: 0 hittat, 1 inget hittat, 2 fel.

<a name="s16"></a>

## 16. Kortkommandon

| Tangent | Åtgärd |
|---|---|
| Enter (i fälten) / Ctrl+Enter | {{Search}} |
| Esc | {{Stop}} |
| F3 / Skift+F3 | {{Next match}} / {{Previous match}} |
| Ctrl+F | {{Find field}} |
| Ctrl+Skift+F | {{Filter results}} |
| Ctrl+Skift+R | {{Replace &all}} |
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
| Mellanslag | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Frågor och problem

**En fil jag väntade mig finns inte i resultaten.** Kontrollera filmasken, fältet *{{Exclude}}*, alternativet
*{{Subfolders}}* och knappen *{{Filters}}* (markerad när den är aktiv). Kontrollera också att *{{Filter results…}}*
är tomt.

**Word-, Excel- eller PDF-filer ändrades inte.** De söks bara: programmet ändrar dem aldrig.

**Konstiga tecken i förhandsvisningen.** Filen använder en ovanlig teckenkodning: ange den i
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**”Ogiltigt uttryck”.** Med *{{Regex}}* på har tecken som `( ) [ ] . * + ? \ |` en särskild betydelse. Om du vill söka
efter dem bokstavligt sätter du `\` framför (`\.` hittar en punkt) eller stänger av *{{Regex}}*.

**Första sökningen är långsam.** Oftast kontrollerar antivirusprogrammet varje fil när den öppnas. Senare sökningar i
samma mapp går mycket snabbare tack vare sökcachen.

**Jag ersatte något av misstag.** Tryck på **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), eller hämta filerna från säkerhetskopiemappen.

**En ny version finns men programmet säger inget.** Kontrollera att *{{Check for updates at startup}}* är på
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), eller använd *{{&Help}} → {{Check for updates…}}*.
Kontrollen behöver internetåtkomst till github.com.

**Rapportera ett problem eller en idé:** öppna ett [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
på GitHub.

---

RegexReplace Pro är fri programvara (GNU GPL 3.0). Om du har nytta av det kan du stödja utvecklingen med en
[donation](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
