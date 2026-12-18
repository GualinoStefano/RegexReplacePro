# RegexReplace Pro: leabhar-iùil a' chleachdaiche

{{LANGUAGES}}

Tha an leabhar-iùil seo a' mìneachadh ceum air cheum mar a chleachdas tu am prògram. Tha na putanan is na clàran-taice air an ainmeachadh mar a sheallas am prògram iad sa chànan seo. Airson liosta nan gleusan, nan luchdaidhean a-nuas agus togail on chòd tùsail, faic an [README](../README.md).

## Clàr-innse

1. [Stàladh is tòiseachadh](#s1)
2. [Am prìomh uinneag](#s2)
3. [A' chiad lorg agad](#s3)
4. [Roghainnean an luirg](#s4)
5. [A' taghadh fhaidhlichean](#s5)
6. [A' leughadh nan toraidhean](#s6)
7. [Cur an àite](#s7)
8. [Neo-dhèanamh is lethbhreacan-glèidhidh](#s8)
9. [Eas-preisean riaghailteach](#s9)
10. [Iomadh cur an àite còmhla](#s10)
11. [A' deasachadh fhaidhlichean](#s11)
12. [Luirg air an sàbhaladh is eachdraidh](#s12)
13. [Às-phortadh nan toraidhean](#s13)
14. [Roghainnean](#s14)
15. [An loidhne-àithne](#s15)
16. [Ath-ghoiridean a' mheur-chlàir](#s16)
17. [Ceistean is duilgheadasan](#s17)

---

<a name="s1"></a>

## 1. Stàladh is tòiseachadh

Luchdaich a-nuas am faidhle airson an t-siostaim agad on duilleag [Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, stàlaichear** (`…-setup.exe`): ruith e, tagh an cànan agus an stàlaich thu dhut fhèin a-mhàin (gun fhacal-faire an rianaire) no do gach cleachdaiche. 'S urrainn dhut ìomhaigheag a chur air an deasg.
- **Windows, so-ghiùlain** (`…-windows-x64.zip`): dì-dhùmhlaich e àite sam bith, fiù 's air bata USB, agus tòisich `RegexReplacePro.exe`. Thèid na roghainnean a ghlèidheadh ann an `settings.dat`, ri taobh a' phrògraim.
- **Linux**: dèan am faidhle `.AppImage` so-ruith (`chmod +x`) agus dèan briogadh dùbailte air.
- **macOS**: fosgail an `.dmg` agus slaod an aplacaid gu *Applications*. A' chiad turas, dèan briogadh deas agus tagh *Open*.

Air Windows, tha am prògram air a shoidhneadh le teisteanas pearsanta, mar sin faodaidh Windows *foillsichear neo-aithnichte* a shealltainn. Ma nochdas SmartScreen, briog air *More info → Run anyway*.

'S urrainn dhut cànan a' phrògraim atharrachadh uair sam bith ann an *{{&View}} → {{Language}}*.

**Lorg on Explorer (Windows).** Ann an *{{&Tools}} → {{Settings…}} → {{General}}*, cuir cromag ri *{{Explorer menu}}*. An uairsin 's urrainn dhut briogadh deas air pasgan sam bith agus *{{Search here with RegexReplace Pro}}* a thaghadh.

**Ùrachaidhean.** Innsidh am prògram dhut nuair a thig tionndadh ùr a-mach: faic [caibideil 14](#s14).

<a name="s2"></a>

## 2. Am prìomh uinneag

![Am prìomh uinneag](screenshots/main.png)

On mhullach sìos:

| Pàirt | Dè a nì e |
|---|---|
| **{{Find}}** | An teacsa no an eas-preis riaghailteach a thathar a' lorg. |
| **{{Replace}}** | An teacsa ùr. Fàg falamh e airson na chaidh a lorg a sguabadh às. |
| **{{In folder}}** | Am pasgan sa bheilear a' lorg. Sgrìobh e, tagh e le *{{Browse…}}* no slaod pasgan on Explorer air. |
| **{{Files}}** | Masgaichean fhaidhlichean: dè na faidhlichean a thèid a rannsachadh, m.e. `*.py;*.js`. Ma tha e falamh, a h-uile faidhle. |
| **{{Exclude}}** | Pasgain a thèid a leum, m.e. `.git;node_modules`. |
| Putanan roghainn | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (faic [caibideil 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Na trì prìomh àitheantan. |
| Liosta nan toraidhean (clì) | Gach faidhle a chaidh a lorg, le na loidhnichean a chaidh a lorg fodha. |
| **{{Filter results…}}** | Bogsa os cionn na liosta a dh'fhalaicheas toraidhean nach eil thu ag iarraidh. |
| Ro-shealladh (deas) | Am faidhle a thagh thu, le àireamhan loidhne agus na co-fhreagairtean soilleir. |
| Bàr na staid (bun) | Adhartas, an ùine a chaidh seachad, àireamh nam faidhlichean 's nan co-fhreagairtean, am putan *{{Stop}}*. |

Ri taobh nan raointean tha putanan beaga:

- **cleoc**: na luachan mu dheireadh a chaidh a sgrìobhadh san raon sin;
- **rionnag**: *{{Saved searches}}* ([caibideil 12](#s12));
- **.\*?**: *{{Regex helper}}* ([caibideil 9](#s9));
- **A→B**: *{{Multiple replace}}* ([caibideil 10](#s10));
- **{{Filters}}**: dìreach faidhlichean le ceann-là no meud sònraichte ([caibideil 5](#s5)).

'S urrainn dhut an loidhne eadar na toraidhean is an ro-shealladh a shlaodadh gus am meud atharrachadh. Falaichidh no seallaidh **F4** an ro-shealladh (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. A' chiad lorg agad

1. Ann am **{{Find}}**, sgrìobh am facal a tha thu a' lorg, m.e. `TODO`.
2. Ann an **{{In folder}}**, tagh pasgan a' phròiseict agad.
3. Ann am **{{Files}}**, sgrìobh `*.txt` (no fàg falamh e airson lorg sa h-uile faidhle).
4. Brùth **Enter** no briog air **{{Search}}**.

Nochdaidh na toraidhean fhad 's a tha an lorg a' dol. Cuiridh **Esc** (no *{{Stop}}*) stad air. Briog air loidhne air an taobh chlì agus seallaidh an ro-shealladh air an taobh deas i san fhaidhle aice; thèid **F3** agus **Shift+F3** chun ath cho-fhreagairt agus chun tè roimhpe.

Chan atharraich *{{Search}}* dad gu bràth: 's urrainn dhut lorg cho tric 's a thogras tu gun chunnart.

<a name="s4"></a>

## 4. Roghainnean an luirg

| Roghainn | Ciall |
|---|---|
| **{{Ignore case}}** | Tha `Name`, `name` agus `NAME` co-ionann. |
| **{{Whole word}}** | Lorgaidh e `cat` ach chan e `category`. Do lorg teacsa àbhaisteach a-mhàin; ann an eas-preis riaghailteach, cleachd `\b`. |
| **{{Regex}}** | 'S e eas-preis riaghailteach (co-chàradh Python) a th' ann am *{{Find}}*, chan e teacsa àbhaisteach. |
| **{{Dot all}}** | Le *{{Regex}}*, co-fhreagraidh am puing `.` ri crìoch loidhne cuideachd, mar sin faodaidh co-fhreagairt a dhol thar iomadh loidhne. |
| **{{Subfolders}}** | Lorgaidh e sna pasgain am broinn a' phasgain a thagh thu cuideachd. |
| **{{Archives}}** | Lorgaidh e am broinn `.zip`, `.tar`, `.tar.gz`, `.tgz` agus `.tar.bz2` cuideachd, agus 's urrainn dha cur an àite annta. |
| **{{Office}}** | Lorgaidh e ann an sgrìobhainnean Word, Excel, PowerPoint agus LibreOffice cuideachd. **Lorg a-mhàin.** |
| **{{PDF}}** | Lorgaidh e ann am faidhlichean PDF cuideachd. **Lorg a-mhàin.** |

Thèid sgrìobhainnean *{{Office}}* is *{{PDF}}* a rannsachadh fiù 's mur eil iad sa mhasg fhaidhlichean, ach **cha tèid an atharrachadh gu bràth**: leumaidh cur an àite thairis orra, agus innsidh am prògram sin dhut.

<a name="s5"></a>

## 5. A' taghadh fhaidhlichean

**Masgaichean fhaidhlichean** (*{{Files}}*). Aon phàtran no barrachd, air an sgaradh le `;`, a tha a' buntainn ri ainm an fhaidhle:

| Masg | Faidhlichean a thèid a rannsachadh |
|---|---|
| *(falamh)* | a h-uile faidhle |
| `*.py` | faidhlichean Python |
| `*.html;*.css;*.js` | duilleagan-lìn, stoidhlean is sgriobtaichean |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` = aon charactar) |

**{{Exclude}}.** Ainmean nam pasgan a thèid a leum, air an sgaradh le `;`, le `*` agus `?` ceadaichte. A ghnàth, thèid `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` agus `.vs` a leum.

Am putan **{{Filters}}**:

- **{{Modified in the last (days)}}**: dìreach faidhlichean ùra;
- **{{Size at least}} / {{Size at most}}**: dìreach faidhlichean de mheud sònraichte;
- **{{Skip what .gitignore excludes}}**: do phrògramaichean, a' leantainn faidhlichean `.gitignore` a' phròiseict.
- **{{File also contains}} / {{File does not contain}}**: lorgaidh e a-mhàin sna faidhlichean anns a bheil teacsa eile cuideachd, no anns nach eil e; ann an tasglannan, tha seo a’ buntainn ri gach faidhle nam broinn.

Mairidh na criathragan an gnìomh gus am falamhaich thu iad (*{{Reset}}*). Fhad 's a tha iad a' fàgail fhaidhlichean a-mach, bidh am putan *{{Filters}}* soilleir, gus am bi fios agad an-còmhnaidh gu bheil iad air.

<a name="s6"></a>

## 6. A' leughadh nan toraidhean

Seallaidh gach faidhle san liosta cia mheud co-fhreagairt a th' ann; fosgail e gus na loidhnichean fhaicinn. Bheir an geàrr-chunntas os cionn na liosta na h-àireamhan iomlan.

Seallaidh **an ro-shealladh** am faidhle gu lèir le àireamhan loidhne, an còdachadh agus seòrsa crìoch nan loidhne, le gach co-fhreagairt soilleir. Nuair a tha *{{Replace}}* air a lìonadh, seallaidh bogsa fon ro-shealladh an loidhne a thagh thu ron atharrachadh (−) agus às a dhèidh (+), gus an urrainn dhut an toradh a sgrùdadh mus tèid suathadh ann am faidhle sam bith.

**{{Filter results…}}** (am bogsa os cionn na liosta, **Ctrl+Shift+F**). Fhad 's a sgrìobhas tu, chan fhaicear ach na faidhlichean is na loidhnichean anns a bheil an teacsa sin:

- seallaidh e air slighe an fhaidhle agus air teacsa loidhnichean nan toraidhean;
- chan eil e mothachail do litrichean mòra is beaga agus gabhaidh e an teacsa mar a tha e (gun eas-preis riaghailteach: tha `.py` a' ciallachadh ".py");
- nuair a cho-fhreagras ainm faidhle, chithear a h-uile loidhne aige;
- seallaidh an **×** sa bhogsa, no sguabadh às an teacsa, a h-uile càil a-rithist.

Eisimpleirean: le mìltean de thoraidhean, sgrìobh `\test\` gus nach fhaic thu ach faidhlichean ann am pasgain *test*, no `import` gus nach fhaic thu ach loidhnichean anns a bheil "import".

> **Cudromach.** Chan atharraich a' chriathrag ach **na chì thu**. Chan atharraich i na thèid a chur an àite: cuiridh *{{Replace all}}* an àite anns gach faidhle a chaidh a lorg, agus *{{Replace in checked}}* anns gach faidhle le cromag, fiù 's an fheadhainn a tha a' chriathrag a' falach. Gus faidhle fhàgail a-mach, thoir air falbh a chromag agus cleachd *{{Replace in checked}}*.

**Clàr-taice a' bhriogaidh dheis** san liosta: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Toraidhean glè mhòr.** Chan fhaicear ach 300 loidhne air a' char as motha anns gach faidhle agus 100,000 loidhne uile gu lèir; seachad air sin, cha tèid na co-fhreagairtean ach a chunntadh (innsidh an geàrr-chunntas sin). Gabhaidh cur an àite is aithisgean a-staigh gach co-fhreagairt an-còmhnaidh.

<a name="s7"></a>

## 7. Cur an àite

Tha dà dhòigh ann:

- **{{Replace all}}** (Ctrl+Shift+R): lorgaidh e a-rithist agus cuiridh e an àite **anns gach faidhle a chaidh a lorg**, le cromag no às aonais.
- **{{Replace in checked}}**: cuiridh e an àite dìreach na tha le cromag sna toraidhean. Tha bogsa-cromaige fhèin aig gach faidhle is gach loidhne: thoir air falbh a' chromag on rud a dh'fheumas fuireach mar a tha e. Cuiridh **Space** cromag ris na loidhnichean a thagh thu no bheir e air falbh i.

**{{Replace preview}}.** Mus tèid dad a sgrìobhadh, seallaidh uinneag na h-atharraichean aon fhaidhle aig an aon àm.
Cleachdaidh *{{Replace all}}*, *{{Replace in checked}}* agus *{{Multiple replace}}* i; nì *{{Replace all}}* lorg an
toiseach. Airson gach faidhle, chì thu gach loidhne mar a tha i an-dràsta (−, a' cho-fhreagairt ann an dearg) agus mar
a bhios i (+, an teacsa ùr ann an uaine). Seallaidh am bann-cinn an t-slighe, àireamh an fhaidhle às an àireamh
iomlan agus cia mheud faidhle a chaidh a dhearbhadh mu thràth; innsidh an uinneag cuideachd an tèid
lethbhreacan-glèidhidh a dhèanamh.

- **{{Replace in this file}}** (Enter): dearbhaidh e am faidhle seo agus seallaidh e an ath fhear;
- **{{Skip this file}}**: fàgaidh e am faidhle seo mar a tha e;
- **{{Replace in all remaining files}}**: dearbhaidh e am faidhle seo agus a h-uile fear a leanas;
- **{{Cancel}}**: cha chuir e dad an àite. Ma chaidh faidhlichean a dhearbhadh mu thràth, faighnichidh am prògram an
  toiseach: *{{Replace}}* (na faidhlichean sin a-mhàin), *{{Replace nothing}}* no *{{Cancel}}* (air ais dhan
  ro-shealladh).

Cha tèid dad a sgrìobhadh gus an deireadh. Cha tèid sgrìobhainnean *{{Office}}* is *{{PDF}}* a shealltainn, oir chan
atharraichear iad gu bràth. Thoir air falbh a' chromag o *{{Show this preview before every replace}}* gus an
ro-shealladh a chur dheth, agus cuir air a-rithist e ann an *{{&Tools}} → {{Settings…}} → {{General}} →
{{Replace preview}}*. Às aonais an ro-sheallaidh, chan iarr am prògram ach dearbhadh agus innsidh e an tèid
lethbhreacan-glèidhidh a dhèanamh.

An dòigh-obrach a mholar:

1. lìon *{{Find}}* is *{{Replace}}* agus briog air **{{Search}}**;
2. seall air na toraidhean agus air a' bhogsa ro/às dèidh fon ro-shealladh;
3. thoir air falbh a' chromag on rud nach bu chòir atharrachadh;
4. briog air **{{Replace all}}** no **{{Replace in checked}}** agus sgrùd gach faidhle ann an uinneag an ro-sheallaidh.

Ma dh'atharraicheas tu *{{Find}}* no na roghainnean às dèidh an luirg, iarraidh *{{Replace in checked}}* ort lorg a-rithist, gus nach cuir e an àite rud sam bith ach na chuir thu cromag ris. Cha tèid suathadh ann am faidhle a dh'atharraich prògram eile às dèidh an luirg.

Thèid faidhlichean a shàbhaladh leis a' chòdachadh thùsail aca agus le crìochan loidhne tùsail (Windows no Unix).

<a name="s8"></a>

## 8. Neo-dhèanamh is lethbhreacan-glèidhidh

- **Neo-dhèan** (Ctrl+Z, no *{{&Search}} → {{&Undo last replace}}*): aisigidh e na faidhlichean a dh'atharraich an cur an àite mu dheireadh.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Ma chaidh cuid dhe na faidhlichean atharrachadh às dèidh sin, bheir am prògram rabhadh dhut agus faodaidh tu am fàgail mar a tha iad. Taghar an àireamh a thèid a ghleidheadh ann an *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Lethbhreacan-glèidhidh**: ann an *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}*, tagh pasgan. Thèid gach faidhle a lethbhreacadh an sin, le structar nam pasgan aige, mus tèid atharrachadh. Mairidh na lethbhreacan seo às dèidh dhut am prògram a dhùnadh.

Airson obair chudromach, suidhich pasgan glèidhidh no cleachd siostam smachd thionndaidhean mar Git.

<a name="s9"></a>

## 9. Eas-preisean riaghailteach

Cuir **{{Regex}}** air gus eas-preisean riaghailteach a chleachdadh (co-chàradh `re` aig Python). Eisimpleirean:

| Eas-preis | Na lorgas i |
|---|---|
| `colou?r` | `color` agus `colour` |
| `\d+` | aon àireamh no barrachd |
| `\bv\d+\.\d+` | tionndaidhean mar `v1.2`, `v10.0` |
| `^\s*#` | loidhnichean a thòisicheas le `#` (beachdan) |
| `\w+@\w+\.\w+` | seòlaidhean puist-d sìmplidh |
| `(\d{2})/(\d{2})/(\d{4})` | cinn-latha mar `31/12/2026`, le trì buidhnean |

**Cur an àite le buidhnean.** Ann an *{{Replace}}*, 's e `\1` **a' cho-fhreagairt gu lèir**, agus 's e `\2`, `\3`, … na buidhnean eadar camagan san eas-preis agad, a rèir an òrdugh. Eisimpleir: gus `31/12/2026` a thionndadh gu `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

'S e crìoch loidhne a th' ann an `\n` san teacsa ùr. Às aonais *{{Regex}}*, thèid an teacsa ùr a chleachdadh dìreach mar a chaidh a sgrìobhadh.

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

**{{Regex helper}}** (**F2** no am putan *.\*?*). Mìnichidh e an eas-preis agad pìos air phìos, leigidh e leat feuchainn oirre leis an teacsa agad fhèin, agus seallaidh e toradh a' chur an àite mus tèid suathadh ann am faidhle sam bith. Air an taobh chlì tha pàtranan deiseil airson puist-d, URLan, cinn-latha, àireamhan is eile.

![Taic nan eas-preisean riaghailteach](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Aon leasan deug goirid, o na bunaitean gu cur an àite le buidhnean. Fosglaidh gach eisimpleir san taic le aon bhriogadh.

<a name="s10"></a>

## 10. Iomadh cur an àite còmhla

Am putan **A→B** (no **Ctrl+M**): *{{Multiple replace}}*. Liosta de chàraidean lorg → cuir an àite, a thèid a chur an sàs còmhla ann an aon chuairt.

- Tha na roghainnean *{{Regex}}*, *{{Ignore case}}* agus *{{Whole word}}* fhèin aig gach sreath.
- Obraichidh a h-uile sreath air an teacsa thùsail, mar sin cuiridh `A→B` agus `B→A` dà fhacal an àite a chèile dha-rìribh.
- Nuair a lorgas dà shreath teacsa a tha a' dol thairis air a chèile, buannaichidh an tè a thòisicheas an toiseach, an uairsin an tè as fhaide.
- 'S urrainn dhut sreathan a chur ann à Excel, no an liosta ion-phortadh is às-phortadh mar CSV (*{{Import…}}*, *{{Export…}}*).
- Seallaidh **{{Search}}** dè a dh'atharraicheadh; cuiridh **{{Replace all}}** an liosta an sàs.

Eisimpleir: trì leubailean eadar-theangachadh air làrach-lìn gu lèir aig an aon àm:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Dachaigh` |
| `Contact us` | `Cuir fios thugainn` |
| `Search` | `Lorg` |

<a name="s11"></a>

## 11. A' deasachadh fhaidhlichean

- **Briogadh dùbailte air loidhne toraidh**: fosglaidh am faidhle san deasaiche agad aig an loidhne sin (thèid Notepad++ dìreach ann). Tagh an deasaiche ann an *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; às aonais, thèid an deasaiche teacsa bunaiteach a chleachdadh.
- **Briogadh dùbailte san ro-shealladh** (no *{{Edit here}}*): fosglaidh deasaiche luath le 30 loidhne timcheall air an loidhne air an do bhriog thu. Sàbhailidh **Ctrl+S**, dùinidh **Esc**. Gleidhidh e còdachadh is crìochan loidhne an fhaidhle, agus cha suath e san fhaidhle ma dh'atharraich prògram eile e san eadar-àm.

<a name="s12"></a>

## 12. Luirg air an sàbhaladh is eachdraidh

**{{Saved searches}}** (putan na rionnaige, **Ctrl+S** airson sàbhaladh, **Ctrl+O** airson fosgladh). Gleidhidh iad teacsa an luirg, an teacsa ùr, am pasgan, na masgaichean, na roghainnean is na criathragan fo ainm a thaghas tu. Nuair a dh'fhosglas tu tè, thèid na raointean a lìonadh gun an lorg a thòiseachadh, gus an urrainn dhut sgrùdadh a dhèanamh an toiseach.

**{{History}}.** Cuimhnichidh gach raon na luachan mu dheireadh agad (suas ri 100). Briog air putan a' chleoc gus am faicinn, no tòisich a' sgrìobhadh airson molaidhean. Ann an *{{&Tools}} → {{History…}}* (**Ctrl+H**), 's urrainn dhut an deasachadh, an ath-òrdachadh, an toirt air falbh no am falamhachadh.

<a name="s13"></a>

## 13. Às-phortadh nan toraidhean

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Leanaidh am fòrmat an leudachan a thaghas tu:

- **Excel** (`.xlsx`): co-fhreagairtean soilleir le criathragan, agus duilleagan leis na faidhlichean, roghainnean an luirg agus mearachdan (ma bha gin);
- **HTML**: aon duilleag airson brabhsair sam bith, le slighean air an gabh briogadh;
- **CSV**, **JSON** no **teacsa**, airson phrògraman eile.

Bidh a h-uile co-fhreagairt san aithisg an-còmhnaidh, fiù 's an fheadhainn seachad air na 300 loidhne anns gach faidhle a chithear san liosta.

<a name="s14"></a>

## 14. Roghainnean

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Bidh gach atharrachadh an sàs sa bhad.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*, *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: thèid faidhlichean a leughadh mar UTF-8 an toiseach; mura h-obraich sin, thèid an còdachadh aithneachadh gu fèin-obrachail, no feuchaidh am prògram na còdachaidhean as fheàrr leat fear às dèidh fir. Na atharraich iad ach ma tha caractaran ceàrr ann am faidhlichean àraidh.
- **{{History}}**: liostaichean nan luachan roimhe anns gach raon.

**Ùrlaran is cànain.** Tha còrr is 70 ùrlar soilleir is dorcha ann an *{{&View}} → {{Theme}}* (chì thu ro-shealladh nuair a chuireas tu an luchag air); tha 47 cànan ann an *{{&View}} → {{Language}}*. Faodaidh an dà chuid Windows a leantainn (*{{Same as Windows}}*).

**Ùrachaidhean.** Aig an toiseach, uair san latha air a' char as motha, faighnichidh am prògram de GitHub dè an
Release as ùire; cha chuir e ach ainm is tionndadh a' phrògraim, gun dàta pearsanta. Ma tha an Release nas ùire,
tairgidh teachdaireachd *{{Download}}* (fosglaidh e duilleag an Release sa bhrabhsair: cha tèid dad a luchdadh a-nuas
no a stàladh leis fhèin), *{{Skip this version}}* (gun bhrathan fèin-obrachail tuilleadh airson an tionndaidh sin)
agus *{{Later}}*. Nì *{{&Help}} → {{Check for updates…}}* sgrùdadh sa bhad agus innsidh e an toradh an-còmhnaidh.
Ann an *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*, cuiridh *{{Check for updates at startup}}* an
sgrùdadh fèin-obrachail air no dheth, agus nì *{{Check now}}* sgrùdadh sa bhad.

**Gluasad gu coimpiutair eile.** Sàbhailidh *{{&Tools}} → {{Export settings…}}* a h-uile càil (eachdraidh, luirg air an sàbhaladh, roghainnean) ann an aon fhaidhle; luchdaichidh *{{&Tools}} → {{Import settings…}}* e air a' choimpiutair eile.

**Càite a bheil na roghainnean:** `%APPDATA%\RegexReplacePro` (Windows le stàlaichear), ri taobh a' phrògraim (tionndadh so-ghiùlain), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS). Fosglaidh *{{&Tools}} → {{Open settings folder}}* am pasgan.

<a name="s15"></a>

## 15. An loidhne-àithne

Cleachdaidh `rdr` an aon einnsean ris an uinneag, airson sgriobtaichean is obraichean air an clàradh ro làimh. Seallaidh `rdr --help` a h-uile roghainn.

    rdr "TODO" C:\project -m "*.py;*.js"                lorg
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             lorg le eas-preis riaghailteach is aithisg Excel
    rdr "old" . -r "new"                                seallaidh e dè a dh'atharraicheadh
    rdr "old" . -r "new" --apply --backup D:\copies     cuiridh e an àite, a' gleidheadh lethbhreacan
    rdr --saved "Ainm" -o report.csv                    ruithidh e lorg a chaidh a shàbhaladh sa phrògram

**Gun `--apply` chan atharraich dad.** Cha ghabh cur an àite on loidhne-àithne a neo-dhèanamh san uinneag, mar sin cleachd `--backup`. Còdan fàgail: 0 chaidh a lorg, 1 cha deach dad a lorg, 2 mearachdan.

<a name="s16"></a>

## 16. Ath-ghoiridean a' mheur-chlàir

| Iuchair | Gnìomh |
|---|---|
| Enter (sna raointean) / Ctrl+Enter | {{Search}} |
| Esc | {{Stop}} |
| F3 / Shift+F3 | {{Next match}} / {{Previous match}} |
| Ctrl+F | {{Find field}} |
| Ctrl+Shift+F | {{Filter results}} |
| Ctrl+Shift+R | {{Replace &all}} |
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
| Space | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Ceistean is duilgheadasan

**Chan eil faidhle ris an robh dùil agam sna toraidhean.** Sgrùd am masg fhaidhlichean, an raon *{{Exclude}}*, an roghainn *{{Subfolders}}* agus am putan *{{Filters}}* (soilleir nuair a tha e an gnìomh). Dèan cinnteach cuideachd gu bheil *{{Filter results…}}* falamh.

**Cha do dh'atharraich faidhlichean Word, Excel no PDF.** Cha tèid ach lorg annta: chan atharraich am prògram iad gu bràth.

**Caractaran neònach san ro-shealladh.** Tha còdachadh annasach aig an fhaidhle: suidhich e ann an *{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**"Eas-preis mhì-dhligheach".** Le *{{Regex}}* air, tha ciall shònraichte aig caractaran mar `( ) [ ] . * + ? \ |`. Gus an lorg mar a tha iad, cuir `\` air am beulaibh (lorgaidh `\.` puing) no cuir dheth *{{Regex}}*.

**Tha a' chiad lorg slaodach.** Mar as trice, bidh am bathar-bog an aghaidh bhìorasan a' sgrùdadh gach faidhle nuair a thèid fhosgladh. Bidh luirg eile san aon phasgan fada nas luaithe air sgàth tasgadan an luirg.

**Chuir mi rudeigin an àite le mearachd.** Brùth **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), no faigh na faidhlichean air ais on phasgan ghlèidhidh.

**Tha tionndadh ùr a-muigh ach chan eil am prògram ag innse sin.** Dèan cinnteach gu bheil
*{{Check for updates at startup}}* air (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), no cleachd
*{{&Help}} → {{Check for updates…}}*. Feumaidh an sgrùdadh ceangal ris an eadar-lìon gu github.com.

**Aithris air duilgheadas no beachd:** fosgail [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) air GitHub.

---

'S e bathar-bog saor a th' ann an RegexReplace Pro (GNU GPL 3.0). Ma tha e feumail dhut, 's urrainn dhut taic a chur ri leasachadh le [tabhartas](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
