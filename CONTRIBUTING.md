# Contributing

Thank you for helping. Corrections from people who run OT remote access every day are the most valuable.

## Reporting a problem

Open an issue and say which page or sheet, what is wrong, and what you expected. For OTCC references, please quote the
control ID, not the official text.

## How the kit is built

`data/requirements.yaml` is the single source for the 36 requirements. These are generated from it, so do not edit them
by hand:

- `mapping/requirements.md`, `mapping/requirements.ar.md`, `mapping/requirements.csv`
- `checklists/audit-checklist.md`, `checklists/audit-checklist.ar.md`
- the **Audit** and **OTCC map** sheets in both workbooks

Everything else (policy, procedures, forms, vendor rules, architecture) is written by hand in English (`.md`) and
Arabic (`.ar.md`). Change both languages in the same pull request.

```bash
python3 scripts/build_docs.py      # regenerate mapping and audit pages
python3 scripts/build_kit.py       # workbooks (needs openpyxl)
python3 scripts/recalc.py kit/ot-remote-access-kit.xlsx examples/example-water-utility.xlsx   # needs LibreOffice
python3 scripts/build_print.py     # Word templates and PDFs (needs pandoc, LibreOffice, python-docx)
python3 scripts/screenshots.py     # pictures of the outputs in docs/images (needs pdftoppm, Pillow)
TOOLS_DIR=/path/to/node_project node scripts/render_diagrams.mjs   # diagram pictures, and parses every Mermaid block
python3 scripts/check_print_margins.py print/*.pdf   # no text touching or cut at a page edge
python3 scripts/check.py && pytest -q
```

`render_diagrams.mjs` needs a folder where `npm install @sparticuz/chromium puppeteer-core mermaid` was run; it is only
used to refresh the diagram pictures.

## Rules for content

- Write requirements in your own words. Do not paste text from OTCC, IEC 62443, SACS-210 or any other standard.
- Every requirement needs at least one OTCC control ID and one IEC 62443 reference, and both languages.
- Plain language: a new OT engineer should understand each sentence on first reading.
- Placeholders that users must replace use `[[double brackets]]`.
