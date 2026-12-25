"""Tests for the workbook and Word files.

Tests marked `libreoffice` recalculate the workbooks with LibreOffice and check every formula result.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_kit  # noqa: E402
from kitdata import load_requirements  # noqa: E402

HAS_LO = shutil.which("soffice") is not None
libreoffice = pytest.mark.skipif(not HAS_LO, reason="LibreOffice not installed")


def recalc(src: Path, out_dir: Path) -> Path:
    subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx", "--outdir", str(out_dir), str(src)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return out_dir / src.name


@pytest.fixture(scope="session")
def example(tmp_path_factory):
    if not HAS_LO:
        pytest.skip("LibreOffice not installed")
    tmp = tmp_path_factory.mktemp("wb")
    src = tmp / "example-water-utility.xlsx"
    build_kit.build(True, src)
    out = tmp_path_factory.mktemp("lo")
    return load_workbook(recalc(src, out), data_only=True)


def col(ws, letter, first=6, n=8):
    return [ws[f"{letter}{r}"].value for r in range(first, first + n)]


@libreoffice
def test_vendor_status(example):
    assert col(example["Vendors"], "H", n=4) == ["OK", "Review due", "Contract ended", "No security annex"]


@libreoffice
def test_account_status(example):
    assert col(example["Accounts"], "L", n=7) == [
        "OK", "Dormant", "Rules not signed", "OK", "Shared account", "Expired but enabled", "No MFA"]
    assert example["Accounts"]["D6"].value == "Example PLC Integrator Co."


@libreoffice
def test_request_risk_and_checks(example):
    ws = example["Requests"]
    assert col(ws, "O", n=6) == ["High", "Low", "Medium", "High", "Low", "Medium"]
    assert col(ws, "Q", n=6) == ["Yes", "No", "No", "Yes", "Yes", "No"]
    assert col(ws, "W", n=6) == ["OK", "OK", "Window over 8 h", "Missing approval: plant manager",
                                 "Emergency: complete approvals within 24 h", "OK"]


@libreoffice
def test_session_checks(example):
    assert col(example["Sessions"], "N", n=6) == [
        "OK", "OK", "Not recorded", "Outside window; Checklist missing", "Account left enabled",
        "No approved request; Checklist missing"]


@libreoffice
def test_dashboard_matches_readme(example):
    ws = example["Dashboard"]
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    block = readme.split("<!-- example-results:start -->")[1].split("<!-- example-results:end -->")[0]
    rows = [ln for ln in block.strip().splitlines()[2:]]
    for i, ln in enumerate(rows):
        cells = [c.strip().strip("*") for c in ln.strip("|").split("|")]
        r = 8 + i
        total, impl, part, notimpl = (ws.cell(row=r, column=c).value for c in (3, 4, 5, 6))
        notass = ws.cell(row=r, column=8).value
        comp = ws.cell(row=r, column=9).value
        assert [int(x) for x in cells[1:6]] == [total, impl, part, notimpl, notass], ln
        assert cells[6] == f"{round(comp * 100)}%", ln
    assert round(ws["C5"].value * 100) == 60


@libreoffice
def test_dashboard_checks(example):
    ws = example["Dashboard"]
    found = {}
    for r in range(1, 60):
        label = ws.cell(row=r, column=2).value
        if isinstance(ws.cell(row=r, column=3).value, (int, float)) and label and ws.cell(row=r, column=4).value in (
                "Accounts", "Vendors", "Requests", "Sessions", "Exceptions"):
            found[label] = ws.cell(row=r, column=3).value
    assert found["Accounts expired but still enabled"] == 1
    assert found["Sessions without an approved request"] == 1
    assert found["Vendors with problems (contract, annex, review)"] == 3
    assert found["Exceptions expired or without end date"] == 1
    assert len(found) == 14


@libreoffice
def test_blank_kit_has_no_errors(tmp_path):
    src = tmp_path / "kit.xlsx"
    build_kit.build(False, src)
    wb = load_workbook(recalc(src, tmp_path / "out"), data_only=True)
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                assert not (isinstance(c.value, str) and c.value.startswith("#") and c.value.endswith(("!", "?", "A"))), \
                    f"{ws.title}!{c.coordinate} = {c.value}"
    assert wb["Dashboard"]["C5"].value == 0


def test_shipped_workbooks_have_calculated_values():
    """kit/ and examples/ files are saved by LibreOffice, so phone previews show results."""
    wb = load_workbook(ROOT / "examples" / "example-water-utility.xlsx", data_only=True)
    assert wb["Requests"]["O6"].value == "High"
    assert round(wb["Dashboard"]["C5"].value * 100) == 60
    kit = load_workbook(ROOT / "kit" / "ot-remote-access-kit.xlsx")
    assert kit["Vendors"]["A6"].value is None  # blank kit carries no example data
    assert len(kit["Audit"]["A6:A41"]) == 36


def test_audit_sheet_lists_every_requirement():
    _, reqs = load_requirements()
    wb = load_workbook(ROOT / "kit" / "ot-remote-access-kit.xlsx")
    ids = [wb["Audit"][f"A{r}"].value for r in range(6, 6 + len(reqs))]
    assert ids == [r["id"] for r in reqs]


def test_word_templates():
    from docx import Document
    files = sorted((ROOT / "kit").glob("*.docx"))
    assert len(files) == 16
    for f in files:
        doc = Document(str(f))
        text = "\n".join(p.text for p in doc.paragraphs)
        assert len(text) > 200, f
        if f.stem.endswith("-ar"):
            assert re.search(r"[\u0600-\u06FF]", text), f
            assert doc.paragraphs[0]._p.pPr.find(
                "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}bidi") is not None, f
    pdfs = sorted((ROOT / "print").glob("*.pdf"))
    assert len(pdfs) == 16


def _tiny_pdf(path: Path, x: int):
    """A one-page PDF with one word at horizontal position x (points)."""
    content = f"BT /F1 12 Tf {x} 400 Td (Edge) Tj ET".encode()
    objs = [b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
            b"<< /Length %d >>\nstream\n" % len(content) + content + b"\nendstream",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    out, offsets = bytearray(b"%PDF-1.4\n"), []
    for i, o in enumerate(objs, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % i + o + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    out += b"".join(b"%010d 00000 n \n" % off for off in offsets)
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, xref)
    path.write_bytes(bytes(out))


@pytest.mark.skipif(shutil.which("pdftotext") is None, reason="poppler-utils not installed")
def test_print_margin_check_catches_edge_text(tmp_path):
    from check_print_margins import check_pdf
    bad, good = tmp_path / "bad.pdf", tmp_path / "good.pdf"
    _tiny_pdf(bad, 3)
    _tiny_pdf(good, 72)
    assert check_pdf(bad), "text 3 pt from the edge should be reported"
    assert not check_pdf(good)


@pytest.mark.skipif(shutil.which("pdftotext") is None, reason="poppler-utils not installed")
def test_shipped_pdfs_keep_text_away_from_the_edges():
    from check_print_margins import check_pdf
    pdfs = sorted((ROOT / "print").glob("*.pdf"))
    problems = [p for pdf in pdfs for p in check_pdf(pdf)]
    assert not problems, "\n".join(problems[:20])


@libreoffice
@pytest.mark.skipif(shutil.which("pdftotext") is None, reason="poppler-utils not installed")
def test_workbooks_print_with_margins(tmp_path):
    from check_print_margins import check_pdf, xlsx_to_pdf
    for x in (ROOT / "kit" / "ot-remote-access-kit.xlsx", ROOT / "examples" / "example-water-utility.xlsx"):
        problems = check_pdf(xlsx_to_pdf(x, tmp_path))
        assert not problems, "\n".join(problems[:20])
