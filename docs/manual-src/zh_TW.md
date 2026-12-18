# RegexReplace Pro：使用手冊

{{LANGUAGES}}

本手冊逐步說明如何使用本程式。按鈕與選單的名稱與程式在此語言下顯示的名稱相同。功能清單、下載以及從原始碼建置的方法，請參閱 [README](../README.md)。

## 目錄

1. [安裝與啟動](#s1)
2. [主視窗](#s2)
3. [第一次搜尋](#s3)
4. [搜尋選項](#s4)
5. [選擇檔案](#s5)
6. [閱讀結果](#s6)
7. [取代](#s7)
8. [復原與備份](#s8)
9. [規則運算式](#s9)
10. [多重取代](#s10)
11. [編輯檔案](#s11)
12. [已儲存的搜尋與歷史記錄](#s12)
13. [匯出結果](#s13)
14. [設定](#s14)
15. [命令列](#s15)
16. [鍵盤快速鍵](#s16)
17. [常見問題](#s17)

---

<a name="s1"></a>

## 1. 安裝與啟動

從 [Releases](https://github.com/GualinoStefano/RegexReplacePro/releases) 頁面下載適合您系統的檔案。

- **Windows，安裝程式**（`…-setup.exe`）：執行它，選擇語言，以及只為自己安裝（不需系統管理員密碼）或為所有使用者安裝。可以在桌面新增圖示。
- **Windows，可攜版**（`…-windows-x64.zip`）：解壓縮到任何位置，甚至隨身碟上，然後啟動 `RegexReplacePro.exe`。設定會儲存在程式旁邊的 `settings.dat`。
- **Linux**：讓 `.AppImage` 檔案可執行（`chmod +x`），然後按兩下它。
- **macOS**：開啟 `.dmg`，把 App 拖到 *應用程式* 資料夾。第一次請按右鍵並選擇 *打開*。

在 Windows 上，程式以個人憑證簽署，因此 Windows 可能顯示 *未知的發行者*。如果出現 SmartScreen，請按一下 *其他資訊 → 仍要執行*。

程式的語言可以隨時在 *{{&View}} → {{Language}}* 中變更。

**從檔案總管搜尋（Windows）。** 在 *{{&Tools}} → {{Settings…}} → {{General}}* 中勾選 *{{Explorer menu}}*。之後即可在任何資料夾上按右鍵並選擇 *{{Search here with RegexReplace Pro}}*。

**更新。** 有新版本發布時，程式會通知您：請參閱[第 14 章](#s14)。

<a name="s2"></a>

## 2. 主視窗

![主視窗](screenshots/main.png)

由上到下：

| 部分 | 用途 |
|---|---|
| **{{Find}}** | 要尋找的文字或規則運算式。 |
| **{{Replace}}** | 取代文字。留空則刪除找到的內容。 |
| **{{In folder}}** | 搜尋的資料夾。可直接輸入、用 *{{Browse…}}* 選擇，或從檔案總管拖入資料夾。 |
| **{{Files}}** | 檔案遮罩：要在哪些檔案中搜尋，例如 `*.py;*.js`。留空表示所有檔案。 |
| **{{Exclude}}** | 要略過的資料夾，例如 `.git;node_modules`。 |
| 選項按鈕 | *{{Ignore case}}*、*{{Whole word}}*、*{{Regex}}*、*{{Dot all}}*、*{{Subfolders}}*、*{{Archives}}*、*{{Office}}*、*{{PDF}}*（見[第 4 章](#s4)）。 |
| **{{Search}}**、**{{Replace all}}**、**{{Replace in checked}}** | 三個主要指令。 |
| 結果清單（左側） | 找到的每個檔案，其下是找到的行。 |
| **{{Filter results…}}** | 清單上方的輸入框，用來隱藏不需要的結果。 |
| 預覽（右側） | 選取的檔案，附行號，相符處以醒目提示顯示。 |
| 狀態列（底部） | 進度、經過時間、檔案數與相符數、*{{Stop}}* 按鈕。 |

輸入欄位旁有幾個小按鈕：

- **時鐘**：該欄位最近輸入過的內容；
- **星號**：*{{Saved searches}}*（[第 12 章](#s12)）；
- **.\*?**：*{{Regex helper}}*（[第 9 章](#s9)）；
- **A→B**：*{{Multiple replace}}*（[第 10 章](#s10)）；
- **{{Filters}}**：只搜尋特定日期或大小的檔案（[第 5 章](#s5)）。

拖曳結果與預覽之間的分隔線可以調整它們的大小。**F4** 隱藏或顯示預覽（*{{&View}} → {{Preview panel}}*）。

<a name="s3"></a>

## 3. 第一次搜尋

1. 在 **{{Find}}** 中輸入要尋找的字詞，例如 `TODO`。
2. 在 **{{In folder}}** 中選擇您的專案資料夾。
3. 在 **{{Files}}** 中輸入 `*.txt`（或留空以搜尋所有檔案）。
4. 按 **Enter** 或按一下 **{{Search}}**。

搜尋時結果會陸續顯示。**Esc**（或 *{{Stop}}*）可停止搜尋。按一下左側某一行，右側預覽會顯示它在檔案中的位置；**F3** 和 **Shift+F3** 跳到下一個和上一個相符處。

*{{Search}}* 從不修改任何內容：您可以放心地隨意搜尋多少次。

<a name="s4"></a>

## 4. 搜尋選項

| 選項 | 意義 |
|---|---|
| **{{Ignore case}}** | `Name`、`name` 與 `NAME` 視為相同。 |
| **{{Whole word}}** | 能找到 `cat`，但找不到 `category`。僅適用於一般文字搜尋；在規則運算式中請使用 `\b`。 |
| **{{Regex}}** | *{{Find}}* 是規則運算式（Python 語法），而不是一般文字。 |
| **{{Dot all}}** | 啟用 *{{Regex}}* 時，點號 `.` 也符合換行字元，因此一個相符處可以跨越多行。 |
| **{{Subfolders}}** | 一併搜尋所選資料夾內的子資料夾。 |
| **{{Archives}}** | 一併搜尋 `.zip`、`.tar`、`.tar.gz`、`.tgz` 與 `.tar.bz2` 內部，並可在其中取代。 |
| **{{Office}}** | 一併搜尋 Word、Excel、PowerPoint 與 LibreOffice 文件。**僅搜尋。** |
| **{{PDF}}** | 一併搜尋 PDF 檔案。**僅搜尋。** |

即使不在檔案遮罩中，*{{Office}}* 與 *{{PDF}}* 文件也會被搜尋，但它們**永遠不會被修改**：取代時會略過它們，並由程式提示。

<a name="s5"></a>

## 5. 選擇檔案

**檔案遮罩**（*{{Files}}*）。一個或多個以 `;` 分隔的模式，套用在檔名上：

| 遮罩 | 搜尋的檔案 |
|---|---|
| *（空白）* | 所有檔案 |
| `*.py` | Python 檔案 |
| `*.html;*.css;*.js` | 網頁、樣式與指令碼 |
| `config.*` | `config.ini`、`config.json`、… |
| `report_??.txt` | `report_01.txt`、`report_AB.txt`、…（`?` 代表一個字元） |

**{{Exclude}}。** 要略過的資料夾名稱，以 `;` 分隔，可使用 `*` 與 `?`。預設略過 `.git`、`.hg`、`.svn`、`node_modules`、`__pycache__`、`.venv`、`venv`、`.idea` 與 `.vs`。

**{{Filters}}** 按鈕：

- **{{Modified in the last (days)}}**：只搜尋最近的檔案；
- **{{Size at least}} / {{Size at most}}**：只搜尋特定大小的檔案；
- **{{Skip what .gitignore excludes}}**：給程式設計師使用，遵循專案中的 `.gitignore` 檔案。
- **{{File also contains}} / {{File does not contain}}**：只在同時包含或不包含另一段文字的檔案中搜尋；對於壓縮檔，此條件適用於其中的每個檔案。

篩選條件會一直有效，直到您清除它們（*{{Reset}}*）。當它們排除檔案時，*{{Filters}}* 按鈕會醒目顯示，讓您隨時知道篩選已開啟。

<a name="s6"></a>

## 6. 閱讀結果

清單中的每個檔案都會顯示相符數；展開即可看到各行。清單上方的摘要顯示總數。

**預覽** 會顯示整個檔案，附有行號、編碼與換行字元類型，每個相符處都以醒目提示顯示。填寫 *{{Replace}}* 時，預覽下方的方框會顯示所選行修改前（−）與修改後（+）的樣子，讓您在變更任何檔案之前檢查結果。

**{{Filter results…}}**（清單上方的輸入框，**Ctrl+Shift+F**）。輸入時，只有包含該文字的檔案與行會保持顯示：

- 它會查看檔案路徑與結果行的文字；
- 不區分大小寫，並按字面解讀文字（不使用規則運算式：`.py` 就是 ".py"）；
- 檔名相符時，該檔案的所有行都會顯示；
- 按一下方框中的 **×** 或刪除文字，即可再次顯示全部內容。

範例：在成千上萬筆結果中，輸入 `\test\` 只看 *test* 資料夾中的檔案，或輸入 `import` 只看包含 "import" 的行。

> **重要。** 篩選只改變**您看到的內容**，不會改變要取代的內容：*{{Replace all}}* 會在找到的所有檔案中取代，*{{Replace in checked}}* 會在所有勾選的檔案中取代，包括被篩選隱藏的檔案。若要排除某個檔案，請取消勾選它並使用 *{{Replace in checked}}*。

清單的**右鍵選單**：*{{Open in editor}}*、*{{Copy lines}}*、*{{Copy file path}}*、*{{Check selected}}*、*{{Uncheck selected}}*、*{{Check all}}*、*{{Uncheck all}}*、*{{Expand all}}*、*{{Collapse all}}*。

**非常大的結果。** 清單中每個檔案最多顯示 300 行，總共最多 100,000 行；超出的部分只計數（摘要中會說明）。取代與報告一律包含所有相符處。

<a name="s7"></a>

## 7. 取代

有兩種方式：

- **{{Replace all}}**（Ctrl+Shift+R）：重新搜尋，並在**找到的所有檔案**中取代，無論是否勾選。
- **{{Replace in checked}}**：只取代結果中勾選的內容。每個檔案與每一行都有自己的核取方塊：取消勾選需要保持不變的內容。**空白鍵**可勾選或取消勾選所選的行。

**{{Replace preview}}。** 在寫入任何內容之前，會有一個視窗逐一顯示每個檔案的變更。*{{Replace all}}*、*{{Replace in checked}}*
和 *{{Multiple replace}}* 都會使用它；*{{Replace all}}* 會先執行一次搜尋。對每個檔案，您都能看到每一行現在的樣子（−，
相符內容為紅色）和將要變成的樣子（+，取代內容為綠色）。標題顯示路徑、該檔案是總數中的第幾個以及已確認的檔案數；
視窗也會說明是否會建立備份副本。

- **{{Replace in this file}}**（Enter）：確認此檔案並顯示下一個；
- **{{Skip this file}}**：保持此檔案不變；
- **{{Replace in all remaining files}}**：確認此檔案及之後的所有檔案；
- **{{Cancel}}**：什麼都不取代。如果已有檔案被確認，程式會先詢問：*{{Replace}}*（僅這些檔案）、*{{Replace nothing}}*
  或 *{{Cancel}}*（返回預覽）。

直到最後才會寫入。*{{Office}}* 和 *{{PDF}}* 文件不會顯示，因為它們從不被修改。取消勾選
*{{Show this preview before every replace}}* 可關閉預覽，在 *{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*
中可重新開啟。關閉預覽後，程式只會要求確認，並說明是否會建立備份副本。

建議的操作流程：

1. 填寫 *{{Find}}* 和 *{{Replace}}*，然後按一下 **{{Search}}**；
2. 查看結果與預覽下方的修改前/後方框；
3. 取消勾選不應變更的內容；
4. 按一下 **{{Replace all}}** 或 **{{Replace in checked}}**，並在預覽視窗中檢查每個檔案。

如果在搜尋後變更了 *{{Find}}* 或選項，*{{Replace in checked}}* 會要求您重新搜尋，確保絕不會取代您勾選以外的內容。搜尋後被其他程式修改過的檔案不會被變更。

檔案會以原本的編碼與原本的換行字元（Windows 或 Unix）儲存。

<a name="s8"></a>

## 8. 復原與備份

- **復原**（Ctrl+Z，或 *{{&Search}} → {{&Undo last replace}}*）：還原上一次取代所修改的檔案。
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}}如果某些檔案之後被變更，程式會發出警告，您可以讓它們保持原樣。保留的取代次數在 *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}* 中設定。
- **備份**：在 *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* 中選擇一個資料夾。每個檔案在修改前都會連同資料夾結構複製到那裡。這些副本在關閉程式後仍會保留。

對於重要的工作，請設定備份資料夾，或使用 Git 等版本控制系統。

<a name="s9"></a>

## 9. 規則運算式

開啟 **{{Regex}}** 即可使用規則運算式（Python 的 `re` 語法）。幾個範例：

| 運算式 | 尋找內容 |
|---|---|
| `colou?r` | `color` 與 `colour` |
| `\d+` | 一個或多個數字 |
| `\bv\d+\.\d+` | `v1.2`、`v10.0` 之類的版本號 |
| `^\s*#` | 以 `#` 開頭的行（註解） |
| `\w+@\w+\.\w+` | 簡單的電子郵件地址 |
| `(\d{2})/(\d{2})/(\d{4})` | `31/12/2026` 之類的日期，含三個群組 |

**使用群組取代。** 在 *{{Replace}}* 中，`\1` 是**整個相符內容**，`\2`、`\3`、… 依序是運算式中括號內的群組。範例：把 `31/12/2026` 變成 `2026-12-31`：

- {{Find}}：`(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}：`\4-\3-\2`

取代文字中的 `\n` 代表換行。未啟用 *{{Regex}}* 時，取代文字會照原樣使用。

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

**{{Regex helper}}**（**F2** 或 *.\*?* 按鈕）。逐段解釋您的運算式，讓您在自己的文字上試用，並在變更任何檔案之前顯示取代結果。左側提供電子郵件地址、URL、日期、數字等現成模式。

![規則運算式小幫手](screenshots/regex-helper.png)

**{{Regex tutorial}}**（**F1**，*{{&Help}} → {{Regex tutorial}}*）。十一堂簡短課程，從基礎講到使用群組的取代。每個範例按一下即可在小幫手中開啟。

<a name="s10"></a>

## 10. 多重取代

**A→B** 按鈕（或 **Ctrl+M**）：*{{Multiple replace}}*。一份「尋找 → 取代」配對清單，一次同時套用。

- 每一列都有自己的 *{{Regex}}*、*{{Ignore case}}* 與 *{{Whole word}}* 選項。
- 所有列都作用於原始文字，因此 `A→B` 與 `B→A` 能真正互換兩個字詞。
- 當兩列找到重疊的文字時，先開始的一列優先，其次是較長的一列。
- 可以從 Excel 貼上列，也可以將清單匯入或匯出為 CSV（*{{Import…}}*、*{{Export…}}*）。
- **{{Search}}** 顯示將會變更的內容；**{{Replace all}}** 套用清單。

範例：一次翻譯整個網站中的三個標籤：

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `首頁` |
| `Contact us` | `聯絡我們` |
| `Search` | `搜尋` |

<a name="s11"></a>

## 11. 編輯檔案

- **按兩下結果行**：檔案會在您的編輯器中開啟並定位到該行（Notepad++ 會直接跳到那裡）。在 *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}* 中選擇編輯器；未設定時使用預設的文字編輯器。
- **在預覽中按兩下**（或 *{{Edit here}}*）：開啟快速編輯器，顯示所按行前後共 30 行。**Ctrl+S** 儲存，**Esc** 關閉。它會保留檔案的編碼與換行字元；如果檔案在此期間被其他程式修改，則不會變更該檔案。

<a name="s12"></a>

## 12. 已儲存的搜尋與歷史記錄

**{{Saved searches}}**（星號按鈕，**Ctrl+S** 儲存，**Ctrl+O** 開啟）。以您選擇的名稱保存尋找文字、取代文字、資料夾、遮罩、選項與篩選。開啟其中一項時只會填入各欄位而不會開始搜尋，方便您先檢查。

**{{History}}。** 每個欄位都會記住您最近輸入的內容（最多 100 筆）。按一下時鐘按鈕即可查看，或開始輸入以取得建議。在 *{{&Tools}} → {{History…}}*（**Ctrl+H**）中可以編輯、重新排序、移除或清空它們。

<a name="s13"></a>

## 13. 匯出結果

*{{&File}} → {{Export results…}}*（**Ctrl+E**）。格式取決於您選擇的副檔名：

- **Excel**（`.xlsx`）：相符處醒目顯示並附篩選，另有檔案、搜尋設定與錯誤（如有）的工作表；
- **HTML**：適用於任何瀏覽器的單一頁面，路徑可點選；
- **CSV**、**JSON** 或 **文字**：供其他程式使用。

報告一律包含所有相符處，包括超出清單中每個檔案 300 行顯示上限的部分。

<a name="s14"></a>

## 14. 設定

*{{&Tools}} → {{Settings…}}*（**Ctrl+,**）。每項變更都會立即生效。

- **{{General}}**：*{{External editor}}*、*{{Backup folder}}*、*{{Replacement history}}*、*{{Theme}}*、*{{Language}}*、*{{Search cache}}*、*{{Search processes}}*、*{{Explorer menu}}*、*{{Updates}}*。
- **{{Encoding}}**：檔案會先以 UTF-8 讀取；如果失敗，會自動偵測編碼，或依序嘗試偏好的編碼。只有當某些檔案顯示亂碼時才需要修改。
- **{{History}}**：各欄位先前輸入內容的清單。

**佈景主題與語言。** *{{&View}} → {{Theme}}* 提供 70 多種淺色與深色佈景主題（滑鼠停留時會顯示預覽）；*{{&View}} → {{Language}}* 提供 47 種語言。兩者都可以跟隨 Windows（*{{Same as Windows}}*）。

**更新。** 啟動時，程式每天最多一次向 GitHub 詢問最新的 Release 是哪個；它只傳送程式名稱和版本，不傳送任何個人
資料。如果該 Release 較新，會出現一則訊息，提供 *{{Download}}*（在瀏覽器中開啟 Release 頁面：不會自動下載或安裝
任何東西）、*{{Skip this version}}*（不再自動提醒該版本）和 *{{Later}}*。*{{&Help}} → {{Check for updates…}}*
會立即檢查並一律告訴您結果。在 *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* 中，
*{{Check for updates at startup}}* 用於開啟或關閉自動檢查，*{{Check now}}* 立即檢查。

**移轉到另一台電腦。** *{{&Tools}} → {{Export settings…}}* 將所有內容（歷史記錄、已儲存的搜尋、選項）儲存到一個檔案；*{{&Tools}} → {{Import settings…}}* 在另一台電腦上載入它。

**設定的位置：** `%APPDATA%\RegexReplacePro`（使用安裝程式的 Windows）、程式旁邊（可攜版）、`~/.config/RegexReplacePro`（Linux）、`~/Library/Application Support/RegexReplacePro`（macOS）。*{{&Tools}} → {{Open settings folder}}* 會開啟該資料夾。

<a name="s15"></a>

## 15. 命令列

`rdr` 使用與視窗相同的引擎，適用於指令碼與排程工作。`rdr --help` 會列出所有選項。

    rdr "TODO" C:\project -m "*.py;*.js"                搜尋
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             規則運算式搜尋，並產生 Excel 報告
    rdr "old" . -r "new"                                顯示將會變更的內容
    rdr "old" . -r "new" --apply --backup D:\copies     取代，並保留原始檔案的副本
    rdr --saved "名稱" -o report.csv                    執行程式中已儲存的搜尋

**沒有 `--apply` 就不會修改任何內容。** 從命令列進行的取代無法在視窗中復原，因此請使用 `--backup`。結束代碼：0 找到，1 什麼也沒找到，2 發生錯誤。

<a name="s16"></a>

## 16. 鍵盤快速鍵

| 按鍵 | 動作 |
|---|---|
| Enter（在欄位中）/ Ctrl+Enter | {{Search}} |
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
| 空白鍵 | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. 常見問題

**預期的檔案不在結果中。** 請檢查檔案遮罩、*{{Exclude}}* 欄位、*{{Subfolders}}* 選項與 *{{Filters}}* 按鈕（啟用時醒目顯示）。也請確認 *{{Filter results…}}* 是空的。

**Word、Excel 或 PDF 檔案沒有改變。** 這些檔案只會被搜尋：程式永遠不會修改它們。

**預覽中出現亂碼。** 檔案使用了不常見的編碼：請在 *{{&Tools}} → {{Settings…}} → {{Encoding}}* 中設定。

**「運算式無效」。** 啟用 *{{Regex}}* 時，`( ) [ ] . * + ? \ |` 等字元有特殊意義。若要按字面尋找它們，請在前面加上 `\`（`\.` 符合一個句點），或關閉 *{{Regex}}*。

**第一次搜尋很慢。** 通常是防毒軟體在每次開啟檔案時進行檢查。在同一資料夾中再次搜尋時，因為有搜尋快取，速度會快得多。

**我不小心取代了內容。** 按 **Ctrl+Z**，或從備份資料夾取回檔案。(*{{Replacement history}}*: Ctrl+Shift+Z)

**新版本已發布，但程式沒有提示。** 請確認 *{{Check for updates at startup}}* 已開啟
（*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*），或使用 *{{&Help}} → {{Check for updates…}}*。
檢查需要能透過網際網路連到 github.com。

**回報問題或提出想法：** 在 GitHub 上建立一個 [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)。

---

RegexReplace Pro 是自由軟體（GNU GPL 3.0）。如果它對您有幫助，歡迎透過[捐款](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6)支持它的開發。
