# DS9 BackupCheck — Free Backup Verification & SHA-256 File Integrity Checker


![Utility workflow diagram](portfolio-cover.svg)


[العربية](README.ar.md) · English edition

**Your backup deserves proof.** Copying your files is not the same as verifying them.

BackupCheck compares original files with a backup or restored folder, and identifies missing, changed and extra files. It can also save a trusted SHA-256 manifest and compare future copies against it.

[Download the standalone Python application](https://raw.githubusercontent.com/shakaleita/Shakaleita/main/tools/backupcheck/backupcheck.py) · [Digital Solution 9](https://digitalsolution9.com/)

## Version 1.3 — stay in control

Both desktop language modes now show scan progress by phase and file counts, with cancellation checked between files and during hashing. A cancelled scan does not generate a verification result. On Windows, use `Start-English.cmd` or `Start-Arabic.cmd` from the extracted source bundle (Python 3.10+ required). These are source launchers, not a signed installer.

## Version 1.2 — choose your language

Launch the separate Arabic desktop presentation with `python backupcheck.py gui --lang ar`, or the English presentation with `python backupcheck.py gui --lang en`. Arabic labels and verification summaries are localized; technical diagnostics and exported HTML/JSON reports remain in English. Visual acceptance on each desktop platform is still pending.

## Version 1.1 — inspect your results, not just a status

Create printable, offline HTML verification reports alongside JSON evidence. Reports escape filenames and contain no external resources or scripts. Use the synthetic demonstration before selecting any personal folders:

```powershell
python backupcheck.py demo
```

Export an HTML report from the desktop interface, or use `--html` with `compare` and `verify`. Reports must be new files outside the scanned directories.

## Why use it?

- Verify a USB drive, external hard drive, NAS copy or restored folder.
- Detect same-size content changes with SHA-256, not just file dates.
- Create reusable checksum manifests and export JSON evidence.
- Run entirely locally: no account, subscription, API key, telemetry or network request.
- Never delete, overwrite, synchronise or repair the files being checked.
- Explicitly report unreadable files, links and incomplete scans instead of claiming a match.

## Start here

Install Python 3.10 or newer. Save `backupcheck.py` and open a terminal in its directory.

```powershell
python backupcheck.py gui
```

Choose the trusted original and its backup. Click **Verify backup**. Tkinter is included in many desktop Python distributions; Linux may need the system Tk package. The command-line version needs only the Python standard library.

## Command-line examples

```powershell
python backupcheck.py compare "C:\Original" "E:\Backup" --html "C:\Reports\verification.html"
python backupcheck.py snapshot "C:\Original" "C:\Reports\trusted-manifest.json"
python backupcheck.py verify "C:\Reports\trusted-manifest.json" "E:\Backup" --report "C:\Reports\verification.json"
python backupcheck.py self-test
```

Use existing report directories and new filenames: reports and manifests cannot overwrite existing files and must be saved outside the scanned trees.

## Interpret results

| Status | Meaning | Exit code |
| --- | --- | --- |
| MATCH | Regular file relative paths and SHA-256 content match, without reported scan issues | 0 |
| DIFFERENT | Missing, altered or additional regular files | 1 |
| INCOMPLETE | A scan issue prevents a clean verification | 2 |
| EMPTY | Both selections contained no regular files | 2 |

A match is **not** proof that a database, virtual machine, application or operating system can be restored. It is not malware detection, ransomware protection, an authenticated audit or a full backup service. Empty directories, filesystem permissions, alternate data streams and metadata are not compared. Keep independent backups and test actual restores.

## Safety and privacy

Use trusted, quiescent folders; do not scan actively modified or hostile directory trees. The program detects common file changes during hashing, but cannot provide a filesystem snapshot or defend against every concurrent filesystem race. Symlinks, junctions and special files are skipped and reported. There is a 200,000-entry scan limit and 100 MiB manifest limit. Files are hashed in 1 MiB chunks.

Manifest/report files contain potentially sensitive relative filenames and checksums; keep them private. Manifests are not signed, so retain a trusted copy separately. GUI visual acceptance and independent security review are not complete. HTML reports are limited to the first 10,000 entries per category; use JSON for the full list.

## Verification

`python backupcheck.py self-test` runs synthetic offline unit tests. [CI results](https://github.com/shakaleita/Shakaleita/actions/workflows/backupcheck.yml) show the actual results on Windows, macOS and Linux.

## Licence

MIT for this newly written tool only. See [LICENSE](LICENSE). No licence change applies to the profile repository or any existing third-party project.

Feedback is welcome: describe the operating system, Python version, and a synthetic reproduction without sharing private filenames or data.
