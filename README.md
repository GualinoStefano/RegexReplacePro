# RegexReplace Pro 19.12.77

Fast search and replace, with plain text or regular expressions, across folders of text files, inside
zip/tar archives and in Office and PDF documents (search only), with a live preview and undo.

Runs on Windows, Linux and macOS. Free and open source (GPL 3.0).

![RegexReplace Pro in 20 seconds: a regex renames functions in a whole project, with preview and replace](docs/screenshots/demo.gif)

*In 20 seconds: type a regex, search, preview every change, replace all files at once.*

> Formerly called *Regex Discover And Replace*. On first start the program moves the settings of the old
> version to the new folder, and the installer replaces the old installation, so upgrading loses nothing.

## Download

Ready-made builds are on the [Releases](https://github.com/GualinoStefano/RegexReplacePro/releases) page:

- **Windows**: `RegexReplacePro-<version>-setup.exe` (installer) or the portable `.zip`
- **Linux**: `.AppImage` (one file: `chmod +x`, then double-click) or `.tar.gz`
- **macOS**: `.dmg` for Apple Silicon or Intel

New to the program? The **[user manual](docs/MANUAL.md)**, available in all 47 languages of the program, explains everything step by step, from the first
search to regular expressions, multiple replace and undo.

## Screenshots

**Rename a function in a whole project with a regex.** `getUser(\w+)\(` finds `getUserName(`,
`getUserEmail(` and `getUserOrders(`; the replacement `fetchUser\2(` reuses the captured part.
Every match is listed on the left with its file and line; on the right the file is shown with the
matches highlighted, and the *Replace preview* shows each line before (−) and after (+) the change.
Untick a file or a single match to leave it out of *Replace in checked*.

![Regex search with replace preview](docs/screenshots/main.png)

**Plain text, dark theme.** Here an old server address is replaced everywhere it appears: in code,
configuration files, HTML and Markdown. The program has over 70 light and dark themes (*View → Theme…*).

![Plain text search in the dark theme](docs/screenshots/main-dark.png)

**Regex helper (F2).** Explains the expression part by part, tries it on your own text and shows the
result of the replacement before you touch any file. On the left, ready-made patterns for e-mail
addresses, URLs, dates, numbers and more.

![Regex helper](docs/screenshots/regex-helper.png)

**Regex tutorial (F1).** Eleven short lessons, from the basics to recipes for code, with examples you
can open in the Regex helper with one click.

![Regex tutorial](docs/screenshots/tutorial.png)

## Features

- **Search** for plain text, whole words or regular expressions (Python `re`). In the replacement,
  `\1` is the whole match and `\2`, `\3`… are the groups of the expression.
- **Case and counters in the replacement** (*Regex* on): `\U…\E` uppercase, `\L…\E` lowercase, `\u` and `\l` only the
  next letter, `\i` a counter (`\i{001}` with leading zeros, `\i{10,5}` from 10 in steps of 5). For example
  `\w+` → `\u\L\1` turns `anna ROSSI` into `Anna Rossi`. The counter restarts in each file and, in *Multiple
  replace*, each row has its own. The *Insert* button of the Regex helper lists them all.
- **File masks** (`*.py;*.php`) and **Exclude** for folders to skip (`.git`, `node_modules`, …).
- **Archives**: search and replace inside `.zip`, `.tar`, `.tar.gz`, `.tgz` and `.tar.bz2`.
- **Documents** (*Office* and *PDF* options): search inside Word, Excel and PowerPoint (`.docx .xlsx .pptx`,
  including the macro-enabled `.docm .xlsm .pptm`), LibreOffice (`.odt .ods .odp`) and PDF. Results show the
  sheet and cell, slide or page. **Search only**: these files are never modified. The old `.doc .xls .ppt`
  formats and password-protected PDFs are not supported.
- **Preview** of the file with line numbers and every match, plus a before/after preview of the replacement.
- **Replace preview**: before anything is written, a window goes through the files one at a time and shows
  every line as it is (−) and as it will become (+). For each file choose *Replace in this file*,
  *Skip this file*, *Replace in all remaining files* or *Cancel*; nothing is modified until the end, and
  cancelling after confirming some files asks whether to replace in those. It works for *Replace all*,
  *Replace in checked* and *Multiple replace*, and can be turned off with its checkbox or in
  *Settings → General*.
- **Update check**: at startup, at most once a day, the program asks GitHub for the latest Release and, if it is
  newer, offers to open its download page (*Download*, *Skip this version*, *Later*). Nothing is downloaded or
  installed automatically, and only the program name and version are sent. *Help → Check for updates…* checks at
  once; *Settings → General → Updates* turns the automatic check off.
- **Replace** in all files or only in the checked ones; **Undo** (Ctrl+Z), even after closing the program;
  optional backup copies that keep the folder structure.
- **Replacement history** (*Search → Replacement history…*, Ctrl+Shift+Z): the last 20 replacements with date, text,
  folder and files, each with its own *Restore…*. Files changed or deleted afterwards are marked, and can be left
  as they are. The originals are kept on disk, at most 1 GB in all (the last replacement is always kept); choose
  how many replacements in *Settings → General*, 0 = only until the program closes. They are stored in
  `replace_history`: in `%LOCALAPPDATA%\RegexReplacePro` (Windows installer), next to the program (portable
  version), `~/.local/share/RegexReplacePro` (Linux) or `~/Library/Application Support/RegexReplacePro` (macOS).
  Replacements made with `rdr` on the command line are not recorded.
- **Pick individual replacements**: every result line has its own checkbox, and *Replace in checked* replaces only
  the checked lines. Space and the context menu work on several selected lines. A file that changed after the
  search is left untouched.
- **Filter results** (box above the results list, Ctrl+Shift+F): while you type, only the files and lines
  containing that text stay visible. It looks at file paths and at the text of the result lines, ignores case
  and treats the text literally (no regex); when a file name matches, all its lines stay visible. The filter
  only changes **what you see**, never what gets replaced: *Replace all* replaces in every matching file, and
  *Replace in checked* in every checked one, including those the filter is hiding. To leave a file out, untick
  it and use *Replace in checked*.
- **Multiple replace** (*A→B* button, Ctrl+M): a find → replace list applied in a single pass to the original
  text, so A→B and B→A swap two words. Regex, match case and whole word are set per row; rows can be pasted
  from Excel or imported and exported as CSV. When two rows overlap, the one that starts first wins, then the
  longer one. *Search* shows the results before anything is replaced.
- **Encodings**: UTF-8 first (with or without BOM), then automatic detection. Files are always saved back in
  their original encoding and with their original line endings.
- **Filters** by file date and size (*Filters* button). They stay active until cleared, and the button is
  highlighted while they are excluding files.
- **Conditions on the content** (in *Filters*): search only files that also contain another text, or that do not
  contain it, as plain text or regex. Inside archives the condition applies to each file. *Replace all* follows it too.
- **`.gitignore`** support (in *Filters*): skips whatever `.gitignore` files exclude, including those in the
  repository's parent folders and `.git/info/exclude`, but not the user's global ignore file.
- **Saved searches** (star button, *Search → Saved searches*, Ctrl+S / Ctrl+O): text, replacement, folder,
  masks, options and filters under a name. Opening one fills in the fields without starting the search.
- **History** of up to 100 entries for searches, replacements, folders, masks and exclusions, managed from
  *Tools → History*. The clock button in each field shows the latest entries, and suggestions appear as you type.
- **Regex helper** (*.\*?* button, F2): ready-made examples, a plain-language explanation and a test area.
- **Regex tutorial** (*Help → Regex tutorial*, F1): 11 lessons with examples, from the basics to replacements
  with groups. Each example shows the highlighted matches and the replaced text, computed by the same engine as
  the search, and *Try it in the Regex helper* opens it there. Lessons are in English and Italian; the other
  languages show the English text.
- **File Explorer context menu** (Windows): turn it on in *Settings → General → Explorer menu*.
  `RegexReplacePro.exe "C:\folder"` also opens the program on that folder.
- **74 themes** (39 light, 35 dark, some with a coloured header; Cobalt by default) or "same as Windows", from
  *View → Theme* or *Settings → General*. Hovering over a theme previews it; closing without choosing restores
  the previous one. Themes are defined in `theme.py`.
- **47 languages** (English by default) or "same as Windows", from *View → Language* or *Settings → General*.
  Like every other setting, the change is immediate. Texts are in `lang/<code>.txt`; check them with
  `python tools\i18n_tool.py check`.
- **Searchable lists** (language, theme, encodings, history): up to half the screen high. Type to filter,
  then use the arrow keys and Enter to choose (`SrWidgets/picker.py`).

## Editing files

- **Double-click on the left**, in the results list: the file opens in your editor at the matching line
  (Notepad++ jumps straight to it). Without an editor set in *Settings → External editor*, the default text
  editor is used. Enter and *Open in editor* do the same.
- **Double-click on the right**, in the preview: the quick editor opens in its own window with 30 lines above
  and below the clicked line. The *Edit here* button does the same. Ctrl+S saves, Esc closes.

The quick editor rewrites only that part of the file: the encoding and line endings stay as they were, and the
matches are recalculated. If another program changed the file after it was opened, the file is left untouched.
Archives, Office/PDF documents and very long lines always open in the editor or in the default program.

## Reports

**File → Export results… (Ctrl+E)** saves the results as Excel (`.xlsx`), HTML, CSV, JSON or text; the format
follows the file extension. The list shows at most 300 lines per file, so files with more matches are searched
again for the report, which then contains every match.

- **Excel**: one sheet with the matches (highlighted, with filters), one with the files, one with the search
  settings and one with any errors. Up to 1,048,000 rows.
- **HTML**: a single page that opens in any browser, light or dark; the paths open the files. Up to
  100,000 rows.
- **CSV**: uses the Windows list separator (comma or semicolon). Text starting with `= + - @` gets a leading
  apostrophe, otherwise Excel would run it as a formula.

## Command line

`rdr.exe` (from source: `python rdr.py`; on macOS inside the `.app`, `Contents/MacOS/rdr`) uses the same engine
as the window. `rdr --help` lists every option.

    rdr "TODO" C:\project -m "*.py;*.js"                    search
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx -o versions.html  regex, with two reports
    rdr "old" . -r "new"                                     preview only
    rdr "old" . -r "new" --apply --backup D:\copies          replace, keeping copies of the originals
    rdr "foo" . --contains "import x" --not-contains "skip"  only files with one text and without the other
    rdr --rules words.csv C:\texts --apply                   list exported from "Multiple replace"
    rdr --saved "Name" -o report.csv                         a search saved in the program

- **Without `--apply` nothing is modified.** Replacements made from the command line cannot be undone from the
  program: without `--backup`, and without a backup folder in the settings, no copies are kept.
- Exit codes: 0 found, 1 nothing found, 2 errors. Results go to stdout; the summary and errors go to stderr.
- It reads `settings.dat` (encodings, backups, saved searches) but never writes it. `--language it` changes the
  language of the reports.

## Keyboard shortcuts

| Key | Action |
|---|---|
| Enter (in the fields) / Ctrl+Enter | Search |
| Esc | Stop the search |
| F3 / Shift+F3 | Next / previous match |
| Ctrl+F | Search field |
| Ctrl+Shift+F | Filter the results |
| Ctrl+Shift+R | Replace all |
| Ctrl+Z | Undo the last replacement |
| Ctrl+Shift+Z | Replacement history |
| Ctrl+E | Export the results |
| Ctrl+H | History |
| Ctrl+, | Settings |
| F1 | Regex tutorial |
| F2 | Regex helper |

## Performance

- Large searches run in several processes (*Settings → General → Search processes*). *Automatic* is the best
  choice: more processes than CPU cores are not faster, use more memory and make the window less responsive.
- Listing the files is also split between the processes (except when *.gitignore* filtering is on).
- Files are read in parallel, and the text of files already searched stays in memory (*Search cache*), so later
  searches do not reopen them until they change. While the cache has room the text is kept uncompressed (faster);
  beyond that, the oldest files are compressed.
- The first search in a folder is limited mostly by the antivirus, which scans every file as it is opened.

## Running from source

```powershell
python -m pip install -r requirements.txt
python sr.py
```

Requires Python 3.10 or later.

## Building

### Windows

```powershell
build_exe.bat
```

Creates the portable version, `build\exe.win-amd64-3.x\RegexReplacePro.exe`. Distribute the whole folder (or a
zip of it); `settings.dat` is kept next to the exe.

```powershell
build_installer.bat
```

Creates `build\RegexReplacePro-<version>-setup.exe` with Inno Setup (`winget install JRSoftware.InnoSetup`).

- **Language:** at start-up it asks for the language: 30 languages, with English preselected. `/LANG=it` on
  the command line skips the question.
- **Look and install type:** the wizard follows the Windows light/dark theme and asks whether to install for
  the current user only (no administrator password) or for all users.
- **Options:** a desktop icon and *Launch now*. The last page explains how to pin the program to the taskbar,
  which Windows does not let installers do.
- **Upgrades:** a new version upgrades the installed one and removes any older `.msi` version.
- **Settings:** they go to `%APPDATA%\RegexReplacePro`. Uninstalling asks whether to delete them, and
  removes the File Explorer menu entry.
- **Artwork:** the wizard images (`installer\art`) are regenerated with `tools\make_installer_art.py`.

### Code signing

`build_exe.bat` and `build_installer.bat` sign the program, `rdr.exe`, the installer and the uninstaller with
the self-signed **CN=Gualino** certificate (`tools\sign.ps1`), if it is in the Windows profile of whoever builds
(*certmgr.msc → Personal → Certificates*). Otherwise signing is skipped. The timestamp (DigiCert, free) keeps the
signature valid after the certificate expires (2036).

Other PCs trust the signature only after the public certificate has been installed once: double-click
`installa_certificato.bat` in `installer\cert`, or deploy it with Group Policy (see `LEGGIMI.txt`). Until then
Windows reports an unknown publisher, and SmartScreen may ask for *More info → Run anyway*.

On GitHub the workflow signs the Windows files with the same certificate when the repository has two secrets
(*Settings → Secrets and variables → Actions*): `CERT_PFX`, the exported `.pfx` file encoded in base64, and
`CERT_PASSWORD`, its password. Every build also gets a GitHub build attestation, which can be checked with
`gh attestation verify <file> -R GualinoStefano/RegexReplacePro`.

Keep a backup of the private key: in *certmgr.msc*, right-click the certificate and choose
*All Tasks → Export*, including the private key and protected by a password. Without it, after reinstalling
Windows a new certificate would have to be created and installed on every PC.

### Linux and macOS

Each system can only build for itself:

- **Linux:** `bash build_linux.sh` creates `build/RegexReplacePro-<version>-linux-<cpu>.AppImage` (one file:
  `chmod +x`, then double-click), plus the same program as a folder in a `.tar.gz`. On Ubuntu/Debian you may need
  `sudo apt install libxcb-cursor0 libfuse2`.
- **macOS:** `bash build_mac.sh` creates `build/RegexReplacePro-<version>-mac-<cpu>.dmg` (open it and drag the
  app to *Applications*), plus the `.app` in a `.zip`. It is not signed with an Apple developer account: the
  first time, right-click → *Open*, or use *System Settings → Privacy & Security → Open Anyway*.
- **GitHub:** the `.github/workflows/build.yml` workflow builds everything: the Windows installer and `.zip`,
  Linux, and macOS for Apple Silicon and Intel. Go to *Actions → build → Run workflow*; the files can be
  downloaded from *Artifacts*.

Settings are stored in `~/.config/RegexReplacePro` (Linux) and
`~/Library/Application Support/RegexReplacePro` (macOS).

## Tests

```powershell
python tests\test_engine.py
python tests\test_features.py
python tests\test_report.py
python tests\test_preview.py
python tests\test_review.py
python tests\test_replacelog.py
python tests\test_replace_syntax.py
python tests\test_updater.py
```

## Project structure

| Path | Contents |
|---|---|
| `sr.py` | main window |
| `rdr.py` | command-line version |
| `apppaths.py` | program and settings folders on the three systems |
| `SrObjects/` | engine: folder scanning (`grabber`), search/replace (`srcore`), replacement history (`replacelog`), worker processes (`mpworker`) |
| `SrWidgets/` | results list, fields with history, searchable lists, file filters |
| `gui/` | preview, built-in editor, settings, saved searches, regex helper and tutorial, about box |
| `updater.py` | update check (latest GitHub Release) |
| `explorermenu.py` | File Explorer context menu entry |
| `modules/settings.py` | reading and writing `settings.dat` (UTF-8) |
| `textcodec.py` | encoding detection and conversion |
| `theme.py` | colours and themes |
| `lang/` | translations |
| `installer/` | Inno Setup script, wizard artwork, signing certificate |
| `tools/` | translation check, icon and artwork generators, signing script |
| `tests/` | automated tests (`test_engine.py`, `test_features.py`, `test_report.py`, `test_preview.py`, `test_review.py`, `test_replacelog.py`, `test_replace_syntax.py`, `test_updater.py`) and `make_samples.py` (sample files) |
| `docs/` | user manual in 47 languages (`MANUAL*.md`, generated from `docs/manual-src` by `tools/make_manuals.py`) and screenshots |
| `web/donation.html` | PayPal donation page (Italian/English, single file), published at `www.gualino.com/rsr_make_donation.php` (*Help → Donate* and the *Donate* button open PayPal directly) |

## Code signing policy

Free code signing provided by [SignPath.io](https://signpath.io), certificate by
[SignPath Foundation](https://signpath.org).

> **Status:** the project is applying to the SignPath Foundation program. Until it is accepted, the Windows files
> are signed with the self-signed *CN=Gualino* certificate (see [Code signing](#code-signing)).

- **Committers and reviewers:** [Stefano Gualino](https://github.com/GualinoStefano)
- **Approvers:** [Stefano Gualino](https://github.com/GualinoStefano)
- Only files built by [GitHub Actions](https://github.com/GualinoStefano/RegexReplacePro/actions) from the source
  code of this repository are signed, and every release is approved by hand.

### Privacy policy

This program does not collect personal data, and has no telemetry. Your files, searches and settings stay on your
computer.

The only connection it makes by itself is the update check: at startup, at most once a day, it asks GitHub
(`api.github.com`) for the number of the latest release. The request contains only the name and version of the
program; as with any connection, GitHub sees your IP address
([GitHub privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement)).
Nothing is downloaded or installed. To turn it off: *Settings → General → Updates*.

Web pages, such as the download or donation page, open in your browser only when you choose them.

## License

Copyright (C) Stefano Gualino. Released under the **GNU GPL 3.0** (see `LICENSE`): you may use, study, modify
and redistribute it; anyone who distributes a modified version must make its source code available under the
same license.

The program is free. If you find it useful, you can support its development with a donation
(*Donate* button, or [donate with PayPal](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6)).

## In other languages

- **Italiano:** cerca e sostituisci con espressioni regolari (regex) in migliaia di file: programma gratuito per Windows, Linux e macOS.
- **Deutsch:** Suchen und Ersetzen mit regulären Ausdrücken (Regex) in Tausenden von Dateien: kostenloses Programm für Windows, Linux und macOS.
- **Español:** buscar y reemplazar con expresiones regulares (regex) en miles de archivos: programa gratuito para Windows, Linux y macOS.
- **Français :** rechercher et remplacer avec des expressions régulières (regex) dans des milliers de fichiers : logiciel gratuit pour Windows, Linux et macOS.
- **Português:** localizar e substituir com expressões regulares (regex) em milhares de arquivos: programa gratuito para Windows, Linux e macOS.
- **Nederlands:** zoeken en vervangen met reguliere expressies (regex) in duizenden bestanden: gratis programma voor Windows, Linux en macOS.
- **Polski:** znajdź i zamień z użyciem wyrażeń regularnych (regex) w tysiącach plików: darmowy program dla Windows, Linux i macOS.
