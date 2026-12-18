# RegexReplace Pro：用户手册

{{LANGUAGES}}

本手册逐步介绍如何使用本程序。按钮和菜单的名称与程序在此语言下显示的名称一致。功能列表、下载以及从源代码构建的方法，请参阅 [README](../README.md)。

## 目录

1. [安装与启动](#s1)
2. [主窗口](#s2)
3. [第一次搜索](#s3)
4. [搜索选项](#s4)
5. [选择文件](#s5)
6. [阅读结果](#s6)
7. [替换](#s7)
8. [撤销与备份](#s8)
9. [正则表达式](#s9)
10. [多重替换](#s10)
11. [编辑文件](#s11)
12. [已保存的搜索与历史记录](#s12)
13. [导出结果](#s13)
14. [设置](#s14)
15. [命令行](#s15)
16. [键盘快捷键](#s16)
17. [常见问题](#s17)

---

<a name="s1"></a>

## 1. 安装与启动

从 [Releases](https://github.com/GualinoStefano/RegexReplacePro/releases) 页面下载适合您系统的文件。

- **Windows，安装程序**（`…-setup.exe`）：运行它，选择语言，以及只为自己安装（无需管理员密码）还是为所有用户安装。可以在桌面添加图标。
- **Windows，便携版**（`…-windows-x64.zip`）：解压到任意位置，甚至 U 盘上，然后启动 `RegexReplacePro.exe`。设置保存在程序旁边的 `settings.dat` 中。
- **Linux**：给 `.AppImage` 文件加上可执行权限（`chmod +x`），然后双击它。
- **macOS**：打开 `.dmg`，把应用拖到 *应用程序* 文件夹。第一次请右键单击并选择 *打开*。

在 Windows 上，程序使用个人证书签名，因此 Windows 可能提示 *未知发布者*。如果出现 SmartScreen，请单击 *更多信息 → 仍要运行*。

程序的语言可以随时在 *{{&View}} → {{Language}}* 中更改。

**从文件资源管理器搜索（Windows）。** 在 *{{&Tools}} → {{Settings…}} → {{General}}* 中勾选 *{{Explorer menu}}*。之后可以右键单击任意文件夹并选择 *{{Search here with RegexReplace Pro}}*。

**更新。** 有新版本发布时，程序会通知您：请参阅[第 14 章](#s14)。

<a name="s2"></a>

## 2. 主窗口

![主窗口](screenshots/main.png)

从上到下：

| 部分 | 用途 |
|---|---|
| **{{Find}}** | 要查找的文本或正则表达式。 |
| **{{Replace}}** | 替换文本。留空则删除找到的内容。 |
| **{{In folder}}** | 搜索的文件夹。可以直接输入、用 *{{Browse…}}* 选择，或从文件资源管理器拖入文件夹。 |
| **{{Files}}** | 文件掩码：在哪些文件中搜索，例如 `*.py;*.js`。留空表示所有文件。 |
| **{{Exclude}}** | 要跳过的文件夹，例如 `.git;node_modules`。 |
| 选项按钮 | *{{Ignore case}}*、*{{Whole word}}*、*{{Regex}}*、*{{Dot all}}*、*{{Subfolders}}*、*{{Archives}}*、*{{Office}}*、*{{PDF}}*（见[第 4 章](#s4)）。 |
| **{{Search}}**、**{{Replace all}}**、**{{Replace in checked}}** | 三个主要命令。 |
| 结果列表（左侧） | 找到的每个文件，其下是找到的行。 |
| **{{Filter results…}}** | 列表上方的输入框，用于隐藏不需要的结果。 |
| 预览（右侧） | 选中的文件，带行号，匹配处高亮显示。 |
| 状态栏（底部） | 进度、已用时间、文件数和匹配数、*{{Stop}}* 按钮。 |

输入框旁边有一些小按钮：

- **时钟**：该输入框最近输入过的内容；
- **星号**：*{{Saved searches}}*（[第 12 章](#s12)）；
- **.\*?**：*{{Regex helper}}*（[第 9 章](#s9)）；
- **A→B**：*{{Multiple replace}}*（[第 10 章](#s10)）；
- **{{Filters}}**：只搜索特定日期或大小的文件（[第 5 章](#s5)）。

拖动结果与预览之间的分隔线可以调整它们的大小。**F4** 隐藏或显示预览（*{{&View}} → {{Preview panel}}*）。

<a name="s3"></a>

## 3. 第一次搜索

1. 在 **{{Find}}** 中输入要查找的词，例如 `TODO`。
2. 在 **{{In folder}}** 中选择您的项目文件夹。
3. 在 **{{Files}}** 中输入 `*.txt`（或留空以搜索所有文件）。
4. 按 **Enter** 或单击 **{{Search}}**。

搜索过程中结果会陆续显示。**Esc**（或 *{{Stop}}*）可停止搜索。单击左侧的某一行，右侧预览会显示它在文件中的位置；**F3** 和 **Shift+F3** 跳到下一个和上一个匹配。

*{{Search}}* 从不修改任何内容：您可以放心地随意搜索多少次。

<a name="s4"></a>

## 4. 搜索选项

| 选项 | 含义 |
|---|---|
| **{{Ignore case}}** | `Name`、`name` 和 `NAME` 视为相同。 |
| **{{Whole word}}** | 能找到 `cat`，但找不到 `category`。仅用于普通文本搜索；在正则表达式中请使用 `\b`。 |
| **{{Regex}}** | *{{Find}}* 是正则表达式（Python 语法），而不是普通文本。 |
| **{{Dot all}}** | 启用 *{{Regex}}* 时，点号 `.` 也匹配换行符，因此一个匹配可以跨越多行。 |
| **{{Subfolders}}** | 同时搜索所选文件夹内的子文件夹。 |
| **{{Archives}}** | 同时搜索 `.zip`、`.tar`、`.tar.gz`、`.tgz` 和 `.tar.bz2` 内部，并可在其中替换。 |
| **{{Office}}** | 同时搜索 Word、Excel、PowerPoint 和 LibreOffice 文档。**仅搜索。** |
| **{{PDF}}** | 同时搜索 PDF 文件。**仅搜索。** |

即使不在文件掩码中，*{{Office}}* 和 *{{PDF}}* 文档也会被搜索，但它们**从不会被修改**：替换时会跳过它们，并由程序给出提示。

<a name="s5"></a>

## 5. 选择文件

**文件掩码**（*{{Files}}*）。一个或多个用 `;` 分隔的模式，应用于文件名：

| 掩码 | 搜索的文件 |
|---|---|
| *（空）* | 所有文件 |
| `*.py` | Python 文件 |
| `*.html;*.css;*.js` | 网页、样式和脚本 |
| `config.*` | `config.ini`、`config.json`、… |
| `report_??.txt` | `report_01.txt`、`report_AB.txt`、…（`?` 表示一个字符） |

**{{Exclude}}。** 要跳过的文件夹名称，用 `;` 分隔，可使用 `*` 和 `?`。默认跳过 `.git`、`.hg`、`.svn`、`node_modules`、`__pycache__`、`.venv`、`venv`、`.idea` 和 `.vs`。

**{{Filters}}** 按钮：

- **{{Modified in the last (days)}}**：只搜索最近的文件；
- **{{Size at least}} / {{Size at most}}**：只搜索特定大小的文件；
- **{{Skip what .gitignore excludes}}**：面向程序员，遵循项目中的 `.gitignore` 文件。
- **{{File also contains}} / {{File does not contain}}**：只在同时包含或不包含另一段文本的文件中搜索；对于压缩包，该条件适用于其中的每个文件。

过滤器会一直生效，直到您清除它们（*{{Reset}}*）。当它们排除了文件时，*{{Filters}}* 按钮会高亮显示，让您始终知道过滤器处于开启状态。

<a name="s6"></a>

## 6. 阅读结果

列表中的每个文件都显示其匹配数；展开即可看到各行。列表上方的摘要给出总数。

**预览** 显示整个文件，带有行号、编码和换行符类型，每个匹配都高亮显示。填写了 *{{Replace}}* 时，预览下方的框会显示所选行修改前（−）和修改后（+）的样子，让您在改动任何文件之前检查结果。

**{{Filter results…}}**（列表上方的输入框，**Ctrl+Shift+F**）。输入时，只有包含该文本的文件和行保持可见：

- 它查看文件路径和结果行的文本；
- 不区分大小写，按字面理解文本（不使用正则：`.py` 就是 ".py"）；
- 文件名匹配时，该文件的所有行都可见；
- 单击框中的 **×** 或删除文本，即可再次显示全部内容。

示例：在成千上万条结果中，输入 `\test\` 只看 *test* 文件夹中的文件，或输入 `import` 只看包含 "import" 的行。

> **重要。** 过滤器只改变**您看到的内容**，不改变要替换的内容：*{{Replace all}}* 会在找到的所有文件中替换，*{{Replace in checked}}* 会在所有勾选的文件中替换，包括被过滤器隐藏的文件。要排除某个文件，请取消勾选它并使用 *{{Replace in checked}}*。

列表的**右键菜单**：*{{Open in editor}}*、*{{Copy lines}}*、*{{Copy file path}}*、*{{Check selected}}*、*{{Uncheck selected}}*、*{{Check all}}*、*{{Uncheck all}}*、*{{Expand all}}*、*{{Collapse all}}*。

**非常大的结果。** 列表中每个文件最多显示 300 行，总计最多 100,000 行；超出部分只计数（摘要中会说明）。替换和报告始终包含所有匹配。

<a name="s7"></a>

## 7. 替换

有两种方式：

- **{{Replace all}}**（Ctrl+Shift+R）：重新搜索，并在**找到的所有文件**中替换，无论是否勾选。
- **{{Replace in checked}}**：只替换结果中勾选的内容。每个文件和每一行都有自己的复选框：取消勾选需要保持不变的内容。**空格**键可勾选或取消勾选所选的行。

**{{Replace preview}}。** 在写入任何内容之前，会有一个窗口逐个文件显示更改。*{{Replace all}}*、*{{Replace in checked}}*
和 *{{Multiple replace}}* 都会使用它；*{{Replace all}}* 会先执行一次搜索。对每个文件，您都能看到每一行现在的样子（−，
匹配内容为红色）和将要变成的样子（+，替换内容为绿色）。标题显示路径、该文件是总数中的第几个以及已确认的文件数；
窗口还会说明是否会创建备份副本。

- **{{Replace in this file}}**（Enter）：确认此文件并显示下一个；
- **{{Skip this file}}**：保持此文件不变；
- **{{Replace in all remaining files}}**：确认此文件及之后的所有文件；
- **{{Cancel}}**：什么都不替换。如果已有文件被确认，程序会先询问：*{{Replace}}*（仅这些文件）、*{{Replace nothing}}*
  或 *{{Cancel}}*（返回预览）。

直到最后才会写入。*{{Office}}* 和 *{{PDF}}* 文档不会显示，因为它们从不被修改。取消勾选
*{{Show this preview before every replace}}* 可关闭预览，在 *{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*
中可重新开启。关闭预览后，程序只会请求确认，并说明是否会创建备份副本。

推荐的操作流程：

1. 填写 *{{Find}}* 和 *{{Replace}}*，然后单击 **{{Search}}**；
2. 查看结果和预览下方的修改前/后框；
3. 取消勾选不应改变的内容；
4. 单击 **{{Replace all}}** 或 **{{Replace in checked}}**，并在预览窗口中检查每个文件。

如果在搜索后更改了 *{{Find}}* 或选项，*{{Replace in checked}}* 会要求您重新搜索，确保绝不会替换您勾选之外的内容。搜索后被其他程序修改过的文件不会被改动。

文件会以原来的编码和原来的换行符（Windows 或 Unix）保存。

<a name="s8"></a>

## 8. 撤销与备份

- **撤销**（Ctrl+Z，或 *{{&Search}} → {{&Undo last replace}}*）：恢复上一次替换所修改的文件。
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}}如果某些文件之后被更改，程序会发出警告，您可以让它们保持原样。保留的替换次数在 *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}* 中设置。
- **备份**：在 *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* 中选择一个文件夹。每个文件在修改前都会连同其文件夹结构复制到那里。这些副本在关闭程序后仍会保留。

对于重要的工作，请设置备份文件夹，或使用 Git 等版本控制系统。

<a name="s9"></a>

## 9. 正则表达式

打开 **{{Regex}}** 即可使用正则表达式（Python 的 `re` 语法）。几个示例：

| 表达式 | 查找内容 |
|---|---|
| `colou?r` | `color` 和 `colour` |
| `\d+` | 一个或多个数字 |
| `\bv\d+\.\d+` | `v1.2`、`v10.0` 之类的版本号 |
| `^\s*#` | 以 `#` 开头的行（注释） |
| `\w+@\w+\.\w+` | 简单的电子邮件地址 |
| `(\d{2})/(\d{2})/(\d{4})` | `31/12/2026` 之类的日期，带三个分组 |

**使用分组替换。** 在 *{{Replace}}* 中，`\1` 是**整个匹配**，`\2`、`\3`、… 依次是表达式中括号内的分组。示例：把 `31/12/2026` 变成 `2026-12-31`：

- {{Find}}：`(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}：`\4-\3-\2`

替换文本中的 `\n` 表示换行。未启用 *{{Regex}}* 时，替换文本会按原样使用。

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

**{{Regex helper}}**（**F2** 或 *.\*?* 按钮）。逐部分解释您的表达式，让您在自己的文本上试用，并在改动任何文件之前显示替换结果。左侧提供电子邮件地址、URL、日期、数字等现成模式。

![正则表达式助手](screenshots/regex-helper.png)

**{{Regex tutorial}}**（**F1**，*{{&Help}} → {{Regex tutorial}}*）。十一节简短课程，从基础讲到使用分组的替换。每个示例单击一下即可在助手中打开。

<a name="s10"></a>

## 10. 多重替换

**A→B** 按钮（或 **Ctrl+M**）：*{{Multiple replace}}*。一组"查找 → 替换"对的列表，一次性同时应用。

- 每一行都有自己的 *{{Regex}}*、*{{Ignore case}}* 和 *{{Whole word}}* 选项。
- 所有行都作用于原始文本，因此 `A→B` 和 `B→A` 能真正互换两个词。
- 当两行找到重叠的文本时，先开始的一行优先，其次是较长的一行。
- 可以从 Excel 粘贴行，也可以将列表导入或导出为 CSV（*{{Import…}}*、*{{Export…}}*）。
- **{{Search}}** 显示将会更改的内容；**{{Replace all}}** 应用该列表。

示例：一次性翻译整个网站中的三个标签：

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `首页` |
| `Contact us` | `联系我们` |
| `Search` | `搜索` |

<a name="s11"></a>

## 11. 编辑文件

- **双击结果行**：文件会在您的编辑器中打开并定位到该行（Notepad++ 会直接跳到那里）。在 *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}* 中选择编辑器；未设置时使用默认文本编辑器。
- **在预览中双击**（或 *{{Edit here}}*）：打开一个快速编辑器，显示所点击行前后共 30 行。**Ctrl+S** 保存，**Esc** 关闭。它会保留文件的编码和换行符；如果在此期间文件被其他程序修改，则不会改动该文件。

<a name="s12"></a>

## 12. 已保存的搜索与历史记录

**{{Saved searches}}**（星号按钮，**Ctrl+S** 保存，**Ctrl+O** 打开）。以您选择的名称保存查找文本、替换文本、文件夹、掩码、选项和过滤器。打开一项时只填写各输入框而不开始搜索，方便您先检查。

**{{History}}。** 每个输入框都会记住您最近输入的内容（最多 100 条）。单击时钟按钮即可查看，或开始输入以获得建议。在 *{{&Tools}} → {{History…}}*（**Ctrl+H**）中可以编辑、重新排序、删除或清空它们。

<a name="s13"></a>

## 13. 导出结果

*{{&File}} → {{Export results…}}*（**Ctrl+E**）。格式取决于您选择的扩展名：

- **Excel**（`.xlsx`）：匹配高亮并带有筛选，另有文件、搜索设置以及错误（如有）的工作表；
- **HTML**：适用于任何浏览器的单个页面，路径可点击；
- **CSV**、**JSON** 或 **文本**：供其他程序使用。

报告始终包含所有匹配，包括超出列表中每个文件 300 行显示上限的部分。

<a name="s14"></a>

## 14. 设置

*{{&Tools}} → {{Settings…}}*（**Ctrl+,**）。每项更改都会立即生效。

- **{{General}}**：*{{External editor}}*、*{{Backup folder}}*、*{{Replacement history}}*、*{{Theme}}*、*{{Language}}*、*{{Search cache}}*、*{{Search processes}}*、*{{Explorer menu}}*、*{{Updates}}*。
- **{{Encoding}}**：文件首先按 UTF-8 读取；如果失败，则自动检测编码，或依次尝试首选编码。只有当某些文件显示乱码时才需要修改。
- **{{History}}**：各输入框以前输入内容的列表。

**主题与语言。** *{{&View}} → {{Theme}}* 提供 70 多种浅色和深色主题（鼠标悬停时显示预览）；*{{&View}} → {{Language}}* 提供 47 种语言。两者都可以跟随 Windows（*{{Same as Windows}}*）。

**更新。** 启动时，程序每天最多一次向 GitHub 询问最新的 Release 是哪个；它只发送程序名称和版本，不发送任何个人
数据。如果该 Release 更新，会弹出一条消息，提供 *{{Download}}*（在浏览器中打开 Release 页面：不会自动下载或安装
任何东西）、*{{Skip this version}}*（不再自动提醒该版本）和 *{{Later}}*。*{{&Help}} → {{Check for updates…}}*
会立即检查并始终告诉您结果。在 *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}* 中，
*{{Check for updates at startup}}* 用于开启或关闭自动检查，*{{Check now}}* 立即检查。

**迁移到另一台电脑。** *{{&Tools}} → {{Export settings…}}* 将所有内容（历史记录、已保存的搜索、选项）保存到一个文件；*{{&Tools}} → {{Import settings…}}* 在另一台电脑上载入它。

**设置的位置：** `%APPDATA%\RegexReplacePro`（使用安装程序的 Windows）、程序旁边（便携版）、`~/.config/RegexReplacePro`（Linux）、`~/Library/Application Support/RegexReplacePro`（macOS）。*{{&Tools}} → {{Open settings folder}}* 会打开该文件夹。

<a name="s15"></a>

## 15. 命令行

`rdr` 使用与窗口相同的引擎，适用于脚本和计划任务。`rdr --help` 列出所有选项。

    rdr "TODO" C:\project -m "*.py;*.js"                搜索
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             正则搜索，并生成 Excel 报告
    rdr "old" . -r "new"                                显示将会更改的内容
    rdr "old" . -r "new" --apply --backup D:\copies     替换，并保留原文件的副本
    rdr --saved "名称" -o report.csv                    运行程序中已保存的搜索

**没有 `--apply` 就不会修改任何内容。** 从命令行进行的替换无法在窗口中撤销，因此请使用 `--backup`。退出代码：0 找到，1 未找到任何内容，2 出错。

<a name="s16"></a>

## 16. 键盘快捷键

| 按键 | 操作 |
|---|---|
| Enter（在输入框中）/ Ctrl+Enter | {{Search}} |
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
| 空格 | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. 常见问题

**预期的文件不在结果中。** 请检查文件掩码、*{{Exclude}}* 输入框、*{{Subfolders}}* 选项和 *{{Filters}}* 按钮（启用时高亮显示）。还要检查 *{{Filter results…}}* 是否为空。

**Word、Excel 或 PDF 文件没有改变。** 这些文件只会被搜索：程序从不修改它们。

**预览中出现乱码。** 文件使用了不常见的编码：请在 *{{&Tools}} → {{Settings…}} → {{Encoding}}* 中设置。

**"表达式无效"。** 启用 *{{Regex}}* 时，`( ) [ ] . * + ? \ |` 等字符有特殊含义。要按字面查找它们，请在前面加上 `\`（`\.` 匹配一个句点），或关闭 *{{Regex}}*。

**第一次搜索很慢。** 通常是杀毒软件在每次打开文件时进行检查。在同一文件夹中再次搜索时，借助搜索缓存会快得多。

**我误替换了内容。** 按 **Ctrl+Z**，或从备份文件夹中取回文件。(*{{Replacement history}}*: Ctrl+Shift+Z)

**新版本已发布，但程序没有提示。** 请确认 *{{Check for updates at startup}}* 已开启
（*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*），或使用 *{{&Help}} → {{Check for updates…}}*。
检查需要能通过互联网访问 github.com。

**报告问题或提出想法：** 在 GitHub 上创建一个 [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)。

---

RegexReplace Pro 是自由软件（GNU GPL 3.0）。如果它对您有帮助，欢迎通过[捐赠](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6)支持它的开发。
