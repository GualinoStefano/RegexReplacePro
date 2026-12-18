# RegexReplace Pro: panduan pengguna

{{LANGUAGES}}

Panduan ini menjelaskan langkah demi langkah cara menggunakan program. Tombol dan menu disebut sesuai nama yang
ditampilkan program dalam bahasa ini. Daftar fitur, unduhan, dan cara membangun dari kode sumber ada di
[README](../README.md).

## Daftar isi

1. [Pemasangan dan menjalankan](#s1)
2. [Jendela utama](#s2)
3. [Pencarian pertama Anda](#s3)
4. [Opsi pencarian](#s4)
5. [Memilih berkas](#s5)
6. [Membaca hasil](#s6)
7. [Mengganti](#s7)
8. [Urungkan dan cadangan](#s8)
9. [Ekspresi reguler](#s9)
10. [Penggantian ganda](#s10)
11. [Menyunting berkas](#s11)
12. [Pencarian tersimpan dan riwayat](#s12)
13. [Mengekspor hasil](#s13)
14. [Pengaturan](#s14)
15. [Baris perintah](#s15)
16. [Pintasan papan ketik](#s16)
17. [Pertanyaan dan masalah](#s17)

---

<a name="s1"></a>

## 1. Pemasangan dan menjalankan

Unduh berkas untuk sistem Anda dari halaman
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, pemasang** (`…-setup.exe`): jalankan, pilih bahasa dan apakah dipasang hanya untuk Anda (tanpa kata sandi
  administrator) atau untuk semua pengguna. Anda dapat menambahkan ikon di desktop.
- **Windows, portabel** (`…-windows-x64.zip`): ekstrak di mana saja, bahkan di flashdisk USB, lalu jalankan
  `RegexReplacePro.exe`. Pengaturan disimpan di `settings.dat`, di sebelah program.
- **Linux**: jadikan berkas `.AppImage` dapat dijalankan (`chmod +x`) lalu klik dua kali.
- **macOS**: buka `.dmg` dan seret aplikasi ke *Aplikasi*. Pertama kali, klik kanan dan pilih *Buka*.

Di Windows program ditandatangani dengan sertifikat pribadi, sehingga Windows dapat menampilkan *penerbit tidak
dikenal*. Jika SmartScreen muncul, klik *Info selengkapnya → Tetap jalankan*.

Bahasa program dapat diubah kapan saja di *{{&View}} → {{Language}}*.

**Mencari dari File Explorer (Windows).** Di *{{&Tools}} → {{Settings…}} → {{General}}* centang *{{Explorer menu}}*.
Setelah itu Anda dapat mengklik kanan folder mana pun dan memilih *{{Search here with RegexReplace Pro}}*.

**Pembaruan.** Program memberi tahu Anda saat versi baru keluar: lihat [bab 14](#s14).

<a name="s2"></a>

## 2. Jendela utama

![Jendela utama](screenshots/main.png)

Dari atas ke bawah:

| Bagian | Kegunaannya |
|---|---|
| **{{Find}}** | Teks atau ekspresi reguler yang dicari. |
| **{{Replace}}** | Teks pengganti. Biarkan kosong untuk menghapus yang ditemukan. |
| **{{In folder}}** | Folder tempat pencarian. Ketik, pilih dengan *{{Browse…}}*, atau seret folder dari File Explorer ke sini. |
| **{{Files}}** | Mask berkas: berkas mana yang dicari, misalnya `*.py;*.js`. Kosong berarti semua berkas. |
| **{{Exclude}}** | Folder yang dilewati, misalnya `.git;node_modules`. |
| Tombol opsi | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (lihat [bab 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Tiga perintah utama. |
| Daftar hasil (kiri) | Setiap berkas yang ditemukan, dengan baris yang ditemukan di bawahnya. |
| **{{Filter results…}}** | Kotak di atas daftar yang menyembunyikan hasil yang tidak Anda perlukan. |
| Pratinjau (kanan) | Berkas yang dipilih, dengan nomor baris dan kecocokan disorot. |
| Bilah status (bawah) | Kemajuan, waktu berlalu, jumlah berkas dan kecocokan, tombol *{{Stop}}*. |

Di samping kolom ada tombol kecil:

- **jam**: entri terakhir yang diketik di kolom itu;
- **bintang**: *{{Saved searches}}* ([bab 12](#s12));
- **.\*?**: *{{Regex helper}}* ([bab 9](#s9));
- **A→B**: *{{Multiple replace}}* ([bab 10](#s10));
- **{{Filters}}**: hanya berkas dengan tanggal atau ukuran tertentu ([bab 5](#s5)).

Anda dapat menyeret garis di antara hasil dan pratinjau untuk mengubah ukurannya. **F4** menyembunyikan atau
menampilkan pratinjau (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Pencarian pertama Anda

1. Di **{{Find}}** ketik kata yang Anda cari, misalnya `TODO`.
2. Di **{{In folder}}** pilih folder proyek Anda.
3. Di **{{Files}}** ketik `*.txt` (atau biarkan kosong untuk mencari di semua berkas).
4. Tekan **Enter** atau klik **{{Search}}**.

Hasil muncul selama pencarian berjalan. **Esc** (atau *{{Stop}}*) menghentikannya. Klik sebuah baris di kiri dan
pratinjau di kanan menampilkannya di dalam berkasnya; **F3** dan **Shift+F3** pindah ke kecocokan berikutnya dan
sebelumnya.

*{{Search}}* tidak pernah mengubah apa pun: Anda dapat mencari sebanyak yang Anda mau tanpa risiko.

<a name="s4"></a>

## 4. Opsi pencarian

| Opsi | Arti |
|---|---|
| **{{Ignore case}}** | `Nama`, `nama`, dan `NAMA` dianggap sama. |
| **{{Whole word}}** | Menemukan `cat` tetapi tidak `category`. Hanya untuk pencarian teks biasa; dalam regex gunakan `\b`. |
| **{{Regex}}** | *{{Find}}* adalah ekspresi reguler (sintaks Python), bukan teks biasa. |
| **{{Dot all}}** | Dengan *{{Regex}}*, titik `.` juga cocok dengan akhir baris, sehingga satu kecocokan dapat mencakup beberapa baris. |
| **{{Subfolders}}** | Juga mencari di folder di dalam folder yang dipilih. |
| **{{Archives}}** | Juga mencari di dalam `.zip`, `.tar`, `.tar.gz`, `.tgz`, dan `.tar.bz2`, dan dapat mengganti di dalamnya. |
| **{{Office}}** | Juga mencari di dokumen Word, Excel, PowerPoint, dan LibreOffice. **Hanya pencarian.** |
| **{{PDF}}** | Juga mencari di berkas PDF. **Hanya pencarian.** |

Dokumen *{{Office}}* dan *{{PDF}}* tetap dicari walaupun tidak ada di mask berkas, tetapi **tidak pernah diubah**:
penggantian melewatinya, dan program memberitahukannya.

<a name="s5"></a>

## 5. Memilih berkas

**Mask berkas** (*{{Files}}*). Satu atau beberapa pola dipisahkan `;`, diterapkan pada nama berkas:

| Mask | Berkas yang dicari |
|---|---|
| *(kosong)* | semua berkas |
| `*.py` | berkas Python |
| `*.html;*.css;*.js` | halaman web, gaya, dan skrip |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` adalah satu karakter) |

**{{Exclude}}.** Nama folder yang dilewati, dipisahkan `;`, dengan `*` dan `?` diperbolehkan. Secara bawaan `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea`, dan `.vs` dilewati.

Tombol **{{Filters}}**:

- **{{Modified in the last (days)}}**: hanya berkas terbaru;
- **{{Size at least}} / {{Size at most}}**: hanya berkas dengan ukuran tertentu;
- **{{Skip what .gitignore excludes}}**: untuk pemrogram, mengikuti berkas `.gitignore` proyek.
- **{{File also contains}} / {{File does not contain}}**: hanya mencari di berkas yang juga memuat, atau tidak memuat, teks lain; di dalam arsip ini berlaku untuk setiap berkas di dalamnya.

Filter tetap aktif sampai Anda menghapusnya (*{{Reset}}*). Selama filter mengecualikan berkas, tombol *{{Filters}}*
disorot, sehingga Anda selalu tahu bahwa filter sedang aktif.

<a name="s6"></a>

## 6. Membaca hasil

Setiap berkas dalam daftar menunjukkan berapa kecocokannya; buka untuk melihat barisnya. Ringkasan di atas daftar
memberi totalnya.

**Pratinjau** menampilkan seluruh berkas dengan nomor baris, pengodean, dan jenis akhir baris, dengan setiap kecocokan
disorot. Ketika *{{Replace}}* terisi, sebuah kotak di bawah pratinjau menampilkan baris terpilih sebelum (−) dan
sesudah (+) perubahan, sehingga Anda dapat memeriksa hasilnya sebelum berkas apa pun disentuh.

**{{Filter results…}}** (kotak di atas daftar, **Ctrl+Shift+F**). Saat Anda mengetik, hanya berkas dan baris yang
berisi teks itu yang tetap terlihat:

- melihat jalur berkas dan teks baris hasil;
- mengabaikan huruf besar/kecil dan membaca teks apa adanya (tanpa regex: `.py` berarti ".py");
- ketika nama berkas cocok, semua barisnya tetap terlihat;
- **×** di kotak, atau menghapus teks, menampilkan semuanya lagi.

Contoh: dengan ribuan hasil, ketik `\test\` untuk melihat hanya berkas di folder *test*, atau `import` untuk melihat
hanya baris yang berisi "import".

> **Penting.** Filter hanya mengubah **apa yang Anda lihat**. Filter tidak mengubah apa yang diganti:
> *{{Replace all}}* mengganti di semua berkas yang ditemukan, dan *{{Replace in checked}}* di semua berkas yang
> dicentang, termasuk yang disembunyikan filter. Untuk mengecualikan sebuah berkas, hapus centangnya lalu gunakan
> *{{Replace in checked}}*.

**Menu klik kanan** daftar: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Hasil sangat besar.** Paling banyak 300 baris per berkas dan total 100.000 baris ditampilkan; selebihnya kecocokan
hanya dihitung (ringkasan memberitahukannya). Penggantian dan laporan selalu mencakup semua kecocokan.

<a name="s7"></a>

## 7. Mengganti

Ada dua cara:

- **{{Replace all}}** (Ctrl+Shift+R): mencari lagi dan mengganti **di semua berkas yang ditemukan**, dicentang atau
  tidak.
- **{{Replace in checked}}**: hanya mengganti yang dicentang di hasil. Setiap berkas dan setiap baris punya kotak
  centangnya sendiri: hapus centang pada yang harus tetap sama. **Spasi** mencentang atau menghapus centang baris
  yang dipilih.

**{{Replace preview}}.** Sebelum apa pun ditulis, sebuah jendela menampilkan perubahan satu file demi satu file.
Jendela ini dipakai oleh *{{Replace all}}*, *{{Replace in checked}}*, dan *{{Multiple replace}}*; *{{Replace all}}*
mencari terlebih dahulu. Untuk setiap file Anda melihat setiap baris seperti sekarang (−, kecocokan berwarna merah) dan
seperti nantinya (+, pengganti berwarna hijau). Judulnya menampilkan jalur, nomor file dari total, dan berapa file
yang sudah dikonfirmasi; jendela juga memberi tahu apakah salinan cadangan akan dibuat.

- **{{Replace in this file}}** (Enter): mengonfirmasi file ini dan menampilkan file berikutnya;
- **{{Skip this file}}**: membiarkan file ini tanpa perubahan;
- **{{Replace in all remaining files}}**: mengonfirmasi file ini dan semua file berikutnya;
- **{{Cancel}}**: tidak mengganti apa pun. Jika beberapa file sudah dikonfirmasi, program bertanya dulu: *{{Replace}}*
  (hanya file-file itu), *{{Replace nothing}}*, atau *{{Cancel}}* (kembali ke pratinjau).

Tidak ada yang ditulis sampai akhir. Dokumen *{{Office}}* dan *{{PDF}}* tidak ditampilkan, karena tidak pernah diubah.
Hapus centang *{{Show this preview before every replace}}* untuk mematikan pratinjau, dan nyalakan lagi di
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Tanpa pratinjau, program hanya meminta konfirmasi
dan memberi tahu apakah salinan cadangan akan dibuat.

Cara kerja yang disarankan:

1. isi *{{Find}}* dan *{{Replace}}* lalu klik **{{Search}}**;
2. lihat hasil dan kotak sebelum/sesudah di bawah pratinjau;
3. hapus centang pada yang tidak boleh berubah;
4. klik **{{Replace all}}** atau **{{Replace in checked}}** dan periksa setiap file di jendela pratinjau.

Jika Anda mengubah *{{Find}}* atau opsi setelah pencarian, *{{Replace in checked}}* meminta Anda mencari lagi, agar
tidak pernah mengganti sesuatu selain yang Anda centang. Berkas yang diubah program lain setelah pencarian tidak
disentuh.

Berkas disimpan dengan pengodean asli dan akhir baris aslinya (Windows atau Unix).

<a name="s8"></a>

## 8. Urungkan dan cadangan

- **Urungkan** (Ctrl+Z, atau *{{&Search}} → {{&Undo last replace}}*) memulihkan berkas yang diubah oleh penggantian
  terakhir.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Jika beberapa berkas diubah setelahnya, program memberi peringatan dan Anda dapat membiarkannya seperti adanya. Jumlah penggantian yang disimpan dipilih di *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Cadangan**: di *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* pilih sebuah folder. Setiap berkas
  disalin ke sana, beserta struktur foldernya, sebelum diubah. Salinan ini tetap ada setelah program ditutup.

Untuk pekerjaan penting, atur folder cadangan atau gunakan sistem kendali versi seperti Git.

<a name="s9"></a>

## 9. Ekspresi reguler

Aktifkan **{{Regex}}** untuk menggunakan ekspresi reguler (sintaks `re` Python). Beberapa contoh:

| Ekspresi | Menemukan |
|---|---|
| `colou?r` | `color` dan `colour` |
| `\d+` | satu atau lebih digit |
| `\bv\d+\.\d+` | versi seperti `v1.2`, `v10.0` |
| `^\s*#` | baris yang diawali `#` (komentar) |
| `\w+@\w+\.\w+` | alamat email sederhana |
| `(\d{2})/(\d{2})/(\d{4})` | tanggal seperti `31/12/2026`, dengan tiga grup |

**Penggantian dengan grup.** Di *{{Replace}}*, `\1` adalah **seluruh kecocokan**, dan `\2`, `\3`, … adalah grup dalam
tanda kurung di ekspresi Anda, berurutan. Contoh: untuk mengubah `31/12/2026` menjadi `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` di penggantian adalah akhir baris. Tanpa *{{Regex}}*, penggantian digunakan persis seperti yang ditulis.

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

**{{Regex helper}}** (**F2** atau tombol *.\*?*). Menjelaskan ekspresi Anda bagian demi bagian, memungkinkan Anda
mencobanya pada teks Anda sendiri, dan menampilkan hasil penggantian sebelum berkas apa pun disentuh. Di kiri ada pola
siap pakai untuk email, URL, tanggal, angka, dan lainnya.

![Asisten regex](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Sebelas pelajaran singkat, dari dasar sampai
penggantian dengan grup. Setiap contoh terbuka di asisten regex dengan satu klik.

<a name="s10"></a>

## 10. Penggantian ganda

Tombol **A→B** (atau **Ctrl+M**): *{{Multiple replace}}*. Daftar pasangan cari → ganti, diterapkan bersama dalam satu
kali proses.

- Setiap baris punya opsi *{{Regex}}*, *{{Ignore case}}*, dan *{{Whole word}}* sendiri.
- Semua baris bekerja pada teks asli, sehingga `A→B` dan `B→A` benar-benar menukar dua kata.
- Jika dua baris menemukan teks yang tumpang tindih, yang dimulai lebih dulu yang menang, lalu yang lebih panjang.
- Anda dapat menempelkan baris dari Excel, atau mengimpor dan mengekspor daftar sebagai CSV (*{{Import…}}*,
  *{{Export…}}*).
- **{{Search}}** menunjukkan apa yang akan berubah; **{{Replace all}}** menerapkan daftar.

Contoh: menerjemahkan tiga label di seluruh situs web sekaligus:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Beranda` |
| `Contact us` | `Hubungi kami` |
| `Search` | `Cari` |

<a name="s11"></a>

## 11. Menyunting berkas

- **Klik dua kali pada baris hasil**: berkas terbuka di editor Anda pada baris itu (Notepad++ langsung melompat ke
  sana). Pilih editor di *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; tanpa itu, editor teks
  bawaan yang dipakai.
- **Klik dua kali di pratinjau** (atau *{{Edit here}}*): editor cepat terbuka dengan 30 baris di sekitar baris yang
  diklik. **Ctrl+S** menyimpan, **Esc** menutup. Editor ini mempertahankan pengodean dan akhir baris berkas, dan tidak
  menyentuh berkas jika program lain mengubahnya sementara itu.

<a name="s12"></a>

## 12. Pencarian tersimpan dan riwayat

**{{Saved searches}}** (tombol bintang, **Ctrl+S** untuk menyimpan, **Ctrl+O** untuk membuka). Menyimpan teks yang
dicari, pengganti, folder, mask, opsi, dan filter dengan nama pilihan Anda. Membuka salah satunya mengisi kolom tanpa
memulai pencarian, sehingga Anda dapat memeriksanya dulu.

**{{History}}.** Setiap kolom mengingat entri terakhir Anda (sampai 100). Klik tombol jam untuk melihatnya, atau mulai
mengetik untuk mendapat saran. Di *{{&Tools}} → {{History…}}* (**Ctrl+H**) Anda dapat menyunting, mengurutkan ulang,
menghapus, atau mengosongkannya.

<a name="s13"></a>

## 13. Mengekspor hasil

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Format mengikuti ekstensi yang Anda pilih:

- **Excel** (`.xlsx`): kecocokan disorot dan dengan filter, ditambah lembar berisi berkas, pengaturan pencarian, dan
  kesalahan jika ada;
- **HTML**: satu halaman untuk peramban apa pun, dengan jalur yang dapat diklik;
- **CSV**, **JSON**, atau **teks**, untuk program lain.

Laporan selalu berisi semua kecocokan, termasuk yang melebihi 300 baris per berkas yang ditampilkan di daftar.

<a name="s14"></a>

## 14. Pengaturan

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Setiap perubahan langsung berlaku.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: berkas dibaca dulu sebagai UTF-8; jika gagal, pengodean dideteksi otomatis, atau program mencoba
  pengodean pilihan secara berurutan. Ubah hanya jika beberapa berkas menampilkan karakter yang salah.
- **{{History}}**: daftar entri sebelumnya untuk setiap kolom.

**Tema dan bahasa.** *{{&View}} → {{Theme}}* menyediakan lebih dari 70 tema terang dan gelap (mengarahkan kursor
menampilkan pratinjau); *{{&View}} → {{Language}}* menyediakan 47 bahasa. Keduanya dapat mengikuti Windows
(*{{Same as Windows}}*).

**Pembaruan.** Saat dimulai, paling banyak sekali sehari, program bertanya ke GitHub Release mana yang terbaru;
program hanya mengirim nama dan versi program, tanpa data pribadi. Jika Release lebih baru, sebuah pesan menawarkan
*{{Download}}* (membuka halaman Release di browser: tidak ada yang diunduh atau dipasang otomatis),
*{{Skip this version}}* (tidak ada lagi pemberitahuan otomatis untuk versi itu), dan *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* langsung memeriksa dan selalu memberi tahu hasilnya. Di
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*, *{{Check for updates at startup}}* menyalakan atau mematikan
pemeriksaan otomatis, dan *{{Check now}}* langsung memeriksa.

**Pindah ke PC lain.** *{{&Tools}} → {{Export settings…}}* menyimpan semuanya (riwayat, pencarian tersimpan, opsi) ke
satu berkas; *{{&Tools}} → {{Import settings…}}* memuatnya di PC lain.

**Lokasi pengaturan:** `%APPDATA%\RegexReplacePro` (Windows dengan pemasang), di sebelah program (versi portabel),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* membukanya.

<a name="s15"></a>

## 15. Baris perintah

`rdr` memakai mesin yang sama dengan jendela, untuk skrip dan tugas terjadwal. `rdr --help` menampilkan semua opsi.

    rdr "TODO" C:\project -m "*.py;*.js"                pencarian
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             pencarian regex, dengan laporan Excel
    rdr "old" . -r "new"                                menunjukkan apa yang akan berubah
    rdr "old" . -r "new" --apply --backup D:\copies     mengganti, menyimpan salinan berkas asli
    rdr --saved "Nama" -o report.csv                    menjalankan pencarian yang tersimpan di program

**Tanpa `--apply` tidak ada yang diubah.** Penggantian dari baris perintah tidak dapat diurungkan dari jendela, jadi
gunakan `--backup`. Kode keluar: 0 ditemukan, 1 tidak ditemukan apa pun, 2 kesalahan.

<a name="s16"></a>

## 16. Pintasan papan ketik

| Tombol | Tindakan |
|---|---|
| Enter (di kolom) / Ctrl+Enter | {{Search}} |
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
| Spasi | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Pertanyaan dan masalah

**Berkas yang saya harapkan tidak ada di hasil.** Periksa mask berkas, kolom *{{Exclude}}*, opsi *{{Subfolders}}*, dan
tombol *{{Filters}}* (disorot saat aktif). Periksa juga bahwa *{{Filter results…}}* kosong.

**Berkas Word, Excel, atau PDF tidak berubah.** Berkas itu hanya dicari: program tidak pernah mengubahnya.

**Karakter aneh di pratinjau.** Berkas memakai pengodean yang tidak umum: atur di
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**"Ekspresi tidak valid".** Dengan *{{Regex}}* aktif, karakter seperti `( ) [ ] . * + ? \ |` punya arti khusus. Untuk
mencarinya apa adanya, beri `\` di depannya (`\.` menemukan titik) atau matikan *{{Regex}}*.

**Pencarian pertama lambat.** Biasanya antivirus memeriksa setiap berkas saat dibuka. Pencarian berikutnya di folder
yang sama jauh lebih cepat berkat cache pencarian.

**Saya tidak sengaja mengganti sesuatu.** Tekan **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), atau ambil berkas dari folder cadangan.

**Versi baru sudah keluar tetapi program tidak memberi tahu.** Pastikan *{{Check for updates at startup}}* menyala
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), atau gunakan *{{&Help}} → {{Check for updates…}}*.
Pemeriksaan memerlukan akses internet ke github.com.

**Melaporkan masalah atau ide:** buka [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) di GitHub.

---

RegexReplace Pro adalah perangkat lunak bebas (GNU GPL 3.0). Jika bermanfaat bagi Anda, Anda dapat mendukung
pengembangannya dengan [donasi](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
