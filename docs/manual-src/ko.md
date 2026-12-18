# RegexReplace Pro: 사용 설명서

{{LANGUAGES}}

이 설명서는 프로그램 사용법을 단계별로 설명합니다. 버튼과 메뉴는 이 언어에서 프로그램에 표시되는 이름으로 적었습니다. 기능 목록, 다운로드, 소스 코드로 빌드하는 방법은 [README](../README.md)를 참고하세요.

## 목차

1. [설치와 실행](#s1)
2. [기본 창](#s2)
3. [첫 번째 검색](#s3)
4. [검색 옵션](#s4)
5. [파일 선택](#s5)
6. [결과 읽기](#s6)
7. [바꾸기](#s7)
8. [실행 취소와 백업](#s8)
9. [정규식](#s9)
10. [여러 항목 바꾸기](#s10)
11. [파일 편집](#s11)
12. [저장된 검색과 기록](#s12)
13. [결과 내보내기](#s13)
14. [설정](#s14)
15. [명령줄](#s15)
16. [바로 가기 키](#s16)
17. [질문과 문제 해결](#s17)

---

<a name="s1"></a>

## 1. 설치와 실행

[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases) 페이지에서 사용하는 시스템에 맞는 파일을 내려받습니다.

- **Windows, 설치 프로그램** (`…-setup.exe`): 실행한 뒤 언어를 고르고, 나만 쓰도록 설치할지(관리자 암호 불필요) 모든 사용자용으로 설치할지 선택합니다. 바탕 화면에 아이콘을 추가할 수 있습니다.
- **Windows, 포터블** (`…-windows-x64.zip`): USB 메모리를 포함해 원하는 곳에 압축을 풀고 `RegexReplacePro.exe`를 실행합니다. 설정은 프로그램 옆의 `settings.dat`에 저장됩니다.
- **Linux**: `.AppImage` 파일에 실행 권한을 주고(`chmod +x`) 두 번 클릭합니다.
- **macOS**: `.dmg`를 열고 앱을 *응용 프로그램*으로 끌어 놓습니다. 처음에는 마우스 오른쪽 버튼으로 클릭한 뒤 *열기*를 선택합니다.

Windows에서는 프로그램이 개인 인증서로 서명되어 있어 Windows가 *알 수 없는 게시자*라고 표시할 수 있습니다. SmartScreen이 나타나면 *추가 정보 → 실행*을 클릭합니다.

프로그램 언어는 언제든지 *{{&View}} → {{Language}}*에서 바꿀 수 있습니다.

**파일 탐색기에서 검색 (Windows).** *{{&Tools}} → {{Settings…}} → {{General}}*에서 *{{Explorer menu}}*를 선택합니다. 그러면 아무 폴더나 마우스 오른쪽 버튼으로 클릭해 *{{Search here with RegexReplace Pro}}*를 선택할 수 있습니다.

**업데이트.** 새 버전이 나오면 프로그램이 알려 줍니다. [14장](#s14)을 참고하세요.

<a name="s2"></a>

## 2. 기본 창

![기본 창](screenshots/main.png)

위에서 아래로:

| 부분 | 용도 |
|---|---|
| **{{Find}}** | 찾을 텍스트 또는 정규식. |
| **{{Replace}}** | 바꿀 텍스트. 비워 두면 찾은 내용을 삭제합니다. |
| **{{In folder}}** | 검색할 폴더. 직접 입력하거나 *{{Browse…}}*로 고르거나 파일 탐색기에서 폴더를 끌어다 놓습니다. |
| **{{Files}}** | 파일 마스크: 검색할 파일. 예: `*.py;*.js`. 비워 두면 모든 파일입니다. |
| **{{Exclude}}** | 건너뛸 폴더. 예: `.git;node_modules`. |
| 옵션 버튼 | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* ([4장](#s4) 참고). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | 세 가지 주요 명령. |
| 결과 목록 (왼쪽) | 찾은 각 파일과 그 아래에 찾은 줄. |
| **{{Filter results…}}** | 목록 위의 상자로, 관심 없는 결과를 숨깁니다. |
| 미리 보기 (오른쪽) | 선택한 파일을 줄 번호와 강조 표시된 일치 항목과 함께 보여 줍니다. |
| 상태 표시줄 (아래) | 진행 상황, 경과 시간, 파일 수와 일치 수, *{{Stop}}* 버튼. |

입력란 옆에는 작은 버튼이 있습니다:

- **시계**: 그 입력란에 최근 입력한 값;
- **별**: *{{Saved searches}}* ([12장](#s12));
- **.\*?**: *{{Regex helper}}* ([9장](#s9));
- **A→B**: *{{Multiple replace}}* ([10장](#s10));
- **{{Filters}}**: 특정 날짜나 크기의 파일만 ([5장](#s5)).

결과와 미리 보기 사이의 경계선을 끌면 크기를 바꿀 수 있습니다. **F4**는 미리 보기를 숨기거나 보여 줍니다(*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. 첫 번째 검색

1. **{{Find}}**에 찾을 단어를 입력합니다. 예: `TODO`.
2. **{{In folder}}**에서 프로젝트 폴더를 고릅니다.
3. **{{Files}}**에 `*.txt`를 입력합니다(모든 파일을 검색하려면 비워 둡니다).
4. **Enter**를 누르거나 **{{Search}}**를 클릭합니다.

결과는 검색하는 동안 바로 나타납니다. **Esc**(또는 *{{Stop}}*)로 멈춥니다. 왼쪽의 줄을 클릭하면 오른쪽 미리 보기에서 파일 안의 위치를 보여 줍니다. **F3**과 **Shift+F3**으로 다음과 이전 일치 항목으로 이동합니다.

*{{Search}}*는 아무것도 바꾸지 않습니다. 원하는 만큼 검색해도 안전합니다.

<a name="s4"></a>

## 4. 검색 옵션

| 옵션 | 의미 |
|---|---|
| **{{Ignore case}}** | `Name`, `name`, `NAME`을 같은 것으로 봅니다. |
| **{{Whole word}}** | `cat`은 찾지만 `category`는 찾지 않습니다. 일반 텍스트 검색에만 해당하며, 정규식에서는 `\b`를 씁니다. |
| **{{Regex}}** | *{{Find}}*를 일반 텍스트가 아닌 정규식(Python 문법)으로 처리합니다. |
| **{{Dot all}}** | *{{Regex}}*를 쓸 때 점 `.`이 줄바꿈과도 일치하므로, 일치 항목이 여러 줄에 걸칠 수 있습니다. |
| **{{Subfolders}}** | 선택한 폴더 안의 폴더도 검색합니다. |
| **{{Archives}}** | `.zip`, `.tar`, `.tar.gz`, `.tgz`, `.tar.bz2` 안도 검색하며, 그 안에서 바꿀 수도 있습니다. |
| **{{Office}}** | Word, Excel, PowerPoint, LibreOffice 문서도 검색합니다. **검색만 합니다.** |
| **{{PDF}}** | PDF 파일도 검색합니다. **검색만 합니다.** |

*{{Office}}*와 *{{PDF}}* 문서는 파일 마스크에 없어도 검색되지만 **절대 수정되지 않습니다**. 바꾸기에서는 건너뛰며, 프로그램이 이를 알려 줍니다.

<a name="s5"></a>

## 5. 파일 선택

**파일 마스크** (*{{Files}}*). `;`로 구분한 하나 이상의 패턴으로, 파일 이름에 적용됩니다:

| 마스크 | 검색되는 파일 |
|---|---|
| *(비어 있음)* | 모든 파일 |
| `*.py` | Python 파일 |
| `*.html;*.css;*.js` | 웹 페이지, 스타일, 스크립트 |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?`는 한 글자) |

**{{Exclude}}.** 건너뛸 폴더 이름을 `;`로 구분해 적으며, `*`와 `?`를 쓸 수 있습니다. 기본적으로 `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea`, `.vs`를 건너뜁니다.

**{{Filters}}** 버튼:

- **{{Modified in the last (days)}}**: 최근 파일만;
- **{{Size at least}} / {{Size at most}}**: 특정 크기의 파일만;
- **{{Skip what .gitignore excludes}}**: 프로그래머용으로, 프로젝트의 `.gitignore` 파일을 따릅니다.
- **{{File also contains}} / {{File does not contain}}**: 다른 텍스트도 포함하거나 포함하지 않는 파일에서만 찾습니다. 압축 파일에서는 그 안의 각 파일에 적용됩니다.

필터는 지울 때까지(*{{Reset}}*) 계속 적용됩니다. 필터가 파일을 제외하는 동안에는 *{{Filters}}* 버튼이 강조 표시되므로 켜져 있다는 것을 항상 알 수 있습니다.

<a name="s6"></a>

## 6. 결과 읽기

목록의 각 파일에는 일치 수가 표시됩니다. 펼치면 줄이 보입니다. 목록 위의 요약에 합계가 표시됩니다.

**미리 보기**는 파일 전체를 줄 번호, 인코딩, 줄바꿈 종류와 함께 보여 주며, 각 일치 항목을 강조 표시합니다. *{{Replace}}*가 채워져 있으면 미리 보기 아래 상자에 선택한 줄의 변경 전(−)과 변경 후(+)가 표시되므로, 파일을 건드리기 전에 결과를 확인할 수 있습니다.

**{{Filter results…}}** (목록 위의 상자, **Ctrl+Shift+F**). 입력하는 동안 그 텍스트가 들어 있는 파일과 줄만 보입니다:

- 파일 경로와 결과 줄의 텍스트를 봅니다;
- 대소문자를 구분하지 않고 텍스트를 그대로 받아들입니다(정규식 아님: `.py`는 ".py"라는 뜻);
- 파일 이름이 일치하면 그 파일의 모든 줄이 보입니다;
- 상자의 **×**를 누르거나 텍스트를 지우면 다시 모두 보입니다.

예: 결과가 수천 개일 때 `\test\`를 입력하면 *test* 폴더의 파일만, `import`를 입력하면 "import"가 들어 있는 줄만 보입니다.

> **중요.** 필터는 **보이는 것만** 바꿉니다. 바뀌는 대상은 달라지지 않습니다. *{{Replace all}}*은 찾은 모든 파일에서 바꾸고, *{{Replace in checked}}*는 필터로 숨겨진 것을 포함해 체크된 모든 파일에서 바꿉니다. 파일을 빼려면 체크를 해제하고 *{{Replace in checked}}*를 사용하세요.

목록의 **오른쪽 클릭 메뉴**: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*, *{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*, *{{Collapse all}}*.

**매우 큰 결과.** 목록에는 파일당 최대 300줄, 전체 100,000줄까지만 표시되고, 그 이상은 개수만 셉니다(요약에 표시됨). 바꾸기와 보고서에는 항상 모든 일치 항목이 포함됩니다.

<a name="s7"></a>

## 7. 바꾸기

두 가지 방법이 있습니다:

- **{{Replace all}}** (Ctrl+Shift+R): 다시 검색한 뒤 체크 여부와 관계없이 **찾은 모든 파일**에서 바꿉니다.
- **{{Replace in checked}}**: 결과에서 체크된 것만 바꿉니다. 각 파일과 각 줄에는 저마다 확인란이 있습니다. 그대로 둘 것은 체크를 해제하세요. **스페이스** 키로 선택한 줄의 체크를 켜거나 끕니다.

**{{Replace preview}}.** 무언가를 쓰기 전에, 창이 변경 내용을 파일별로 하나씩 보여 줍니다. 이 창은
*{{Replace all}}*, *{{Replace in checked}}*, *{{Multiple replace}}*에서 사용되며, *{{Replace all}}*은 먼저 검색을 합니다.
각 파일마다 모든 줄의 지금 모습(−, 일치 항목은 빨간색)과 바뀔 모습(+, 바꿀 내용은 초록색)을 볼 수 있습니다. 머리글에는
경로, 전체 중 몇 번째 파일인지, 이미 확인된 파일 수가 표시되며, 백업 사본을 만들지 여부도 창에 표시됩니다.

- **{{Replace in this file}}** (Enter): 이 파일을 확정하고 다음 파일을 보여 줍니다.
- **{{Skip this file}}**: 이 파일은 바꾸지 않습니다.
- **{{Replace in all remaining files}}**: 이 파일과 이후의 모든 파일을 확정합니다.
- **{{Cancel}}**: 아무것도 바꾸지 않습니다. 이미 확정된 파일이 있으면 먼저 묻습니다: *{{Replace}}* (그 파일만),
  *{{Replace nothing}}* 또는 *{{Cancel}}* (미리 보기로 돌아가기).

끝날 때까지 아무것도 쓰지 않습니다. *{{Office}}* 및 *{{PDF}}* 문서는 절대 수정되지 않으므로 표시되지 않습니다.
미리 보기를 끄려면 *{{Show this preview before every replace}}*의 선택을 해제하고, 다시 켜려면
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*를 사용합니다. 미리 보기가 꺼져 있으면 확인만 묻고
백업 사본을 만들지 여부를 알려 줍니다.

권장하는 작업 순서:

1. *{{Find}}*와 *{{Replace}}*를 채우고 **{{Search}}**를 클릭합니다;
2. 결과와 미리 보기 아래의 변경 전/후 상자를 확인합니다;
3. 바뀌면 안 되는 것의 체크를 해제합니다;
4. **{{Replace all}}** 또는 **{{Replace in checked}}**를 클릭하고 미리 보기 창에서 각 파일을 확인합니다.

검색한 뒤 *{{Find}}*나 옵션을 바꾸면 *{{Replace in checked}}*가 다시 검색하라고 요청하므로, 체크한 것 외의 내용이 바뀌는 일은 없습니다. 검색 후 다른 프로그램이 수정한 파일은 건드리지 않습니다.

파일은 원래 인코딩과 원래 줄바꿈(Windows 또는 Unix) 그대로 저장됩니다.

<a name="s8"></a>

## 8. 실행 취소와 백업

- **실행 취소** (Ctrl+Z 또는 *{{&Search}} → {{&Undo last replace}}*): 마지막 바꾸기로 변경된 파일을 되돌립니다.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} 이후에 수정된 파일이 있으면 프로그램이 경고하며, 그대로 둘 수 있습니다. 보관할 바꾸기 횟수는 *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*에서 정합니다.
- **백업**: *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}*에서 폴더를 고릅니다. 각 파일은 수정되기 전에 폴더 구조와 함께 그곳에 복사됩니다. 이 복사본은 프로그램을 닫은 뒤에도 남습니다.

중요한 작업에는 백업 폴더를 설정하거나 Git 같은 버전 관리 시스템을 사용하세요.

<a name="s9"></a>

## 9. 정규식

정규식(Python의 `re` 문법)을 쓰려면 **{{Regex}}**를 켭니다. 몇 가지 예:

| 식 | 찾는 것 |
|---|---|
| `colou?r` | `color`와 `colour` |
| `\d+` | 한 자리 이상의 숫자 |
| `\bv\d+\.\d+` | `v1.2`, `v10.0` 같은 버전 |
| `^\s*#` | `#`으로 시작하는 줄(주석) |
| `\w+@\w+\.\w+` | 간단한 이메일 주소 |
| `(\d{2})/(\d{2})/(\d{4})` | `31/12/2026` 같은 날짜(그룹 3개) |

**그룹을 이용한 바꾸기.** *{{Replace}}*에서 `\1`은 **일치한 전체**이고, `\2`, `\3`, …은 식 안의 괄호로 묶은 그룹을 차례로 가리킵니다. 예: `31/12/2026`을 `2026-12-31`로 바꾸려면:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

바꿀 문자열의 `\n`은 줄바꿈입니다. *{{Regex}}*가 꺼져 있으면 바꿀 문자열을 적은 그대로 사용합니다.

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

**{{Regex helper}}** (**F2** 또는 *.\*?* 버튼). 식을 부분별로 설명하고, 내 텍스트로 시험해 볼 수 있으며, 파일을 건드리기 전에 바꾸기 결과를 보여 줍니다. 왼쪽에는 이메일 주소, URL, 날짜, 숫자 등을 위한 기본 패턴이 있습니다.

![정규식 도우미](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). 기초부터 그룹을 이용한 바꾸기까지 11개의 짧은 강의입니다. 각 예제는 클릭 한 번으로 도우미에서 열립니다.

<a name="s10"></a>

## 10. 여러 항목 바꾸기

**A→B** 버튼(또는 **Ctrl+M**): *{{Multiple replace}}*. 찾기 → 바꾸기 쌍의 목록으로, 한 번의 처리에서 함께 적용됩니다.

- 각 행에는 고유한 *{{Regex}}*, *{{Ignore case}}*, *{{Whole word}}* 옵션이 있습니다.
- 모든 행은 원래 텍스트를 대상으로 동작하므로, `A→B`와 `B→A`로 두 단어를 실제로 맞바꿀 수 있습니다.
- 두 행이 겹치는 텍스트를 찾으면 먼저 시작하는 쪽이, 그다음에는 더 긴 쪽이 우선합니다.
- Excel에서 행을 붙여 넣거나, 목록을 CSV로 가져오고 내보낼 수 있습니다(*{{Import…}}*, *{{Export…}}*).
- **{{Search}}**는 무엇이 바뀔지 보여 주고, **{{Replace all}}**은 목록을 적용합니다.

예: 웹 사이트 전체에서 세 개의 레이블을 한 번에 번역하기:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `홈` |
| `Contact us` | `문의하기` |
| `Search` | `검색` |

<a name="s11"></a>

## 11. 파일 편집

- **결과 줄을 두 번 클릭**: 파일이 편집기에서 그 줄 위치로 열립니다(Notepad++는 그 줄로 바로 이동합니다). 편집기는 *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*에서 고르며, 지정하지 않으면 기본 텍스트 편집기를 씁니다.
- **미리 보기에서 두 번 클릭**(또는 *{{Edit here}}*): 클릭한 줄 주변 30줄을 보여 주는 빠른 편집기가 열립니다. **Ctrl+S**로 저장, **Esc**로 닫습니다. 파일의 인코딩과 줄바꿈을 유지하며, 그사이 다른 프로그램이 파일을 바꿨다면 파일을 건드리지 않습니다.

<a name="s12"></a>

## 12. 저장된 검색과 기록

**{{Saved searches}}** (별 버튼, 저장은 **Ctrl+S**, 열기는 **Ctrl+O**). 찾을 텍스트, 바꿀 텍스트, 폴더, 마스크, 옵션, 필터를 원하는 이름으로 저장합니다. 열면 검색을 시작하지 않고 입력란만 채우므로 먼저 확인할 수 있습니다.

**{{History}}.** 각 입력란은 최근 값을 최대 100개까지 기억합니다. 시계 버튼을 클릭하면 볼 수 있고, 입력을 시작하면 추천이 나타납니다. *{{&Tools}} → {{History…}}* (**Ctrl+H**)에서 편집, 순서 변경, 삭제, 전체 지우기를 할 수 있습니다.

<a name="s13"></a>

## 13. 결과 내보내기

*{{&File}} → {{Export results…}}* (**Ctrl+E**). 형식은 고른 확장자에 따라 정해집니다:

- **Excel** (`.xlsx`): 일치 항목이 강조 표시되고 필터가 적용되며, 파일, 검색 설정, 오류(있는 경우) 시트도 포함됩니다;
- **HTML**: 어떤 브라우저에서도 볼 수 있는 한 페이지로, 경로를 클릭할 수 있습니다;
- **CSV**, **JSON**, **텍스트**: 다른 프로그램용.

보고서에는 목록에서 파일당 300줄을 넘은 것까지 포함해 항상 모든 일치 항목이 들어 있습니다.

<a name="s14"></a>

## 14. 설정

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). 변경 사항은 바로 적용됩니다.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*, *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: 파일은 먼저 UTF-8로 읽습니다. 실패하면 인코딩을 자동으로 감지하거나, 선호하는 인코딩을 차례로 시도합니다. 일부 파일의 글자가 깨질 때만 바꾸세요.
- **{{History}}**: 각 입력란의 이전 값 목록.

**테마와 언어.** *{{&View}} → {{Theme}}*에는 70가지가 넘는 밝은 테마와 어두운 테마가 있습니다(마우스를 올리면 미리 보기가 나타남). *{{&View}} → {{Language}}*에서는 47개 언어를 고를 수 있습니다. 둘 다 Windows 설정을 따를 수 있습니다(*{{Same as Windows}}*).

**업데이트.** 시작할 때 하루에 최대 한 번, 프로그램은 GitHub에 최신 Release가 무엇인지 묻습니다. 보내는 것은
프로그램 이름과 버전뿐이며 개인 정보는 보내지 않습니다. Release가 더 새로우면 메시지가 *{{Download}}* (브라우저에서
Release 페이지를 엽니다. 자동으로 내려받거나 설치하지 않습니다), *{{Skip this version}}* (그 버전에 대해서는 더 이상
자동 알림 없음), *{{Later}}*를 제안합니다. *{{&Help}} → {{Check for updates…}}*는 바로 확인하고 항상 결과를
알려 줍니다. *{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*에서 *{{Check for updates at startup}}*은
자동 확인을 켜거나 끄고, *{{Check now}}*는 바로 확인합니다.

**다른 PC로 옮기기.** *{{&Tools}} → {{Export settings…}}*는 모든 것(기록, 저장된 검색, 옵션)을 하나의 파일로 저장하고, *{{&Tools}} → {{Import settings…}}*는 그 파일을 다른 PC에서 불러옵니다.

**설정 위치:** `%APPDATA%\RegexReplacePro`(설치 프로그램을 쓴 Windows), 프로그램 옆(포터블 버전), `~/.config/RegexReplacePro`(Linux), `~/Library/Application Support/RegexReplacePro`(macOS). *{{&Tools}} → {{Open settings folder}}*로 이 폴더를 엽니다.

<a name="s15"></a>

## 15. 명령줄

`rdr`은 창과 같은 엔진을 쓰며, 스크립트와 예약 작업에 사용합니다. `rdr --help`로 모든 옵션을 볼 수 있습니다.

    rdr "TODO" C:\project -m "*.py;*.js"                검색
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx             정규식 검색 후 Excel 보고서 작성
    rdr "old" . -r "new"                                무엇이 바뀔지 표시
    rdr "old" . -r "new" --apply --backup D:\copies     원본 복사본을 남기고 바꾸기
    rdr --saved "이름" -o report.csv                    프로그램에 저장한 검색 실행

**`--apply`가 없으면 아무것도 바뀌지 않습니다.** 명령줄에서 한 바꾸기는 창에서 실행 취소할 수 없으므로 `--backup`을 쓰세요. 종료 코드: 0 찾음, 1 아무것도 찾지 못함, 2 오류.

<a name="s16"></a>

## 16. 바로 가기 키

| 키 | 동작 |
|---|---|
| Enter (입력란에서) / Ctrl+Enter | {{Search}} |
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
| 스페이스 | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. 질문과 문제 해결

**예상한 파일이 결과에 없습니다.** 파일 마스크, *{{Exclude}}* 입력란, *{{Subfolders}}* 옵션, *{{Filters}}* 버튼(켜져 있으면 강조 표시)을 확인하세요. *{{Filter results…}}*가 비어 있는지도 확인하세요.

**Word, Excel, PDF 파일이 바뀌지 않았습니다.** 이 파일들은 검색만 합니다. 프로그램은 이 파일들을 절대 수정하지 않습니다.

**미리 보기에서 글자가 이상하게 보입니다.** 파일이 흔치 않은 인코딩을 쓰고 있습니다. *{{&Tools}} → {{Settings…}} → {{Encoding}}*에서 지정하세요.

**"잘못된 식".** *{{Regex}}*가 켜져 있으면 `( ) [ ] . * + ? \ |` 같은 문자에 특별한 의미가 있습니다. 글자 그대로 찾으려면 앞에 `\`를 붙이거나(`\.`은 마침표를 찾음) *{{Regex}}*를 끄세요.

**첫 번째 검색이 느립니다.** 보통 백신 프로그램이 파일을 열 때마다 검사하기 때문입니다. 같은 폴더에서 다시 검색하면 검색 캐시 덕분에 훨씬 빨라집니다.

**실수로 바꿨습니다.** **Ctrl+Z**를 누르거나, 백업 폴더에서 파일을 되찾으세요. (*{{Replacement history}}*: Ctrl+Shift+Z)

**새 버전이 나왔는데 프로그램이 알려 주지 않습니다.** *{{Check for updates at startup}}*이 켜져 있는지
확인하거나(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), *{{&Help}} → {{Check for updates…}}*를
사용하세요. 확인하려면 github.com에 인터넷으로 접속할 수 있어야 합니다.

**문제나 아이디어 보고:** GitHub에서 [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)를 여세요.

---

RegexReplace Pro는 자유 소프트웨어(GNU GPL 3.0)입니다. 유용하다면 [후원](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6)으로 개발을 지원할 수 있습니다.
