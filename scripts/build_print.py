"""Build the Word templates (kit/*.docx) and printable PDFs (print/*.pdf) from the Markdown pages.

Needs pandoc, LibreOffice (soffice) and python-docx. Diagram pictures come from docs/images
(made by scripts/render_diagrams.mjs).

    python3 scripts/build_print.py            # docx + pdf
    python3 scripts/build_print.py --no-pdf   # docx only
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Cm

ROOT = Path(__file__).resolve().parent.parent
NAVY = RGBColor(0x1F, 0x3A, 0x5F)

# (source markdown without extension, output base name, title for the file properties)
DOCS = [
    ("policy/remote-access-policy", "remote-access-policy", "OT Remote Access Policy"),
    ("procedures/request-and-approval", "request-and-approval-procedure", "Remote access request procedure"),
    ("procedures/emergency-access", "emergency-access-procedure", "Emergency remote access procedure"),
    ("checklists/request-form", "request-form", "Remote access request form"),
    ("checklists/session-checklist", "session-checklist", "Remote session checklist"),
    ("checklists/audit-checklist", "audit-checklist", "Remote access audit checklist"),
    ("vendor/rules-of-engagement", "vendor-rules", "Vendor rules for remote access"),
    ("architecture/reference-architecture", "reference-architecture", "Reference architecture for OT remote access"),
]
# mermaid block -> picture, per source page
PICTURES = {
    "procedures/request-and-approval": ["request-flow"],
    "procedures/emergency-access": ["emergency-flow"],
    "architecture/reference-architecture": [None],  # page already shows the picture above the block
}

LINK = re.compile(r"(?<!!)\[([^\]]+)\]\((?!https?://)[^)]+\)")


def prepare(md: str, src: str, lang: str) -> str:
    md = md.replace("\u2060", "")  # Word handles narrow cells itself; avoid missing glyphs in Arabic fonts
    md = re.sub(r"<!--.*?-->\n*", "", md, flags=re.S)
    md = md.replace('<div dir="rtl">', "").replace("</div>", "")
    lines = md.split("\n")
    # drop the navigation line under the title (links to the other language / Word version)
    lines = [ln for ln in lines if not re.match(r"^\[(Arabic version|English|النسخة الإنجليزية)\]", ln)]
    md = "\n".join(lines)
    pics = iter(PICTURES.get(src, []))

    def mermaid(_m):
        name = next(pics, None)
        if not name:
            return ""
        suffix = "-ar" if lang == "ar" else ""
        return f"![]({ROOT}/docs/images/{name}{suffix}.png){{width=16cm}}\n"

    md = re.sub(r"```mermaid\n.*?```\n?", mermaid, md, flags=re.S)
    md = re.sub(r"!\[([^\]]*)\]\(\.\./docs/images/([^)]+)\)", lambda m: f"![]({ROOT}/docs/images/{m.group(2)}){{width=16cm}}", md)
    md = LINK.sub(r"\1", md)  # relative links mean nothing inside a Word file
    md = md.replace("> [!IMPORTANT]\n", "")
    md = md.replace("**<br>", "**: ").replace("<br>", ", ")
    return size_tables(md)


def size_tables(md: str) -> str:
    """Give pandoc relative column widths (dash counts) from the cell lengths, so Word tables
    get a narrow ID column and a wide text column instead of equal widths."""
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        if lines[i].startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1]):
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for k, ln in enumerate(lines[i:j]) if k != 1]
            n = len(rows[0])
            def need(c):
                cells = [r[c] for r in rows if c < len(r)]
                longest = max((len(x) for x in cells), default=0)
                word = max((len(w) for x in cells for w in re.sub(r"[*`]", "", x).split()), default=0)
                return min(70, max(16 if c == 0 else 13, word + 4, longest))
            widths = [need(c) for c in range(n)]
            old = [c.strip() for c in lines[i + 1].strip().strip("|").split("|")]
            seps = []
            for c in range(n):
                o = old[c] if c < len(old) else "---"
                left, right = o.startswith(":"), o.endswith(":")
                d = "-" * widths[c]
                seps.append((":" if left else "") + d + (":" if right else ""))
            lines[i + 1] = "|" + "|".join(seps) + "|"
            i = j
        else:
            i += 1
    return "\n".join(lines)


def reference_docx(path: Path):
    subprocess.run(["pandoc", "-o", str(path), "--print-default-data-file", "reference.docx"], check=True)
    doc = Document(str(path))
    st = doc.styles
    for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
        if name in st:
            f = st[name].font
            f.name, f.size = "Calibri", Pt(10.5)
            rpr = st[name].element.get_or_add_rPr()
            fonts = rpr.find(qn("w:rFonts"))
            if fonts is None:
                fonts = OxmlElement("w:rFonts")
                rpr.append(fonts)
            fonts.set(qn("w:cs"), "Arial")
            fonts.set(qn("w:ascii"), "Calibri")
            fonts.set(qn("w:hAnsi"), "Calibri")
    for name, size in (("Title", 20), ("Heading 1", 17), ("Heading 2", 13.5), ("Heading 3", 11.5)):
        if name in st:
            st[name].font.color.rgb = NAVY
            st[name].font.size = Pt(size)
            st[name].font.name = "Calibri"
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Cm(2)
    sec.top_margin = sec.bottom_margin = Cm(1.8)
    doc.save(str(path))


def shade(cell, hex_fill: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def borders(table):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:color"), "A8B3C2")
        b.append(e)
    tblPr.append(b)


def polish(path: Path, lang: str, title: str):
    doc = Document(str(path))
    rtl = lang == "ar"
    for t in doc.tables:
        borders(t)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        if rtl:
            bidi = OxmlElement("w:bidiVisual")
            t._tbl.tblPr.append(bidi)
        if t.rows:
            for c in t.rows[0].cells:
                if c.text.strip():
                    shade(c, "DCE3EC")
                    for p in c.paragraphs:
                        for r in p.runs:
                            r.bold = True
    if rtl:
        for p in doc.paragraphs:
            pPr = p._p.get_or_add_pPr()
            if pPr.find(qn("w:bidi")) is None:
                pPr.append(OxmlElement("w:bidi"))
            for r in p.runs:
                rPr = r._r.get_or_add_rPr()
                if rPr.find(qn("w:rtl")) is None:
                    rPr.append(OxmlElement("w:rtl"))
        for t in doc.tables:
            for row in t.rows:
                for c in row.cells:
                    for p in c.paragraphs:
                        pPr = p._p.get_or_add_pPr()
                        if pPr.find(qn("w:bidi")) is None:
                            pPr.append(OxmlElement("w:bidi"))
                        for r in p.runs:
                            rPr = r._r.get_or_add_rPr()
                            if rPr.find(qn("w:rtl")) is None:
                                rPr.append(OxmlElement("w:rtl"))
    footer = doc.sections[0].footer.paragraphs[0]
    footer.text = ("github.com/abbashuss95/ot-remote-access-kit · CC BY 4.0 · غير رسمي" if rtl else
                   "github.com/abbashuss95/ot-remote-access-kit · CC BY 4.0 · Unofficial template")
    footer.runs[0].font.size = Pt(8)
    footer.runs[0].font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    doc.core_properties.title = title
    doc.core_properties.author = "ot-remote-access-kit"
    doc.core_properties.language = "ar-SA" if rtl else "en"
    doc.save(str(path))


def main():
    make_pdf = "--no-pdf" not in sys.argv
    kit, prt = ROOT / "kit", ROOT / "print"
    kit.mkdir(exist_ok=True)
    prt.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        ref = tmp / "reference.docx"
        reference_docx(ref)
        built = []
        for src, base, title in DOCS:
            for lang in ("en", "ar"):
                mdfile = ROOT / (src + (".ar.md" if lang == "ar" else ".md"))
                md = prepare(mdfile.read_text(encoding="utf-8"), src, lang)
                pre = tmp / f"{base}-{lang}.md"
                pre.write_text(md, encoding="utf-8")
                out = kit / f"{base}-{lang}.docx"
                meta = ["-M", "lang=ar-SA", "-M", "dir=rtl"] if lang == "ar" else ["-M", "lang=en"]
                subprocess.run(["pandoc", str(pre), "-f", "markdown-smart-implicit_figures-subscript-superscript", "-t", "docx", "--reference-doc", str(ref),
                                "-o", str(out), "--columns=20", *meta], check=True)
                polish(out, lang, title)
                built.append(out)
                print("wrote", out.relative_to(ROOT))
        if make_pdf:
            for f in prt.glob("*.pdf"):
                f.unlink()
            subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(prt), *map(str, built)],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("wrote", len(list(prt.glob("*.pdf"))), "PDFs in print/")


if __name__ == "__main__":
    main()
