- **Replacement history** (Ctrl+Shift+Z): undo works even after closing the program. The last 20 replacements are
  listed with date, text, folder and files, and each one can be restored. Files changed afterwards are marked and
  can be left as they are. The number of replacements to keep is in Settings → General
- **Case and counters in the replacement** (with Regex on): `\U…\E` uppercase, `\L…\E` lowercase, `\u` / `\l` next
  letter only, `\i` counter, also `\i{001}` and `\i{10,5}`. The Insert button of the Regex helper lists them
- **Conditions on the content** (Filters button): search and replace only in files that also contain another text,
  or that do not contain it. On the command line: `rdr --contains` and `--not-contains`
- If the program is interrupted during a replace, the files already modified can still be restored

**Downloads**

- Windows: `RegexReplacePro-<version>-setup.exe` (installer) or the portable `-windows-x64.zip`
- Linux: `.AppImage` (`chmod +x`, then double-click) or `.tar.gz`
- macOS: `.dmg` for Apple Silicon (`arm64`) or Intel (`x86_64`); first start: right-click → Open

The Windows files are signed with a self-signed "Gualino" certificate.
