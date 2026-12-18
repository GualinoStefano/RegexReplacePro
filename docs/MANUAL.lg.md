# RegexReplace Pro: ekitabo ky'okukozesa

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · **Luganda** · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Ekitabo kino kinnyonnyola mutendera ku mutendera engeri y'okukozesaamu puloguramu. Obutambi n'emiko biyitibwa amannya puloguramu g'eraga mu lulimi luno. Olukalala lw'ebyo by'ekola, okuwanula, n'okugizimba okuva mu koodi yaayo, biri mu [README](../README.md).

## Ebirimu

1. [Okuteeka ku kompyuta n'okutandika](#s1)
2. [Ddirisa enkulu](#s2)
3. [Okunoonya kwo okusooka](#s3)
4. [Eby'okulondako mu kunoonya](#s4)
5. [Okulonda fayiro](#s5)
6. [Okusoma ebivuddemu](#s6)
7. [Okukyusa](#s7)
8. [Okuzzaawo n'ebikoppi eby'okwerinda](#s8)
9. [Regular expressions](#s9)
10. [Okukyusa ebingi omulundi gumu](#s10)
11. [Okulongoosa fayiro](#s11)
12. [Okunoonya okwaterekebwa n'ebyafaayo](#s12)
13. [Okufulumya ebivuddemu](#s13)
14. [Enteekateeka](#s14)
15. [Command line](#s15)
16. [Obusumuluzo bwa kiibodi](#s16)
17. [Ebibuuzo n'ebizibu](#s17)

---

<a name="s1"></a>

## 1. Okuteeka ku kompyuta n'okutandika

Wanula fayiro ya sisitemu yo okuva ku lupapula [Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, installer** (`…-setup.exe`): giggule, londa olulimi era osalewo oba ogiteeka ku lulwo wekka (awatali kigambo kya kyama kya administrator) oba ku bakozesa bonna. Osobola okuteeka akabonero ku desktop.
- **Windows, portable** (`…-windows-x64.zip`): gigaziya wonna w'oyagala, ne ku USB, otandike `RegexReplacePro.exe`. Enteekateeka zitereka mu `settings.dat`, okumpi ne puloguramu.
- **Linux**: fuula fayiro `.AppImage` esobola okuddukanyizibwa (`chmod +x`) ogikoneko emirundi ebiri.
- **macOS**: ggulawo `.dmg` osike app ogitwale mu *Applications*. Omulundi ogusooka, nyiga ku ludda olwa ddyo olonde *Open*.

Ku Windows, puloguramu essiddwako omukono ne satifikeeti y'omuntu ku bubwe, kale Windows eyinza okulaga *omufulumya atamanyiddwa*. SmartScreen bw'erabika, nyiga *More info → Run anyway*.

Olulimi lwa puloguramu osobola okulukyusa essaawa yonna mu *Laba → Olulimi*.

**Okunoonya okuva mu File Explorer (Windows).** Mu *Ebikozesebwa → Enteekateeka → Ebya bulijjo* teekako akabonero ku *Menyu ya Explorer*. Oluvannyuma osobola okunyiga ku ludda olwa ddyo ku folda yonna n'olonda *Noonya wano ne RegexReplace Pro*.

**Okulongoosebwa.** Puloguramu ekutegeeza enkyusa empya bw'efuluma: laba [essuula 14](#s14).

<a name="s2"></a>

## 2. Ddirisa enkulu

![Ddirisa enkulu](screenshots/main.png)

Okuva waggulu okudda wansi:

| Ekitundu | Kye kikola |
|---|---|
| **Zuula** | Ekiwandiiko oba regular expression ky'onoonya. |
| **Wanyisa** | Ekiwandiiko ekiggya. Kireke nga kyereere okusangula ekizuuliddwa. |
| **Mu kisawo** | Folda mw'onoonyeza. Giwandiike, gironde ne *Lambula* oba osike folda okuva mu File Explorer. |
| **Fayiro** | Masks za fayiro: fayiro ezinoonyezebwamu, okugeza `*.py;*.js`. Nga kyereere, fayiro zonna. |
| **Ggyako** | Folda ezibuukibwa, okugeza `.git;node_modules`. |
| Obutambi bw'eby'okulondako | *Tofaayo ku nnukuta nnene/ntono*, *Ekigambo kyonna*, *Regex*, *Akatonnyeze = byonna*, *Ebisawo eby'omunda*, *Etterekero*, *Office*, *PDF* (laba [essuula 4](#s4)). |
| **Noonya**, **Wanyisa byonna**, **Wanyisa mu zirondeddwa** | Ebiragiro ebikulu bisatu. |
| Olukalala lw'ebivuddemu (kkono) | Buli fayiro ezuuliddwa, n'ennyiriri ezizuuliddwa wansi waayo. |
| **Sengejja ebivuddemu** | Akasanduuko waggulu w'olukalala akakweka ebivuddemu by'otoyagala. |
| Okulaba (ddyo) | Fayiro elondeddwa, n'ennamba z'ennyiriri n'ebikwatagana nga birabika bulungi. |
| Status bar (wansi) | Enkulaakulana, obudde obuyiseewo, omuwendo gwa fayiro n'ebikwatagana, akatambi *Yimiriza*. |

Okumpi n'ebifo eby'okuwandiikamu waliwo obutambi obutono:

- **essaawa**: ebyasembyeyo okuwandiikibwa mu kifo ekyo;
- **emmunyeenye**: *Okunoonya okuterekeddwa* ([essuula 12](#s12));
- **.\*?**: *Omuyambi wa Regex* ([essuula 9](#s9));
- **A→B**: *Okuwanyisa okungi* ([essuula 10](#s10));
- **Ebisunsula**: fayiro ez'olunaku oba obunene obumu bwokka ([essuula 5](#s5)).

Osobola okusika olunyiriri wakati w'ebivuddemu n'okulaba okukyusa obunene bwabyo. **F4** ekweka oba eraga okulaba (*Laba → Olubaawo lw'okulaba*).

<a name="s3"></a>

## 3. Okunoonya kwo okusooka

1. Mu **Zuula** wandiika ekigambo ky'onoonya, okugeza `TODO`.
2. Mu **Mu kisawo** londa folda ya pulojekiti yo.
3. Mu **Fayiro** wandiika `*.txt` (oba kireke nga kyereere okunoonya mu fayiro zonna).
4. Nyiga **Enter** oba nyiga **Noonya**.

Ebivuddemu birabika ng'okunoonya kugenda mu maaso. **Esc** (oba *Yimiriza*) kukuyimiriza. Nyiga ku lunyiriri ku kkono, okulaba ku ddyo ne kululaga mu fayiro yaalwo; **F3** ne **Shift+F3** bigenda ku kikwatagana ekiddako n'ekyasooka.

*Noonya* tekyusa kintu na kimu: osobola okunoonya emirundi gy'oyagala awatali kabi.

<a name="s4"></a>

## 4. Eby'okulondako mu kunoonya

| Eky'okulondako | Amakulu |
|---|---|
| **Tofaayo ku nnukuta nnene/ntono** | `Name`, `name` ne `NAME` bitwalibwa nga bye bimu. |
| **Ekigambo kyonna** | Kizuula `cat` naye si `category`. Mu kunoonya ekiwandiiko ekyabulijjo kyokka; mu regular expression kozesa `\b`. |
| **Regex** | *Zuula* ye regular expression (enkola ya Python), si kiwandiiko kyabulijjo. |
| **Akatonnyeze = byonna** | Ne *Regex*, akatonnyeze `.` kakwatagana n'enkomerero z'ennyiriri, kale ekikwatagana kisobola okubuna ennyiriri eziwera. |
| **Ebisawo eby'omunda** | Kinoonya ne mu folda eziri munda mu folda elondeddwa. |
| **Etterekero** | Kinoonya ne munda mu `.zip`, `.tar`, `.tar.gz`, `.tgz` ne `.tar.bz2`, era kisobola okukyusa omwo. |
| **Office** | Kinoonya ne mu biwandiiko bya Word, Excel, PowerPoint ne LibreOffice. **Kunoonya kwokka.** |
| **PDF** | Kinoonya ne mu fayiro za PDF. **Kunoonya kwokka.** |

Ebiwandiiko bya *Office* ne *PDF* binoonyezebwamu ne bwe biba nga tebiri mu mask ya fayiro, naye **tebikyusibwa n'akatono**: okukyusa kubibuuka, era puloguramu ekikutegeeza.

<a name="s5"></a>

## 5. Okulonda fayiro

**Masks za fayiro** (*Fayiro*). Enkola emu oba eziwera ezaawuddwamu `;`, ezikozesebwa ku linnya lya fayiro:

| Mask | Fayiro ezinoonyezebwamu |
|---|---|
| *(kyereere)* | fayiro zonna |
| `*.py` | fayiro za Python |
| `*.html;*.css;*.js` | empapula z'omukutu, styles ne scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` ye nnukuta emu) |

**Ggyako.** Amannya ga folda ezibuukibwa, ezaawuddwamu `;`, nga `*` ne `?` bikkirizibwa. Mu bulijjo `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` ne `.vs` zibuukibwa.

Akatambi **Ebisunsula**:

- **Ezikyusiddwa mu (nnaku) eziyise**: fayiro empya zokka;
- **Obunene obusinga obutono / Obunene obusinga**: fayiro ez'obunene obumu zokka;
- **Buuka ebyo .gitignore by'eggyamu**: ku bapulogulaamu, kigoberera fayiro `.gitignore` eza pulojekiti.
- **Fayiro erimu ne / Fayiro temuli**: enoonya mu fayiro zokka ezirimu n'ebigambo ebirala, oba ezitabirimu; mu tterekero kikwata ku buli fayiro erimu.

Filters zisigala nga zikola okutuusa lw'oziggyawo (*Zzaawo*). Bwe ziba nga ziggyamu fayiro, akatambi *Ebisunsula* kalabika bulungi, n'omanya bulijjo nti zikola.

<a name="s6"></a>

## 6. Okusoma ebivuddemu

Buli fayiro mu lukalala eraga ebikwatagana bimeka by'erina; gigguleewo olabe ennyiriri. Ennyinyonnyola waggulu w'olukalala eraga omugatte.

**Okulaba** kulaga fayiro yonna n'ennamba z'ennyiriri, encoding n'ekika ky'enkomerero z'ennyiriri, nga buli kikwatagana kirabika bulungi. *Wanyisa* bw'eba ejjuziddwa, akasanduuko wansi w'okulaba kalaga olunyiriri olulondeddwa nga tekunnakyusibwa (−) n'oluvannyuma (+), osobole okukebera ekivaamu nga fayiro yonna tennakwatibwako.

**Sengejja ebivuddemu** (akasanduuko waggulu w'olukalala, **Ctrl+Shift+F**). Ng'owandiika, fayiro n'ennyiriri ezirimu ekiwandiiko ekyo zokka ze zisigala nga zirabika:

- kitunuulira ekkubo lya fayiro n'ekiwandiiko ky'ennyiriri z'ebivuddemu;
- tekyawula nnukuta nnene na ntono era kitwala ekiwandiiko nga bwe kiri (si regular expression: `.py` kitegeeza ".py");
- erinnya lya fayiro bwe likwatagana, ennyiriri zaayo zonna zisigala nga zirabika;
- **×** mu kasanduuko, oba okusangula ekiwandiiko, kiddamu okulaga byonna.

Eby'okulabirako: ng'olina ebivuddemu nkumi na nkumi, wandiika `\test\` olabe fayiro eziri mu folda za *test* zokka, oba `import` olabe ennyiriri zokka ezirimu "import".

> **Kikulu.** Filter ekyusa **ky'olaba** kyokka. Tekyusa ekigenda okukyusibwa: *Wanyisa byonna* ekyusa mu fayiro zonna ezizuuliddwa, ate *Wanyisa mu zirondeddwa* mu fayiro zonna eziteereddwako akabonero, ne ezo filter z'ekweka. Okuleka fayiro ebweru, ggyako akabonero kaayo okozese *Wanyisa mu zirondeddwa*.

**Omuko gw'okunyiga ku ddyo** mu lukalala: *Ggulawo mu muwandiisi*, *Koppa ennyiriri*, *Koppa ekkubo lya fayiro*, *Teeka akabonero ku birondeddwa*, *Ggyako akabonero ku birondeddwa*, *Londa byonna*, *Ggyako okulonda kwonna*, *Gaziya byonna*, *Funza byonna*.

**Ebivuddemu ebingi ennyo.** Ennyiriri 300 zokka ku buli fayiro n'ennyiriri 100,000 zonna awamu ze ziragibwa; ebisukka awo bibalibwa bubazi (ennyinyonnyola ekiraga). Okukyusa ne lipoota bulijjo birimu ebikwatagana byonna.

<a name="s7"></a>

## 7. Okukyusa

Waliwo engeri bbiri:

- **Wanyisa byonna** (Ctrl+Shift+R): kiddamu okunoonya era kikyusa **mu fayiro zonna ezizuuliddwa**, nga ziteereddwako akabonero oba nedda.
- **Wanyisa mu zirondeddwa**: kikyusa ebyo byokka ebiteereddwako akabonero mu bivuddemu. Buli fayiro na buli lunyiriri birina akasanduuko kaabyo: ggyako akabonero ku ekyo ekirina okusigala nga bwe kiri. **Space** eteekako oba eggyako akabonero ku nnyiriri ezirondeddwa.

**Okulaba nga bw’okyusa.** Nga tewannaba kuwandiikibwa kintu kyonna, ddirisa liraga enkyukakyuka fayiro emu ku emu.
Likozesebwa *Wanyisa byonna*, *Wanyisa mu zirondeddwa* ne *Okuwanyisa okungi*; *Wanyisa byonna* esooka kunoonya.
Ku buli fayiro olaba buli lunyiriri nga bwe luli kati (−, ekikwatagana mu langi emmyufu) ne nga bwe lujja okuba (+,
ekiggya mu langi eya kiragala). Omutwe guraga ekkubo, ennamba ya fayiro ku muwendo gwonna, n'omuwendo gwa fayiro
ezakakasibwa; ddirisa era ligamba oba ebikoppi eby'okwerinda bijja kukolebwa.

- **Kyusa mu fayiro eno** (Enter): kakasa fayiro eno era olage eddako;
- **Buuka fayiro eno**: leka fayiro eno nga bw'eri;
- **Kyusa mu fayiro zonna ezisigaddewo**: kakasa fayiro eno n'ezo zonna eziddako;
- **Sazaamu**: tewali kikyusibwa. Singa waliwo fayiro ezaakakasibwa edda, puloguramu esooka kubuuza: *Wanyisa*
  (mu fayiro ezo zokka), *Tokyusa kintu kyonna* oba *Sazaamu* (okudda ku kulaba).

Tewali kiwandiikibwa okutuusa ku nkomerero. Ebiwandiiko bya *Office* ne *PDF* tebiragibwa, kubanga
tebikyusibwa n'akatono. Ggyako akabonero ku *Laga okulaba kuno nga tonnakyusa buli mulundi* okuggyako okulaba, era
okuzzaako mu *Ebikozesebwa → Enteekateeka → Ebya bulijjo → Okulaba nga bw’okyusa*. Okulaba bwe kuba nga kuggiddwako,
puloguramu esaba okukakasa kwokka era egamba oba ebikoppi eby'okwerinda bijja kukolebwa.

Engeri y'okukola esembwa:

1. jjuza *Zuula* ne *Wanyisa* onyige **Noonya**;
2. tunuulira ebivuddemu n'akasanduuko ak'olubereberye/oluvannyuma wansi w'okulaba;
3. ggyako akabonero ku ekyo ekitalina kukyuka;
4. nyiga **Wanyisa byonna** oba **Wanyisa mu zirondeddwa** okebere buli fayiro mu ddirisa ly'okulaba.

Bw'okyusa *Zuula* oba eby'okulondako oluvannyuma lw'okunoonya, *Wanyisa mu zirondeddwa* ekusaba okuddamu okunoonya, kireme kukyusa kintu kirala okuggyako kye wateekako akabonero. Fayiro puloguramu endala gye yakyusa oluvannyuma lw'okunoonya tekwatibwako.

Fayiro ziterekebwa ne encoding yaazo eyasooka n'enkomerero z'ennyiriri ezaasooka (Windows oba Unix).

<a name="s8"></a>

## 8. Okuzzaawo n'ebikoppi eby'okwerinda

- **Okuzzaawo** (Ctrl+Z, oba *Noonya → Ggyawo okuwanyisa okwasembayo*): kizzaawo fayiro ezakyusibwa okukyusa okwasembyeyo.
- **Ebyafaayo by'okukyusa** (Ctrl+Shift+Z): Fayiro ezaasooka, ezaakyusibwa okukyusa okwasembyeyo, zikuumibwa wano: osobola okuzizzaawo ne bw'oba oggaddewo puloguramu. Singa fayiro ezimu zaakyusibwa oluvannyuma, puloguramu ekulabula era osobola okuzireka nga bwe ziri. Omuwendo gw'okukyusa okukuumibwa gulondebwa mu *Ebikozesebwa → Enteekateeka → Ebya bulijjo → Ebyafaayo by'okukyusa*.
- **Ebikoppi eby'okwerinda**: mu *Ebikozesebwa → Enteekateeka → Ebya bulijjo → Ekisawo ky'okutereka kkopi* londa folda. Buli fayiro ekoppololwa eyo, n'entegeka ya folda zaayo, nga tennakyusibwa. Ebikoppi bino bisigalawo ne bw'oggalawo puloguramu.

Ku mulimu omukulu, teekawo folda y'ebikoppi oba kozesa sisitemu y'okulondoola enkyusa nga Git.

<a name="s9"></a>

## 9. Regular expressions

Ggulawo **Regex** okukozesa regular expressions (enkola ya `re` eya Python). Eby'okulabirako:

| Expression | Ky'ezuula |
|---|---|
| `colou?r` | `color` ne `colour` |
| `\d+` | ennamba emu oba eziwera |
| `\bv\d+\.\d+` | enkyusa nga `v1.2`, `v10.0` |
| `^\s*#` | ennyiriri ezitandika ne `#` (comments) |
| `\w+@\w+\.\w+` | endagiriro za email ennyangu |
| `(\d{2})/(\d{2})/(\d{4})` | ennaku nga `31/12/2026`, n'ebibinja bisatu |

**Okukyusa n'ebibinja.** Mu *Wanyisa*, `\1` kye **kikwatagana kyonna**, ate `\2`, `\3`, … bye bibinja ebiri mu bukomera mu expression yo, mu nsengeka. Eky'okulabirako: okufuula `31/12/2026` okuba `2026-12-31`:

- Zuula: `(\d{2})/(\d{2})/(\d{4})`
- Wanyisa: `\4-\3-\2`

`\n` mu kiwandiiko ekiggya ye nkomerero y'olunyiriri. Awatali *Regex*, ekiwandiiko ekiggya kikozesebwa nga bwe kyawandiikiddwa ddala.

| Wanyisa | |
|---|---|
| `\U` | okuva wano okutuuka ku \E: ennukuta ennene |
| `\L` | okuva wano okutuuka ku \E: ennukuta entono |
| `\E` | enkomerero ya \U oba \L |
| `\u` | ennukuta eddako nnene |
| `\l` | ennukuta eddako ntono |
| `\i` | omubazi: 1, 2, 3… (atandika buto mu buli fayiro) |
| `\i{001}` | omubazi alina ziro mu maaso: 001, 002 |
| `\i{10,5}` | omubazi okuva ku 10, ng’ayongerako 5 buli mulundi |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Omuyambi wa Regex** (**F2** oba akatambi *.\*?*). Kinnyonnyola expression yo kitundu ku kitundu, kikusobozesa okugigezesa ku kiwandiiko kyo, era kiraga ekivudde mu kukyusa nga fayiro yonna tennakwatibwako. Ku kkono waliwo enkola ezitegekeddwa ez'email, URL, ennaku, ennamba n'ebirala.

![Omuyambi wa regular expressions](screenshots/regex-helper.png)

**Okuyiga regex** (**F1**, *Obuyambi → Okuyiga regex*). Essomo kkumi na limu ennyimpi, okuva ku musingi okutuuka ku kukyusa n'ebibinja. Buli kyakulabirako kiggulwa mu muyambi n'okunyiga omulundi gumu.

<a name="s10"></a>

## 10. Okukyusa ebingi omulundi gumu

Akatambi **A→B** (oba **Ctrl+M**): *Okuwanyisa okungi*. Olukalala lw'ebibiri noonya → kyusa, ebikozesebwa wamu mu kuyita omulundi gumu.

- Buli lunyiriri lulina eby'okulondako byalwo *Regex*, *Tofaayo ku nnukuta nnene/ntono* ne *Ekigambo kyonna*.
- Ennyiriri zonna zikola ku kiwandiiko ekyasooka, kale `A→B` ne `B→A` ddala bikyusakyusa ebigambo bibiri.
- Ennyiriri bbiri bwe zizuula ekiwandiiko ekikwatagana, ey'esooka okutandika y'ewangula, oluvannyuma ey'esinga obuwanvu.
- Osobola okuteeka ennyiriri okuva mu Excel, oba okuyingiza n'okufulumya olukalala nga CSV (*Yingiza*, *Fulumya*).
- **Noonya** kiraga ekyandikyuse; **Wanyisa byonna** kikozesa olukalala.

Eky'okulabirako: okuvvuunula ebiwandiiko bisatu ku mukutu gwonna omulundi gumu:

| Zuula | Wanyisa |
|---|---|
| `Home` | `Awaka` |
| `Contact us` | `Tuukirire` |
| `Search` | `Noonya` |

<a name="s11"></a>

## 11. Okulongoosa fayiro

- **Okunyiga emirundi ebiri ku lunyiriri lw'ebivuddemu**: fayiro eggulwa mu editor yo ku lunyiriri olwo (Notepad++ ebuukira eyo butereevu). Londa editor mu *Ebikozesebwa → Enteekateeka → Ebya bulijjo → Omuwandiisi ow'ebweru*; bw'oteeyilonda, editor y'ebiwandiiko eya bulijjo ekozesebwa.
- **Okunyiga emirundi ebiri mu kulaba** (oba *Kyusiza wano*): editor ey'amangu eggulwa n'ennyiriri 30 okwetooloola olunyiriri lw'onyize. **Ctrl+S** etereka, **Esc** eggalawo. Ekuuma encoding n'enkomerero z'ennyiriri eza fayiro, era tekwata ku fayiro singa puloguramu endala egikyusizza mu kiseera ekyo.

<a name="s12"></a>

## 12. Okunoonya okwaterekebwa n'ebyafaayo

**Okunoonya okuterekeddwa** (akatambi k'emmunyeenye, **Ctrl+S** okutereka, **Ctrl+O** okuggulawo). Bitereka ekiwandiiko ky'onoonya, ekiggya, folda, masks, eby'okulondako ne filters mu linnya ly'olonda. Okuggulawo kumu kujjuza ebifo awatali kutandika kunoonya, osobole okusooka okukebera.

**Ebyafaayo.** Buli kifo kijjukira by'owandiise ku nkomerero (okutuuka ku 100). Nyiga akatambi k'essaawa okubiraba, oba tandika okuwandiika ofune ebiteeso. Mu *Ebikozesebwa → Ebyafaayo* (**Ctrl+H**) osobola okubilongoosa, okubisengeka obuggya, okubiggyawo oba okubisangula byonna.

<a name="s13"></a>

## 13. Okufulumya ebivuddemu

*Fayiro → Fulumya ebivuddemu* (**Ctrl+E**). Enkola egoberera extension gy'olonda:

- **Excel** (`.xlsx`): ebikwatagana nga birabika bulungi era nga biriko filters, n'empapula eziriko fayiro, enteekateeka z'okunoonya n'ensobi (bwe ziba nga waliwo);
- **HTML**: olupapula lumu olwa browser yonna, n'amakubo agasobola okunyigibwako;
- **CSV**, **JSON** oba **ekiwandiiko**, ku puloguramu endala.

Lipoota bulijjo erimu ebikwatagana byonna, ne ebyo ebisukka ennyiriri 300 ku buli fayiro eziragibwa mu lukalala.

<a name="s14"></a>

## 14. Enteekateeka

*Ebikozesebwa → Enteekateeka* (**Ctrl+,**). Buli nkyukakyuka ekola mangu ddala.

- **Ebya bulijjo**: *Omuwandiisi ow'ebweru*, *Ekisawo ky'okutereka kkopi*, *Ebyafaayo by'okukyusa*, *Endabika*, *Olulimi*, *Etterekero ly'okunoonya*, *Enkola z'okunoonya*, *Menyu ya Explorer*, *Ebipya*.
- **Enkoding**: fayiro zisooka kusomebwa nga UTF-8; bwe kiremererwa, encoding ezuulibwa yokka, oba puloguramu egezesa encodings z'osinga okwagala mu nsengeka. Zikyuse kyokka singa fayiro ezimu ziraga ennukuta enkyamu.
- **Ebyafaayo**: enkalala z'ebyawandiikibwa edda mu buli kifo.

**Themes n'ennimi.** *Laba → Endabika* erina themes ezisoba mu 70 ez'ekitangaala n'ez'ekizikiza (okuteeka mouse ku yo kiraga okulaba); *Laba → Olulimi* erina ennimi 47. Byombi bisobola okugoberera Windows (*Nga Windows*).

**Okulongoosebwa.** Ng'etandika, omulundi gumu gwokka buli lunaku, puloguramu ebuuza GitHub Release esembayo kye
ki; esindika linnya lya puloguramu n'enkyusa yaayo byokka, tewali bikukwatako. Release bw'eba empya, obubaka buwa
*Wanula* (eggulawo olupapula lwa Release mu browser: tewali kiwanulwa wadde okuteekebwako kyokka),
*Buuka enkyusa eno* (tewakyali bubaka obwa otomatiki ku nkyusa eyo) ne *Oluvannyuma*.
*Obuyambi → Kebera oba waliwo ebipya* ekebera amangu ddala era bulijjo egamba ekivuddemu. Mu
*Ebikozesebwa → Enteekateeka → Ebya bulijjo → Ebipya*, *Kebera ebipya ng’otandika* eggulawo oba eggyako
okukebera okwa otomatiki, ate *Kebera kati* ekebera amangu ddala.

**Okusenguka ku kompyuta endala.** *Ebikozesebwa → Fulumya enteekateeka* etereka buli kimu (ebyafaayo, okunoonya okwaterekebwa, eby'okulondako) mu fayiro emu; *Ebikozesebwa → Yingiza enteekateeka* egiteeka ku kompyuta endala.

**Enteekateeka gye ziri:** `%APPDATA%\RegexReplacePro` (Windows ne installer), okumpi ne puloguramu (enkyusa ya portable), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS). *Ebikozesebwa → Ggulawo ekisawo ky'enteekateeka* eggulawo folda eyo.

<a name="s15"></a>

## 15. Command line

`rdr` ekozesa yingini y'emu nga ddirisa, ku scripts n'emirimu egitegekeddwa. `rdr --help` eraga eby'okulondako byonna.

    rdr "TODO" C:\project -m "*.py;*.js"                okunoonya
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             okunoonya ne regex, ne lipoota ya Excel
    rdr "old" . -r "new"                                kiraga ekyandikyuse
    rdr "old" . -r "new" --apply --backup D:\copies     kikyusa, nga kitereka ebikoppi by'ebyasooka
    rdr --saved "Erinnya" -o report.csv                 kiddukanya okunoonya okwaterekebwa mu puloguramu

**Awatali `--apply` tewali kikyuka.** Okukyusa okukoleddwa okuva mu command line tekusobola kuzzibwawo okuva mu ddirisa, kale kozesa `--backup`. Koodi z'okufuluma: 0 kizuuliddwa, 1 tewali kizuuliddwa, 2 ensobi.

<a name="s16"></a>

## 16. Obusumuluzo bwa kiibodi

| Ekisumuluzo | Ekikolwa |
|---|---|
| Enter (mu bifo) / Ctrl+Enter | Noonya |
| Esc | Yimiriza |
| F3 / Shift+F3 | Ekizuuliddwa ekiddako / Ekizuuliddwa ekyayise |
| Ctrl+F | Ekifo ky'okunoonya |
| Ctrl+Shift+F | Sengejja ebivuddemu |
| Ctrl+Shift+R | Wanyisa byonna |
| Ctrl+Z | Ggyawo okuwanyisa okwasembayo |
| Ctrl+Shift+Z | Ebyafaayo by'okukyusa |
| Ctrl+M | Okuwanyisa okungi |
| Ctrl+S / Ctrl+O | Tereka okunoonya kuno / Okunoonya okuterekeddwa |
| Ctrl+E | Fulumya ebivuddemu |
| Ctrl+H | Ebyafaayo |
| Ctrl+, | Enteekateeka |
| F1 | Okuyiga regex |
| F2 | Omuyambi wa Regex |
| F4 | Olubaawo lw'okulaba |
| Enter (Okulaba nga bw’okyusa) | Kyusa mu fayiro eno |
| Space | Teeka akabonero ku birondeddwa / Ggyako akabonero ku birondeddwa |
| Ctrl+Q | Fuluma |

<a name="s17"></a>

## 17. Ebibuuzo n'ebizibu

**Fayiro gye nnali nsuubira terimu mu bivuddemu.** Kebera mask ya fayiro, ekifo *Ggyako*, eky'okulondako *Ebisawo eby'omunda* n'akatambi *Ebisunsula* (kalabika bulungi nga kakola). Kebera n'oba *Sengejja ebivuddemu* kyereere.

**Fayiro za Word, Excel oba PDF tezikyuse.** Zinoonyezebwamu bunoonyezebwa: puloguramu tezikyusa n'akatono.

**Ennukuta ezeewuunyisa mu kulaba.** Fayiro ekozesa encoding etali ya bulijjo: gissengeke mu *Ebikozesebwa → Enteekateeka → Enkoding*.

**"Expression enkyamu".** *Regex* bw'eba ekola, ennukuta nga `( ) [ ] . * + ? \ |` zirina amakulu ag'enjawulo. Okuzinoonya nga bwe ziri, teeka `\` mu maaso gaazo (`\.` kizuula akatonnyeze) oba ggyako *Regex*.

**Okunoonya okusooka kugenda mpola.** Emirundi mingi antivirus ekebera buli fayiro ng'eggulwa. Okunoonya okuddako mu folda y'emu kwa mangu nnyo olw'ekyuma ekitereka eby'okunoonya (search cache).

**Nkyusizza ekintu mu nsobi.** Nyiga **Ctrl+Z** (*Ebyafaayo by'okukyusa*: Ctrl+Shift+Z), oba ggya fayiro mu folda y'ebikoppi eby'okwerinda.

**Enkyusa empya efulumye naye puloguramu tegamba.** Kebera nti *Kebera ebipya ng’otandika* ekola
(*Ebikozesebwa → Enteekateeka → Ebya bulijjo → Ebipya*), oba kozesa *Obuyambi → Kebera oba waliwo ebipya*.
Okukebera kwetaaga intaneeti etuuka ku github.com.

**Okulaga ekizibu oba ekirowoozo:** ggulawo [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) ku GitHub.

---

RegexReplace Pro ye puloguramu ey'eddembe (GNU GPL 3.0). Bw'eba ekuyamba, osobola okuwagira enkulaakulana yaayo n'[ekirabo](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
