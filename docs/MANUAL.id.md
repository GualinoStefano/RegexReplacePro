# RegexReplace Pro: panduan pengguna

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · **Bahasa Indonesia** · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

Bahasa program dapat diubah kapan saja di *Tampilan → Bahasa*.

**Mencari dari File Explorer (Windows).** Di *Alat → Pengaturan → Umum* centang *Menu Explorer*.
Setelah itu Anda dapat mengklik kanan folder mana pun dan memilih *Cari di sini dengan RegexReplace Pro*.

**Pembaruan.** Program memberi tahu Anda saat versi baru keluar: lihat [bab 14](#s14).

<a name="s2"></a>

## 2. Jendela utama

![Jendela utama](screenshots/main.png)

Dari atas ke bawah:

| Bagian | Kegunaannya |
|---|---|
| **Temukan** | Teks atau ekspresi reguler yang dicari. |
| **Ganti** | Teks pengganti. Biarkan kosong untuk menghapus yang ditemukan. |
| **Di folder** | Folder tempat pencarian. Ketik, pilih dengan *Telusuri*, atau seret folder dari File Explorer ke sini. |
| **File** | Mask berkas: berkas mana yang dicari, misalnya `*.py;*.js`. Kosong berarti semua berkas. |
| **Kecualikan** | Folder yang dilewati, misalnya `.git;node_modules`. |
| Tombol opsi | *Abaikan besar/kecil huruf*, *Kata utuh*, *Regex*, *Titik = semua*, *Subfolder*, *Arsip*, *Office*, *PDF* (lihat [bab 4](#s4)). |
| **Cari**, **Ganti semua**, **Ganti di yang dicentang** | Tiga perintah utama. |
| Daftar hasil (kiri) | Setiap berkas yang ditemukan, dengan baris yang ditemukan di bawahnya. |
| **Saring hasil** | Kotak di atas daftar yang menyembunyikan hasil yang tidak Anda perlukan. |
| Pratinjau (kanan) | Berkas yang dipilih, dengan nomor baris dan kecocokan disorot. |
| Bilah status (bawah) | Kemajuan, waktu berlalu, jumlah berkas dan kecocokan, tombol *Hentikan*. |

Di samping kolom ada tombol kecil:

- **jam**: entri terakhir yang diketik di kolom itu;
- **bintang**: *Pencarian tersimpan* ([bab 12](#s12));
- **.\*?**: *Bantuan regex* ([bab 9](#s9));
- **A→B**: *Penggantian ganda* ([bab 10](#s10));
- **Filter**: hanya berkas dengan tanggal atau ukuran tertentu ([bab 5](#s5)).

Anda dapat menyeret garis di antara hasil dan pratinjau untuk mengubah ukurannya. **F4** menyembunyikan atau
menampilkan pratinjau (*Tampilan → Panel pratinjau*).

<a name="s3"></a>

## 3. Pencarian pertama Anda

1. Di **Temukan** ketik kata yang Anda cari, misalnya `TODO`.
2. Di **Di folder** pilih folder proyek Anda.
3. Di **File** ketik `*.txt` (atau biarkan kosong untuk mencari di semua berkas).
4. Tekan **Enter** atau klik **Cari**.

Hasil muncul selama pencarian berjalan. **Esc** (atau *Hentikan*) menghentikannya. Klik sebuah baris di kiri dan
pratinjau di kanan menampilkannya di dalam berkasnya; **F3** dan **Shift+F3** pindah ke kecocokan berikutnya dan
sebelumnya.

*Cari* tidak pernah mengubah apa pun: Anda dapat mencari sebanyak yang Anda mau tanpa risiko.

<a name="s4"></a>

## 4. Opsi pencarian

| Opsi | Arti |
|---|---|
| **Abaikan besar/kecil huruf** | `Nama`, `nama`, dan `NAMA` dianggap sama. |
| **Kata utuh** | Menemukan `cat` tetapi tidak `category`. Hanya untuk pencarian teks biasa; dalam regex gunakan `\b`. |
| **Regex** | *Temukan* adalah ekspresi reguler (sintaks Python), bukan teks biasa. |
| **Titik = semua** | Dengan *Regex*, titik `.` juga cocok dengan akhir baris, sehingga satu kecocokan dapat mencakup beberapa baris. |
| **Subfolder** | Juga mencari di folder di dalam folder yang dipilih. |
| **Arsip** | Juga mencari di dalam `.zip`, `.tar`, `.tar.gz`, `.tgz`, dan `.tar.bz2`, dan dapat mengganti di dalamnya. |
| **Office** | Juga mencari di dokumen Word, Excel, PowerPoint, dan LibreOffice. **Hanya pencarian.** |
| **PDF** | Juga mencari di berkas PDF. **Hanya pencarian.** |

Dokumen *Office* dan *PDF* tetap dicari walaupun tidak ada di mask berkas, tetapi **tidak pernah diubah**:
penggantian melewatinya, dan program memberitahukannya.

<a name="s5"></a>

## 5. Memilih berkas

**Mask berkas** (*File*). Satu atau beberapa pola dipisahkan `;`, diterapkan pada nama berkas:

| Mask | Berkas yang dicari |
|---|---|
| *(kosong)* | semua berkas |
| `*.py` | berkas Python |
| `*.html;*.css;*.js` | halaman web, gaya, dan skrip |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` adalah satu karakter) |

**Kecualikan.** Nama folder yang dilewati, dipisahkan `;`, dengan `*` dan `?` diperbolehkan. Secara bawaan `.git`,
`.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea`, dan `.vs` dilewati.

Tombol **Filter**:

- **Diubah dalam (hari) terakhir**: hanya berkas terbaru;
- **Ukuran minimal / Ukuran maksimal**: hanya berkas dengan ukuran tertentu;
- **Lewati yang dikecualikan .gitignore**: untuk pemrogram, mengikuti berkas `.gitignore` proyek.
- **Berkas juga memuat / Berkas tidak memuat**: hanya mencari di berkas yang juga memuat, atau tidak memuat, teks lain; di dalam arsip ini berlaku untuk setiap berkas di dalamnya.

Filter tetap aktif sampai Anda menghapusnya (*Atur ulang*). Selama filter mengecualikan berkas, tombol *Filter*
disorot, sehingga Anda selalu tahu bahwa filter sedang aktif.

<a name="s6"></a>

## 6. Membaca hasil

Setiap berkas dalam daftar menunjukkan berapa kecocokannya; buka untuk melihat barisnya. Ringkasan di atas daftar
memberi totalnya.

**Pratinjau** menampilkan seluruh berkas dengan nomor baris, pengodean, dan jenis akhir baris, dengan setiap kecocokan
disorot. Ketika *Ganti* terisi, sebuah kotak di bawah pratinjau menampilkan baris terpilih sebelum (−) dan
sesudah (+) perubahan, sehingga Anda dapat memeriksa hasilnya sebelum berkas apa pun disentuh.

**Saring hasil** (kotak di atas daftar, **Ctrl+Shift+F**). Saat Anda mengetik, hanya berkas dan baris yang
berisi teks itu yang tetap terlihat:

- melihat jalur berkas dan teks baris hasil;
- mengabaikan huruf besar/kecil dan membaca teks apa adanya (tanpa regex: `.py` berarti ".py");
- ketika nama berkas cocok, semua barisnya tetap terlihat;
- **×** di kotak, atau menghapus teks, menampilkan semuanya lagi.

Contoh: dengan ribuan hasil, ketik `\test\` untuk melihat hanya berkas di folder *test*, atau `import` untuk melihat
hanya baris yang berisi "import".

> **Penting.** Filter hanya mengubah **apa yang Anda lihat**. Filter tidak mengubah apa yang diganti:
> *Ganti semua* mengganti di semua berkas yang ditemukan, dan *Ganti di yang dicentang* di semua berkas yang
> dicentang, termasuk yang disembunyikan filter. Untuk mengecualikan sebuah berkas, hapus centangnya lalu gunakan
> *Ganti di yang dicentang*.

**Menu klik kanan** daftar: *Buka di editor*, *Salin baris*, *Salin jalur file*, *Centang yang dipilih*,
*Hapus centang yang dipilih*, *Centang semua*, *Hapus semua centang*, *Bentangkan semua*, *Ciutkan semua*.

**Hasil sangat besar.** Paling banyak 300 baris per berkas dan total 100.000 baris ditampilkan; selebihnya kecocokan
hanya dihitung (ringkasan memberitahukannya). Penggantian dan laporan selalu mencakup semua kecocokan.

<a name="s7"></a>

## 7. Mengganti

Ada dua cara:

- **Ganti semua** (Ctrl+Shift+R): mencari lagi dan mengganti **di semua berkas yang ditemukan**, dicentang atau
  tidak.
- **Ganti di yang dicentang**: hanya mengganti yang dicentang di hasil. Setiap berkas dan setiap baris punya kotak
  centangnya sendiri: hapus centang pada yang harus tetap sama. **Spasi** mencentang atau menghapus centang baris
  yang dipilih.

**Pratinjau penggantian.** Sebelum apa pun ditulis, sebuah jendela menampilkan perubahan satu file demi satu file.
Jendela ini dipakai oleh *Ganti semua*, *Ganti di yang dicentang*, dan *Penggantian ganda*; *Ganti semua*
mencari terlebih dahulu. Untuk setiap file Anda melihat setiap baris seperti sekarang (−, kecocokan berwarna merah) dan
seperti nantinya (+, pengganti berwarna hijau). Judulnya menampilkan jalur, nomor file dari total, dan berapa file
yang sudah dikonfirmasi; jendela juga memberi tahu apakah salinan cadangan akan dibuat.

- **Ganti di berkas ini** (Enter): mengonfirmasi file ini dan menampilkan file berikutnya;
- **Lewati berkas ini**: membiarkan file ini tanpa perubahan;
- **Ganti di semua berkas yang tersisa**: mengonfirmasi file ini dan semua file berikutnya;
- **Batal**: tidak mengganti apa pun. Jika beberapa file sudah dikonfirmasi, program bertanya dulu: *Ganti*
  (hanya file-file itu), *Jangan ganti apa pun*, atau *Batal* (kembali ke pratinjau).

Tidak ada yang ditulis sampai akhir. Dokumen *Office* dan *PDF* tidak ditampilkan, karena tidak pernah diubah.
Hapus centang *Tampilkan pratinjau ini sebelum setiap penggantian* untuk mematikan pratinjau, dan nyalakan lagi di
*Alat → Pengaturan → Umum → Pratinjau penggantian*. Tanpa pratinjau, program hanya meminta konfirmasi
dan memberi tahu apakah salinan cadangan akan dibuat.

Cara kerja yang disarankan:

1. isi *Temukan* dan *Ganti* lalu klik **Cari**;
2. lihat hasil dan kotak sebelum/sesudah di bawah pratinjau;
3. hapus centang pada yang tidak boleh berubah;
4. klik **Ganti semua** atau **Ganti di yang dicentang** dan periksa setiap file di jendela pratinjau.

Jika Anda mengubah *Temukan* atau opsi setelah pencarian, *Ganti di yang dicentang* meminta Anda mencari lagi, agar
tidak pernah mengganti sesuatu selain yang Anda centang. Berkas yang diubah program lain setelah pencarian tidak
disentuh.

Berkas disimpan dengan pengodean asli dan akhir baris aslinya (Windows atau Unix).

<a name="s8"></a>

## 8. Urungkan dan cadangan

- **Urungkan** (Ctrl+Z, atau *Cari → Urungkan penggantian terakhir*) memulihkan berkas yang diubah oleh penggantian
  terakhir.
- **Riwayat penggantian** (Ctrl+Shift+Z): Berkas asli yang diubah oleh penggantian terakhir disimpan di sini: Anda dapat memulihkannya bahkan setelah program ditutup. Jika beberapa berkas diubah setelahnya, program memberi peringatan dan Anda dapat membiarkannya seperti adanya. Jumlah penggantian yang disimpan dipilih di *Alat → Pengaturan → Umum → Riwayat penggantian*.
- **Cadangan**: di *Alat → Pengaturan → Umum → Folder cadangan* pilih sebuah folder. Setiap berkas
  disalin ke sana, beserta struktur foldernya, sebelum diubah. Salinan ini tetap ada setelah program ditutup.

Untuk pekerjaan penting, atur folder cadangan atau gunakan sistem kendali versi seperti Git.

<a name="s9"></a>

## 9. Ekspresi reguler

Aktifkan **Regex** untuk menggunakan ekspresi reguler (sintaks `re` Python). Beberapa contoh:

| Ekspresi | Menemukan |
|---|---|
| `colou?r` | `color` dan `colour` |
| `\d+` | satu atau lebih digit |
| `\bv\d+\.\d+` | versi seperti `v1.2`, `v10.0` |
| `^\s*#` | baris yang diawali `#` (komentar) |
| `\w+@\w+\.\w+` | alamat email sederhana |
| `(\d{2})/(\d{2})/(\d{4})` | tanggal seperti `31/12/2026`, dengan tiga grup |

**Penggantian dengan grup.** Di *Ganti*, `\1` adalah **seluruh kecocokan**, dan `\2`, `\3`, … adalah grup dalam
tanda kurung di ekspresi Anda, berurutan. Contoh: untuk mengubah `31/12/2026` menjadi `2026-12-31`:

- Temukan: `(\d{2})/(\d{2})/(\d{4})`
- Ganti: `\4-\3-\2`

`\n` di penggantian adalah akhir baris. Tanpa *Regex*, penggantian digunakan persis seperti yang ditulis.

| Ganti | |
|---|---|
| `\U` | dari sini sampai \E: huruf besar |
| `\L` | dari sini sampai \E: huruf kecil |
| `\E` | akhir \U atau \L |
| `\u` | huruf berikutnya huruf besar |
| `\l` | huruf berikutnya huruf kecil |
| `\i` | penghitung: 1, 2, 3… (mulai lagi di setiap berkas) |
| `\i{001}` | penghitung dengan nol di depan: 001, 002 |
| `\i{10,5}` | penghitung dari 10, bertambah 5 setiap kali |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Bantuan regex** (**F2** atau tombol *.\*?*). Menjelaskan ekspresi Anda bagian demi bagian, memungkinkan Anda
mencobanya pada teks Anda sendiri, dan menampilkan hasil penggantian sebelum berkas apa pun disentuh. Di kiri ada pola
siap pakai untuk email, URL, tanggal, angka, dan lainnya.

![Asisten regex](screenshots/regex-helper.png)

**Tutorial ekspresi reguler** (**F1**, *Bantuan → Tutorial ekspresi reguler*). Sebelas pelajaran singkat, dari dasar sampai
penggantian dengan grup. Setiap contoh terbuka di asisten regex dengan satu klik.

<a name="s10"></a>

## 10. Penggantian ganda

Tombol **A→B** (atau **Ctrl+M**): *Penggantian ganda*. Daftar pasangan cari → ganti, diterapkan bersama dalam satu
kali proses.

- Setiap baris punya opsi *Regex*, *Abaikan besar/kecil huruf*, dan *Kata utuh* sendiri.
- Semua baris bekerja pada teks asli, sehingga `A→B` dan `B→A` benar-benar menukar dua kata.
- Jika dua baris menemukan teks yang tumpang tindih, yang dimulai lebih dulu yang menang, lalu yang lebih panjang.
- Anda dapat menempelkan baris dari Excel, atau mengimpor dan mengekspor daftar sebagai CSV (*Impor*,
  *Ekspor*).
- **Cari** menunjukkan apa yang akan berubah; **Ganti semua** menerapkan daftar.

Contoh: menerjemahkan tiga label di seluruh situs web sekaligus:

| Temukan | Ganti |
|---|---|
| `Home` | `Beranda` |
| `Contact us` | `Hubungi kami` |
| `Search` | `Cari` |

<a name="s11"></a>

## 11. Menyunting berkas

- **Klik dua kali pada baris hasil**: berkas terbuka di editor Anda pada baris itu (Notepad++ langsung melompat ke
  sana). Pilih editor di *Alat → Pengaturan → Umum → Editor eksternal*; tanpa itu, editor teks
  bawaan yang dipakai.
- **Klik dua kali di pratinjau** (atau *Edit di sini*): editor cepat terbuka dengan 30 baris di sekitar baris yang
  diklik. **Ctrl+S** menyimpan, **Esc** menutup. Editor ini mempertahankan pengodean dan akhir baris berkas, dan tidak
  menyentuh berkas jika program lain mengubahnya sementara itu.

<a name="s12"></a>

## 12. Pencarian tersimpan dan riwayat

**Pencarian tersimpan** (tombol bintang, **Ctrl+S** untuk menyimpan, **Ctrl+O** untuk membuka). Menyimpan teks yang
dicari, pengganti, folder, mask, opsi, dan filter dengan nama pilihan Anda. Membuka salah satunya mengisi kolom tanpa
memulai pencarian, sehingga Anda dapat memeriksanya dulu.

**Riwayat.** Setiap kolom mengingat entri terakhir Anda (sampai 100). Klik tombol jam untuk melihatnya, atau mulai
mengetik untuk mendapat saran. Di *Alat → Riwayat* (**Ctrl+H**) Anda dapat menyunting, mengurutkan ulang,
menghapus, atau mengosongkannya.

<a name="s13"></a>

## 13. Mengekspor hasil

*File → Ekspor hasil* (**Ctrl+E**). Format mengikuti ekstensi yang Anda pilih:

- **Excel** (`.xlsx`): kecocokan disorot dan dengan filter, ditambah lembar berisi berkas, pengaturan pencarian, dan
  kesalahan jika ada;
- **HTML**: satu halaman untuk peramban apa pun, dengan jalur yang dapat diklik;
- **CSV**, **JSON**, atau **teks**, untuk program lain.

Laporan selalu berisi semua kecocokan, termasuk yang melebihi 300 baris per berkas yang ditampilkan di daftar.

<a name="s14"></a>

## 14. Pengaturan

*Alat → Pengaturan* (**Ctrl+,**). Setiap perubahan langsung berlaku.

- **Umum**: *Editor eksternal*, *Folder cadangan*, *Riwayat penggantian*, *Tema*, *Bahasa*, *Cache pencarian*,
  *Proses pencarian*, *Menu Explorer*, *Pembaruan*.
- **Pengodean**: berkas dibaca dulu sebagai UTF-8; jika gagal, pengodean dideteksi otomatis, atau program mencoba
  pengodean pilihan secara berurutan. Ubah hanya jika beberapa berkas menampilkan karakter yang salah.
- **Riwayat**: daftar entri sebelumnya untuk setiap kolom.

**Tema dan bahasa.** *Tampilan → Tema* menyediakan lebih dari 70 tema terang dan gelap (mengarahkan kursor
menampilkan pratinjau); *Tampilan → Bahasa* menyediakan 47 bahasa. Keduanya dapat mengikuti Windows
(*Sama seperti Windows*).

**Pembaruan.** Saat dimulai, paling banyak sekali sehari, program bertanya ke GitHub Release mana yang terbaru;
program hanya mengirim nama dan versi program, tanpa data pribadi. Jika Release lebih baru, sebuah pesan menawarkan
*Unduh* (membuka halaman Release di browser: tidak ada yang diunduh atau dipasang otomatis),
*Lewati versi ini* (tidak ada lagi pemberitahuan otomatis untuk versi itu), dan *Nanti*.
*Bantuan → Periksa pembaruan* langsung memeriksa dan selalu memberi tahu hasilnya. Di
*Alat → Pengaturan → Umum → Pembaruan*, *Periksa pembaruan saat mulai* menyalakan atau mematikan
pemeriksaan otomatis, dan *Periksa sekarang* langsung memeriksa.

**Pindah ke PC lain.** *Alat → Ekspor pengaturan* menyimpan semuanya (riwayat, pencarian tersimpan, opsi) ke
satu berkas; *Alat → Impor pengaturan* memuatnya di PC lain.

**Lokasi pengaturan:** `%APPDATA%\RegexReplacePro` (Windows dengan pemasang), di sebelah program (versi portabel),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Alat → Buka folder pengaturan* membukanya.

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
| Enter (di kolom) / Ctrl+Enter | Cari |
| Esc | Hentikan |
| F3 / Shift+F3 | Kecocokan berikutnya / Kecocokan sebelumnya |
| Ctrl+F | Kolom pencarian |
| Ctrl+Shift+F | Saring hasil |
| Ctrl+Shift+R | Ganti semua |
| Ctrl+Z | Urungkan penggantian terakhir |
| Ctrl+Shift+Z | Riwayat penggantian |
| Ctrl+M | Penggantian ganda |
| Ctrl+S / Ctrl+O | Simpan pencarian ini / Pencarian tersimpan |
| Ctrl+E | Ekspor hasil |
| Ctrl+H | Riwayat |
| Ctrl+, | Pengaturan |
| F1 | Tutorial ekspresi reguler |
| F2 | Bantuan regex |
| F4 | Panel pratinjau |
| Enter (Pratinjau penggantian) | Ganti di berkas ini |
| Spasi | Centang yang dipilih / Hapus centang yang dipilih |
| Ctrl+Q | Keluar |

<a name="s17"></a>

## 17. Pertanyaan dan masalah

**Berkas yang saya harapkan tidak ada di hasil.** Periksa mask berkas, kolom *Kecualikan*, opsi *Subfolder*, dan
tombol *Filter* (disorot saat aktif). Periksa juga bahwa *Saring hasil* kosong.

**Berkas Word, Excel, atau PDF tidak berubah.** Berkas itu hanya dicari: program tidak pernah mengubahnya.

**Karakter aneh di pratinjau.** Berkas memakai pengodean yang tidak umum: atur di
*Alat → Pengaturan → Pengodean*.

**"Ekspresi tidak valid".** Dengan *Regex* aktif, karakter seperti `( ) [ ] . * + ? \ |` punya arti khusus. Untuk
mencarinya apa adanya, beri `\` di depannya (`\.` menemukan titik) atau matikan *Regex*.

**Pencarian pertama lambat.** Biasanya antivirus memeriksa setiap berkas saat dibuka. Pencarian berikutnya di folder
yang sama jauh lebih cepat berkat cache pencarian.

**Saya tidak sengaja mengganti sesuatu.** Tekan **Ctrl+Z** (*Riwayat penggantian*: Ctrl+Shift+Z), atau ambil berkas dari folder cadangan.

**Versi baru sudah keluar tetapi program tidak memberi tahu.** Pastikan *Periksa pembaruan saat mulai* menyala
(*Alat → Pengaturan → Umum → Pembaruan*), atau gunakan *Bantuan → Periksa pembaruan*.
Pemeriksaan memerlukan akses internet ke github.com.

**Melaporkan masalah atau ide:** buka [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) di GitHub.

---

RegexReplace Pro adalah perangkat lunak bebas (GNU GPL 3.0). Jika bermanfaat bagi Anda, Anda dapat mendukung
pengembangannya dengan [donasi](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
