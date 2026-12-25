#!/usr/bin/env bash
# Rebuild everything in the right order. Needs Python packages (pyyaml openpyxl python-docx pillow),
# pandoc, LibreOffice and poppler-utils. Diagram pictures: see CONTRIBUTING.md.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/build_docs.py
python3 scripts/build_kit.py
python3 scripts/recalc.py kit/ot-remote-access-kit.xlsx examples/example-water-utility.xlsx
python3 scripts/build_print.py
python3 scripts/screenshots.py
if [ -n "${TOOLS_DIR:-}" ]; then node scripts/render_diagrams.mjs; fi
python3 scripts/check.py
