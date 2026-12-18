# RegexReplace Pro: kullanım kılavuzu

{{LANGUAGES}}

Bu kılavuz programın nasıl kullanılacağını adım adım anlatır. Düğmeler ve menüler, programın bu dilde gösterdiği
adlarla geçer. Özellik listesi, indirmeler ve kaynak koddan derleme için [README](../README.md) dosyasına bakın.

## İçindekiler

1. [Kurulum ve başlatma](#s1)
2. [Ana pencere](#s2)
3. [İlk aramanız](#s3)
4. [Arama seçenekleri](#s4)
5. [Dosyaları seçme](#s5)
6. [Sonuçları okuma](#s6)
7. [Değiştirme](#s7)
8. [Geri alma ve yedekler](#s8)
9. [Düzenli ifadeler](#s9)
10. [Çoklu değiştirme](#s10)
11. [Dosyaları düzenleme](#s11)
12. [Kayıtlı aramalar ve geçmiş](#s12)
13. [Sonuçları dışa aktarma](#s13)
14. [Ayarlar](#s14)
15. [Komut satırı](#s15)
16. [Klavye kısayolları](#s16)
17. [Sorular ve sorunlar](#s17)

---

<a name="s1"></a>

## 1. Kurulum ve başlatma

Sisteminize uygun dosyayı [Releases](https://github.com/GualinoStefano/RegexReplacePro/releases) sayfasından
indirin.

- **Windows, kurulum programı** (`…-setup.exe`): çalıştırın, dili ve yalnızca kendiniz için mi (yönetici parolası
  gerekmez) yoksa tüm kullanıcılar için mi kuracağınızı seçin. Masaüstüne simge ekleyebilirsiniz.
- **Windows, taşınabilir** (`…-windows-x64.zip`): istediğiniz yere, USB belleğe bile açın ve `RegexReplacePro.exe`
  dosyasını başlatın. Ayarlar programın yanındaki `settings.dat` dosyasında saklanır.
- **Linux**: `.AppImage` dosyasını çalıştırılabilir yapın (`chmod +x`) ve çift tıklayın.
- **macOS**: `.dmg` dosyasını açın ve uygulamayı *Uygulamalar* klasörüne sürükleyin. İlk seferde sağ tıklayıp *Aç*
  seçeneğini seçin.

Windows'ta program kişisel bir sertifikayla imzalanmıştır, bu yüzden Windows *bilinmeyen yayımcı* uyarısı
gösterebilir. SmartScreen çıkarsa *Ek bilgi → Yine de çalıştır* seçeneğine tıklayın.

Programın dili istediğiniz zaman *{{&View}} → {{Language}}* menüsünden değiştirilebilir.

**Dosya Gezgini'nden arama (Windows).** *{{&Tools}} → {{Settings…}} → {{General}}* içinde *{{Explorer menu}}*
seçeneğini işaretleyin. Ardından herhangi bir klasöre sağ tıklayıp *{{Search here with RegexReplace Pro}}*
seçeneğini seçebilirsiniz.

**Güncellemeler.** Yeni bir sürüm çıktığında program size haber verir: bkz. [Bölüm 14](#s14).

<a name="s2"></a>

## 2. Ana pencere

![Ana pencere](screenshots/main.png)

Yukarıdan aşağıya:

| Bölüm | Ne işe yarar |
|---|---|
| **{{Find}}** | Aranan metin veya düzenli ifade. |
| **{{Replace}}** | Yerine konacak metin. Bulunanı silmek için boş bırakın. |
| **{{In folder}}** | Aramanın yapılacağı klasör. Yazın, *{{Browse…}}* ile seçin veya Dosya Gezgini'nden bir klasörü üzerine sürükleyin. |
| **{{Files}}** | Dosya maskeleri: hangi dosyalarda aranacağı, örneğin `*.py;*.js`. Boş, tüm dosyalar demektir. |
| **{{Exclude}}** | Atlanacak klasörler, örneğin `.git;node_modules`. |
| Seçenek düğmeleri | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (bkz. [bölüm 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Üç ana komut. |
| Sonuç listesi (solda) | Bulunan her dosya ve altında bulunan satırlar. |
| **{{Filter results…}}** | Listenin üstünde, ilgilenmediğiniz sonuçları gizleyen bir kutu. |
| Önizleme (sağda) | Seçili dosya, satır numaraları ve vurgulanmış eşleşmelerle. |
| Durum çubuğu (altta) | İlerleme, geçen süre, dosya ve eşleşme sayısı, *{{Stop}}* düğmesi. |

Alanların yanında küçük düğmeler vardır:

- **saat**: o alana en son yazılan değerler;
- **yıldız**: *{{Saved searches}}* ([bölüm 12](#s12));
- **.\*?**: *{{Regex helper}}* ([bölüm 9](#s9));
- **A→B**: *{{Multiple replace}}* ([bölüm 10](#s10));
- **{{Filters}}**: yalnızca belirli tarih veya boyuttaki dosyalar ([bölüm 5](#s5)).

Sonuçlar ile önizleme arasındaki çizgiyi sürükleyerek boyutlarını değiştirebilirsiniz. **F4** önizlemeyi gizler veya
gösterir (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. İlk aramanız

1. **{{Find}}** alanına aradığınız kelimeyi yazın, örneğin `TODO`.
2. **{{In folder}}** alanında projenizin klasörünü seçin.
3. **{{Files}}** alanına `*.txt` yazın (veya tüm dosyalarda aramak için boş bırakın).
4. **Enter** tuşuna basın veya **{{Search}}** düğmesine tıklayın.

Sonuçlar arama sürerken görünür. **Esc** (veya *{{Stop}}*) aramayı durdurur. Soldaki bir satıra tıklayın; sağdaki
önizleme onu dosyasında gösterir. **F3** ve **Shift+F3** sonraki ve önceki eşleşmeye gider.

*{{Search}}* hiçbir zaman hiçbir şeyi değiştirmez: risk olmadan istediğiniz kadar arama yapabilirsiniz.

<a name="s4"></a>

## 4. Arama seçenekleri

| Seçenek | Anlamı |
|---|---|
| **{{Ignore case}}** | `Ad`, `ad` ve `AD` aynıdır. |
| **{{Whole word}}** | `cat` bulunur ama `category` bulunmaz. Yalnızca düz metin aramasında; düzenli ifadede `\b` kullanın. |
| **{{Regex}}** | *{{Find}}* düz metin değil, düzenli ifadedir (Python sözdizimi). |
| **{{Dot all}}** | *{{Regex}}* ile nokta `.` satır sonlarıyla da eşleşir, böylece bir eşleşme birden çok satıra yayılabilir. |
| **{{Subfolders}}** | Seçilen klasörün içindeki klasörlerde de arar. |
| **{{Archives}}** | `.zip`, `.tar`, `.tar.gz`, `.tgz` ve `.tar.bz2` içinde de arar ve bunların içinde değiştirme yapabilir. |
| **{{Office}}** | Word, Excel, PowerPoint ve LibreOffice belgelerinde de arar. **Yalnızca arama.** |
| **{{PDF}}** | PDF dosyalarında da arar. **Yalnızca arama.** |

*{{Office}}* ve *{{PDF}}* belgeleri dosya maskesinde olmasalar da aranır, ancak **hiçbir zaman değiştirilmez**:
değiştirme işlemi onları atlar ve program bunu bildirir.

<a name="s5"></a>

## 5. Dosyaları seçme

**Dosya maskeleri** (*{{Files}}*). Dosya adına uygulanan, `;` ile ayrılmış bir veya daha çok desen:

| Maske | Aranan dosyalar |
|---|---|
| *(boş)* | tüm dosyalar |
| `*.py` | Python dosyaları |
| `*.html;*.css;*.js` | web sayfaları, stiller ve betikler |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` tek bir karakterdir) |

**{{Exclude}}.** Atlanacak klasörlerin adları, `;` ile ayrılmış, `*` ve `?` kullanılabilir. Varsayılan olarak `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` ve `.vs` atlanır.

**{{Filters}}** düğmesi:

- **{{Modified in the last (days)}}**: yalnızca yeni dosyalar;
- **{{Size at least}} / {{Size at most}}**: yalnızca belirli boyuttaki dosyalar;
- **{{Skip what .gitignore excludes}}**: programcılar için, projenin `.gitignore` dosyalarına uyar.
- **{{File also contains}} / {{File does not contain}}**: yalnızca başka bir metni de içeren veya içermeyen dosyalarda arar; arşivlerde bu, içindeki her dosya için geçerlidir.

Filtreler siz temizleyene kadar (*{{Reset}}*) etkin kalır. Dosyaları dışarıda bıraktıkları sürece *{{Filters}}*
düğmesi vurgulanır, böylece açık olduklarını her zaman bilirsiniz.

<a name="s6"></a>

## 6. Sonuçları okuma

Listedeki her dosya kaç eşleşmesi olduğunu gösterir; satırları görmek için açın. Listenin üstündeki özet toplamları
verir.

**Önizleme** tüm dosyayı satır numaraları, karakter kodlaması ve satır sonu türüyle gösterir; her eşleşme vurgulanır.
*{{Replace}}* doluyken, önizlemenin altındaki bir kutu seçili satırı değişiklikten önce (−) ve sonra (+) gösterir;
böylece hiçbir dosyaya dokunmadan sonucu kontrol edebilirsiniz.

**{{Filter results…}}** (listenin üstündeki kutu, **Ctrl+Shift+F**). Siz yazarken yalnızca o metni içeren dosyalar ve
satırlar görünür kalır:

- dosyanın yoluna ve sonuç satırlarının metnine bakar;
- büyük/küçük harf ayırmaz ve metni olduğu gibi alır (düzenli ifade yok: `.py` ".py" demektir);
- bir dosya adı eşleştiğinde o dosyanın tüm satırları görünür kalır;
- kutudaki **×** veya metni silmek her şeyi yeniden gösterir.

Örnekler: binlerce sonuç varken yalnızca *test* klasörlerindeki dosyaları görmek için `\test\`, yalnızca "import"
içeren satırları görmek için `import` yazın.

> **Önemli.** Filtre yalnızca **gördüğünüzü** değiştirir. Neyin değiştirileceğini değiştirmez: *{{Replace all}}*
> bulunan tüm dosyalarda, *{{Replace in checked}}* ise filtrenin gizledikleri de dahil tüm işaretli dosyalarda
> değiştirir. Bir dosyayı dışarıda bırakmak için işaretini kaldırın ve *{{Replace in checked}}* kullanın.

Listenin **sağ tık menüsü**: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Çok büyük sonuçlar.** Dosya başına en fazla 300 satır ve toplamda 100.000 satır listelenir; bunun ötesinde
eşleşmeler yalnızca sayılır (özet bunu belirtir). Değiştirmeler ve raporlar her zaman tüm eşleşmeleri kapsar.

<a name="s7"></a>

## 7. Değiştirme

İki yol vardır:

- **{{Replace all}}** (Ctrl+Shift+R): yeniden arar ve işaretli olsun olmasın **bulunan tüm dosyalarda** değiştirir.
- **{{Replace in checked}}**: yalnızca sonuçlarda işaretli olanı değiştirir. Her dosyanın ve her satırın kendi onay
  kutusu vardır: aynı kalması gerekenin işaretini kaldırın. **Boşluk** tuşu seçili satırları işaretler veya işaretini
  kaldırır.

**{{Replace preview}}.** Herhangi bir şey yazılmadan önce bir pencere değişiklikleri dosya dosya gösterir. Bunu
*{{Replace all}}*, *{{Replace in checked}}* ve *{{Multiple replace}}* kullanır; *{{Replace all}}* önce bir arama yapar.
Her dosyada her satırı şimdiki hâliyle (−, eşleşme kırmızı) ve olacağı hâliyle (+, yeni metin yeşil) görürsünüz.
Başlıkta yol, dosyanın toplam içindeki numarası ve kaç dosyanın onaylandığı görünür; pencere ayrıca yedek kopya
yapılıp yapılmayacağını da söyler.

- **{{Replace in this file}}** (Enter): bu dosyayı onaylar ve sonrakini gösterir;
- **{{Skip this file}}**: bu dosyayı değiştirmeden bırakır;
- **{{Replace in all remaining files}}**: bu dosyayı ve sonraki tüm dosyaları onaylar;
- **{{Cancel}}**: hiçbir şeyi değiştirmez. Onaylanmış dosyalar varsa program önce sorar: *{{Replace}}* (yalnızca o
  dosyalar), *{{Replace nothing}}* veya *{{Cancel}}* (önizlemeye geri dön).

Sona kadar hiçbir şey yazılmaz. *{{Office}}* ve *{{PDF}}* belgeleri gösterilmez, çünkü hiçbir zaman değiştirilmezler.
Önizlemeyi kapatmak için *{{Show this preview before every replace}}* işaretini kaldırın; yeniden açmak için
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}* yolunu kullanın. Önizleme kapalıyken program yalnızca
onay ister ve yedek kopya yapılıp yapılmayacağını söyler.

Önerilen çalışma şekli:

1. *{{Find}}* ve *{{Replace}}* alanlarını doldurun ve **{{Search}}** düğmesine tıklayın;
2. sonuçlara ve önizlemenin altındaki önce/sonra kutusuna bakın;
3. değişmemesi gerekenlerin işaretini kaldırın;
4. **{{Replace all}}** veya **{{Replace in checked}}** düğmesine tıklayın ve her dosyayı önizleme penceresinde kontrol edin.

Aramadan sonra *{{Find}}* alanını veya seçenekleri değiştirirseniz, *{{Replace in checked}}* yeniden arama yapmanızı
ister; böylece işaretlediğinizden başka bir şeyi asla değiştirmez. Aramadan sonra başka bir programın değiştirdiği bir
dosyaya dokunulmaz.

Dosyalar özgün karakter kodlamaları ve özgün satır sonlarıyla (Windows veya Unix) kaydedilir.

<a name="s8"></a>

## 8. Geri alma ve yedekler

- **Geri al** (Ctrl+Z veya *{{&Search}} → {{&Undo last replace}}*) son değiştirmenin değiştirdiği dosyaları geri
  yükler.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Bazı dosyalar sonradan değiştiyse program uyarır ve onları olduğu gibi bırakabilirsiniz. Saklanacak değiştirme sayısı şuradan seçilir: *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Yedekler**: *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* içinde bir klasör seçin. Her dosya
  değiştirilmeden önce klasör yapısıyla birlikte oraya kopyalanır. Bu kopyalar program kapandıktan sonra da kalır.

Önemli işler için bir yedek klasörü ayarlayın veya Git gibi bir sürüm denetim sistemi kullanın.

<a name="s9"></a>

## 9. Düzenli ifadeler

Düzenli ifadeleri (Python'un `re` sözdizimi) kullanmak için **{{Regex}}** seçeneğini açın. Birkaç örnek:

| İfade | Bulduğu |
|---|---|
| `colou?r` | `color` ve `colour` |
| `\d+` | bir veya daha çok rakam |
| `\bv\d+\.\d+` | `v1.2`, `v10.0` gibi sürümler |
| `^\s*#` | `#` ile başlayan satırlar (yorumlar) |
| `\w+@\w+\.\w+` | basit e-posta adresleri |
| `(\d{2})/(\d{2})/(\d{4})` | `31/12/2026` gibi tarihler, üç grupla |

**Gruplarla değiştirme.** *{{Replace}}* içinde `\1` **eşleşmenin tamamıdır**; `\2`, `\3`, … ise ifadenizdeki parantez
içi gruplardır, sırayla. Örnek: `31/12/2026` değerini `2026-12-31` yapmak için:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

Değiştirmedeki `\n` bir satır sonudur. *{{Regex}}* kapalıyken değiştirme metni tam yazıldığı gibi kullanılır.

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

**{{Regex helper}}** (**F2** veya *.\*?* düğmesi). İfadenizi parça parça açıklar, kendi metniniz üzerinde denemenizi
sağlar ve hiçbir dosyaya dokunmadan değiştirmenin sonucunu gösterir. Solda e-posta adresleri, URL'ler, tarihler,
sayılar ve daha fazlası için hazır desenler vardır.

![Düzenli ifade yardımcısı](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Temellerden gruplarla değiştirmeye kadar on bir
kısa ders. Her örnek tek tıkla yardımcıda açılır.

<a name="s10"></a>

## 10. Çoklu değiştirme

**A→B** düğmesi (veya **Ctrl+M**): *{{Multiple replace}}*. Tek geçişte birlikte uygulanan bul → değiştir çiftlerinin
listesi.

- Her satırın kendi *{{Regex}}*, *{{Ignore case}}* ve *{{Whole word}}* seçenekleri vardır.
- Tüm satırlar özgün metin üzerinde çalışır, bu yüzden `A→B` ve `B→A` iki kelimenin yerini gerçekten değiştirir.
- İki satır çakışan metin bulduğunda önce başlayan, sonra daha uzun olan kazanır.
- Excel'den satır yapıştırabilir veya listeyi CSV olarak içe ve dışa aktarabilirsiniz (*{{Import…}}*,
  *{{Export…}}*).
- **{{Search}}** neyin değişeceğini gösterir; **{{Replace all}}** listeyi uygular.

Örnek: bütün bir web sitesinde üç etiketi tek seferde çevirmek:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Ana Sayfa` |
| `Contact us` | `Bize Ulaşın` |
| `Search` | `Ara` |

<a name="s11"></a>

## 11. Dosyaları düzenleme

- **Bir sonuç satırına çift tıklama**: dosya düzenleyicinizde o satırda açılır (Notepad++ doğrudan oraya atlar).
  Düzenleyiciyi *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}* içinde seçin; seçilmemişse
  varsayılan metin düzenleyici kullanılır.
- **Önizlemede çift tıklama** (veya *{{Edit here}}*): tıklanan satırın çevresindeki 30 satırla hızlı bir düzenleyici
  açılır. **Ctrl+S** kaydeder, **Esc** kapatır. Dosyanın kodlamasını ve satır sonlarını korur; bu arada başka bir
  program dosyayı değiştirdiyse dosyaya dokunmaz.

<a name="s12"></a>

## 12. Kayıtlı aramalar ve geçmiş

**{{Saved searches}}** (yıldız düğmesi, kaydetmek için **Ctrl+S**, açmak için **Ctrl+O**). Aranan metni, değiştirmeyi,
klasörü, maskeleri, seçenekleri ve filtreleri seçtiğiniz bir adla saklar. Birini açmak, aramayı başlatmadan alanları
doldurur; böylece önce kontrol edebilirsiniz.

**{{History}}.** Her alan son değerlerinizi hatırlar (en fazla 100). Görmek için saat düğmesine tıklayın veya öneri
almak için yazmaya başlayın. *{{&Tools}} → {{History…}}* (**Ctrl+H**) içinde onları düzenleyebilir, sıralayabilir,
kaldırabilir veya temizleyebilirsiniz.

<a name="s13"></a>

## 13. Sonuçları dışa aktarma

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Biçim seçtiğiniz uzantıya göre belirlenir:

- **Excel** (`.xlsx`): vurgulanmış ve filtreli eşleşmeler, ayrıca dosyalar, arama ayarları ve olası hatalar için
  sayfalar;
- **HTML**: her tarayıcı için tek bir sayfa, tıklanabilir yollarla;
- diğer programlar için **CSV**, **JSON** veya **metin**.

Rapor her zaman tüm eşleşmeleri içerir; listede dosya başına gösterilen 300 satırı aşanlar da dahil.

<a name="s14"></a>

## 14. Ayarlar

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Her değişiklik hemen uygulanır.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: dosyalar önce UTF-8 olarak okunur; bu başarısız olursa kodlama otomatik algılanır veya program
  tercih edilen kodlamaları sırayla dener. Bunları yalnızca bazı dosyalar yanlış karakterler gösteriyorsa değiştirin.
- **{{History}}**: her alanın önceki değer listeleri.

**Temalar ve diller.** *{{&View}} → {{Theme}}* 70'ten fazla açık ve koyu tema sunar (üzerine gelince önizleme
gösterir); *{{&View}} → {{Language}}* 47 dil sunar. İkisi de Windows'u izleyebilir (*{{Same as Windows}}*).

**Güncellemeler.** Program açılışta, günde en fazla bir kez, GitHub'a en yeni Release'in hangisi olduğunu sorar;
yalnızca programın adını ve sürümünü gönderir, kişisel veri göndermez. Release daha yeniyse bir mesaj
*{{Download}}* (Release sayfasını tarayıcıda açar: hiçbir şey otomatik olarak indirilmez veya kurulmaz),
*{{Skip this version}}* (o sürüm için artık otomatik bildirim yok) ve *{{Later}}* seçeneklerini sunar.
*{{&Help}} → {{Check for updates…}}* hemen denetler ve sonucu her zaman söyler.
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* içinde *{{Check for updates at startup}}* otomatik denetimi
açar veya kapatır, *{{Check now}}* ise hemen denetler.

**Başka bir bilgisayara taşıma.** *{{&Tools}} → {{Export settings…}}* her şeyi (geçmiş, kayıtlı aramalar, seçenekler)
bir dosyaya kaydeder; *{{&Tools}} → {{Import settings…}}* onu diğer bilgisayara yükler.

**Ayarların yeri:** `%APPDATA%\RegexReplacePro` (kurulum programlı Windows), programın yanı (taşınabilir sürüm),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* klasörü açar.

<a name="s15"></a>

## 15. Komut satırı

`rdr`, betikler ve zamanlanmış görevler için pencereyle aynı motoru kullanır. `rdr --help` tüm seçenekleri listeler.

    rdr "TODO" C:\project -m "*.py;*.js"                arama
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             Excel raporlu düzenli ifade araması
    rdr "old" . -r "new"                                neyin değişeceğini gösterir
    rdr "old" . -r "new" --apply --backup D:\copies     değiştirir ve özgünlerin kopyalarını saklar
    rdr --saved "Ad" -o report.csv                      programda kayıtlı bir aramayı çalıştırır

**`--apply` olmadan hiçbir şey değişmez.** Komut satırından yapılan değiştirmeler pencereden geri alınamaz, bu yüzden
`--backup` kullanın. Çıkış kodları: 0 bulundu, 1 hiçbir şey bulunamadı, 2 hata.

<a name="s16"></a>

## 16. Klavye kısayolları

| Tuş | İşlem |
|---|---|
| Enter (alanlarda) / Ctrl+Enter | {{Search}} |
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
| Boşluk | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Sorular ve sorunlar

**Beklediğim bir dosya sonuçlarda yok.** Dosya maskesini, *{{Exclude}}* alanını, *{{Subfolders}}* seçeneğini ve
*{{Filters}}* düğmesini (etkinken vurgulanır) kontrol edin. *{{Filter results…}}* kutusunun boş olduğunu da kontrol
edin.

**Word, Excel veya PDF dosyaları değişmedi.** Bunlarda yalnızca arama yapılır: program onları hiçbir zaman
değiştirmez.

**Önizlemede garip karakterler.** Dosya alışılmadık bir kodlama kullanıyor: *{{&Tools}} → {{Settings…}} →
{{Encoding}}* içinde ayarlayın.

**“Geçersiz ifade”.** *{{Regex}}* açıkken `( ) [ ] . * + ? \ |` gibi karakterlerin özel anlamı vardır. Onları olduğu
gibi aramak için önlerine `\` koyun (`\.` bir nokta bulur) veya *{{Regex}}* seçeneğini kapatın.

**İlk arama yavaş.** Genellikle virüsten koruma programı her dosyayı açılırken denetler. Aynı klasördeki sonraki
aramalar, arama önbelleği sayesinde çok daha hızlıdır.

**Yanlışlıkla bir şey değiştirdim.** **Ctrl+Z** tuşlarına basın veya dosyaları yedek klasöründen geri alın. (*{{Replacement history}}*: Ctrl+Shift+Z)

**Yeni bir sürüm çıktı ama program bunu söylemiyor.** *{{Check for updates at startup}}* seçeneğinin açık olduğunu
denetleyin (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*) veya *{{&Help}} → {{Check for updates…}}*
kullanın. Denetim için github.com'a internet erişimi gerekir.

**Bir sorun veya fikir bildirmek:** GitHub'da bir [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
açın.

---

RegexReplace Pro özgür yazılımdır (GNU GPL 3.0). İşinize yarıyorsa geliştirilmesini bir
[bağışla](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6) destekleyebilirsiniz.
