"""Make the README pictures of the real outputs: workbook sheets and Word/PDF pages.

Needs LibreOffice, pdftoppm, pdftotext and Pillow. Run after build_kit.py, recalc.py and build_print.py.
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "docs" / "images"

SHEETS = {  # text that appears on the sheet's first page -> picture name
    "Things to fix now": "excel-dashboard",
    "Request register and approval matrix": "excel-requests",
    "Session log": "excel-sessions",
    "Remote access accounts": "excel-accounts",
    "Audit checklist": "excel-audit",
    "Vendor register": "excel-vendors",
}
PAGES = [  # (pdf in print/, page, picture name)
    ("remote-access-policy-en.pdf", 1, "doc-policy-en"),
    ("remote-access-policy-ar.pdf", 1, "doc-policy-ar"),
    ("request-form-en.pdf", 1, "doc-request-form-en"),
    ("session-checklist-ar.pdf", 1, "doc-session-checklist-ar"),
    ("vendor-rules-en.pdf", 1, "doc-vendor-rules-en"),
    ("vendor-rules-ar.pdf", 1, "doc-vendor-rules-ar"),
]


def trim(path: Path, pad=24):
    im = Image.open(path).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    box = ImageChops.difference(im, bg).getbbox()
    if box:
        l, t, r, b = box
        im = im.crop((max(0, l - pad), max(0, t - pad), min(im.width, r + pad), min(im.height, b + pad)))
    im.save(path, optimize=True)


def page_png(pdf: Path, page: int, out: Path, dpi: int):
    stem = out.with_suffix("")
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", "-singlefile", "-f", str(page), "-l", str(page), str(pdf), str(stem)],
                   check=True)
    trim(out)


HIDE = {  # columns hidden only in the pictures, so they stay readable at README size
    "Requests": "BCDEGJKLRSTU",
    "Sessions": "GHJ",
    "Accounts": "DF",
    "Audit": "BDEGILMN",
}


def picture_copy(tmp: Path) -> Path:
    from openpyxl import load_workbook
    wb = load_workbook(ROOT / "examples" / "example-water-utility.xlsx")
    for name, cols in HIDE.items():
        for col in cols:
            wb[name].column_dimensions[col].hidden = True
    out = tmp / "example-water-utility.xlsx"
    wb.save(out)
    return out


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        src = picture_copy(Path(tmp) / "")
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, str(src)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        pdf = Path(tmp) / "example-water-utility.pdf"
        n = int([ln for ln in subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout.splitlines()
                 if ln.startswith("Pages:")][0].split()[1])
        found = {}
        for p in range(1, n + 1):
            text = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(pdf), "-"], capture_output=True, text=True).stdout
            for key, name in SHEETS.items():
                if key in text and name not in found:
                    found[name] = p
        for name, p in found.items():
            page_png(pdf, p, IMG / f"{name}.png", 110)
            print("wrote", f"docs/images/{name}.png", "(page", p, ")")
        missing = set(SHEETS.values()) - set(found)
        if missing:
            raise SystemExit(f"sheets not found in PDF: {missing}")
    for pdfname, page, name in PAGES:
        page_png(ROOT / "print" / pdfname, page, IMG / f"{name}.png", 80)
        print("wrote", f"docs/images/{name}.png")


if __name__ == "__main__":
    main()
