# RegexReplace Pro: kullanım kılavuzu

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · **Türkçe** · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

Programın dili istediğiniz zaman *Görünüm → Dil* menüsünden değiştirilebilir.

**Dosya Gezgini'nden arama (Windows).** *Araçlar → Ayarlar → Genel* içinde *Gezgin menüsü*
seçeneğini işaretleyin. Ardından herhangi bir klasöre sağ tıklayıp *RegexReplace Pro ile burada ara*
seçeneğini seçebilirsiniz.

**Güncellemeler.** Yeni bir sürüm çıktığında program size haber verir: bkz. [Bölüm 14](#s14).

<a name="s2"></a>

## 2. Ana pencere

![Ana pencere](screenshots/main.png)

Yukarıdan aşağıya:

| Bölüm | Ne işe yarar |
|---|---|
| **Bul** | Aranan metin veya düzenli ifade. |
| **Değiştir** | Yerine konacak metin. Bulunanı silmek için boş bırakın. |
| **Klasör** | Aramanın yapılacağı klasör. Yazın, *Gözat* ile seçin veya Dosya Gezgini'nden bir klasörü üzerine sürükleyin. |
| **Dosyalar** | Dosya maskeleri: hangi dosyalarda aranacağı, örneğin `*.py;*.js`. Boş, tüm dosyalar demektir. |
| **Hariç tut** | Atlanacak klasörler, örneğin `.git;node_modules`. |
| Seçenek düğmeleri | *Büyük/küçük harf yok say*, *Tam sözcük*, *Regex*, *Nokta = tümü*, *Alt klasörler*, *Arşivler*, *Office*, *PDF* (bkz. [bölüm 4](#s4)). |
| **Ara**, **Tümünü değiştir**, **İşaretlilerde değiştir** | Üç ana komut. |
| Sonuç listesi (solda) | Bulunan her dosya ve altında bulunan satırlar. |
| **Sonuçları süz** | Listenin üstünde, ilgilenmediğiniz sonuçları gizleyen bir kutu. |
| Önizleme (sağda) | Seçili dosya, satır numaraları ve vurgulanmış eşleşmelerle. |
| Durum çubuğu (altta) | İlerleme, geçen süre, dosya ve eşleşme sayısı, *Durdur* düğmesi. |

Alanların yanında küçük düğmeler vardır:

- **saat**: o alana en son yazılan değerler;
- **yıldız**: *Kayıtlı aramalar* ([bölüm 12](#s12));
- **.\*?**: *Regex yardımcısı* ([bölüm 9](#s9));
- **A→B**: *Çoklu değiştirme* ([bölüm 10](#s10));
- **Filtreler**: yalnızca belirli tarih veya boyuttaki dosyalar ([bölüm 5](#s5)).

Sonuçlar ile önizleme arasındaki çizgiyi sürükleyerek boyutlarını değiştirebilirsiniz. **F4** önizlemeyi gizler veya
gösterir (*Görünüm → Önizleme bölmesi*).

<a name="s3"></a>

## 3. İlk aramanız

1. **Bul** alanına aradığınız kelimeyi yazın, örneğin `TODO`.
2. **Klasör** alanında projenizin klasörünü seçin.
3. **Dosyalar** alanına `*.txt` yazın (veya tüm dosyalarda aramak için boş bırakın).
4. **Enter** tuşuna basın veya **Ara** düğmesine tıklayın.

Sonuçlar arama sürerken görünür. **Esc** (veya *Durdur*) aramayı durdurur. Soldaki bir satıra tıklayın; sağdaki
önizleme onu dosyasında gösterir. **F3** ve **Shift+F3** sonraki ve önceki eşleşmeye gider.

*Ara* hiçbir zaman hiçbir şeyi değiştirmez: risk olmadan istediğiniz kadar arama yapabilirsiniz.

<a name="s4"></a>

## 4. Arama seçenekleri

| Seçenek | Anlamı |
|---|---|
| **Büyük/küçük harf yok say** | `Ad`, `ad` ve `AD` aynıdır. |
| **Tam sözcük** | `cat` bulunur ama `category` bulunmaz. Yalnızca düz metin aramasında; düzenli ifadede `\b` kullanın. |
| **Regex** | *Bul* düz metin değil, düzenli ifadedir (Python sözdizimi). |
| **Nokta = tümü** | *Regex* ile nokta `.` satır sonlarıyla da eşleşir, böylece bir eşleşme birden çok satıra yayılabilir. |
| **Alt klasörler** | Seçilen klasörün içindeki klasörlerde de arar. |
| **Arşivler** | `.zip`, `.tar`, `.tar.gz`, `.tgz` ve `.tar.bz2` içinde de arar ve bunların içinde değiştirme yapabilir. |
| **Office** | Word, Excel, PowerPoint ve LibreOffice belgelerinde de arar. **Yalnızca arama.** |
| **PDF** | PDF dosyalarında da arar. **Yalnızca arama.** |

*Office* ve *PDF* belgeleri dosya maskesinde olmasalar da aranır, ancak **hiçbir zaman değiştirilmez**:
değiştirme işlemi onları atlar ve program bunu bildirir.

<a name="s5"></a>

## 5. Dosyaları seçme

**Dosya maskeleri** (*Dosyalar*). Dosya adına uygulanan, `;` ile ayrılmış bir veya daha çok desen:

| Maske | Aranan dosyalar |
|---|---|
| *(boş)* | tüm dosyalar |
| `*.py` | Python dosyaları |
| `*.html;*.css;*.js` | web sayfaları, stiller ve betikler |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` tek bir karakterdir) |

**Hariç tut.** Atlanacak klasörlerin adları, `;` ile ayrılmış, `*` ve `?` kullanılabilir. Varsayılan olarak `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` ve `.vs` atlanır.

**Filtreler** düğmesi:

- **Son (gün) içinde değiştirilen**: yalnızca yeni dosyalar;
- **En küçük boyut / En büyük boyut**: yalnızca belirli boyuttaki dosyalar;
- **.gitignore'un dışladıklarını atla**: programcılar için, projenin `.gitignore` dosyalarına uyar.
- **Dosya şunu da içerir / Dosya şunu içermez**: yalnızca başka bir metni de içeren veya içermeyen dosyalarda arar; arşivlerde bu, içindeki her dosya için geçerlidir.

Filtreler siz temizleyene kadar (*Sıfırla*) etkin kalır. Dosyaları dışarıda bıraktıkları sürece *Filtreler*
düğmesi vurgulanır, böylece açık olduklarını her zaman bilirsiniz.

<a name="s6"></a>

## 6. Sonuçları okuma

Listedeki her dosya kaç eşleşmesi olduğunu gösterir; satırları görmek için açın. Listenin üstündeki özet toplamları
verir.

**Önizleme** tüm dosyayı satır numaraları, karakter kodlaması ve satır sonu türüyle gösterir; her eşleşme vurgulanır.
*Değiştir* doluyken, önizlemenin altındaki bir kutu seçili satırı değişiklikten önce (−) ve sonra (+) gösterir;
böylece hiçbir dosyaya dokunmadan sonucu kontrol edebilirsiniz.

**Sonuçları süz** (listenin üstündeki kutu, **Ctrl+Shift+F**). Siz yazarken yalnızca o metni içeren dosyalar ve
satırlar görünür kalır:

- dosyanın yoluna ve sonuç satırlarının metnine bakar;
- büyük/küçük harf ayırmaz ve metni olduğu gibi alır (düzenli ifade yok: `.py` ".py" demektir);
- bir dosya adı eşleştiğinde o dosyanın tüm satırları görünür kalır;
- kutudaki **×** veya metni silmek her şeyi yeniden gösterir.

Örnekler: binlerce sonuç varken yalnızca *test* klasörlerindeki dosyaları görmek için `\test\`, yalnızca "import"
içeren satırları görmek için `import` yazın.

> **Önemli.** Filtre yalnızca **gördüğünüzü** değiştirir. Neyin değiştirileceğini değiştirmez: *Tümünü değiştir*
> bulunan tüm dosyalarda, *İşaretlilerde değiştir* ise filtrenin gizledikleri de dahil tüm işaretli dosyalarda
> değiştirir. Bir dosyayı dışarıda bırakmak için işaretini kaldırın ve *İşaretlilerde değiştir* kullanın.

Listenin **sağ tık menüsü**: *Düzenleyicide aç*, *Satırları kopyala*, *Dosya yolunu kopyala*, *Seçilenleri işaretle*,
*Seçilenlerin işaretini kaldır*, *Tümünü işaretle*, *Tüm işaretleri kaldır*, *Tümünü genişlet*, *Tümünü daralt*.

**Çok büyük sonuçlar.** Dosya başına en fazla 300 satır ve toplamda 100.000 satır listelenir; bunun ötesinde
eşleşmeler yalnızca sayılır (özet bunu belirtir). Değiştirmeler ve raporlar her zaman tüm eşleşmeleri kapsar.

<a name="s7"></a>

## 7. Değiştirme

İki yol vardır:

- **Tümünü değiştir** (Ctrl+Shift+R): yeniden arar ve işaretli olsun olmasın **bulunan tüm dosyalarda** değiştirir.
- **İşaretlilerde değiştir**: yalnızca sonuçlarda işaretli olanı değiştirir. Her dosyanın ve her satırın kendi onay
  kutusu vardır: aynı kalması gerekenin işaretini kaldırın. **Boşluk** tuşu seçili satırları işaretler veya işaretini
  kaldırır.

**Değiştirme önizlemesi.** Herhangi bir şey yazılmadan önce bir pencere değişiklikleri dosya dosya gösterir. Bunu
*Tümünü değiştir*, *İşaretlilerde değiştir* ve *Çoklu değiştirme* kullanır; *Tümünü değiştir* önce bir arama yapar.
Her dosyada her satırı şimdiki hâliyle (−, eşleşme kırmızı) ve olacağı hâliyle (+, yeni metin yeşil) görürsünüz.
Başlıkta yol, dosyanın toplam içindeki numarası ve kaç dosyanın onaylandığı görünür; pencere ayrıca yedek kopya
yapılıp yapılmayacağını da söyler.

- **Bu dosyada değiştir** (Enter): bu dosyayı onaylar ve sonrakini gösterir;
- **Bu dosyayı atla**: bu dosyayı değiştirmeden bırakır;
- **Kalan tüm dosyalarda değiştir**: bu dosyayı ve sonraki tüm dosyaları onaylar;
- **İptal**: hiçbir şeyi değiştirmez. Onaylanmış dosyalar varsa program önce sorar: *Değiştir* (yalnızca o
  dosyalar), *Hiçbir şeyi değiştirme* veya *İptal* (önizlemeye geri dön).

Sona kadar hiçbir şey yazılmaz. *Office* ve *PDF* belgeleri gösterilmez, çünkü hiçbir zaman değiştirilmezler.
Önizlemeyi kapatmak için *Her değiştirmeden önce bu önizlemeyi göster* işaretini kaldırın; yeniden açmak için
*Araçlar → Ayarlar → Genel → Değiştirme önizlemesi* yolunu kullanın. Önizleme kapalıyken program yalnızca
onay ister ve yedek kopya yapılıp yapılmayacağını söyler.

Önerilen çalışma şekli:

1. *Bul* ve *Değiştir* alanlarını doldurun ve **Ara** düğmesine tıklayın;
2. sonuçlara ve önizlemenin altındaki önce/sonra kutusuna bakın;
3. değişmemesi gerekenlerin işaretini kaldırın;
4. **Tümünü değiştir** veya **İşaretlilerde değiştir** düğmesine tıklayın ve her dosyayı önizleme penceresinde kontrol edin.

Aramadan sonra *Bul* alanını veya seçenekleri değiştirirseniz, *İşaretlilerde değiştir* yeniden arama yapmanızı
ister; böylece işaretlediğinizden başka bir şeyi asla değiştirmez. Aramadan sonra başka bir programın değiştirdiği bir
dosyaya dokunulmaz.

Dosyalar özgün karakter kodlamaları ve özgün satır sonlarıyla (Windows veya Unix) kaydedilir.

<a name="s8"></a>

## 8. Geri alma ve yedekler

- **Geri al** (Ctrl+Z veya *Ara → Son değiştirmeyi geri al*) son değiştirmenin değiştirdiği dosyaları geri
  yükler.
- **Değiştirme geçmişi** (Ctrl+Shift+Z): Son değiştirmelerde değişen dosyaların özgün halleri burada saklanır: program kapatıldıktan sonra da geri yüklenebilirler. Bazı dosyalar sonradan değiştiyse program uyarır ve onları olduğu gibi bırakabilirsiniz. Saklanacak değiştirme sayısı şuradan seçilir: *Araçlar → Ayarlar → Genel → Değiştirme geçmişi*.
- **Yedekler**: *Araçlar → Ayarlar → Genel → Yedek klasörü* içinde bir klasör seçin. Her dosya
  değiştirilmeden önce klasör yapısıyla birlikte oraya kopyalanır. Bu kopyalar program kapandıktan sonra da kalır.

Önemli işler için bir yedek klasörü ayarlayın veya Git gibi bir sürüm denetim sistemi kullanın.

<a name="s9"></a>

## 9. Düzenli ifadeler

Düzenli ifadeleri (Python'un `re` sözdizimi) kullanmak için **Regex** seçeneğini açın. Birkaç örnek:

| İfade | Bulduğu |
|---|---|
| `colou?r` | `color` ve `colour` |
| `\d+` | bir veya daha çok rakam |
| `\bv\d+\.\d+` | `v1.2`, `v10.0` gibi sürümler |
| `^\s*#` | `#` ile başlayan satırlar (yorumlar) |
| `\w+@\w+\.\w+` | basit e-posta adresleri |
| `(\d{2})/(\d{2})/(\d{4})` | `31/12/2026` gibi tarihler, üç grupla |

**Gruplarla değiştirme.** *Değiştir* içinde `\1` **eşleşmenin tamamıdır**; `\2`, `\3`, … ise ifadenizdeki parantez
içi gruplardır, sırayla. Örnek: `31/12/2026` değerini `2026-12-31` yapmak için:

- Bul: `(\d{2})/(\d{2})/(\d{4})`
- Değiştir: `\4-\3-\2`

Değiştirmedeki `\n` bir satır sonudur. *Regex* kapalıyken değiştirme metni tam yazıldığı gibi kullanılır.

| Değiştir | |
|---|---|
| `\U` | buradan \E konumuna kadar: büyük harf |
| `\L` | buradan \E konumuna kadar: küçük harf |
| `\E` | \U veya \L sonu |
| `\u` | sonraki harf büyük |
| `\l` | sonraki harf küçük |
| `\i` | sayaç: 1, 2, 3… (her dosyada baştan başlar) |
| `\i{001}` | başında sıfır olan sayaç: 001, 002 |
| `\i{10,5}` | 10’dan başlayan, 5’er artan sayaç |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Regex yardımcısı** (**F2** veya *.\*?* düğmesi). İfadenizi parça parça açıklar, kendi metniniz üzerinde denemenizi
sağlar ve hiçbir dosyaya dokunmadan değiştirmenin sonucunu gösterir. Solda e-posta adresleri, URL'ler, tarihler,
sayılar ve daha fazlası için hazır desenler vardır.

![Düzenli ifade yardımcısı](screenshots/regex-helper.png)

**Düzenli ifadeler eğitimi** (**F1**, *Yardım → Düzenli ifadeler eğitimi*). Temellerden gruplarla değiştirmeye kadar on bir
kısa ders. Her örnek tek tıkla yardımcıda açılır.

<a name="s10"></a>

## 10. Çoklu değiştirme

**A→B** düğmesi (veya **Ctrl+M**): *Çoklu değiştirme*. Tek geçişte birlikte uygulanan bul → değiştir çiftlerinin
listesi.

- Her satırın kendi *Regex*, *Büyük/küçük harf yok say* ve *Tam sözcük* seçenekleri vardır.
- Tüm satırlar özgün metin üzerinde çalışır, bu yüzden `A→B` ve `B→A` iki kelimenin yerini gerçekten değiştirir.
- İki satır çakışan metin bulduğunda önce başlayan, sonra daha uzun olan kazanır.
- Excel'den satır yapıştırabilir veya listeyi CSV olarak içe ve dışa aktarabilirsiniz (*İçe aktar*,
  *Dışa aktar*).
- **Ara** neyin değişeceğini gösterir; **Tümünü değiştir** listeyi uygular.

Örnek: bütün bir web sitesinde üç etiketi tek seferde çevirmek:

| Bul | Değiştir |
|---|---|
| `Home` | `Ana Sayfa` |
| `Contact us` | `Bize Ulaşın` |
| `Search` | `Ara` |

<a name="s11"></a>

## 11. Dosyaları düzenleme

- **Bir sonuç satırına çift tıklama**: dosya düzenleyicinizde o satırda açılır (Notepad++ doğrudan oraya atlar).
  Düzenleyiciyi *Araçlar → Ayarlar → Genel → Harici düzenleyici* içinde seçin; seçilmemişse
  varsayılan metin düzenleyici kullanılır.
- **Önizlemede çift tıklama** (veya *Burada düzenle*): tıklanan satırın çevresindeki 30 satırla hızlı bir düzenleyici
  açılır. **Ctrl+S** kaydeder, **Esc** kapatır. Dosyanın kodlamasını ve satır sonlarını korur; bu arada başka bir
  program dosyayı değiştirdiyse dosyaya dokunmaz.

<a name="s12"></a>

## 12. Kayıtlı aramalar ve geçmiş

**Kayıtlı aramalar** (yıldız düğmesi, kaydetmek için **Ctrl+S**, açmak için **Ctrl+O**). Aranan metni, değiştirmeyi,
klasörü, maskeleri, seçenekleri ve filtreleri seçtiğiniz bir adla saklar. Birini açmak, aramayı başlatmadan alanları
doldurur; böylece önce kontrol edebilirsiniz.

**Geçmiş.** Her alan son değerlerinizi hatırlar (en fazla 100). Görmek için saat düğmesine tıklayın veya öneri
almak için yazmaya başlayın. *Araçlar → Geçmiş* (**Ctrl+H**) içinde onları düzenleyebilir, sıralayabilir,
kaldırabilir veya temizleyebilirsiniz.

<a name="s13"></a>

## 13. Sonuçları dışa aktarma

*Dosya → Sonuçları dışa aktar* (**Ctrl+E**). Biçim seçtiğiniz uzantıya göre belirlenir:

- **Excel** (`.xlsx`): vurgulanmış ve filtreli eşleşmeler, ayrıca dosyalar, arama ayarları ve olası hatalar için
  sayfalar;
- **HTML**: her tarayıcı için tek bir sayfa, tıklanabilir yollarla;
- diğer programlar için **CSV**, **JSON** veya **metin**.

Rapor her zaman tüm eşleşmeleri içerir; listede dosya başına gösterilen 300 satırı aşanlar da dahil.

<a name="s14"></a>

## 14. Ayarlar

*Araçlar → Ayarlar* (**Ctrl+,**). Her değişiklik hemen uygulanır.

- **Genel**: *Harici düzenleyici*, *Yedek klasörü*, *Değiştirme geçmişi*, *Tema*, *Dil*, *Arama önbelleği*,
  *Arama işlemleri*, *Gezgin menüsü*, *Güncellemeler*.
- **Kodlama**: dosyalar önce UTF-8 olarak okunur; bu başarısız olursa kodlama otomatik algılanır veya program
  tercih edilen kodlamaları sırayla dener. Bunları yalnızca bazı dosyalar yanlış karakterler gösteriyorsa değiştirin.
- **Geçmiş**: her alanın önceki değer listeleri.

**Temalar ve diller.** *Görünüm → Tema* 70'ten fazla açık ve koyu tema sunar (üzerine gelince önizleme
gösterir); *Görünüm → Dil* 47 dil sunar. İkisi de Windows'u izleyebilir (*Windows ile aynı*).

**Güncellemeler.** Program açılışta, günde en fazla bir kez, GitHub'a en yeni Release'in hangisi olduğunu sorar;
yalnızca programın adını ve sürümünü gönderir, kişisel veri göndermez. Release daha yeniyse bir mesaj
*İndir* (Release sayfasını tarayıcıda açar: hiçbir şey otomatik olarak indirilmez veya kurulmaz),
*Bu sürümü atla* (o sürüm için artık otomatik bildirim yok) ve *Daha sonra* seçeneklerini sunar.
*Yardım → Güncellemeleri denetle* hemen denetler ve sonucu her zaman söyler.
*Araçlar → Ayarlar → Genel → Güncellemeler* içinde *Başlangıçta güncellemeleri denetle* otomatik denetimi
açar veya kapatır, *Şimdi denetle* ise hemen denetler.

**Başka bir bilgisayara taşıma.** *Araçlar → Ayarları dışa aktar* her şeyi (geçmiş, kayıtlı aramalar, seçenekler)
bir dosyaya kaydeder; *Araçlar → Ayarları içe aktar* onu diğer bilgisayara yükler.

**Ayarların yeri:** `%APPDATA%\RegexReplacePro` (kurulum programlı Windows), programın yanı (taşınabilir sürüm),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Araçlar → Ayarlar klasörünü aç* klasörü açar.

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
| Enter (alanlarda) / Ctrl+Enter | Ara |
| Esc | Durdur |
| F3 / Shift+F3 | Sonraki eşleşme / Önceki eşleşme |
| Ctrl+F | Arama alanı |
| Ctrl+Shift+F | Sonuçları süz |
| Ctrl+Shift+R | Tümünü değiştir |
| Ctrl+Z | Son değiştirmeyi geri al |
| Ctrl+Shift+Z | Değiştirme geçmişi |
| Ctrl+M | Çoklu değiştirme |
| Ctrl+S / Ctrl+O | Bu aramayı kaydet / Kayıtlı aramalar |
| Ctrl+E | Sonuçları dışa aktar |
| Ctrl+H | Geçmiş |
| Ctrl+, | Ayarlar |
| F1 | Düzenli ifadeler eğitimi |
| F2 | Regex yardımcısı |
| F4 | Önizleme bölmesi |
| Enter (Değiştirme önizlemesi) | Bu dosyada değiştir |
| Boşluk | Seçilenleri işaretle / Seçilenlerin işaretini kaldır |
| Ctrl+Q | Çıkış |

<a name="s17"></a>

## 17. Sorular ve sorunlar

**Beklediğim bir dosya sonuçlarda yok.** Dosya maskesini, *Hariç tut* alanını, *Alt klasörler* seçeneğini ve
*Filtreler* düğmesini (etkinken vurgulanır) kontrol edin. *Sonuçları süz* kutusunun boş olduğunu da kontrol
edin.

**Word, Excel veya PDF dosyaları değişmedi.** Bunlarda yalnızca arama yapılır: program onları hiçbir zaman
değiştirmez.

**Önizlemede garip karakterler.** Dosya alışılmadık bir kodlama kullanıyor: *Araçlar → Ayarlar →
Kodlama* içinde ayarlayın.

**“Geçersiz ifade”.** *Regex* açıkken `( ) [ ] . * + ? \ |` gibi karakterlerin özel anlamı vardır. Onları olduğu
gibi aramak için önlerine `\` koyun (`\.` bir nokta bulur) veya *Regex* seçeneğini kapatın.

**İlk arama yavaş.** Genellikle virüsten koruma programı her dosyayı açılırken denetler. Aynı klasördeki sonraki
aramalar, arama önbelleği sayesinde çok daha hızlıdır.

**Yanlışlıkla bir şey değiştirdim.** **Ctrl+Z** tuşlarına basın veya dosyaları yedek klasöründen geri alın. (*Değiştirme geçmişi*: Ctrl+Shift+Z)

**Yeni bir sürüm çıktı ama program bunu söylemiyor.** *Başlangıçta güncellemeleri denetle* seçeneğinin açık olduğunu
denetleyin (*Araçlar → Ayarlar → Genel → Güncellemeler*) veya *Yardım → Güncellemeleri denetle*
kullanın. Denetim için github.com'a internet erişimi gerekir.

**Bir sorun veya fikir bildirmek:** GitHub'da bir [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
açın.

---

RegexReplace Pro özgür yazılımdır (GNU GPL 3.0). İşinize yarıyorsa geliştirilmesini bir
[bağışla](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6) destekleyebilirsiniz.
