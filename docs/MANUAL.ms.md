# RegexReplace Pro: manual pengguna

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · **Bahasa Melayu** · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Manual ini menerangkan langkah demi langkah cara menggunakan program. Butang dan menu dinamakan seperti yang
dipaparkan oleh program dalam bahasa ini. Senarai ciri, muat turun dan cara membina daripada kod sumber terdapat dalam
[README](../README.md).

## Kandungan

1. [Pemasangan dan permulaan](#s1)
2. [Tetingkap utama](#s2)
3. [Carian pertama anda](#s3)
4. [Pilihan carian](#s4)
5. [Memilih fail](#s5)
6. [Membaca keputusan](#s6)
7. [Menggantikan](#s7)
8. [Buat asal dan sandaran](#s8)
9. [Ungkapan nalar](#s9)
10. [Penggantian berbilang](#s10)
11. [Menyunting fail](#s11)
12. [Carian tersimpan dan sejarah](#s12)
13. [Mengeksport keputusan](#s13)
14. [Tetapan](#s14)
15. [Baris arahan](#s15)
16. [Pintasan papan kekunci](#s16)
17. [Soalan dan masalah](#s17)

---

<a name="s1"></a>

## 1. Pemasangan dan permulaan

Muat turun fail untuk sistem anda daripada halaman
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, pemasang** (`…-setup.exe`): jalankannya, pilih bahasa dan sama ada untuk memasang bagi diri anda sahaja
  (tanpa kata laluan pentadbir) atau untuk semua pengguna. Anda boleh menambah ikon pada desktop.
- **Windows, mudah alih** (`…-windows-x64.zip`): nyahzipkannya di mana-mana, malah pada pemacu USB, dan mulakan
  `RegexReplacePro.exe`. Tetapan disimpan dalam `settings.dat`, di sebelah program.
- **Linux**: jadikan fail `.AppImage` boleh laku (`chmod +x`) dan klik dua kali padanya.
- **macOS**: buka `.dmg` dan seret aplikasi ke *Aplikasi*. Kali pertama, klik kanan dan pilih *Buka*.

Pada Windows program ditandatangani dengan sijil peribadi, jadi Windows mungkin memaparkan *penerbit tidak diketahui*.
Jika SmartScreen muncul, klik *Maklumat lanjut → Jalankan juga*.

Bahasa program boleh ditukar pada bila-bila masa dalam *Paparan → Bahasa*.

**Mencari daripada File Explorer (Windows).** Dalam *Alat → Tetapan → Umum* tandakan
*Menu Explorer*. Selepas itu anda boleh klik kanan pada mana-mana folder dan memilih
*Cari di sini dengan RegexReplace Pro*.

**Kemas kini.** Program memberitahu anda apabila versi baharu keluar: lihat [bab 14](#s14).

<a name="s2"></a>

## 2. Tetingkap utama

![Tetingkap utama](screenshots/main.png)

Dari atas ke bawah:

| Bahagian | Kegunaannya |
|---|---|
| **Cari** | Teks atau ungkapan nalar yang dicari. |
| **Ganti** | Teks pengganti. Biarkan kosong untuk memadam apa yang ditemui. |
| **Dalam folder** | Folder tempat carian dibuat. Taipkannya, pilih dengan *Semak imbas* atau seret folder dari File Explorer ke sini. |
| **Fail** | Topeng fail: fail mana yang dicari, contohnya `*.py;*.js`. Kosong bermakna semua fail. |
| **Kecualikan** | Folder yang dilangkau, contohnya `.git;node_modules`. |
| Butang pilihan | *Abaikan huruf besar/kecil*, *Perkataan penuh*, *Regex*, *Titik = semua*, *Subfolder*, *Arkib*, *Office*, *PDF* (lihat [bab 4](#s4)). |
| **Cari**, **Ganti semua**, **Ganti dalam yang ditanda** | Tiga arahan utama. |
| Senarai keputusan (kiri) | Setiap fail yang ditemui, dengan baris yang ditemui di bawahnya. |
| **Tapis hasil** | Kotak di atas senarai yang menyembunyikan keputusan yang tidak anda perlukan. |
| Pratonton (kanan) | Fail yang dipilih, dengan nombor baris dan padanan diserlahkan. |
| Bar status (bawah) | Kemajuan, masa berlalu, bilangan fail dan padanan, butang *Henti*. |

Di sebelah medan terdapat butang kecil:

- **jam**: entri terakhir yang ditaip dalam medan itu;
- **bintang**: *Carian disimpan* ([bab 12](#s12));
- **.\*?**: *Bantuan regex* ([bab 9](#s9));
- **A→B**: *Penggantian berbilang* ([bab 10](#s10));
- **Penapis**: hanya fail dengan tarikh atau saiz tertentu ([bab 5](#s5)).

Anda boleh menyeret garisan di antara keputusan dan pratonton untuk mengubah saiznya. **F4** menyembunyikan atau
memaparkan pratonton (*Paparan → Panel pratonton*).

<a name="s3"></a>

## 3. Carian pertama anda

1. Dalam **Cari** taipkan perkataan yang anda cari, contohnya `TODO`.
2. Dalam **Dalam folder** pilih folder projek anda.
3. Dalam **Fail** taipkan `*.txt` (atau biarkan kosong untuk mencari dalam semua fail).
4. Tekan **Enter** atau klik **Cari**.

Keputusan muncul semasa carian berjalan. **Esc** (atau *Henti*) menghentikannya. Klik satu baris di sebelah kiri
dan pratonton di sebelah kanan memaparkannya dalam failnya; **F3** dan **Shift+F3** pergi ke padanan seterusnya dan
sebelumnya.

*Cari* tidak pernah mengubah apa-apa: anda boleh mencari seberapa kerap yang anda mahu tanpa risiko.

<a name="s4"></a>

## 4. Pilihan carian

| Pilihan | Maksud |
|---|---|
| **Abaikan huruf besar/kecil** | `Nama`, `nama` dan `NAMA` dianggap sama. |
| **Perkataan penuh** | Menemui `cat` tetapi bukan `category`. Hanya untuk carian teks biasa; dalam regex gunakan `\b`. |
| **Regex** | *Cari* ialah ungkapan nalar (sintaks Python), bukan teks biasa. |
| **Titik = semua** | Dengan *Regex*, titik `.` juga sepadan dengan hujung baris, jadi satu padanan boleh merentasi beberapa baris. |
| **Subfolder** | Juga mencari dalam folder di dalam folder yang dipilih. |
| **Arkib** | Juga mencari di dalam `.zip`, `.tar`, `.tar.gz`, `.tgz` dan `.tar.bz2`, dan boleh menggantikan di dalamnya. |
| **Office** | Juga mencari dalam dokumen Word, Excel, PowerPoint dan LibreOffice. **Carian sahaja.** |
| **PDF** | Juga mencari dalam fail PDF. **Carian sahaja.** |

Dokumen *Office* dan *PDF* tetap dicari walaupun tiada dalam topeng fail, tetapi **tidak pernah diubah**:
penggantian melangkaunya, dan program memaklumkannya.

<a name="s5"></a>

## 5. Memilih fail

**Topeng fail** (*Fail*). Satu atau lebih corak dipisahkan dengan `;`, digunakan pada nama fail:

| Topeng | Fail yang dicari |
|---|---|
| *(kosong)* | semua fail |
| `*.py` | fail Python |
| `*.html;*.css;*.js` | halaman web, gaya dan skrip |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` ialah satu aksara) |

**Kecualikan.** Nama folder yang dilangkau, dipisahkan dengan `;`, dengan `*` dan `?` dibenarkan. Secara lalai `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` dan `.vs` dilangkau.

Butang **Penapis**:

- **Diubah dalam (hari) terakhir**: hanya fail terkini;
- **Saiz minimum / Saiz maksimum**: hanya fail dengan saiz tertentu;
- **Langkau yang dikecualikan .gitignore**: untuk pengatur cara, mengikut fail `.gitignore` projek.
- **Fail juga mengandungi / Fail tidak mengandungi**: hanya mencari dalam fail yang juga mengandungi, atau tidak mengandungi, teks lain; dalam arkib ini terpakai pada setiap fail di dalamnya.

Penapis kekal aktif sehingga anda mengosongkannya (*Tetapkan semula*). Selagi penapis mengecualikan fail, butang
*Penapis* diserlahkan, jadi anda sentiasa tahu ia sedang aktif.

<a name="s6"></a>

## 6. Membaca keputusan

Setiap fail dalam senarai menunjukkan bilangan padanannya; bukanya untuk melihat baris. Ringkasan di atas senarai
memberikan jumlahnya.

**Pratonton** memaparkan seluruh fail dengan nombor baris, pengekodan dan jenis hujung baris, dengan setiap padanan
diserlahkan. Apabila *Ganti* diisi, sebuah kotak di bawah pratonton memaparkan baris yang dipilih sebelum (−) dan
selepas (+) perubahan, supaya anda boleh menyemak hasilnya sebelum mana-mana fail disentuh.

**Tapis hasil** (kotak di atas senarai, **Ctrl+Shift+F**). Semasa anda menaip, hanya fail dan baris yang
mengandungi teks itu kekal kelihatan:

- ia melihat laluan fail dan teks baris keputusan;
- ia tidak membezakan huruf besar dan kecil dan membaca teks secara harfiah (tanpa regex: `.py` bermakna ".py");
- apabila nama fail sepadan, semua barisnya kekal kelihatan;
- **×** dalam kotak, atau memadam teks, memaparkan semuanya semula.

Contoh: dengan ribuan keputusan, taip `\test\` untuk melihat hanya fail dalam folder *test*, atau `import` untuk melihat
hanya baris yang mengandungi "import".

> **Penting.** Penapis hanya mengubah **apa yang anda lihat**. Ia tidak mengubah apa yang digantikan:
> *Ganti semua* menggantikan dalam semua fail yang ditemui, dan *Ganti dalam yang ditanda* dalam semua fail yang
> ditanda, termasuk yang disembunyikan oleh penapis. Untuk mengecualikan fail, nyahtandanya dan gunakan
> *Ganti dalam yang ditanda*.

**Menu klik kanan** senarai: *Buka dalam editor*, *Salin baris*, *Salin laluan fail*, *Tanda yang dipilih*,
*Nyahtanda yang dipilih*, *Tanda semua*, *Nyahtanda semua*, *Kembangkan semua*, *Runtuhkan semua*.

**Keputusan yang sangat besar.** Paling banyak 300 baris setiap fail dan 100,000 baris kesemuanya dipaparkan;
selebihnya padanan hanya dikira (ringkasan memaklumkannya). Penggantian dan laporan sentiasa merangkumi semua padanan.

<a name="s7"></a>

## 7. Menggantikan

Terdapat dua cara:

- **Ganti semua** (Ctrl+Shift+R): mencari semula dan menggantikan **dalam semua fail yang ditemui**, ditanda atau
  tidak.
- **Ganti dalam yang ditanda**: hanya menggantikan apa yang ditanda dalam keputusan. Setiap fail dan setiap baris
  mempunyai kotak tandanya sendiri: nyahtanda apa yang mesti kekal sama. **Jarak** menanda atau menyahtanda baris
  yang dipilih.

**Pratonton penggantian.** Sebelum apa-apa ditulis, satu tetingkap menunjukkan perubahan satu fail demi satu fail. Ia
digunakan oleh *Ganti semua*, *Ganti dalam yang ditanda* dan *Penggantian berbilang*; *Ganti semua* membuat
carian dahulu. Bagi setiap fail anda melihat setiap baris seperti sekarang (−, padanan berwarna merah) dan seperti
yang akan jadi (+, gantian berwarna hijau). Pengepala menunjukkan laluan, nombor fail daripada jumlah dan berapa fail
yang telah disahkan; tetingkap juga memberitahu sama ada salinan sandaran akan dibuat.

- **Ganti dalam fail ini** (Enter): mengesahkan fail ini dan menunjukkan fail seterusnya;
- **Langkau fail ini**: membiarkan fail ini tanpa perubahan;
- **Ganti dalam semua fail yang tinggal**: mengesahkan fail ini dan semua fail seterusnya;
- **Batal**: tidak menggantikan apa-apa. Jika ada fail yang telah disahkan, program bertanya dahulu:
  *Ganti* (hanya fail-fail itu), *Jangan ganti apa-apa* atau *Batal* (kembali ke pratonton).

Tiada apa-apa ditulis sehingga akhir. Dokumen *Office* dan *PDF* tidak ditunjukkan, kerana ia tidak pernah
diubah. Nyahtanda *Tunjukkan pratonton ini sebelum setiap penggantian* untuk mematikan pratonton, dan hidupkannya semula di
*Alat → Tetapan → Umum → Pratonton penggantian*. Tanpa pratonton, program hanya meminta pengesahan
dan memberitahu sama ada salinan sandaran akan dibuat.

Cara kerja yang disyorkan:

1. isi *Cari* dan *Ganti* dan klik **Cari**;
2. lihat keputusan dan kotak sebelum/selepas di bawah pratonton;
3. nyahtanda apa yang tidak boleh berubah;
4. klik **Ganti semua** atau **Ganti dalam yang ditanda** dan semak setiap fail dalam tetingkap pratonton.

Jika anda menukar *Cari* atau pilihan selepas carian, *Ganti dalam yang ditanda* meminta anda mencari semula, supaya
ia tidak pernah menggantikan sesuatu selain apa yang anda tanda. Fail yang diubah oleh program lain selepas carian
tidak disentuh.

Fail disimpan dengan pengekodan asal dan hujung baris asalnya (Windows atau Unix).

<a name="s8"></a>

## 8. Buat asal dan sandaran

- **Buat asal** (Ctrl+Z, atau *Cari → Buat asal gantian terakhir*) memulihkan fail yang diubah oleh penggantian
  terakhir.
- **Sejarah penggantian** (Ctrl+Shift+Z): Fail asal yang diubah oleh penggantian terakhir disimpan di sini: anda boleh memulihkannya walaupun selepas program ditutup. Jika sesetengah fail diubah kemudian, program memberi amaran dan anda boleh membiarkannya seperti sedia ada. Bilangan penggantian yang disimpan dipilih di *Alat → Tetapan → Umum → Sejarah penggantian*.
- **Sandaran**: dalam *Alat → Tetapan → Umum → Folder sandaran* pilih sebuah folder. Setiap fail
  disalin ke sana, bersama struktur foldernya, sebelum diubah. Salinan ini kekal selepas program ditutup.

Untuk kerja penting, tetapkan folder sandaran atau gunakan sistem kawalan versi seperti Git.

<a name="s9"></a>

## 9. Ungkapan nalar

Hidupkan **Regex** untuk menggunakan ungkapan nalar (sintaks `re` Python). Beberapa contoh:

| Ungkapan | Menemui |
|---|---|
| `colou?r` | `color` dan `colour` |
| `\d+` | satu atau lebih digit |
| `\bv\d+\.\d+` | versi seperti `v1.2`, `v10.0` |
| `^\s*#` | baris yang bermula dengan `#` (ulasan) |
| `\w+@\w+\.\w+` | alamat e-mel ringkas |
| `(\d{2})/(\d{2})/(\d{4})` | tarikh seperti `31/12/2026`, dengan tiga kumpulan |

**Penggantian dengan kumpulan.** Dalam *Ganti*, `\1` ialah **keseluruhan padanan**, dan `\2`, `\3`, … ialah
kumpulan dalam kurungan dalam ungkapan anda, mengikut urutan. Contoh: untuk menukar `31/12/2026` kepada `2026-12-31`:

- Cari: `(\d{2})/(\d{2})/(\d{4})`
- Ganti: `\4-\3-\2`

`\n` dalam penggantian ialah hujung baris. Tanpa *Regex*, penggantian digunakan tepat seperti yang ditulis.

| Ganti | |
|---|---|
| `\U` | dari sini hingga \E: huruf besar |
| `\L` | dari sini hingga \E: huruf kecil |
| `\E` | akhir \U atau \L |
| `\u` | huruf seterusnya huruf besar |
| `\l` | huruf seterusnya huruf kecil |
| `\i` | pembilang: 1, 2, 3… (bermula semula dalam setiap fail) |
| `\i{001}` | pembilang dengan sifar di hadapan: 001, 002 |
| `\i{10,5}` | pembilang dari 10, bertambah 5 setiap kali |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Bantuan regex** (**F2** atau butang *.\*?*). Menerangkan ungkapan anda sedikit demi sedikit, membolehkan anda
mencubanya pada teks anda sendiri, dan memaparkan hasil penggantian sebelum mana-mana fail disentuh. Di sebelah kiri
terdapat corak sedia ada untuk e-mel, URL, tarikh, nombor dan banyak lagi.

![Pembantu regex](screenshots/regex-helper.png)

**Tutorial ungkapan nalar** (**F1**, *Bantuan → Tutorial ungkapan nalar*). Sebelas pelajaran ringkas, daripada asas hingga
penggantian dengan kumpulan. Setiap contoh dibuka dalam pembantu dengan satu klik.

<a name="s10"></a>

## 10. Penggantian berbilang

Butang **A→B** (atau **Ctrl+M**): *Penggantian berbilang*. Senarai pasangan cari → ganti, digunakan bersama dalam satu
laluan.

- Setiap baris mempunyai pilihan *Regex*, *Abaikan huruf besar/kecil* dan *Perkataan penuh* sendiri.
- Semua baris bekerja pada teks asal, jadi `A→B` dan `B→A` benar-benar menukar dua perkataan.
- Apabila dua baris menemui teks yang bertindih, yang bermula dahulu menang, kemudian yang lebih panjang.
- Anda boleh menampal baris daripada Excel, atau mengimport dan mengeksport senarai sebagai CSV (*Import*,
  *Eksport*).
- **Cari** menunjukkan apa yang akan berubah; **Ganti semua** menggunakan senarai.

Contoh: menterjemah tiga label di seluruh laman web sekali gus:

| Cari | Ganti |
|---|---|
| `Home` | `Laman Utama` |
| `Contact us` | `Hubungi kami` |
| `Search` | `Cari` |

<a name="s11"></a>

## 11. Menyunting fail

- **Klik dua kali pada baris keputusan**: fail dibuka dalam editor anda pada baris itu (Notepad++ terus melompat ke
  sana). Pilih editor dalam *Alat → Tetapan → Umum → Editor luaran*; tanpanya, editor teks
  lalai digunakan.
- **Klik dua kali dalam pratonton** (atau *Sunting di sini*): editor pantas dibuka dengan 30 baris di sekitar baris yang
  diklik. **Ctrl+S** menyimpan, **Esc** menutup. Ia mengekalkan pengekodan dan hujung baris fail, dan tidak menyentuh
  fail jika program lain telah mengubahnya sementara itu.

<a name="s12"></a>

## 12. Carian tersimpan dan sejarah

**Carian disimpan** (butang bintang, **Ctrl+S** untuk menyimpan, **Ctrl+O** untuk membuka). Ia menyimpan teks yang
dicari, pengganti, folder, topeng, pilihan dan penapis di bawah nama pilihan anda. Membuka salah satunya mengisi medan
tanpa memulakan carian, supaya anda boleh menyemaknya dahulu.

**Sejarah.** Setiap medan mengingati entri terakhir anda (sehingga 100). Klik butang jam untuk melihatnya, atau
mula menaip untuk mendapatkan cadangan. Dalam *Alat → Sejarah* (**Ctrl+H**) anda boleh menyunting, menyusun
semula, membuang atau mengosongkannya.

<a name="s13"></a>

## 13. Mengeksport keputusan

*Fail → Eksport hasil* (**Ctrl+E**). Format mengikut sambungan yang anda pilih:

- **Excel** (`.xlsx`): padanan diserlahkan dan dengan penapis, serta helaian dengan fail, tetapan carian dan ralat jika
  ada;
- **HTML**: satu halaman untuk mana-mana pelayar, dengan laluan yang boleh diklik;
- **CSV**, **JSON** atau **teks**, untuk program lain.

Laporan sentiasa mengandungi semua padanan, termasuk yang melebihi 300 baris setiap fail yang dipaparkan dalam senarai.

<a name="s14"></a>

## 14. Tetapan

*Alat → Tetapan* (**Ctrl+,**). Setiap perubahan berkuat kuasa serta-merta.

- **Umum**: *Editor luaran*, *Folder sandaran*, *Sejarah penggantian*, *Tema*, *Bahasa*, *Cache carian*,
  *Proses carian*, *Menu Explorer*, *Kemas kini*.
- **Pengekodan**: fail dibaca dahulu sebagai UTF-8; jika gagal, pengekodan dikesan secara automatik, atau program
  mencuba pengekodan pilihan mengikut urutan. Ubahnya hanya jika sesetengah fail memaparkan aksara yang salah.
- **Sejarah**: senarai entri terdahulu bagi setiap medan.

**Tema dan bahasa.** *Paparan → Tema* menawarkan lebih 70 tema cerah dan gelap (menuding memaparkan pratonton);
*Paparan → Bahasa* menawarkan 47 bahasa. Kedua-duanya boleh mengikut Windows (*Sama seperti Windows*).

**Kemas kini.** Semasa bermula, paling banyak sekali sehari, program bertanya kepada GitHub Release mana yang
terkini; ia hanya menghantar nama dan versi program, tiada data peribadi. Jika Release lebih baharu, satu mesej
menawarkan *Muat turun* (membuka halaman Release dalam pelayar: tiada apa-apa dimuat turun atau dipasang secara
automatik), *Langkau versi ini* (tiada lagi notis automatik untuk versi itu) dan *Kemudian*.
*Bantuan → Semak kemas kini* menyemak serta-merta dan sentiasa memberitahu keputusannya. Dalam
*Alat → Tetapan → Umum → Kemas kini*, *Semak kemas kini semasa permulaan* menghidupkan atau
mematikan semakan automatik, dan *Semak sekarang* menyemak serta-merta.

**Berpindah ke PC lain.** *Alat → Eksport tetapan* menyimpan semuanya (sejarah, carian tersimpan, pilihan)
ke dalam satu fail; *Alat → Import tetapan* memuatkannya pada PC lain.

**Lokasi tetapan:** `%APPDATA%\RegexReplacePro` (Windows dengan pemasang), di sebelah program (versi mudah alih),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Alat → Buka folder tetapan* membukanya.

<a name="s15"></a>

## 15. Baris arahan

`rdr` menggunakan enjin yang sama dengan tetingkap, untuk skrip dan tugas berjadual. `rdr --help` menyenaraikan semua
pilihan.

    rdr "TODO" C:\project -m "*.py;*.js"                carian
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             carian regex, dengan laporan Excel
    rdr "old" . -r "new"                                menunjukkan apa yang akan berubah
    rdr "old" . -r "new" --apply --backup D:\copies     menggantikan, menyimpan salinan fail asal
    rdr --saved "Nama" -o report.csv                    menjalankan carian yang disimpan dalam program

**Tanpa `--apply` tiada apa yang diubah.** Penggantian daripada baris arahan tidak boleh dibuat asal daripada
tetingkap, jadi gunakan `--backup`. Kod keluar: 0 ditemui, 1 tiada apa ditemui, 2 ralat.

<a name="s16"></a>

## 16. Pintasan papan kekunci

| Kekunci | Tindakan |
|---|---|
| Enter (dalam medan) / Ctrl+Enter | Cari |
| Esc | Henti |
| F3 / Shift+F3 | Padanan seterusnya / Padanan sebelumnya |
| Ctrl+F | Medan carian |
| Ctrl+Shift+F | Tapis hasil |
| Ctrl+Shift+R | Ganti semua |
| Ctrl+Z | Buat asal gantian terakhir |
| Ctrl+Shift+Z | Sejarah penggantian |
| Ctrl+M | Penggantian berbilang |
| Ctrl+S / Ctrl+O | Simpan carian ini / Carian disimpan |
| Ctrl+E | Eksport hasil |
| Ctrl+H | Sejarah |
| Ctrl+, | Tetapan |
| F1 | Tutorial ungkapan nalar |
| F2 | Bantuan regex |
| F4 | Panel pratonton |
| Enter (Pratonton penggantian) | Ganti dalam fail ini |
| Jarak | Tanda yang dipilih / Nyahtanda yang dipilih |
| Ctrl+Q | Keluar |

<a name="s17"></a>

## 17. Soalan dan masalah

**Fail yang saya jangka tiada dalam keputusan.** Semak topeng fail, medan *Kecualikan*, pilihan *Subfolder* dan
butang *Penapis* (diserlahkan apabila aktif). Semak juga bahawa *Tapis hasil* kosong.

**Fail Word, Excel atau PDF tidak berubah.** Fail itu hanya dicari: program tidak pernah mengubahnya.

**Aksara pelik dalam pratonton.** Fail menggunakan pengekodan yang luar biasa: tetapkannya dalam
*Alat → Tetapan → Pengekodan*.

**"Ungkapan tidak sah".** Dengan *Regex* dihidupkan, aksara seperti `( ) [ ] . * + ? \ |` mempunyai makna khas.
Untuk mencarinya secara harfiah, letakkan `\` di hadapannya (`\.` menemui titik) atau matikan *Regex*.

**Carian pertama perlahan.** Biasanya antivirus memeriksa setiap fail apabila dibuka. Carian seterusnya dalam folder
yang sama jauh lebih pantas berkat cache carian.

**Saya tersilap menggantikan sesuatu.** Tekan **Ctrl+Z** (*Sejarah penggantian*: Ctrl+Shift+Z), atau ambil fail daripada folder sandaran.

**Versi baharu sudah keluar tetapi program tidak memberitahu.** Pastikan *Semak kemas kini semasa permulaan* hidup
(*Alat → Tetapan → Umum → Kemas kini*), atau gunakan *Bantuan → Semak kemas kini*. Semakan
memerlukan akses internet ke github.com.

**Melaporkan masalah atau idea:** buka [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) di GitHub.

---

RegexReplace Pro ialah perisian bebas (GNU GPL 3.0). Jika ia berguna kepada anda, anda boleh menyokong pembangunannya
dengan [derma](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
