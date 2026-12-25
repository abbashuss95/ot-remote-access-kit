"""Fail if any text in a PDF touches or crosses the page edge (clipped when printed).

Checks every word box from pdftotext -bbox. Default minimum margin: 28 pt (about 1 cm).

    python3 scripts/check_print_margins.py print/*.pdf
    python3 scripts/check_print_margins.py --xlsx examples/example-water-utility.xlsx   # print it via LibreOffice first
"""
from __future__ import annotations

import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

MIN_MARGIN = 28.0  # points


def check_pdf(pdf: Path, min_margin: float = MIN_MARGIN) -> list[str]:
    out = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    problems = []
    for pno, page in enumerate(re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', out, re.S), 1):
        w, h, body = float(page[0]), float(page[1]), page[2]
        for m in re.finditer(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>', body):
            x0, y0, x1, y1 = map(float, m.groups()[:4])
            word = html.unescape(m.group(5))
            edge = min(x0, y0, w - x1, h - y1)
            if edge < min_margin:
                side = ["left", "top", "right", "bottom"][[x0, y0, w - x1, h - y1].index(edge)]
                problems.append(f"{pdf.name} p{pno}: '{word}' is {edge:.0f} pt from the {side} edge")
    return problems


def xlsx_to_pdf(xlsx: Path, tmp: Path) -> Path:
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(xlsx)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return tmp / (xlsx.stem + ".pdf")


def main(argv: list[str]) -> int:
    problems: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        args, i = [], 0
        while i < len(argv):
            if argv[i] == "--xlsx":
                args.append(xlsx_to_pdf(Path(argv[i + 1]), Path(tmp)))
                i += 2
            else:
                args.append(Path(argv[i]))
                i += 1
        for pdf in args:
            found = check_pdf(pdf)
            problems += found
            print(f"{pdf.name}: {'OK' if not found else f'{len(found)} word(s) too close to an edge'}")
    if problems:
        print("\n".join(problems[:40]))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
