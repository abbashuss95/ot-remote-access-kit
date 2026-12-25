"""Shared loading and validation for ot-remote-access-kit.

Only uses the Python standard library plus PyYAML.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

ID_RE = re.compile(r"^RA-(GOV|REQ|IAM|ARC|SES|FILE|VEN|EMG|AUD)-\d{2}$")
IEC_RE = re.compile(r"^62443-(3-3 SR \d+\.\d+( RE \d+)?|2-4 SP\.\d{2}|3-2 ZCR \d+\.\d+)$")
LANG_FIELDS = ("title_en", "title_ar", "text_en", "text_ar", "evidence_en", "evidence_ar")
ARABIC = re.compile(r"[\u0600-\u06FF]")


def load_catalog() -> dict[str, dict]:
    """OTCC catalog (IDs, paraphrased titles, levels) vendored from otcc-mapping."""
    with open(DATA / "otcc-catalog.csv", encoding="utf-8") as f:
        rows = {r["otcc_id"]: r for r in csv.DictReader(f)}
    for r in rows.values():
        r["level_list"] = [int(x) for x in r["levels"].split(";") if x]
    return rows


def load_requirements() -> tuple[dict, list[dict]]:
    with open(DATA / "requirements.yaml", encoding="utf-8") as f:
        doc = yaml.safe_load(f)
    return doc["areas"], doc["requirements"]


def validate(areas: dict, reqs: list[dict], catalog: dict) -> list[str]:
    """Return a list of problems (empty when everything is fine)."""
    problems: list[str] = []
    seen: set[str] = set()
    for r in reqs:
        rid = r.get("id", "?")
        if not ID_RE.match(rid):
            problems.append(f"{rid}: bad ID format")
        if rid in seen:
            problems.append(f"{rid}: duplicate ID")
        seen.add(rid)
        if r.get("area") not in areas:
            problems.append(f"{rid}: unknown area {r.get('area')}")
        elif not rid.startswith(f"RA-{r['area']}-"):
            problems.append(f"{rid}: ID does not match area {r['area']}")
        for fld in LANG_FIELDS:
            val = (r.get(fld) or "").strip()
            if not val:
                problems.append(f"{rid}: missing {fld}")
            elif fld.endswith("_ar") and not ARABIC.search(val):
                problems.append(f"{rid}: {fld} has no Arabic text")
            elif fld.endswith("_en") and ARABIC.search(val):
                problems.append(f"{rid}: {fld} contains Arabic text")
        if not r.get("otcc"):
            problems.append(f"{rid}: no OTCC control mapped")
        for cid in r.get("otcc", []):
            if cid not in catalog:
                problems.append(f"{rid}: OTCC {cid} is not in the catalog")
        if not r.get("iec"):
            problems.append(f"{rid}: no IEC 62443 reference")
        for ref in r.get("iec", []):
            if not IEC_RE.match(ref):
                problems.append(f"{rid}: IEC reference '{ref}' has an unexpected format")
    return problems


def levels_for(req: dict, catalog: dict) -> list[int]:
    """OTCC facility levels at which at least one mapped control applies."""
    out: set[int] = set()
    for cid in req["otcc"]:
        out.update(catalog[cid]["level_list"])
    return sorted(out)


def levels_text(levels: list[int]) -> str:
    return ", ".join(f"L{x}" for x in levels)


def reverse_map(reqs: list[dict]) -> dict[str, list[str]]:
    rev: dict[str, list[str]] = {}
    for r in reqs:
        for cid in r["otcc"]:
            rev.setdefault(cid, []).append(r["id"])
    return rev


def otcc_sort_key(cid: str) -> tuple:
    return tuple(int(p) for p in cid.split("-"))
