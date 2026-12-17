# RegexReplace Pro: user manual

This manual explains how to use the program step by step. For the list of features, downloads and building
from source, see the [README](../README.md).

## Contents

1. [Installing and starting](#1-installing-and-starting)
2. [The main window](#2-the-main-window)
3. [Your first search](#3-your-first-search)
4. [Search options](#4-search-options)
5. [Choosing the files](#5-choosing-the-files)
6. [Reading the results](#6-reading-the-results)
7. [Replacing](#7-replacing)
8. [Undo and backup copies](#8-undo-and-backup-copies)
9. [Regular expressions](#9-regular-expressions)
10. [Multiple replace](#10-multiple-replace)
11. [Editing files](#11-editing-files)
12. [Saved searches and history](#12-saved-searches-and-history)
13. [Exporting the results](#13-exporting-the-results)
14. [Settings](#14-settings)
15. [Command line](#15-command-line)
16. [Keyboard shortcuts](#16-keyboard-shortcuts)
17. [Questions and problems](#17-questions-and-problems)

---

## 1. Installing and starting

Download the file for your system from the
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases) page.

- **Windows, installer** (`…-setup.exe`): run it, choose the language and whether to install for yourself only
  (no administrator password needed) or for all users. You can add a desktop icon.
- **Windows, portable** (`…-windows-x64.zip`): unzip it anywhere, even on a USB stick, and start
  `RegexReplacePro.exe`. The settings are kept in `settings.dat`, next to the program.
- **Linux**: make the `.AppImage` executable (`chmod +x`) and double-click it.
- **macOS**: open the `.dmg` and drag the app to *Applications*. The first time, right-click it and choose
  *Open*.

On Windows the program is signed with a personal certificate, so Windows may report an *unknown publisher*.
If SmartScreen appears, click *More info → Run anyway*.

**Search from File Explorer (Windows).** In *Tools → Settings → General* tick *Explorer menu*. You can then
right-click any folder and choose *Search here with RegexReplace Pro*.

## 2. The main window

![Main window](screenshots/main.png)

From top to bottom:

| Part | What it is for |
|---|---|
| **Find** | The text or regular expression to look for. |
| **Replace** | The replacement text. Leave it empty to delete what is found. |
| **In folder** | The folder to search. Type it, choose it with *Browse…*, or drag a folder from File Explorer onto it. |
| **Files** | File masks: which files to search, for example `*.py;*.js`. Empty means every file. |
| **Exclude** | Folders to skip, for example `.git;node_modules`. |
| Option buttons | *Ignore case*, *Whole word*, *Regex*, *Dot all*, *Subfolders*, *Archives*, *Office*, *PDF* (see [section 4](#4-search-options)). |
| **Search**, **Replace all**, **Replace in checked** | The three main commands. |
| Results list (left) | Every file found, with its matching lines underneath. |
| **Filter results…** | A box above the list that hides the results you are not interested in. |
| Preview (right) | The selected file, with line numbers and the matches highlighted. |
| Status bar (bottom) | Progress, elapsed time, number of files and matches, *Stop* button. |

Next to the fields there are small buttons:

- **clock**: the latest entries you typed in that field;
- **star**: saved searches ([section 12](#12-saved-searches-and-history));
- **.\*?**: the regex helper ([section 9](#9-regular-expressions));
- **A→B**: multiple replace ([section 10](#10-multiple-replace));
- **Filters**: only files of a certain date or size ([section 5](#5-choosing-the-files)).

You can drag the line between the results and the preview to resize them. **F4** hides or shows the preview.

## 3. Your first search

1. In **Find** type the word to look for, for example `TODO`.
2. In **In folder** choose the folder of your project.
3. In **Files** type `*.txt` (or leave it empty to search every file).
4. Press **Enter** or click **Search**.

The results appear while the search is running. **Esc** (or *Stop*) stops it. Click a line on the left and
the preview on the right shows it in its file; **F3** and **Shift+F3** move to the next and previous match.

Nothing is ever modified by *Search*: you can search as many times as you like without risk.

## 4. Search options

| Option | Meaning |
|---|---|
| **Ignore case** | `Name`, `name` and `NAME` are the same. |
| **Whole word** | Finds `cat` but not `category`. Only for plain text searches; in a regex use `\b`. |
| **Regex** | *Find* is a regular expression (Python syntax) instead of plain text. |
| **Dot all** | With *Regex*, the dot `.` also matches line breaks, so a match can span several lines. |
| **Subfolders** | Also searches the folders inside the chosen folder. |
| **Archives** | Also searches inside `.zip`, `.tar`, `.tar.gz`, `.tgz` and `.tar.bz2`, and can replace inside them. |
| **Office** | Also searches Word, Excel, PowerPoint and LibreOffice documents. **Search only.** |
| **PDF** | Also searches PDF files. **Search only.** |

*Office* and *PDF* documents are searched even when they are not in the file mask, but they are **never
modified**: replacements skip them, and the program says so.

## 5. Choosing the files

**File masks** (*Files*). One or more patterns separated by `;`, applied to the file name:

| Mask | Files searched |
|---|---|
| *(empty)* | every file |
| `*.py` | Python files |
| `*.html;*.css;*.js` | web pages, styles and scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` is one character) |

**Exclude.** Names of folders to skip, separated by `;`, with `*` and `?` allowed. By default `.git`, `.hg`,
`.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` and `.vs` are skipped.

**Filters** button:

- **Modified in the last (days)**: only recent files;
- **Size at least / at most**: only files of a certain size;
- **Skip what .gitignore excludes**: for programmers, follows the `.gitignore` files of the project.

Filters stay active until you clear them (*Reset*). While they are excluding files the *Filters* button is
highlighted, so you always know they are on.

## 6. Reading the results

Each file in the list shows how many matches it has; open it to see the lines. The summary above the list gives
the totals.

**The preview** shows the whole file with line numbers, its encoding and line endings, and every match
highlighted. When *Replace* is filled in, the *Replace preview* box shows the selected line before (−) and
after (+) the change, so you can check the result before touching any file.

**Filter results** (the box above the list, **Ctrl+Shift+F**). While you type, only the files and lines that
contain that text stay visible:

- it looks at the file path and at the text of the result lines;
- it ignores upper and lower case and takes the text literally (no regex: `.py` means ".py");
- when a file name matches, all its lines stay visible;
- the **×** in the box, or deleting the text, shows everything again.

Examples: with thousands of results, type `\test\` to see only the files in *test* folders, or `import` to see
only the lines containing "import".

> **Important.** The filter only changes **what you see**. It does not change what gets replaced:
> *Replace all* replaces in every matching file, and *Replace in checked* in every checked file, including
> those the filter is hiding. To leave a file out, untick it and use *Replace in checked*.

**Right-click menu** of the list: *Open in editor*, *Copy lines*, *Copy file path*, *Check / Uncheck selected*,
*Check / Uncheck all*, *Expand / Collapse all*.

**Very large results.** At most 300 lines per file and 100,000 lines in total are listed; beyond that the
matches are only counted (the summary says so). Replacements and reports always include every match.

## 7. Replacing

There are two ways:

- **Replace all** (Ctrl+Shift+R): searches again and replaces **in every matching file**, checked or not.
- **Replace in checked**: replaces only what is ticked in the results. Every file and every single line has its
  own checkbox: untick the ones to keep as they are. **Space** ticks or unticks the selected lines.

Before replacing, the program asks for confirmation and tells you whether backup copies will be made.

Recommended way of working:

1. fill in *Find* and *Replace* and click **Search**;
2. look at the results and at the *Replace preview*;
3. untick what must not change;
4. click **Replace in checked**.

If you change *Find* or the options after the search, *Replace in checked* asks you to search again, so it never
replaces something different from what you checked. A file that was changed by another program after the
search is left untouched.

Files are saved in their original encoding and with their original line endings (Windows or Unix).

## 8. Undo and backup copies

- **Undo** (Ctrl+Z, or *Search → Undo last replace*) restores the files changed by the last replacement. It
  works until you close the program.
- **Backup copies**: in *Tools → Settings → General → Backup folder* choose a folder. Every file is copied there,
  with its folder structure, before being modified. These copies stay after the program is closed.

For important work, set a backup folder or use a version control system such as Git.

## 9. Regular expressions

Turn on **Regex** to use regular expressions (Python `re` syntax). Some examples:

| Expression | Finds |
|---|---|
| `colou?r` | `color` and `colour` |
| `\d+` | one or more digits |
| `\bv\d+\.\d+` | versions like `v1.2`, `v10.0` |
| `^\s*#` | lines starting with `#` (comments) |
| `\w+@\w+\.\w+` | simple e-mail addresses |
| `(\d{2})/(\d{2})/(\d{4})` | dates like `31/12/2026`, with three groups |

**Replacement with groups.** In *Replace*, `\1` is the **whole match**, and `\2`, `\3`, … are the groups in
brackets of your expression, in order. Example: to turn `31/12/2026` into `2026-12-31`:

- Find: `(\d{2})/(\d{2})/(\d{4})`
- Replace: `\4-\3-\2`

`\n` in the replacement is a line break. Without *Regex*, the replacement is used exactly as typed.

**Regex helper** (**F2** or the *.\*?* button). Explains your expression part by part, lets you try it on your own
text and shows the result of the replacement before you touch any file. On the left there are ready-made
patterns for e-mail addresses, URLs, dates, numbers and more.

![Regex helper](screenshots/regex-helper.png)

**Regex tutorial** (**F1**, *Help → Regex tutorial*). Eleven short lessons, from the basics to replacements with
groups. Each example can be opened in the regex helper with one click.

## 10. Multiple replace

**A→B** button (or **Ctrl+M**). A list of find → replace pairs, applied together in a single pass.

- Each row has its own *Regex*, *Ignore case* and *Whole word* options.
- All rows work on the original text, so `A→B` and `B→A` really swap two words.
- When two rows find overlapping text, the one that starts first wins, then the longer one.
- You can paste rows from Excel, or import and export the list as CSV.
- **Search** shows what would change; **Replace all** applies the list.

Example, translating three labels in a whole web site at once:

| Find | Replace |
|---|---|
| `Home` | `Inizio` |
| `Contact us` | `Contatti` |
| `Search` | `Cerca` |

## 11. Editing files

- **Double-click a line in the results**: the file opens in your editor at that line (Notepad++ jumps straight
  to it). Choose your editor in *Settings → General → External editor*; without one, the default text editor
  is used.
- **Double-click in the preview** (or *Edit here*): a quick editor opens with 30 lines around the clicked line.
  **Ctrl+S** saves, **Esc** closes. It keeps the encoding and line endings of the file, and refuses to save if
  another program changed the file in the meantime.

## 12. Saved searches and history

**Saved searches** (star button, **Ctrl+S** to save, **Ctrl+O** to open). They keep the search text,
replacement, folder, masks, options and filters under a name of your choice. Opening one fills in the fields
without starting the search, so you can check them first.

**History.** Every field remembers your latest entries (up to 100). Click the clock button to see them, or start
typing to get suggestions. In *Tools → History* (**Ctrl+H**) you can edit, reorder, remove or clear them.

## 13. Exporting the results

**File → Export results…** (**Ctrl+E**). The format follows the extension you choose:

- **Excel** (`.xlsx`): matches highlighted and with filters, plus sheets with the files, the search settings and
  any errors;
- **HTML**: a single page for any browser, with clickable paths;
- **CSV**, **JSON** or **text**, for other programs.

The report always contains every match, even those beyond the 300 lines per file shown in the list.

## 14. Settings

*Tools → Settings…* (**Ctrl+,**). Every change is applied at once.

- **General**: external editor, backup folder, theme, language, search cache, number of search processes,
  File Explorer menu.
- **Encoding**: files are read as UTF-8 first; if that fails the encoding is detected automatically, or the
  program tries the preferred encodings in order. Change them only if some files show wrong characters.
- **History**: the lists of past entries of each field.

**Themes and languages.** *View → Theme…* offers more than 70 light and dark themes (hovering previews them);
*View → Language…* offers 47 languages. Both can follow Windows (*Same as Windows*).

**Moving to another PC.** *Tools → Export settings…* saves everything (history, saved searches, options) to a
file; *Tools → Import settings…* loads it on the other PC.

**Where settings are stored:** `%APPDATA%\RegexReplacePro` (Windows installer), next to the program (portable
version), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Tools → Open settings folder* opens it.

## 15. Command line

`rdr` uses the same engine as the window, for scripts and scheduled tasks. `rdr --help` lists every option.

    rdr "TODO" C:\project -m "*.py;*.js"             search
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx           regex search, with an Excel report
    rdr "old" . -r "new"                              shows what would change
    rdr "old" . -r "new" --apply --backup D:\copies   replaces, keeping copies of the originals
    rdr --saved "Name" -o report.csv                  runs a search saved in the program

**Without `--apply` nothing is modified.** Replacements made from the command line cannot be undone from the
window, so use `--backup`. Exit codes: 0 found, 1 nothing found, 2 errors.

## 16. Keyboard shortcuts

| Key | Action |
|---|---|
| Enter (in the fields) / Ctrl+Enter | Search |
| Esc | Stop the search |
| F3 / Shift+F3 | Next / previous match |
| Ctrl+F | Go to the *Find* field |
| Ctrl+Shift+F | Go to *Filter results* |
| Ctrl+Shift+R | Replace all |
| Ctrl+Z | Undo the last replacement |
| Ctrl+M | Multiple replace |
| Ctrl+S / Ctrl+O | Save a search / open saved searches |
| Ctrl+E | Export the results |
| Ctrl+H | History |
| Ctrl+, | Settings |
| F1 | Regex tutorial |
| F2 | Regex helper |
| F4 | Show or hide the preview |
| Space | Tick or untick the selected result lines |
| Ctrl+Q | Exit |

## 17. Questions and problems

**A file I expected is not in the results.** Check the file mask, the *Exclude* field, the *Subfolders* option
and the *Filters* button (highlighted when active). Check also that *Filter results* is empty.

**Word, Excel or PDF files were not changed.** They are search only: the program never modifies them.

**Strange characters in the preview.** The file uses an unusual encoding: set it in
*Settings → Encoding → Preferred encoding*.

**"Invalid expression".** With *Regex* on, characters like `( ) [ ] . * + ? \ |` have a special meaning. To look
for them literally, put `\` in front (`\.` finds a dot) or turn *Regex* off.

**The first search is slow.** Usually the antivirus scans every file as it is opened. Later searches in the same
folder are much faster, thanks to the search cache.

**I replaced something by mistake.** Press **Ctrl+Z** before closing the program, or take the files from the
backup folder.

**Reporting a problem or an idea:** open an [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
on GitHub.

---

RegexReplace Pro is free software (GNU GPL 3.0). If it is useful to you, you can support its development with a
[donation](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
