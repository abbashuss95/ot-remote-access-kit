"""Open each workbook in LibreOffice, recalculate, and save it back, so the files carry calculated
values (phones and quick previews show results without recalculating).

    python3 scripts/recalc.py kit/ot-remote-access-kit.xlsx examples/example-water-utility.xlsx
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

for name in sys.argv[1:]:
    src = Path(name).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx:Calc MS Excel 2007 XML",
                        "--outdir", tmp, str(src)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        out = Path(tmp) / src.name
        if not out.exists():
            sys.exit(f"LibreOffice did not produce {out}")
        shutil.move(str(out), str(src))
    print("recalculated", name)
