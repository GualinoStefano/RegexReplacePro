# RegexReplace Pro: hướng dẫn sử dụng

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · **Tiếng Việt** · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Tài liệu này giải thích từng bước cách sử dụng chương trình. Các nút và menu được gọi đúng tên mà chương trình hiển
thị bằng ngôn ngữ này. Danh sách tính năng, tải về và cách biên dịch từ mã nguồn có trong [README](../README.md).

## Mục lục

1. [Cài đặt và khởi động](#s1)
2. [Cửa sổ chính](#s2)
3. [Lần tìm kiếm đầu tiên](#s3)
4. [Tùy chọn tìm kiếm](#s4)
5. [Chọn tệp](#s5)
6. [Đọc kết quả](#s6)
7. [Thay thế](#s7)
8. [Hoàn tác và sao lưu](#s8)
9. [Biểu thức chính quy](#s9)
10. [Thay thế nhiều mục](#s10)
11. [Chỉnh sửa tệp](#s11)
12. [Tìm kiếm đã lưu và lịch sử](#s12)
13. [Xuất kết quả](#s13)
14. [Cài đặt](#s14)
15. [Dòng lệnh](#s15)
16. [Phím tắt](#s16)
17. [Câu hỏi và sự cố](#s17)

---

<a name="s1"></a>

## 1. Cài đặt và khởi động

Tải tệp cho hệ thống của bạn từ trang [Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, trình cài đặt** (`…-setup.exe`): chạy nó, chọn ngôn ngữ và chọn cài chỉ cho bạn (không cần mật khẩu
  quản trị) hay cho mọi người dùng. Bạn có thể thêm biểu tượng ra màn hình nền.
- **Windows, bản di động** (`…-windows-x64.zip`): giải nén ở bất kỳ đâu, kể cả trên USB, rồi chạy
  `RegexReplacePro.exe`. Cài đặt được lưu trong `settings.dat`, cạnh chương trình.
- **Linux**: cấp quyền thực thi cho tệp `.AppImage` (`chmod +x`) rồi nhấp đúp vào nó.
- **macOS**: mở `.dmg` và kéo ứng dụng vào *Ứng dụng*. Lần đầu tiên, nhấp chuột phải và chọn *Mở*.

Trên Windows chương trình được ký bằng chứng chỉ cá nhân, nên Windows có thể báo *nhà phát hành không xác định*. Nếu
SmartScreen xuất hiện, nhấp *Thông tin thêm → Vẫn chạy*.

Ngôn ngữ của chương trình có thể đổi bất cứ lúc nào trong *Xem → Ngôn ngữ*.

**Tìm kiếm từ File Explorer (Windows).** Trong *Công cụ → Cài đặt → Chung* đánh dấu *Menu Explorer*.
Sau đó bạn có thể nhấp chuột phải vào bất kỳ thư mục nào và chọn *Tìm ở đây bằng RegexReplace Pro*.

**Cập nhật.** Chương trình báo cho bạn khi có phiên bản mới: xem [chương 14](#s14).

<a name="s2"></a>

## 2. Cửa sổ chính

![Cửa sổ chính](screenshots/main.png)

Từ trên xuống dưới:

| Phần | Công dụng |
|---|---|
| **Tìm** | Văn bản hoặc biểu thức chính quy cần tìm. |
| **Thay bằng** | Văn bản thay thế. Để trống để xóa những gì tìm thấy. |
| **Thư mục** | Thư mục để tìm. Gõ vào, chọn bằng *Duyệt* hoặc kéo một thư mục từ File Explorer vào đây. |
| **Tệp** | Mặt nạ tệp: tìm trong những tệp nào, ví dụ `*.py;*.js`. Để trống nghĩa là mọi tệp. |
| **Loại trừ** | Các thư mục bị bỏ qua, ví dụ `.git;node_modules`. |
| Các nút tùy chọn | *Bỏ qua hoa/thường*, *Nguyên từ*, *Regex*, *Dấu chấm = tất cả*, *Thư mục con*, *Tệp nén*, *Office*, *PDF* (xem [chương 4](#s4)). |
| **Tìm kiếm**, **Thay thế tất cả**, **Thay trong tệp đã chọn** | Ba lệnh chính. |
| Danh sách kết quả (bên trái) | Mỗi tệp tìm thấy, với các dòng tìm thấy bên dưới. |
| **Lọc kết quả** | Ô phía trên danh sách giúp ẩn các kết quả bạn không quan tâm. |
| Xem trước (bên phải) | Tệp đang chọn, có số dòng và các kết quả khớp được tô sáng. |
| Thanh trạng thái (dưới cùng) | Tiến độ, thời gian đã trôi qua, số tệp và số kết quả khớp, nút *Dừng*. |

Cạnh các ô có những nút nhỏ:

- **đồng hồ**: các mục gõ gần đây nhất trong ô đó;
- **ngôi sao**: *Tìm kiếm đã lưu* ([chương 12](#s12));
- **.\*?**: *Trợ giúp regex* ([chương 9](#s9));
- **A→B**: *Thay nhiều mục* ([chương 10](#s10));
- **Bộ lọc**: chỉ các tệp có ngày hoặc kích thước nhất định ([chương 5](#s5)).

Bạn có thể kéo đường phân cách giữa kết quả và phần xem trước để đổi kích thước. **F4** ẩn hoặc hiện phần xem trước
(*Xem → Khung xem trước*).

<a name="s3"></a>

## 3. Lần tìm kiếm đầu tiên

1. Trong **Tìm** gõ từ bạn cần tìm, ví dụ `TODO`.
2. Trong **Thư mục** chọn thư mục dự án của bạn.
3. Trong **Tệp** gõ `*.txt` (hoặc để trống để tìm trong mọi tệp).
4. Nhấn **Enter** hoặc nhấp **Tìm kiếm**.

Kết quả xuất hiện ngay trong khi tìm. **Esc** (hoặc *Dừng*) dừng việc tìm. Nhấp vào một dòng bên trái và phần
xem trước bên phải sẽ hiển thị nó trong tệp; **F3** và **Shift+F3** chuyển tới kết quả khớp kế tiếp và trước đó.

*Tìm kiếm* không bao giờ thay đổi gì: bạn có thể tìm bao nhiêu lần tùy thích mà không có rủi ro.

<a name="s4"></a>

## 4. Tùy chọn tìm kiếm

| Tùy chọn | Ý nghĩa |
|---|---|
| **Bỏ qua hoa/thường** | `Tên`, `tên` và `TÊN` được coi là như nhau. |
| **Nguyên từ** | Tìm thấy `cat` nhưng không tìm `category`. Chỉ áp dụng khi tìm văn bản thường; trong regex hãy dùng `\b`. |
| **Regex** | *Tìm* là biểu thức chính quy (cú pháp Python) thay vì văn bản thường. |
| **Dấu chấm = tất cả** | Với *Regex*, dấu chấm `.` cũng khớp với ký tự xuống dòng, nên một kết quả có thể trải trên nhiều dòng. |
| **Thư mục con** | Tìm cả trong các thư mục nằm trong thư mục đã chọn. |
| **Tệp nén** | Tìm cả bên trong `.zip`, `.tar`, `.tar.gz`, `.tgz` và `.tar.bz2`, và có thể thay thế bên trong chúng. |
| **Office** | Tìm cả trong tài liệu Word, Excel, PowerPoint và LibreOffice. **Chỉ tìm kiếm.** |
| **PDF** | Tìm cả trong tệp PDF. **Chỉ tìm kiếm.** |

Tài liệu *Office* và *PDF* vẫn được tìm ngay cả khi không nằm trong mặt nạ tệp, nhưng **không bao giờ bị sửa
đổi**: việc thay thế bỏ qua chúng và chương trình sẽ thông báo.

<a name="s5"></a>

## 5. Chọn tệp

**Mặt nạ tệp** (*Tệp*). Một hoặc nhiều mẫu, phân cách bằng `;`, áp dụng cho tên tệp:

| Mặt nạ | Tệp được tìm |
|---|---|
| *(trống)* | mọi tệp |
| `*.py` | tệp Python |
| `*.html;*.css;*.js` | trang web, kiểu dáng và script |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` là một ký tự) |

**Loại trừ.** Tên các thư mục bị bỏ qua, phân cách bằng `;`, cho phép `*` và `?`. Mặc định bỏ qua `.git`, `.hg`,
`.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` và `.vs`.

Nút **Bộ lọc**:

- **Sửa đổi trong (ngày) gần đây**: chỉ tệp mới gần đây;
- **Kích thước tối thiểu / Kích thước tối đa**: chỉ tệp có kích thước nhất định;
- **Bỏ qua những gì .gitignore loại trừ**: cho lập trình viên, tuân theo các tệp `.gitignore` của dự án.
- **Tệp cũng chứa / Tệp không chứa**: chỉ tìm trong các tệp cũng chứa, hoặc không chứa, một văn bản khác; trong tệp nén, điều kiện áp dụng cho từng tệp bên trong.

Bộ lọc vẫn hoạt động cho đến khi bạn xóa chúng (*Đặt lại*). Khi chúng loại trừ tệp, nút *Bộ lọc* được tô sáng,
nên bạn luôn biết chúng đang bật.

<a name="s6"></a>

## 6. Đọc kết quả

Mỗi tệp trong danh sách cho biết có bao nhiêu kết quả khớp; mở nó ra để xem các dòng. Phần tóm tắt phía trên danh
sách cho biết tổng số.

**Phần xem trước** hiển thị toàn bộ tệp với số dòng, bảng mã và kiểu xuống dòng, mỗi kết quả khớp được tô sáng. Khi
*Thay bằng* có nội dung, một khung bên dưới phần xem trước hiển thị dòng đang chọn trước (−) và sau (+) khi thay
đổi, để bạn kiểm tra kết quả trước khi bất kỳ tệp nào bị động đến.

**Lọc kết quả** (ô phía trên danh sách, **Ctrl+Shift+F**). Khi bạn gõ, chỉ những tệp và dòng chứa văn bản đó
còn hiển thị:

- nó xét đường dẫn tệp và văn bản của các dòng kết quả;
- không phân biệt chữ hoa chữ thường và hiểu văn bản đúng nguyên văn (không dùng regex: `.py` nghĩa là ".py");
- khi tên một tệp khớp, mọi dòng của tệp đó đều hiển thị;
- dấu **×** trong ô, hoặc xóa văn bản, sẽ hiển thị lại tất cả.

Ví dụ: với hàng nghìn kết quả, gõ `\test\` để chỉ xem tệp trong các thư mục *test*, hoặc `import` để chỉ xem các dòng
có chứa "import".

> **Quan trọng.** Bộ lọc chỉ thay đổi **những gì bạn thấy**. Nó không thay đổi những gì được thay thế:
> *Thay thế tất cả* thay thế trong mọi tệp tìm thấy, còn *Thay trong tệp đã chọn* thay thế trong mọi tệp được đánh
> dấu, kể cả những tệp bị bộ lọc ẩn đi. Để loại một tệp ra, hãy bỏ đánh dấu nó và dùng *Thay trong tệp đã chọn*.

**Menu chuột phải** của danh sách: *Mở trong trình soạn thảo*, *Sao chép dòng*, *Sao chép đường dẫn tệp*, *Đánh dấu mục đã chọn*,
*Bỏ đánh dấu mục đã chọn*, *Đánh dấu tất cả*, *Bỏ đánh dấu tất cả*, *Mở rộng tất cả*, *Thu gọn tất cả*.

**Kết quả rất lớn.** Danh sách hiển thị tối đa 300 dòng mỗi tệp và tổng cộng 100.000 dòng; vượt quá đó thì kết quả
khớp chỉ được đếm (phần tóm tắt có ghi). Việc thay thế và báo cáo luôn bao gồm mọi kết quả khớp.

<a name="s7"></a>

## 7. Thay thế

Có hai cách:

- **Thay thế tất cả** (Ctrl+Shift+R): tìm lại và thay thế **trong mọi tệp tìm thấy**, dù có được đánh dấu hay không.
- **Thay trong tệp đã chọn**: chỉ thay thế những gì được đánh dấu trong kết quả. Mỗi tệp và mỗi dòng có ô đánh dấu
  riêng: bỏ đánh dấu những gì cần giữ nguyên. Phím **cách** đánh dấu hoặc bỏ đánh dấu các dòng đang chọn.

**Xem trước thay thế.** Trước khi ghi bất cứ thứ gì, một cửa sổ hiển thị các thay đổi lần lượt từng tệp. Cửa sổ này
được dùng bởi *Thay thế tất cả*, *Thay trong tệp đã chọn* và *Thay nhiều mục*; *Thay thế tất cả* tìm kiếm trước.
Với mỗi tệp, bạn thấy từng dòng như hiện tại (−, phần khớp màu đỏ) và như sẽ trở thành (+, phần thay thế màu xanh
lá). Phần đầu hiển thị đường dẫn, số thứ tự của tệp trên tổng số và số tệp đã được xác nhận; cửa sổ cũng cho biết có
tạo bản sao lưu hay không.

- **Thay thế trong tệp này** (Enter): xác nhận tệp này và hiển thị tệp tiếp theo;
- **Bỏ qua tệp này**: giữ nguyên tệp này;
- **Thay thế trong tất cả các tệp còn lại**: xác nhận tệp này và tất cả các tệp sau;
- **Hủy**: không thay thế gì. Nếu đã có tệp được xác nhận, chương trình hỏi trước: *Thay bằng* (chỉ những
  tệp đó), *Không thay thế gì* hoặc *Hủy* (quay lại bản xem trước).

Không có gì được ghi cho đến cuối. Tài liệu *Office* và *PDF* không được hiển thị, vì chúng không bao giờ bị
sửa đổi. Bỏ chọn *Hiện bản xem trước này trước mỗi lần thay thế* để tắt bản xem trước, và bật lại trong
*Công cụ → Cài đặt → Chung → Xem trước thay thế*. Khi tắt bản xem trước, chương trình chỉ hỏi xác
nhận và cho biết có tạo bản sao lưu hay không.

Cách làm việc được khuyên dùng:

1. điền *Tìm* và *Thay bằng* rồi nhấp **Tìm kiếm**;
2. xem kết quả và khung trước/sau bên dưới phần xem trước;
3. bỏ đánh dấu những gì không được thay đổi;
4. nhấp **Thay thế tất cả** hoặc **Thay trong tệp đã chọn** và kiểm tra từng tệp trong cửa sổ xem trước.

Nếu bạn đổi *Tìm* hoặc các tùy chọn sau khi tìm, *Thay trong tệp đã chọn* sẽ yêu cầu bạn tìm lại, để không bao
giờ thay thế thứ gì khác ngoài những gì bạn đã đánh dấu. Tệp bị chương trình khác thay đổi sau khi tìm sẽ không bị
động đến.

Tệp được lưu với bảng mã gốc và kiểu xuống dòng gốc (Windows hoặc Unix).

<a name="s8"></a>

## 8. Hoàn tác và sao lưu

- **Hoàn tác** (Ctrl+Z, hoặc *Tìm kiếm → Hoàn tác lần thay thế gần nhất*) khôi phục các tệp bị thay đổi bởi lần thay thế
  gần nhất.
- **Lịch sử thay thế** (Ctrl+Shift+Z): Bản gốc của các tệp bị những lần thay thế gần đây thay đổi được giữ ở đây: bạn có thể khôi phục chúng kể cả sau khi đóng chương trình. Nếu một số tệp đã bị sửa sau đó, chương trình sẽ cảnh báo và bạn có thể để nguyên chúng. Số lần thay thế được giữ lại chọn trong *Công cụ → Cài đặt → Chung → Lịch sử thay thế*.
- **Sao lưu**: trong *Công cụ → Cài đặt → Chung → Thư mục sao lưu* chọn một thư mục. Mỗi tệp được
  sao chép vào đó, kèm cấu trúc thư mục, trước khi bị sửa đổi. Các bản sao này vẫn còn sau khi đóng chương trình.

Với công việc quan trọng, hãy đặt thư mục sao lưu hoặc dùng hệ thống quản lý phiên bản như Git.

<a name="s9"></a>

## 9. Biểu thức chính quy

Bật **Regex** để dùng biểu thức chính quy (cú pháp `re` của Python). Vài ví dụ:

| Biểu thức | Tìm thấy |
|---|---|
| `colou?r` | `color` và `colour` |
| `\d+` | một hoặc nhiều chữ số |
| `\bv\d+\.\d+` | phiên bản như `v1.2`, `v10.0` |
| `^\s*#` | dòng bắt đầu bằng `#` (chú thích) |
| `\w+@\w+\.\w+` | địa chỉ email đơn giản |
| `(\d{2})/(\d{2})/(\d{4})` | ngày như `31/12/2026`, với ba nhóm |

**Thay thế với nhóm.** Trong *Thay bằng*, `\1` là **toàn bộ kết quả khớp**, còn `\2`, `\3`, … là các nhóm trong
ngoặc đơn của biểu thức, theo thứ tự. Ví dụ: để biến `31/12/2026` thành `2026-12-31`:

- Tìm: `(\d{2})/(\d{2})/(\d{4})`
- Thay bằng: `\4-\3-\2`

`\n` trong phần thay thế là ký tự xuống dòng. Khi không bật *Regex*, phần thay thế được dùng đúng như đã viết.

| Thay bằng | |
|---|---|
| `\U` | từ đây đến \E: chữ hoa |
| `\L` | từ đây đến \E: chữ thường |
| `\E` | kết thúc \U hoặc \L |
| `\u` | chữ cái tiếp theo viết hoa |
| `\l` | chữ cái tiếp theo viết thường |
| `\i` | bộ đếm: 1, 2, 3… (bắt đầu lại trong mỗi tệp) |
| `\i{001}` | bộ đếm có số 0 ở đầu: 001, 002 |
| `\i{10,5}` | bộ đếm từ 10, mỗi lần thêm 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Trợ giúp regex** (**F2** hoặc nút *.\*?*). Giải thích biểu thức của bạn từng phần, cho bạn thử trên văn bản của
mình và hiển thị kết quả thay thế trước khi bất kỳ tệp nào bị động đến. Bên trái có các mẫu dựng sẵn cho email, URL,
ngày tháng, số và nhiều thứ khác.

![Trợ lý regex](screenshots/regex-helper.png)

**Hướng dẫn biểu thức chính quy** (**F1**, *Trợ giúp → Hướng dẫn biểu thức chính quy*). Mười một bài học ngắn, từ cơ bản đến thay thế với
nhóm. Mỗi ví dụ mở trong trợ lý regex chỉ với một cú nhấp.

<a name="s10"></a>

## 10. Thay thế nhiều mục

Nút **A→B** (hoặc **Ctrl+M**): *Thay nhiều mục*. Danh sách các cặp tìm → thay, được áp dụng cùng nhau trong một
lượt.

- Mỗi hàng có tùy chọn *Regex*, *Bỏ qua hoa/thường* và *Nguyên từ* riêng.
- Mọi hàng đều làm việc trên văn bản gốc, nên `A→B` và `B→A` thực sự hoán đổi hai từ.
- Khi hai hàng tìm thấy văn bản chồng lấn nhau, hàng bắt đầu trước sẽ thắng, sau đó đến hàng dài hơn.
- Bạn có thể dán các hàng từ Excel, hoặc nhập và xuất danh sách dưới dạng CSV (*Nhập*, *Xuất*).
- **Tìm kiếm** cho thấy những gì sẽ thay đổi; **Thay thế tất cả** áp dụng danh sách.

Ví dụ: dịch ba nhãn trên toàn bộ một trang web cùng lúc:

| Tìm | Thay bằng |
|---|---|
| `Home` | `Trang chủ` |
| `Contact us` | `Liên hệ` |
| `Search` | `Tìm kiếm` |

<a name="s11"></a>

## 11. Chỉnh sửa tệp

- **Nhấp đúp vào một dòng kết quả**: tệp mở trong trình soạn thảo của bạn tại dòng đó (Notepad++ nhảy thẳng tới đó).
  Chọn trình soạn thảo trong *Công cụ → Cài đặt → Chung → Trình soạn thảo ngoài*; nếu không chọn, trình
  soạn thảo văn bản mặc định sẽ được dùng.
- **Nhấp đúp trong phần xem trước** (hoặc *Sửa tại đây*): một trình soạn thảo nhanh mở ra với 30 dòng quanh dòng đã
  nhấp. **Ctrl+S** lưu, **Esc** đóng. Nó giữ nguyên bảng mã và kiểu xuống dòng của tệp, và không động vào tệp nếu
  trong lúc đó chương trình khác đã thay đổi nó.

<a name="s12"></a>

## 12. Tìm kiếm đã lưu và lịch sử

**Tìm kiếm đã lưu** (nút ngôi sao, **Ctrl+S** để lưu, **Ctrl+O** để mở). Chúng giữ văn bản tìm kiếm, phần thay
thế, thư mục, mặt nạ, tùy chọn và bộ lọc dưới một tên do bạn chọn. Mở một mục sẽ điền các ô mà không bắt đầu tìm, để
bạn kiểm tra trước.

**Lịch sử.** Mỗi ô ghi nhớ các mục gần đây nhất của bạn (tối đa 100). Nhấp nút đồng hồ để xem, hoặc bắt đầu gõ để
nhận gợi ý. Trong *Công cụ → Lịch sử* (**Ctrl+H**) bạn có thể sửa, sắp xếp lại, xóa bớt hoặc xóa hết.

<a name="s13"></a>

## 13. Xuất kết quả

*Tệp → Xuất kết quả* (**Ctrl+E**). Định dạng theo phần mở rộng bạn chọn:

- **Excel** (`.xlsx`): kết quả khớp được tô sáng và có bộ lọc, kèm các trang tính về tệp, cài đặt tìm kiếm và lỗi
  nếu có;
- **HTML**: một trang duy nhất cho mọi trình duyệt, với đường dẫn có thể nhấp;
- **CSV**, **JSON** hoặc **văn bản**, cho các chương trình khác.

Báo cáo luôn chứa mọi kết quả khớp, kể cả những kết quả vượt quá 300 dòng mỗi tệp hiển thị trong danh sách.

<a name="s14"></a>

## 14. Cài đặt

*Công cụ → Cài đặt* (**Ctrl+,**). Mỗi thay đổi có hiệu lực ngay lập tức.

- **Chung**: *Trình soạn thảo ngoài*, *Thư mục sao lưu*, *Lịch sử thay thế*, *Chủ đề*, *Ngôn ngữ*, *Bộ nhớ đệm tìm kiếm*,
  *Số tiến trình tìm kiếm*, *Menu Explorer*, *Cập nhật*.
- **Mã hóa ký tự**: tệp được đọc trước tiên dưới dạng UTF-8; nếu thất bại, bảng mã được tự động nhận diện, hoặc
  chương trình thử lần lượt các bảng mã ưu tiên. Chỉ thay đổi khi một số tệp hiển thị ký tự sai.
- **Lịch sử**: danh sách các mục trước đây của mỗi ô.

**Giao diện và ngôn ngữ.** *Xem → Chủ đề* có hơn 70 giao diện sáng và tối (di chuột qua để xem trước);
*Xem → Ngôn ngữ* có 47 ngôn ngữ. Cả hai đều có thể theo Windows (*Giống Windows*).

**Cập nhật.** Khi khởi động, tối đa mỗi ngày một lần, chương trình hỏi GitHub bản Release nào mới nhất; chương
trình chỉ gửi tên và phiên bản của chương trình, không có dữ liệu cá nhân. Nếu Release mới hơn, một thông báo đưa ra
*Tải xuống* (mở trang Release trong trình duyệt: không có gì được tự động tải về hay cài đặt),
*Bỏ qua phiên bản này* (không còn thông báo tự động cho phiên bản đó) và *Để sau*.
*Trợ giúp → Kiểm tra cập nhật* kiểm tra ngay và luôn cho biết kết quả. Trong
*Công cụ → Cài đặt → Chung → Cập nhật*, *Kiểm tra cập nhật khi khởi động* bật hoặc tắt việc kiểm
tra tự động, và *Kiểm tra ngay* kiểm tra ngay.

**Chuyển sang máy khác.** *Công cụ → Xuất cài đặt* lưu mọi thứ (lịch sử, tìm kiếm đã lưu, tùy chọn) vào
một tệp; *Công cụ → Nhập cài đặt* nạp tệp đó trên máy kia.

**Nơi lưu cài đặt:** `%APPDATA%\RegexReplacePro` (Windows có trình cài đặt), cạnh chương trình (bản di động),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Công cụ → Mở thư mục cài đặt* mở thư mục này.

<a name="s15"></a>

## 15. Dòng lệnh

`rdr` dùng cùng bộ máy với cửa sổ, cho script và tác vụ theo lịch. `rdr --help` liệt kê mọi tùy chọn.

    rdr "TODO" C:\project -m "*.py;*.js"                tìm kiếm
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             tìm regex, kèm báo cáo Excel
    rdr "old" . -r "new"                                cho thấy những gì sẽ thay đổi
    rdr "old" . -r "new" --apply --backup D:\copies     thay thế, giữ bản sao của tệp gốc
    rdr --saved "Tên" -o report.csv                     chạy một tìm kiếm đã lưu trong chương trình

**Không có `--apply` thì không có gì bị thay đổi.** Các lần thay thế từ dòng lệnh không thể hoàn tác từ cửa sổ, vì
vậy hãy dùng `--backup`. Mã thoát: 0 có kết quả, 1 không tìm thấy gì, 2 có lỗi.

<a name="s16"></a>

## 16. Phím tắt

| Phím | Hành động |
|---|---|
| Enter (trong các ô) / Ctrl+Enter | Tìm kiếm |
| Esc | Dừng |
| F3 / Shift+F3 | Kết quả tiếp theo / Kết quả trước |
| Ctrl+F | Ô tìm kiếm |
| Ctrl+Shift+F | Lọc kết quả |
| Ctrl+Shift+R | Thay thế tất cả |
| Ctrl+Z | Hoàn tác lần thay thế gần nhất |
| Ctrl+Shift+Z | Lịch sử thay thế |
| Ctrl+M | Thay nhiều mục |
| Ctrl+S / Ctrl+O | Lưu tìm kiếm này / Tìm kiếm đã lưu |
| Ctrl+E | Xuất kết quả |
| Ctrl+H | Lịch sử |
| Ctrl+, | Cài đặt |
| F1 | Hướng dẫn biểu thức chính quy |
| F2 | Trợ giúp regex |
| F4 | Khung xem trước |
| Enter (Xem trước thay thế) | Thay thế trong tệp này |
| Phím cách | Đánh dấu mục đã chọn / Bỏ đánh dấu mục đã chọn |
| Ctrl+Q | Thoát |

<a name="s17"></a>

## 17. Câu hỏi và sự cố

**Một tệp tôi mong đợi không có trong kết quả.** Kiểm tra mặt nạ tệp, ô *Loại trừ*, tùy chọn *Thư mục con* và
nút *Bộ lọc* (được tô sáng khi đang bật). Kiểm tra cả ô *Lọc kết quả* có trống không.

**Tệp Word, Excel hoặc PDF không thay đổi.** Chúng chỉ được tìm kiếm: chương trình không bao giờ sửa đổi chúng.

**Ký tự lạ trong phần xem trước.** Tệp dùng bảng mã không phổ biến: đặt nó trong
*Công cụ → Cài đặt → Mã hóa ký tự*.

**"Biểu thức không hợp lệ".** Khi bật *Regex*, các ký tự như `( ) [ ] . * + ? \ |` có nghĩa đặc biệt. Để tìm
chúng theo nghĩa đen, đặt `\` phía trước (`\.` tìm dấu chấm) hoặc tắt *Regex*.

**Lần tìm đầu tiên chậm.** Thường là do phần mềm diệt virus kiểm tra từng tệp khi mở. Các lần tìm sau trong cùng thư
mục nhanh hơn nhiều nhờ bộ nhớ đệm tìm kiếm.

**Tôi lỡ thay thế nhầm.** Nhấn **Ctrl+Z** (*Lịch sử thay thế*: Ctrl+Shift+Z), hoặc lấy lại tệp từ thư mục sao lưu.

**Đã có phiên bản mới nhưng chương trình không báo.** Hãy kiểm tra *Kiểm tra cập nhật khi khởi động* đang bật
(*Công cụ → Cài đặt → Chung → Cập nhật*), hoặc dùng *Trợ giúp → Kiểm tra cập nhật*. Việc kiểm
tra cần truy cập internet tới github.com.

**Báo cáo sự cố hoặc ý tưởng:** mở một [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) trên GitHub.

---

RegexReplace Pro là phần mềm tự do (GNU GPL 3.0). Nếu nó hữu ích với bạn, bạn có thể ủng hộ việc phát triển bằng một
khoản [quyên góp](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
