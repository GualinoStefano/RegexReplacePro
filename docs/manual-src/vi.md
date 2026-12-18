# RegexReplace Pro: hướng dẫn sử dụng

{{LANGUAGES}}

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

Ngôn ngữ của chương trình có thể đổi bất cứ lúc nào trong *{{&View}} → {{Language}}*.

**Tìm kiếm từ File Explorer (Windows).** Trong *{{&Tools}} → {{Settings…}} → {{General}}* đánh dấu *{{Explorer menu}}*.
Sau đó bạn có thể nhấp chuột phải vào bất kỳ thư mục nào và chọn *{{Search here with RegexReplace Pro}}*.

**Cập nhật.** Chương trình báo cho bạn khi có phiên bản mới: xem [chương 14](#s14).

<a name="s2"></a>

## 2. Cửa sổ chính

![Cửa sổ chính](screenshots/main.png)

Từ trên xuống dưới:

| Phần | Công dụng |
|---|---|
| **{{Find}}** | Văn bản hoặc biểu thức chính quy cần tìm. |
| **{{Replace}}** | Văn bản thay thế. Để trống để xóa những gì tìm thấy. |
| **{{In folder}}** | Thư mục để tìm. Gõ vào, chọn bằng *{{Browse…}}* hoặc kéo một thư mục từ File Explorer vào đây. |
| **{{Files}}** | Mặt nạ tệp: tìm trong những tệp nào, ví dụ `*.py;*.js`. Để trống nghĩa là mọi tệp. |
| **{{Exclude}}** | Các thư mục bị bỏ qua, ví dụ `.git;node_modules`. |
| Các nút tùy chọn | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (xem [chương 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Ba lệnh chính. |
| Danh sách kết quả (bên trái) | Mỗi tệp tìm thấy, với các dòng tìm thấy bên dưới. |
| **{{Filter results…}}** | Ô phía trên danh sách giúp ẩn các kết quả bạn không quan tâm. |
| Xem trước (bên phải) | Tệp đang chọn, có số dòng và các kết quả khớp được tô sáng. |
| Thanh trạng thái (dưới cùng) | Tiến độ, thời gian đã trôi qua, số tệp và số kết quả khớp, nút *{{Stop}}*. |

Cạnh các ô có những nút nhỏ:

- **đồng hồ**: các mục gõ gần đây nhất trong ô đó;
- **ngôi sao**: *{{Saved searches}}* ([chương 12](#s12));
- **.\*?**: *{{Regex helper}}* ([chương 9](#s9));
- **A→B**: *{{Multiple replace}}* ([chương 10](#s10));
- **{{Filters}}**: chỉ các tệp có ngày hoặc kích thước nhất định ([chương 5](#s5)).

Bạn có thể kéo đường phân cách giữa kết quả và phần xem trước để đổi kích thước. **F4** ẩn hoặc hiện phần xem trước
(*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. Lần tìm kiếm đầu tiên

1. Trong **{{Find}}** gõ từ bạn cần tìm, ví dụ `TODO`.
2. Trong **{{In folder}}** chọn thư mục dự án của bạn.
3. Trong **{{Files}}** gõ `*.txt` (hoặc để trống để tìm trong mọi tệp).
4. Nhấn **Enter** hoặc nhấp **{{Search}}**.

Kết quả xuất hiện ngay trong khi tìm. **Esc** (hoặc *{{Stop}}*) dừng việc tìm. Nhấp vào một dòng bên trái và phần
xem trước bên phải sẽ hiển thị nó trong tệp; **F3** và **Shift+F3** chuyển tới kết quả khớp kế tiếp và trước đó.

*{{Search}}* không bao giờ thay đổi gì: bạn có thể tìm bao nhiêu lần tùy thích mà không có rủi ro.

<a name="s4"></a>

## 4. Tùy chọn tìm kiếm

| Tùy chọn | Ý nghĩa |
|---|---|
| **{{Ignore case}}** | `Tên`, `tên` và `TÊN` được coi là như nhau. |
| **{{Whole word}}** | Tìm thấy `cat` nhưng không tìm `category`. Chỉ áp dụng khi tìm văn bản thường; trong regex hãy dùng `\b`. |
| **{{Regex}}** | *{{Find}}* là biểu thức chính quy (cú pháp Python) thay vì văn bản thường. |
| **{{Dot all}}** | Với *{{Regex}}*, dấu chấm `.` cũng khớp với ký tự xuống dòng, nên một kết quả có thể trải trên nhiều dòng. |
| **{{Subfolders}}** | Tìm cả trong các thư mục nằm trong thư mục đã chọn. |
| **{{Archives}}** | Tìm cả bên trong `.zip`, `.tar`, `.tar.gz`, `.tgz` và `.tar.bz2`, và có thể thay thế bên trong chúng. |
| **{{Office}}** | Tìm cả trong tài liệu Word, Excel, PowerPoint và LibreOffice. **Chỉ tìm kiếm.** |
| **{{PDF}}** | Tìm cả trong tệp PDF. **Chỉ tìm kiếm.** |

Tài liệu *{{Office}}* và *{{PDF}}* vẫn được tìm ngay cả khi không nằm trong mặt nạ tệp, nhưng **không bao giờ bị sửa
đổi**: việc thay thế bỏ qua chúng và chương trình sẽ thông báo.

<a name="s5"></a>

## 5. Chọn tệp

**Mặt nạ tệp** (*{{Files}}*). Một hoặc nhiều mẫu, phân cách bằng `;`, áp dụng cho tên tệp:

| Mặt nạ | Tệp được tìm |
|---|---|
| *(trống)* | mọi tệp |
| `*.py` | tệp Python |
| `*.html;*.css;*.js` | trang web, kiểu dáng và script |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` là một ký tự) |

**{{Exclude}}.** Tên các thư mục bị bỏ qua, phân cách bằng `;`, cho phép `*` và `?`. Mặc định bỏ qua `.git`, `.hg`,
`.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` và `.vs`.

Nút **{{Filters}}**:

- **{{Modified in the last (days)}}**: chỉ tệp mới gần đây;
- **{{Size at least}} / {{Size at most}}**: chỉ tệp có kích thước nhất định;
- **{{Skip what .gitignore excludes}}**: cho lập trình viên, tuân theo các tệp `.gitignore` của dự án.
- **{{File also contains}} / {{File does not contain}}**: chỉ tìm trong các tệp cũng chứa, hoặc không chứa, một văn bản khác; trong tệp nén, điều kiện áp dụng cho từng tệp bên trong.

Bộ lọc vẫn hoạt động cho đến khi bạn xóa chúng (*{{Reset}}*). Khi chúng loại trừ tệp, nút *{{Filters}}* được tô sáng,
nên bạn luôn biết chúng đang bật.

<a name="s6"></a>

## 6. Đọc kết quả

Mỗi tệp trong danh sách cho biết có bao nhiêu kết quả khớp; mở nó ra để xem các dòng. Phần tóm tắt phía trên danh
sách cho biết tổng số.

**Phần xem trước** hiển thị toàn bộ tệp với số dòng, bảng mã và kiểu xuống dòng, mỗi kết quả khớp được tô sáng. Khi
*{{Replace}}* có nội dung, một khung bên dưới phần xem trước hiển thị dòng đang chọn trước (−) và sau (+) khi thay
đổi, để bạn kiểm tra kết quả trước khi bất kỳ tệp nào bị động đến.

**{{Filter results…}}** (ô phía trên danh sách, **Ctrl+Shift+F**). Khi bạn gõ, chỉ những tệp và dòng chứa văn bản đó
còn hiển thị:

- nó xét đường dẫn tệp và văn bản của các dòng kết quả;
- không phân biệt chữ hoa chữ thường và hiểu văn bản đúng nguyên văn (không dùng regex: `.py` nghĩa là ".py");
- khi tên một tệp khớp, mọi dòng của tệp đó đều hiển thị;
- dấu **×** trong ô, hoặc xóa văn bản, sẽ hiển thị lại tất cả.

Ví dụ: với hàng nghìn kết quả, gõ `\test\` để chỉ xem tệp trong các thư mục *test*, hoặc `import` để chỉ xem các dòng
có chứa "import".

> **Quan trọng.** Bộ lọc chỉ thay đổi **những gì bạn thấy**. Nó không thay đổi những gì được thay thế:
> *{{Replace all}}* thay thế trong mọi tệp tìm thấy, còn *{{Replace in checked}}* thay thế trong mọi tệp được đánh
> dấu, kể cả những tệp bị bộ lọc ẩn đi. Để loại một tệp ra, hãy bỏ đánh dấu nó và dùng *{{Replace in checked}}*.

**Menu chuột phải** của danh sách: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*,
*{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**Kết quả rất lớn.** Danh sách hiển thị tối đa 300 dòng mỗi tệp và tổng cộng 100.000 dòng; vượt quá đó thì kết quả
khớp chỉ được đếm (phần tóm tắt có ghi). Việc thay thế và báo cáo luôn bao gồm mọi kết quả khớp.

<a name="s7"></a>

## 7. Thay thế

Có hai cách:

- **{{Replace all}}** (Ctrl+Shift+R): tìm lại và thay thế **trong mọi tệp tìm thấy**, dù có được đánh dấu hay không.
- **{{Replace in checked}}**: chỉ thay thế những gì được đánh dấu trong kết quả. Mỗi tệp và mỗi dòng có ô đánh dấu
  riêng: bỏ đánh dấu những gì cần giữ nguyên. Phím **cách** đánh dấu hoặc bỏ đánh dấu các dòng đang chọn.

**{{Replace preview}}.** Trước khi ghi bất cứ thứ gì, một cửa sổ hiển thị các thay đổi lần lượt từng tệp. Cửa sổ này
được dùng bởi *{{Replace all}}*, *{{Replace in checked}}* và *{{Multiple replace}}*; *{{Replace all}}* tìm kiếm trước.
Với mỗi tệp, bạn thấy từng dòng như hiện tại (−, phần khớp màu đỏ) và như sẽ trở thành (+, phần thay thế màu xanh
lá). Phần đầu hiển thị đường dẫn, số thứ tự của tệp trên tổng số và số tệp đã được xác nhận; cửa sổ cũng cho biết có
tạo bản sao lưu hay không.

- **{{Replace in this file}}** (Enter): xác nhận tệp này và hiển thị tệp tiếp theo;
- **{{Skip this file}}**: giữ nguyên tệp này;
- **{{Replace in all remaining files}}**: xác nhận tệp này và tất cả các tệp sau;
- **{{Cancel}}**: không thay thế gì. Nếu đã có tệp được xác nhận, chương trình hỏi trước: *{{Replace}}* (chỉ những
  tệp đó), *{{Replace nothing}}* hoặc *{{Cancel}}* (quay lại bản xem trước).

Không có gì được ghi cho đến cuối. Tài liệu *{{Office}}* và *{{PDF}}* không được hiển thị, vì chúng không bao giờ bị
sửa đổi. Bỏ chọn *{{Show this preview before every replace}}* để tắt bản xem trước, và bật lại trong
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Khi tắt bản xem trước, chương trình chỉ hỏi xác
nhận và cho biết có tạo bản sao lưu hay không.

Cách làm việc được khuyên dùng:

1. điền *{{Find}}* và *{{Replace}}* rồi nhấp **{{Search}}**;
2. xem kết quả và khung trước/sau bên dưới phần xem trước;
3. bỏ đánh dấu những gì không được thay đổi;
4. nhấp **{{Replace all}}** hoặc **{{Replace in checked}}** và kiểm tra từng tệp trong cửa sổ xem trước.

Nếu bạn đổi *{{Find}}* hoặc các tùy chọn sau khi tìm, *{{Replace in checked}}* sẽ yêu cầu bạn tìm lại, để không bao
giờ thay thế thứ gì khác ngoài những gì bạn đã đánh dấu. Tệp bị chương trình khác thay đổi sau khi tìm sẽ không bị
động đến.

Tệp được lưu với bảng mã gốc và kiểu xuống dòng gốc (Windows hoặc Unix).

<a name="s8"></a>

## 8. Hoàn tác và sao lưu

- **Hoàn tác** (Ctrl+Z, hoặc *{{&Search}} → {{&Undo last replace}}*) khôi phục các tệp bị thay đổi bởi lần thay thế
  gần nhất.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Nếu một số tệp đã bị sửa sau đó, chương trình sẽ cảnh báo và bạn có thể để nguyên chúng. Số lần thay thế được giữ lại chọn trong *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Sao lưu**: trong *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* chọn một thư mục. Mỗi tệp được
  sao chép vào đó, kèm cấu trúc thư mục, trước khi bị sửa đổi. Các bản sao này vẫn còn sau khi đóng chương trình.

Với công việc quan trọng, hãy đặt thư mục sao lưu hoặc dùng hệ thống quản lý phiên bản như Git.

<a name="s9"></a>

## 9. Biểu thức chính quy

Bật **{{Regex}}** để dùng biểu thức chính quy (cú pháp `re` của Python). Vài ví dụ:

| Biểu thức | Tìm thấy |
|---|---|
| `colou?r` | `color` và `colour` |
| `\d+` | một hoặc nhiều chữ số |
| `\bv\d+\.\d+` | phiên bản như `v1.2`, `v10.0` |
| `^\s*#` | dòng bắt đầu bằng `#` (chú thích) |
| `\w+@\w+\.\w+` | địa chỉ email đơn giản |
| `(\d{2})/(\d{2})/(\d{4})` | ngày như `31/12/2026`, với ba nhóm |

**Thay thế với nhóm.** Trong *{{Replace}}*, `\1` là **toàn bộ kết quả khớp**, còn `\2`, `\3`, … là các nhóm trong
ngoặc đơn của biểu thức, theo thứ tự. Ví dụ: để biến `31/12/2026` thành `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` trong phần thay thế là ký tự xuống dòng. Khi không bật *{{Regex}}*, phần thay thế được dùng đúng như đã viết.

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

**{{Regex helper}}** (**F2** hoặc nút *.\*?*). Giải thích biểu thức của bạn từng phần, cho bạn thử trên văn bản của
mình và hiển thị kết quả thay thế trước khi bất kỳ tệp nào bị động đến. Bên trái có các mẫu dựng sẵn cho email, URL,
ngày tháng, số và nhiều thứ khác.

![Trợ lý regex](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Mười một bài học ngắn, từ cơ bản đến thay thế với
nhóm. Mỗi ví dụ mở trong trợ lý regex chỉ với một cú nhấp.

<a name="s10"></a>

## 10. Thay thế nhiều mục

Nút **A→B** (hoặc **Ctrl+M**): *{{Multiple replace}}*. Danh sách các cặp tìm → thay, được áp dụng cùng nhau trong một
lượt.

- Mỗi hàng có tùy chọn *{{Regex}}*, *{{Ignore case}}* và *{{Whole word}}* riêng.
- Mọi hàng đều làm việc trên văn bản gốc, nên `A→B` và `B→A` thực sự hoán đổi hai từ.
- Khi hai hàng tìm thấy văn bản chồng lấn nhau, hàng bắt đầu trước sẽ thắng, sau đó đến hàng dài hơn.
- Bạn có thể dán các hàng từ Excel, hoặc nhập và xuất danh sách dưới dạng CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** cho thấy những gì sẽ thay đổi; **{{Replace all}}** áp dụng danh sách.

Ví dụ: dịch ba nhãn trên toàn bộ một trang web cùng lúc:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Trang chủ` |
| `Contact us` | `Liên hệ` |
| `Search` | `Tìm kiếm` |

<a name="s11"></a>

## 11. Chỉnh sửa tệp

- **Nhấp đúp vào một dòng kết quả**: tệp mở trong trình soạn thảo của bạn tại dòng đó (Notepad++ nhảy thẳng tới đó).
  Chọn trình soạn thảo trong *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; nếu không chọn, trình
  soạn thảo văn bản mặc định sẽ được dùng.
- **Nhấp đúp trong phần xem trước** (hoặc *{{Edit here}}*): một trình soạn thảo nhanh mở ra với 30 dòng quanh dòng đã
  nhấp. **Ctrl+S** lưu, **Esc** đóng. Nó giữ nguyên bảng mã và kiểu xuống dòng của tệp, và không động vào tệp nếu
  trong lúc đó chương trình khác đã thay đổi nó.

<a name="s12"></a>

## 12. Tìm kiếm đã lưu và lịch sử

**{{Saved searches}}** (nút ngôi sao, **Ctrl+S** để lưu, **Ctrl+O** để mở). Chúng giữ văn bản tìm kiếm, phần thay
thế, thư mục, mặt nạ, tùy chọn và bộ lọc dưới một tên do bạn chọn. Mở một mục sẽ điền các ô mà không bắt đầu tìm, để
bạn kiểm tra trước.

**{{History}}.** Mỗi ô ghi nhớ các mục gần đây nhất của bạn (tối đa 100). Nhấp nút đồng hồ để xem, hoặc bắt đầu gõ để
nhận gợi ý. Trong *{{&Tools}} → {{History…}}* (**Ctrl+H**) bạn có thể sửa, sắp xếp lại, xóa bớt hoặc xóa hết.

<a name="s13"></a>

## 13. Xuất kết quả

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Định dạng theo phần mở rộng bạn chọn:

- **Excel** (`.xlsx`): kết quả khớp được tô sáng và có bộ lọc, kèm các trang tính về tệp, cài đặt tìm kiếm và lỗi
  nếu có;
- **HTML**: một trang duy nhất cho mọi trình duyệt, với đường dẫn có thể nhấp;
- **CSV**, **JSON** hoặc **văn bản**, cho các chương trình khác.

Báo cáo luôn chứa mọi kết quả khớp, kể cả những kết quả vượt quá 300 dòng mỗi tệp hiển thị trong danh sách.

<a name="s14"></a>

## 14. Cài đặt

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Mỗi thay đổi có hiệu lực ngay lập tức.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: tệp được đọc trước tiên dưới dạng UTF-8; nếu thất bại, bảng mã được tự động nhận diện, hoặc
  chương trình thử lần lượt các bảng mã ưu tiên. Chỉ thay đổi khi một số tệp hiển thị ký tự sai.
- **{{History}}**: danh sách các mục trước đây của mỗi ô.

**Giao diện và ngôn ngữ.** *{{&View}} → {{Theme}}* có hơn 70 giao diện sáng và tối (di chuột qua để xem trước);
*{{&View}} → {{Language}}* có 47 ngôn ngữ. Cả hai đều có thể theo Windows (*{{Same as Windows}}*).

**Cập nhật.** Khi khởi động, tối đa mỗi ngày một lần, chương trình hỏi GitHub bản Release nào mới nhất; chương
trình chỉ gửi tên và phiên bản của chương trình, không có dữ liệu cá nhân. Nếu Release mới hơn, một thông báo đưa ra
*{{Download}}* (mở trang Release trong trình duyệt: không có gì được tự động tải về hay cài đặt),
*{{Skip this version}}* (không còn thông báo tự động cho phiên bản đó) và *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* kiểm tra ngay và luôn cho biết kết quả. Trong
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*, *{{Check for updates at startup}}* bật hoặc tắt việc kiểm
tra tự động, và *{{Check now}}* kiểm tra ngay.

**Chuyển sang máy khác.** *{{&Tools}} → {{Export settings…}}* lưu mọi thứ (lịch sử, tìm kiếm đã lưu, tùy chọn) vào
một tệp; *{{&Tools}} → {{Import settings…}}* nạp tệp đó trên máy kia.

**Nơi lưu cài đặt:** `%APPDATA%\RegexReplacePro` (Windows có trình cài đặt), cạnh chương trình (bản di động),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* mở thư mục này.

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
| Enter (trong các ô) / Ctrl+Enter | {{Search}} |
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
| Phím cách | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Câu hỏi và sự cố

**Một tệp tôi mong đợi không có trong kết quả.** Kiểm tra mặt nạ tệp, ô *{{Exclude}}*, tùy chọn *{{Subfolders}}* và
nút *{{Filters}}* (được tô sáng khi đang bật). Kiểm tra cả ô *{{Filter results…}}* có trống không.

**Tệp Word, Excel hoặc PDF không thay đổi.** Chúng chỉ được tìm kiếm: chương trình không bao giờ sửa đổi chúng.

**Ký tự lạ trong phần xem trước.** Tệp dùng bảng mã không phổ biến: đặt nó trong
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**"Biểu thức không hợp lệ".** Khi bật *{{Regex}}*, các ký tự như `( ) [ ] . * + ? \ |` có nghĩa đặc biệt. Để tìm
chúng theo nghĩa đen, đặt `\` phía trước (`\.` tìm dấu chấm) hoặc tắt *{{Regex}}*.

**Lần tìm đầu tiên chậm.** Thường là do phần mềm diệt virus kiểm tra từng tệp khi mở. Các lần tìm sau trong cùng thư
mục nhanh hơn nhiều nhờ bộ nhớ đệm tìm kiếm.

**Tôi lỡ thay thế nhầm.** Nhấn **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), hoặc lấy lại tệp từ thư mục sao lưu.

**Đã có phiên bản mới nhưng chương trình không báo.** Hãy kiểm tra *{{Check for updates at startup}}* đang bật
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), hoặc dùng *{{&Help}} → {{Check for updates…}}*. Việc kiểm
tra cần truy cập internet tới github.com.

**Báo cáo sự cố hoặc ý tưởng:** mở một [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) trên GitHub.

---

RegexReplace Pro là phần mềm tự do (GNU GPL 3.0). Nếu nó hữu ích với bạn, bạn có thể ủng hộ việc phát triển bằng một
khoản [quyên góp](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
