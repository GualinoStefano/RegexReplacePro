# RegexReplace Pro: manual pengguna

{{LANGUAGES}}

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

Bahasa program boleh ditukar pada bila-bila masa dalam *{{&View}} → {{Language}}*.

**Mencari daripada File Explorer (Windows).** Dalam *{{&Tools}} → {{Settings…}} → {{General}}* tandakan
*{{Explorer menu}}*. Selepas itu anda boleh klik kanan pada mana-mana folder dan memilih
*{{Search here with RegexReplace Pro}}*.

**Kemas kini.** Program memberitahu anda apabila versi baharu keluar: lihat [bab 14](#s14).

<a name="s2"></a>

## 2. Tetingkap utama

![Tetingkap utama](screenshots/main.png)

Dari atas ke bawah:

| Bahagian | Kegunaannya |
|---|---|
| **{{Find}}** | Teks atau ungkapan nalar yang dicari. |
| **{{Replace}}** | Teks pengganti. Biarkan kosong untuk memadam apa yang ditemui. |
| **{{In folder}}** | Folder tempat carian dibuat. Taipkannya, pilih dengan *{{Browse…}}* atau seret folder dari File Explorer ke sini. |
| **{{Files}}** | Topeng fail: fail mana yang dicari, contohnya `*.py;*.js`. Kosong bermakna semua fail. |
| **{{Exclude}}** | Folder yang dilangkau, contohnya `.git;node_modules`. |
| Butang pilihan | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (lihat [bab 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Tiga arahan utama. |
| Senarai keputusan (kiri) | Setiap fail yang ditemui, dengan baris yang ditemui di bawahnya. |
| **{{Filter results…}}** | Kotak di atas senarai yang menyembunyikan keputusan yang tidak anda perlukan. |
| Pratonton (kanan) | Fail yang dipilih, dengan nombor baris dan padanan diserlahkan. |
| Bar status (bawah) | Kemajuan, masa berlalu, bilangan fail dan padanan, butang *{{Stop}}*. |

Di sebelah medan terdapat butang kecil:

- **jam**: entri terakhir yang ditaip dalam medan itu;
- **bintang**: *{{Saved searches}}* ([bab 12](#s12));
- **.\*?**: *{{Regex helper}}* ([bab 9](#s9));
- **A→B**: *{{Multiple replace}}* ([bab 10](#s10));
- **{{Filters}}**: hanya fail dengan tarikh atau saiz tertentu ([bab 5](#s5)).

Anda boleh menyeret garisan di antara keputusan dan pratonton untuk mengubah saiznya. **F4** menyembunyikan atau
memaparkan pratonton (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Carian pertama anda

1. Dalam **{{Find}}** taipkan perkataan yang anda cari, contohnya `TODO`.
2. Dalam **{{In folder}}** pilih folder projek anda.
3. Dalam **{{Files}}** taipkan `*.txt` (atau biarkan kosong untuk mencari dalam semua fail).
4. Tekan **Enter** atau klik **{{Search}}**.

Keputusan muncul semasa carian berjalan. **Esc** (atau *{{Stop}}*) menghentikannya. Klik satu baris di sebelah kiri
dan pratonton di sebelah kanan memaparkannya dalam failnya; **F3** dan **Shift+F3** pergi ke padanan seterusnya dan
sebelumnya.

*{{Search}}* tidak pernah mengubah apa-apa: anda boleh mencari seberapa kerap yang anda mahu tanpa risiko.

<a name="s4"></a>

## 4. Pilihan carian

| Pilihan | Maksud |
|---|---|
| **{{Ignore case}}** | `Nama`, `nama` dan `NAMA` dianggap sama. |
| **{{Whole word}}** | Menemui `cat` tetapi bukan `category`. Hanya untuk carian teks biasa; dalam regex gunakan `\b`. |
| **{{Regex}}** | *{{Find}}* ialah ungkapan nalar (sintaks Python), bukan teks biasa. |
| **{{Dot all}}** | Dengan *{{Regex}}*, titik `.` juga sepadan dengan hujung baris, jadi satu padanan boleh merentasi beberapa baris. |
| **{{Subfolders}}** | Juga mencari dalam folder di dalam folder yang dipilih. |
| **{{Archives}}** | Juga mencari di dalam `.zip`, `.tar`, `.tar.gz`, `.tgz` dan `.tar.bz2`, dan boleh menggantikan di dalamnya. |
| **{{Office}}** | Juga mencari dalam dokumen Word, Excel, PowerPoint dan LibreOffice. **Carian sahaja.** |
| **{{PDF}}** | Juga mencari dalam fail PDF. **Carian sahaja.** |

Dokumen *{{Office}}* dan *{{PDF}}* tetap dicari walaupun tiada dalam topeng fail, tetapi **tidak pernah diubah**:
penggantian melangkaunya, dan program memaklumkannya.

<a name="s5"></a>

## 5. Memilih fail

**Topeng fail** (*{{Files}}*). Satu atau lebih corak dipisahkan dengan `;`, digunakan pada nama fail:

| Topeng | Fail yang dicari |
|---|---|
| *(kosong)* | semua fail |
| `*.py` | fail Python |
| `*.html;*.css;*.js` | halaman web, gaya dan skrip |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` ialah satu aksara) |

**{{Exclude}}.** Nama folder yang dilangkau, dipisahkan dengan `;`, dengan `*` dan `?` dibenarkan. Secara lalai `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` dan `.vs` dilangkau.

Butang **{{Filters}}**:

- **{{Modified in the last (days)}}**: hanya fail terkini;
- **{{Size at least}} / {{Size at most}}**: hanya fail dengan saiz tertentu;
- **{{Skip what .gitignore excludes}}**: untuk pengatur cara, mengikut fail `.gitignore` projek.
- **{{File also contains}} / {{File does not contain}}**: hanya mencari dalam fail yang juga mengandungi, atau tidak mengandungi, teks lain; dalam arkib ini terpakai pada setiap fail di dalamnya.

Penapis kekal aktif sehingga anda mengosongkannya (*{{Reset}}*). Selagi penapis mengecualikan fail, butang
*{{Filters}}* diserlahkan, jadi anda sentiasa tahu ia sedang aktif.

<a name="s6"></a>

## 6. Membaca keputusan

Setiap fail dalam senarai menunjukkan bilangan padanannya; bukanya untuk melihat baris. Ringkasan di atas senarai
memberikan jumlahnya.

**Pratonton** memaparkan seluruh fail dengan nombor baris, pengekodan dan jenis hujung baris, dengan setiap padanan
diserlahkan. Apabila *{{Replace}}* diisi, sebuah kotak di bawah pratonton memaparkan baris yang dipilih sebelum (−) dan
selepas (+) perubahan, supaya anda boleh menyemak hasilnya sebelum mana-mana fail disentuh.

**{{Filter results…}}** (kotak di atas senarai, **Ctrl+Shift+F**). Semasa anda menaip, hanya fail dan baris yang
mengandungi teks itu kekal kelihatan:

- ia melihat laluan fail dan teks baris keputusan;
- ia tidak membezakan huruf besar dan kecil dan membaca teks secara harfiah (tanpa regex: `.py` bermakna ".py");
- apabila nama fail sepadan, semua barisnya kekal kelihatan;
- **×** dalam kotak, atau memadam teks, memaparkan semuanya semula.

Contoh: dengan ribuan keputusan, taip `\test\` untuk melihat hanya fail dalam folder *test*, atau `import` untuk melihat
hanya baris yang mengandungi "import".

> **Penting.** Penapis hanya mengubah **apa yang anda lihat**. Ia tidak mengubah apa yang digantikan:
> *{{Replace all}}* menggantikan dalam semua fail yang ditemui, dan *{{Replace in checked}}* dalam semua fail yang
> ditanda, termasuk yang disembunyikan oleh penapis. Untuk mengecualikan fail, nyahtandanya dan gunakan
> *{{Replace in checked}}*.

**Menu klik kanan** senarai: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Keputusan yang sangat besar.** Paling banyak 300 baris setiap fail dan 100,000 baris kesemuanya dipaparkan;
selebihnya padanan hanya dikira (ringkasan memaklumkannya). Penggantian dan laporan sentiasa merangkumi semua padanan.

<a name="s7"></a>

## 7. Menggantikan

Terdapat dua cara:

- **{{Replace all}}** (Ctrl+Shift+R): mencari semula dan menggantikan **dalam semua fail yang ditemui**, ditanda atau
  tidak.
- **{{Replace in checked}}**: hanya menggantikan apa yang ditanda dalam keputusan. Setiap fail dan setiap baris
  mempunyai kotak tandanya sendiri: nyahtanda apa yang mesti kekal sama. **Jarak** menanda atau menyahtanda baris
  yang dipilih.

**{{Replace preview}}.** Sebelum apa-apa ditulis, satu tetingkap menunjukkan perubahan satu fail demi satu fail. Ia
digunakan oleh *{{Replace all}}*, *{{Replace in checked}}* dan *{{Multiple replace}}*; *{{Replace all}}* membuat
carian dahulu. Bagi setiap fail anda melihat setiap baris seperti sekarang (−, padanan berwarna merah) dan seperti
yang akan jadi (+, gantian berwarna hijau). Pengepala menunjukkan laluan, nombor fail daripada jumlah dan berapa fail
yang telah disahkan; tetingkap juga memberitahu sama ada salinan sandaran akan dibuat.

- **{{Replace in this file}}** (Enter): mengesahkan fail ini dan menunjukkan fail seterusnya;
- **{{Skip this file}}**: membiarkan fail ini tanpa perubahan;
- **{{Replace in all remaining files}}**: mengesahkan fail ini dan semua fail seterusnya;
- **{{Cancel}}**: tidak menggantikan apa-apa. Jika ada fail yang telah disahkan, program bertanya dahulu:
  *{{Replace}}* (hanya fail-fail itu), *{{Replace nothing}}* atau *{{Cancel}}* (kembali ke pratonton).

Tiada apa-apa ditulis sehingga akhir. Dokumen *{{Office}}* dan *{{PDF}}* tidak ditunjukkan, kerana ia tidak pernah
diubah. Nyahtanda *{{Show this preview before every replace}}* untuk mematikan pratonton, dan hidupkannya semula di
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Tanpa pratonton, program hanya meminta pengesahan
dan memberitahu sama ada salinan sandaran akan dibuat.

Cara kerja yang disyorkan:

1. isi *{{Find}}* dan *{{Replace}}* dan klik **{{Search}}**;
2. lihat keputusan dan kotak sebelum/selepas di bawah pratonton;
3. nyahtanda apa yang tidak boleh berubah;
4. klik **{{Replace all}}** atau **{{Replace in checked}}** dan semak setiap fail dalam tetingkap pratonton.

Jika anda menukar *{{Find}}* atau pilihan selepas carian, *{{Replace in checked}}* meminta anda mencari semula, supaya
ia tidak pernah menggantikan sesuatu selain apa yang anda tanda. Fail yang diubah oleh program lain selepas carian
tidak disentuh.

Fail disimpan dengan pengekodan asal dan hujung baris asalnya (Windows atau Unix).

<a name="s8"></a>

## 8. Buat asal dan sandaran

- **Buat asal** (Ctrl+Z, atau *{{&Search}} → {{&Undo last replace}}*) memulihkan fail yang diubah oleh penggantian
  terakhir.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Jika sesetengah fail diubah kemudian, program memberi amaran dan anda boleh membiarkannya seperti sedia ada. Bilangan penggantian yang disimpan dipilih di *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Sandaran**: dalam *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* pilih sebuah folder. Setiap fail
  disalin ke sana, bersama struktur foldernya, sebelum diubah. Salinan ini kekal selepas program ditutup.

Untuk kerja penting, tetapkan folder sandaran atau gunakan sistem kawalan versi seperti Git.

<a name="s9"></a>

## 9. Ungkapan nalar

Hidupkan **{{Regex}}** untuk menggunakan ungkapan nalar (sintaks `re` Python). Beberapa contoh:

| Ungkapan | Menemui |
|---|---|
| `colou?r` | `color` dan `colour` |
| `\d+` | satu atau lebih digit |
| `\bv\d+\.\d+` | versi seperti `v1.2`, `v10.0` |
| `^\s*#` | baris yang bermula dengan `#` (ulasan) |
| `\w+@\w+\.\w+` | alamat e-mel ringkas |
| `(\d{2})/(\d{2})/(\d{4})` | tarikh seperti `31/12/2026`, dengan tiga kumpulan |

**Penggantian dengan kumpulan.** Dalam *{{Replace}}*, `\1` ialah **keseluruhan padanan**, dan `\2`, `\3`, … ialah
kumpulan dalam kurungan dalam ungkapan anda, mengikut urutan. Contoh: untuk menukar `31/12/2026` kepada `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` dalam penggantian ialah hujung baris. Tanpa *{{Regex}}*, penggantian digunakan tepat seperti yang ditulis.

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

**{{Regex helper}}** (**F2** atau butang *.\*?*). Menerangkan ungkapan anda sedikit demi sedikit, membolehkan anda
mencubanya pada teks anda sendiri, dan memaparkan hasil penggantian sebelum mana-mana fail disentuh. Di sebelah kiri
terdapat corak sedia ada untuk e-mel, URL, tarikh, nombor dan banyak lagi.

![Pembantu regex](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Sebelas pelajaran ringkas, daripada asas hingga
penggantian dengan kumpulan. Setiap contoh dibuka dalam pembantu dengan satu klik.

<a name="s10"></a>

## 10. Penggantian berbilang

Butang **A→B** (atau **Ctrl+M**): *{{Multiple replace}}*. Senarai pasangan cari → ganti, digunakan bersama dalam satu
laluan.

- Setiap baris mempunyai pilihan *{{Regex}}*, *{{Ignore case}}* dan *{{Whole word}}* sendiri.
- Semua baris bekerja pada teks asal, jadi `A→B` dan `B→A` benar-benar menukar dua perkataan.
- Apabila dua baris menemui teks yang bertindih, yang bermula dahulu menang, kemudian yang lebih panjang.
- Anda boleh menampal baris daripada Excel, atau mengimport dan mengeksport senarai sebagai CSV (*{{Import…}}*,
  *{{Export…}}*).
- **{{Search}}** menunjukkan apa yang akan berubah; **{{Replace all}}** menggunakan senarai.

Contoh: menterjemah tiga label di seluruh laman web sekali gus:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Laman Utama` |
| `Contact us` | `Hubungi kami` |
| `Search` | `Cari` |

<a name="s11"></a>

## 11. Menyunting fail

- **Klik dua kali pada baris keputusan**: fail dibuka dalam editor anda pada baris itu (Notepad++ terus melompat ke
  sana). Pilih editor dalam *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; tanpanya, editor teks
  lalai digunakan.
- **Klik dua kali dalam pratonton** (atau *{{Edit here}}*): editor pantas dibuka dengan 30 baris di sekitar baris yang
  diklik. **Ctrl+S** menyimpan, **Esc** menutup. Ia mengekalkan pengekodan dan hujung baris fail, dan tidak menyentuh
  fail jika program lain telah mengubahnya sementara itu.

<a name="s12"></a>

## 12. Carian tersimpan dan sejarah

**{{Saved searches}}** (butang bintang, **Ctrl+S** untuk menyimpan, **Ctrl+O** untuk membuka). Ia menyimpan teks yang
dicari, pengganti, folder, topeng, pilihan dan penapis di bawah nama pilihan anda. Membuka salah satunya mengisi medan
tanpa memulakan carian, supaya anda boleh menyemaknya dahulu.

**{{History}}.** Setiap medan mengingati entri terakhir anda (sehingga 100). Klik butang jam untuk melihatnya, atau
mula menaip untuk mendapatkan cadangan. Dalam *{{&Tools}} → {{History…}}* (**Ctrl+H**) anda boleh menyunting, menyusun
semula, membuang atau mengosongkannya.

<a name="s13"></a>

## 13. Mengeksport keputusan

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Format mengikut sambungan yang anda pilih:

- **Excel** (`.xlsx`): padanan diserlahkan dan dengan penapis, serta helaian dengan fail, tetapan carian dan ralat jika
  ada;
- **HTML**: satu halaman untuk mana-mana pelayar, dengan laluan yang boleh diklik;
- **CSV**, **JSON** atau **teks**, untuk program lain.

Laporan sentiasa mengandungi semua padanan, termasuk yang melebihi 300 baris setiap fail yang dipaparkan dalam senarai.

<a name="s14"></a>

## 14. Tetapan

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Setiap perubahan berkuat kuasa serta-merta.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: fail dibaca dahulu sebagai UTF-8; jika gagal, pengekodan dikesan secara automatik, atau program
  mencuba pengekodan pilihan mengikut urutan. Ubahnya hanya jika sesetengah fail memaparkan aksara yang salah.
- **{{History}}**: senarai entri terdahulu bagi setiap medan.

**Tema dan bahasa.** *{{&View}} → {{Theme}}* menawarkan lebih 70 tema cerah dan gelap (menuding memaparkan pratonton);
*{{&View}} → {{Language}}* menawarkan 47 bahasa. Kedua-duanya boleh mengikut Windows (*{{Same as Windows}}*).

**Kemas kini.** Semasa bermula, paling banyak sekali sehari, program bertanya kepada GitHub Release mana yang
terkini; ia hanya menghantar nama dan versi program, tiada data peribadi. Jika Release lebih baharu, satu mesej
menawarkan *{{Download}}* (membuka halaman Release dalam pelayar: tiada apa-apa dimuat turun atau dipasang secara
automatik), *{{Skip this version}}* (tiada lagi notis automatik untuk versi itu) dan *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* menyemak serta-merta dan sentiasa memberitahu keputusannya. Dalam
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*, *{{Check for updates at startup}}* menghidupkan atau
mematikan semakan automatik, dan *{{Check now}}* menyemak serta-merta.

**Berpindah ke PC lain.** *{{&Tools}} → {{Export settings…}}* menyimpan semuanya (sejarah, carian tersimpan, pilihan)
ke dalam satu fail; *{{&Tools}} → {{Import settings…}}* memuatkannya pada PC lain.

**Lokasi tetapan:** `%APPDATA%\RegexReplacePro` (Windows dengan pemasang), di sebelah program (versi mudah alih),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* membukanya.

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
| Enter (dalam medan) / Ctrl+Enter | {{Search}} |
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
| Jarak | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Soalan dan masalah

**Fail yang saya jangka tiada dalam keputusan.** Semak topeng fail, medan *{{Exclude}}*, pilihan *{{Subfolders}}* dan
butang *{{Filters}}* (diserlahkan apabila aktif). Semak juga bahawa *{{Filter results…}}* kosong.

**Fail Word, Excel atau PDF tidak berubah.** Fail itu hanya dicari: program tidak pernah mengubahnya.

**Aksara pelik dalam pratonton.** Fail menggunakan pengekodan yang luar biasa: tetapkannya dalam
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**"Ungkapan tidak sah".** Dengan *{{Regex}}* dihidupkan, aksara seperti `( ) [ ] . * + ? \ |` mempunyai makna khas.
Untuk mencarinya secara harfiah, letakkan `\` di hadapannya (`\.` menemui titik) atau matikan *{{Regex}}*.

**Carian pertama perlahan.** Biasanya antivirus memeriksa setiap fail apabila dibuka. Carian seterusnya dalam folder
yang sama jauh lebih pantas berkat cache carian.

**Saya tersilap menggantikan sesuatu.** Tekan **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), atau ambil fail daripada folder sandaran.

**Versi baharu sudah keluar tetapi program tidak memberitahu.** Pastikan *{{Check for updates at startup}}* hidup
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), atau gunakan *{{&Help}} → {{Check for updates…}}*. Semakan
memerlukan akses internet ke github.com.

**Melaporkan masalah atau idea:** buka [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) di GitHub.

---

RegexReplace Pro ialah perisian bebas (GNU GPL 3.0). Jika ia berguna kepada anda, anda boleh menyokong pembangunannya
dengan [derma](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
