# DS9 DataClean — Free CSV Data Quality Checker

[العربية](README.ar.md) · [Source download](https://raw.githubusercontent.com/shakaleita/Shakaleita/main/tools/dataclean/dataclean.py) · [Automated tests](https://github.com/shakaleita/Shakaleita/actions/workflows/dataclean.yml)

**Know what's wrong with your spreadsheet before importing it.**

DataClean audits CSV exports from accounting, e-commerce, CRM and business systems. Find inconsistent records, blank cells, duplicate records and formula-like values before migration or analysis. No account, subscription, API or cloud upload. The tool never edits the original CSV.

## Desktop app — separate English and Arabic modes

Use `python dataclean.py gui --lang en` or `python dataclean.py gui --lang ar`. Select a file and delimiter, try the fictional demo, then export a private HTML or JSON report. Windows source launchers `Start-English.cmd` and `Start-Arabic.cmd` require Python with Tkinter. System dialogs and technical diagnostics may remain in English; visual desktop acceptance is pending.

## Quick start

Install Python 3.10+ and download `dataclean.py`. From its folder:

```powershell
python dataclean.py demo --html example.html
python dataclean.py audit customers.csv --html audit-en.html --json audit.json
python dataclean.py audit customers.csv --html audit-ar.html --lang ar
python dataclean.py self-test
```

Open the HTML report locally in a browser. Use new output filenames; existing files are never overwritten. The demo uses fictional data. For semicolon-separated files, add `--delimiter semicolon`; tab and pipe are also supported.

## What the audit checks

- Blank, duplicate (trimmed and case-insensitive) and formula-like column headers.
- Records with the wrong number of fields; blank records; repeated exact, well-shaped records.
- Blank and formula-like cells by column in well-shaped records; formula-like cells in ragged records are counted in the overall total.
- UTF-8 / UTF-8 BOM, quoted fields and multiline quoted records.
- Up to 20 example logical record numbers for each finding. Header is record 1.
- Private-by-design JSON evidence and script-free printable HTML reports, in separate English and Arabic editions.

No cell values, header names, source paths or record digests are included in reports. Counts and record numbers can still reveal business information, so keep reports private.

## Limits and interpretation

The CSV must be UTF-8, include a header, have no more than 256 header columns and fit within 32 MiB and 100,000 data records. Individual fields are limited to 65,536 characters. The auditor works on trusted local files that are not being edited. It is not a concurrent filesystem snapshot, malware scanner, data repair tool, spreadsheet formula evaluator or PII detector. Formula-like values may be legitimate (including negative numbers). Findings require human review; no findings does not mean the data is complete or correct.

Exit status: 0 for no configured findings (or successful synthetic demo), 1 for review or no data records, 2 for stopped/error. JSON uses stable English field names. Visual and independent security acceptance remain separate from unit tests.

## Licence

[MIT](LICENSE) for this new utility. Free to use, inspect, adapt and redistribute subject to the licence.
