# RegexReplace Pro: användarhandbok

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · **Svenska** · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

Programmets språk kan ändras när som helst i *Visa → Språk*.

**Sök från Utforskaren (Windows).** Markera *Utforskarens meny* i *Verktyg → Inställningar → Allmänt*. Sedan
kan du högerklicka på vilken mapp som helst och välja *Sök här med RegexReplace Pro*.

**Uppdateringar.** Programmet säger till när en ny version finns: se [kapitel 14](#s14).

<a name="s2"></a>

## 2. Huvudfönstret

![Huvudfönster](screenshots/main.png)

Uppifrån och ned:

| Del | Vad den är till för |
|---|---|
| **Sök efter** | Texten eller det reguljära uttrycket att söka efter. |
| **Ersätt** | Ersättningstexten. Lämna tomt för att ta bort det som hittas. |
| **I mapp** | Mappen att söka i. Skriv den, välj den med *Bläddra* eller dra dit en mapp från Utforskaren. |
| **Filer** | Filmasker: vilka filer som söks, till exempel `*.py;*.js`. Tomt betyder alla filer. |
| **Uteslut** | Mappar som hoppas över, till exempel `.git;node_modules`. |
| Alternativknappar | *Ignorera skiftläge*, *Hela ord*, *Regex*, *Punkt = allt*, *Undermappar*, *Arkiv*, *Office*, *PDF* (se [kapitel 4](#s4)). |
| **Sök**, **Ersätt alla**, **Ersätt i markerade** | De tre huvudkommandona. |
| Resultatlista (vänster) | Varje hittad fil, med de hittade raderna under. |
| **Filtrera resultat** | En ruta ovanför listan som döljer resultat du inte är intresserad av. |
| Förhandsvisning (höger) | Den valda filen med radnummer och träffarna markerade. |
| Statusfält (nederst) | Förlopp, förfluten tid, antal filer och träffar, knappen *Stoppa*. |

Bredvid fälten finns små knappar:

- **klocka**: de senaste inmatningarna i fältet;
- **stjärna**: *Sparade sökningar* ([kapitel 12](#s12));
- **.\*?**: *Regex-hjälp* ([kapitel 9](#s9));
- **A→B**: *Ersätt flera* ([kapitel 10](#s10));
- **Filter**: bara filer med ett visst datum eller en viss storlek ([kapitel 5](#s5)).

Du kan dra linjen mellan resultaten och förhandsvisningen för att ändra storleken. **F4** döljer eller visar
förhandsvisningen (*Visa → Förhandsgranskning*).

<a name="s3"></a>

## 3. Din första sökning

1. Skriv ordet du söker i **Sök efter**, till exempel `TODO`.
2. Välj mappen för ditt projekt i **I mapp**.
3. Skriv `*.txt` i **Filer** (eller lämna tomt för att söka i alla filer).
4. Tryck på **Enter** eller klicka på **Sök**.

Resultaten visas medan sökningen pågår. **Esc** (eller *Stoppa*) stoppar den. Klicka på en rad till vänster så visar
förhandsvisningen till höger den i sin fil; **F3** och **Skift+F3** går till nästa och föregående träff.

*Sök* ändrar aldrig något: du kan söka hur många gånger du vill utan risk.

<a name="s4"></a>

## 4. Sökalternativ

| Alternativ | Betydelse |
|---|---|
| **Ignorera skiftläge** | `Namn`, `namn` och `NAMN` är samma. |
| **Hela ord** | Hittar `cat` men inte `category`. Bara vid vanlig textsökning; använd `\b` i ett reguljärt uttryck. |
| **Regex** | *Sök efter* är ett reguljärt uttryck (Python-syntax) i stället för vanlig text. |
| **Punkt = allt** | Med *Regex* matchar punkten `.` även radbrytningar, så en träff kan sträcka sig över flera rader. |
| **Undermappar** | Söker även i mapparna inuti den valda mappen. |
| **Arkiv** | Söker även i `.zip`, `.tar`, `.tar.gz`, `.tgz` och `.tar.bz2`, och kan ersätta i dem. |
| **Office** | Söker även i Word-, Excel-, PowerPoint- och LibreOffice-dokument. **Bara sökning.** |
| **PDF** | Söker även i PDF-filer. **Bara sökning.** |

*Office*- och *PDF*-dokument söks även när de inte finns i filmasken, men de **ändras aldrig**: ersättningar
hoppar över dem, och programmet säger till.

<a name="s5"></a>

## 5. Välja filer

**Filmasker** (*Filer*). Ett eller flera mönster åtskilda med `;`, som gäller filnamnet:

| Mask | Filer som söks |
|---|---|
| *(tomt)* | alla filer |
| `*.py` | Python-filer |
| `*.html;*.css;*.js` | webbsidor, stilar och skript |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` är ett tecken) |

**Uteslut.** Namn på mappar som hoppas över, åtskilda med `;`, med `*` och `?` tillåtna. Som standard hoppas
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` och `.vs` över.

Knappen **Filter**:

- **Ändrade de senaste (dagarna)**: bara nya filer;
- **Minsta storlek / Största storlek**: bara filer av en viss storlek;
- **Hoppa över det som .gitignore utesluter**: för programmerare, följer projektets `.gitignore`-filer.
- **Filen innehåller även / Filen innehåller inte**: söker bara i filer som även innehåller, eller inte innehåller, en annan text; i arkiv gäller det varje fil i arkivet.

Filtren är aktiva tills du rensar dem (*Återställ*). Medan de utesluter filer är knappen *Filter* markerad, så
att du alltid vet att de är på.

<a name="s6"></a>

## 6. Läsa resultaten

Varje fil i listan visar hur många träffar den har; öppna den för att se raderna. Sammanfattningen ovanför listan ger
totalerna.

**Förhandsvisningen** visar hela filen med radnummer, teckenkodning och typ av radslut, och varje träff markerad. När
*Ersätt* är ifyllt visar en ruta under förhandsvisningen den valda raden före (−) och efter (+) ändringen, så att
du kan kontrollera resultatet innan någon fil rörs.

**Filtrera resultat** (rutan ovanför listan, **Ctrl+Skift+F**). Medan du skriver syns bara de filer och rader som
innehåller texten:

- den tittar på filens sökväg och på texten i resultatraderna;
- den bryr sig inte om stora och små bokstäver och tar texten bokstavligt (inget regex: `.py` betyder ".py");
- när ett filnamn matchar syns alla dess rader;
- **×** i rutan, eller att radera texten, visar allt igen.

Exempel: med tusentals resultat skriver du `\test\` för att bara se filer i *test*-mappar, eller `import` för att bara
se rader som innehåller "import".

> **Viktigt.** Filtret ändrar bara **vad du ser**. Det ändrar inte vad som ersätts: *Ersätt alla* ersätter i
> alla hittade filer och *Ersätt i markerade* i alla markerade filer, även de som filtret döljer. Om du vill
> utelämna en fil avmarkerar du den och använder *Ersätt i markerade*.

**Högerklicksmenyn** i listan: *Öppna i redigerare*, *Kopiera rader*, *Kopiera filsökväg*, *Markera valda*,
*Avmarkera valda*, *Markera alla*, *Avmarkera alla*, *Expandera alla*, *Fäll ihop alla*.

**Mycket stora resultat.** Högst 300 rader per fil och 100 000 rader totalt listas; därutöver räknas träffarna bara
(sammanfattningen säger det). Ersättningar och rapporter omfattar alltid alla träffar.

<a name="s7"></a>

## 7. Ersätta

Det finns två sätt:

- **Ersätt alla** (Ctrl+Skift+R): söker igen och ersätter **i alla hittade filer**, markerade eller inte.
- **Ersätt i markerade**: ersätter bara det som är markerat i resultaten. Varje fil och varje rad har en egen
  kryssruta: avmarkera det som ska förbli oförändrat. **Mellanslag** markerar eller avmarkerar de valda raderna.

**Förhandsvisning av ersättning.** Innan något skrivs visar ett fönster ändringarna en fil i taget. Det används av
*Ersätt alla*, *Ersätt i markerade* och *Ersätt flera*; *Ersätt alla* söker först. För varje fil
ser du varje rad som den är nu (−, träffen i rött) och som den kommer att bli (+, ersättningen i grönt). Rubriken visar
sökvägen, filens nummer av det totala antalet och hur många filer som redan är bekräftade; fönstret säger också om
säkerhetskopior kommer att göras.

- **Ersätt i den här filen** (Enter): bekräftar den här filen och visar nästa;
- **Hoppa över den här filen**: lämnar den här filen oförändrad;
- **Ersätt i alla återstående filer**: bekräftar den här filen och alla följande;
- **Avbryt**: ersätter ingenting. Om några filer redan är bekräftade frågar programmet först: *Ersätt* (bara
  de filerna), *Ersätt ingenting* eller *Avbryt* (tillbaka till förhandsvisningen).

Ingenting skrivs förrän i slutet. *Office*- och *PDF*-dokument visas inte, eftersom de aldrig ändras. Avmarkera
*Visa den här förhandsvisningen före varje ersättning* för att stänga av förhandsvisningen, och slå på den igen i
*Verktyg → Inställningar → Allmänt → Förhandsvisning av ersättning*. Utan förhandsvisning ber programmet bara om en
bekräftelse och säger om säkerhetskopior kommer att göras.

Rekommenderat arbetssätt:

1. fyll i *Sök efter* och *Ersätt* och klicka på **Sök**;
2. titta på resultaten och före/efter-rutan under förhandsvisningen;
3. avmarkera det som inte får ändras;
4. klicka på **Ersätt alla** eller **Ersätt i markerade** och granska varje fil i förhandsvisningsfönstret.

Om du ändrar *Sök efter* eller alternativen efter sökningen ber *Ersätt i markerade* dig att söka igen, så att den
aldrig ersätter något annat än det du markerade. En fil som ändrats av ett annat program efter sökningen lämnas orörd.

Filer sparas i sin ursprungliga teckenkodning och med sina ursprungliga radslut (Windows eller Unix).

<a name="s8"></a>

## 8. Ångra och säkerhetskopior

- **Ångra** (Ctrl+Z, eller *Sök → Ångra senaste ersättningen*) återställer filerna som ändrades av den senaste
  ersättningen.
- **Ersättningshistorik** (Ctrl+Shift+Z): Här sparas originalen till filerna som ändrades av de senaste ersättningarna: de kan återställas även efter att programmet har stängts. Om några filer har ändrats efteråt varnar programmet och du kan lämna dem som de är. Antalet ersättningar som sparas väljs i *Verktyg → Inställningar → Allmänt → Ersättningshistorik*.
- **Säkerhetskopior**: välj en mapp i *Verktyg → Inställningar → Allmänt → Mapp för säkerhetskopior*. Varje fil
  kopieras dit, med sin mappstruktur, innan den ändras. Kopiorna finns kvar efter att programmet stängts.

För viktigt arbete: ange en säkerhetskopiemapp eller använd ett versionshanteringssystem som Git.

<a name="s9"></a>

## 9. Reguljära uttryck

Slå på **Regex** för att använda reguljära uttryck (Pythons `re`-syntax). Några exempel:

| Uttryck | Hittar |
|---|---|
| `colou?r` | `color` och `colour` |
| `\d+` | en eller flera siffror |
| `\bv\d+\.\d+` | versioner som `v1.2`, `v10.0` |
| `^\s*#` | rader som börjar med `#` (kommentarer) |
| `\w+@\w+\.\w+` | enkla e-postadresser |
| `(\d{2})/(\d{2})/(\d{4})` | datum som `31/12/2026`, med tre grupper |

**Ersättning med grupper.** I *Ersätt* är `\1` **hela träffen**, och `\2`, `\3`, … är grupperna inom parentes i
ditt uttryck, i ordning. Exempel: för att göra om `31/12/2026` till `2026-12-31`:

- Sök efter: `(\d{2})/(\d{2})/(\d{4})`
- Ersätt: `\4-\3-\2`

`\n` i ersättningen är en radbrytning. Utan *Regex* används ersättningen exakt som den skrevs.

| Ersätt | |
|---|---|
| `\U` | härifrån till \E: versaler |
| `\L` | härifrån till \E: gemener |
| `\E` | slut på \U eller \L |
| `\u` | nästa bokstav versal |
| `\l` | nästa bokstav gemen |
| `\i` | räknare: 1, 2, 3… (börjar om i varje fil) |
| `\i{001}` | räknare med inledande nollor: 001, 002 |
| `\i{10,5}` | räknare från 10, 5 i taget |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex-hjälp** (**F2** eller knappen *.\*?*). Förklarar ditt uttryck del för del, låter dig prova det på din egen
text och visar resultatet av ersättningen innan någon fil rörs. Till vänster finns färdiga mönster för e-postadresser,
URL:er, datum, tal med mera.

![Regexhjälp](screenshots/regex-helper.png)

**Guide till reguljära uttryck** (**F1**, *Hjälp → Guide till reguljära uttryck*). Elva korta lektioner, från grunderna till
ersättningar med grupper. Varje exempel öppnas i regexhjälpen med ett klick.

<a name="s10"></a>

## 10. Flerfaldig ersättning

Knappen **A→B** (eller **Ctrl+M**): *Ersätt flera*. En lista med par sök → ersätt, som tillämpas tillsammans
i en enda genomgång.

- Varje rad har egna alternativ *Regex*, *Ignorera skiftläge* och *Hela ord*.
- Alla rader arbetar på originaltexten, så `A→B` och `B→A` byter verkligen plats på två ord.
- När två rader hittar överlappande text vinner den som börjar först, därefter den längre.
- Du kan klistra in rader från Excel, eller importera och exportera listan som CSV (*Importera*, *Exportera*).
- **Sök** visar vad som skulle ändras; **Ersätt alla** tillämpar listan.

Exempel: översätta tre etiketter på en hel webbplats på en gång:

| Sök efter | Ersätt |
|---|---|
| `Home` | `Hem` |
| `Contact us` | `Kontakt` |
| `Search` | `Sök` |

<a name="s11"></a>

## 11. Redigera filer

- **Dubbelklicka på en resultatrad**: filen öppnas i din redigerare på den raden (Notepad++ hoppar direkt dit). Välj
  redigerare i *Verktyg → Inställningar → Allmänt → Extern redigerare*; utan en används standardredigeraren
  för text.
- **Dubbelklicka i förhandsvisningen** (eller *Redigera här*): en snabbredigerare öppnas med 30 rader runt den
  klickade raden. **Ctrl+S** sparar, **Esc** stänger. Den behåller filens teckenkodning och radslut, och lämnar filen
  orörd om ett annat program har ändrat den under tiden.

<a name="s12"></a>

## 12. Sparade sökningar och historik

**Sparade sökningar** (stjärnknappen, **Ctrl+S** för att spara, **Ctrl+O** för att öppna). De sparar söktext,
ersättning, mapp, masker, alternativ och filter under ett namn du väljer. Att öppna en fyller i fälten utan att
starta sökningen, så att du kan kontrollera dem först.

**Historik.** Varje fält kommer ihåg dina senaste inmatningar (upp till 100). Klicka på klockknappen för att se dem,
eller börja skriva för att få förslag. I *Verktyg → Historik* (**Ctrl+H**) kan du redigera, ordna om, ta bort
eller rensa dem.

<a name="s13"></a>

## 13. Exportera resultaten

*Arkiv → Exportera resultat* (**Ctrl+E**). Formatet följer filändelsen du väljer:

- **Excel** (`.xlsx`): träffar markerade och med filter, plus blad med filerna, sökinställningarna och eventuella fel;
- **HTML**: en enda sida för valfri webbläsare, med klickbara sökvägar;
- **CSV**, **JSON** eller **text**, för andra program.

Rapporten innehåller alltid alla träffar, även de utöver de 300 rader per fil som visas i listan.

<a name="s14"></a>

## 14. Inställningar

*Verktyg → Inställningar* (**Ctrl+,**). Varje ändring gäller direkt.

- **Allmänt**: *Extern redigerare*, *Mapp för säkerhetskopior*, *Ersättningshistorik*, *Tema*, *Språk*, *Sökcache*,
  *Sökprocesser*, *Utforskarens meny*, *Uppdateringar*.
- **Kodning**: filer läses först som UTF-8; om det misslyckas identifieras teckenkodningen automatiskt, eller så
  provar programmet de föredragna kodningarna i tur och ordning. Ändra dem bara om vissa filer visar fel tecken.
- **Historik**: listorna med tidigare inmatningar i varje fält.

**Teman och språk.** *Visa → Tema* erbjuder mer än 70 ljusa och mörka teman (hovring visar en
förhandsvisning); *Visa → Språk* erbjuder 47 språk. Båda kan följa Windows (*Samma som Windows*).

**Uppdateringar.** Vid start frågar programmet högst en gång om dagen GitHub vilken Release som är den senaste; det
skickar bara programmets namn och version, inga personuppgifter. Om Release är nyare erbjuder ett meddelande
*Ladda ned* (öppnar Release-sidan i webbläsaren: ingenting laddas ner eller installeras automatiskt),
*Hoppa över den här versionen* (inga fler automatiska meddelanden för den versionen) och *Senare*.
*Hjälp → Sök efter uppdateringar* kontrollerar direkt och berättar alltid resultatet. I
*Verktyg → Inställningar → Allmänt → Uppdateringar* slår *Sök efter uppdateringar vid start* på eller av den
automatiska kontrollen, och *Sök nu* kontrollerar direkt.

**Flytta till en annan dator.** *Verktyg → Exportera inställningar* sparar allt (historik, sparade sökningar,
alternativ) i en fil; *Verktyg → Importera inställningar* läser in den på den andra datorn.

**Var inställningarna finns:** `%APPDATA%\RegexReplacePro` (Windows med installationsprogram), bredvid programmet
(portabel version), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Verktyg → Öppna inställningsmappen* öppnar mappen.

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
| Enter (i fälten) / Ctrl+Enter | Sök |
| Esc | Stoppa |
| F3 / Skift+F3 | Nästa träff / Föregående träff |
| Ctrl+F | Sökfältet |
| Ctrl+Skift+F | Filtrera resultat |
| Ctrl+Skift+R | Ersätt alla |
| Ctrl+Z | Ångra senaste ersättningen |
| Ctrl+Shift+Z | Ersättningshistorik |
| Ctrl+M | Ersätt flera |
| Ctrl+S / Ctrl+O | Spara den här sökningen / Sparade sökningar |
| Ctrl+E | Exportera resultat |
| Ctrl+H | Historik |
| Ctrl+, | Inställningar |
| F1 | Guide till reguljära uttryck |
| F2 | Regex-hjälp |
| F4 | Förhandsgranskning |
| Enter (Förhandsvisning av ersättning) | Ersätt i den här filen |
| Mellanslag | Markera valda / Avmarkera valda |
| Ctrl+Q | Avsluta |

<a name="s17"></a>

## 17. Frågor och problem

**En fil jag väntade mig finns inte i resultaten.** Kontrollera filmasken, fältet *Uteslut*, alternativet
*Undermappar* och knappen *Filter* (markerad när den är aktiv). Kontrollera också att *Filtrera resultat*
är tomt.

**Word-, Excel- eller PDF-filer ändrades inte.** De söks bara: programmet ändrar dem aldrig.

**Konstiga tecken i förhandsvisningen.** Filen använder en ovanlig teckenkodning: ange den i
*Verktyg → Inställningar → Kodning*.

**”Ogiltigt uttryck”.** Med *Regex* på har tecken som `( ) [ ] . * + ? \ |` en särskild betydelse. Om du vill söka
efter dem bokstavligt sätter du `\` framför (`\.` hittar en punkt) eller stänger av *Regex*.

**Första sökningen är långsam.** Oftast kontrollerar antivirusprogrammet varje fil när den öppnas. Senare sökningar i
samma mapp går mycket snabbare tack vare sökcachen.

**Jag ersatte något av misstag.** Tryck på **Ctrl+Z** (*Ersättningshistorik*: Ctrl+Shift+Z), eller hämta filerna från säkerhetskopiemappen.

**En ny version finns men programmet säger inget.** Kontrollera att *Sök efter uppdateringar vid start* är på
(*Verktyg → Inställningar → Allmänt → Uppdateringar*), eller använd *Hjälp → Sök efter uppdateringar*.
Kontrollen behöver internetåtkomst till github.com.

**Rapportera ett problem eller en idé:** öppna ett [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
på GitHub.

---

RegexReplace Pro är fri programvara (GNU GPL 3.0). Om du har nytta av det kan du stödja utvecklingen med en
[donation](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
