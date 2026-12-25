"""Structure checks that CI runs on every push. Only needs Python and PyYAML.

    python3 scripts/check.py
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitdata import ROOT, load_catalog, load_requirements, reverse_map, validate  # noqa: E402

PAIRED_DIRS = ["policy", "procedures", "checklists", "vendor", "architecture", "mapping", "examples"]
SKIP = {"node_modules", ".git", "build"}
LINK = re.compile(r"\]\(([^)\s]+)\)|src=\"([^\"]+)\"|href=\"([^\"]+)\"")
RA = re.compile(r"\bRA-(?:GOV|REQ|IAM|ARC|SES|FILE|VEN|EMG|AUD)-\d{2}\b")
SECRETS = [re.compile(p) for p in (r"AKIA[0-9A-Z]{16}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"ghp_[A-Za-z0-9]{30,}",
                                   r"xox[baprs]-[A-Za-z0-9-]{10,}", r"(?i)password\s*[:=]\s*\S{6,}")]
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def md_files():
    return [p for p in ROOT.rglob("*.md") if not SKIP & set(p.relative_to(ROOT).parts)]


def main() -> int:
    problems: list[str] = []
    catalog = load_catalog()
    areas, reqs = load_requirements()
    problems += validate(areas, reqs, catalog)
    ids = {r["id"] for r in reqs}

    # generated pages are up to date
    res = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_docs.py"), "--check"], capture_output=True, text=True)
    if res.returncode:
        problems.append(res.stderr.strip() or res.stdout.strip())

    # every English page has an Arabic page and the other way round
    for d in PAIRED_DIRS:
        for p in (ROOT / d).glob("*.md"):
            twin = p.with_name(p.name[:-6] + ".md") if p.name.endswith(".ar.md") else p.with_name(p.name[:-3] + ".ar.md")
            if not twin.exists():
                problems.append(f"{p.relative_to(ROOT)}: missing language twin {twin.name}")
    if not (ROOT / "README.ar.md").exists():
        problems.append("README.ar.md missing")

    # requirement IDs and links in every page
    for p in md_files():
        raw = p.read_text(encoding="utf-8")
        for i, ln in enumerate(raw.split("\n"), 1):
            if ln.lstrip().startswith("|") and re.search(r"RA-[A-Z]+-\d{2}|62443-\d-\d|\b\d+-\d+-\d+", re.sub(r"\]\([^)]*\)|(?:src|href)=\"[^\"]*\"", "", ln)):
                problems.append(f"{p.relative_to(ROOT)}:{i}: ID with breakable hyphens in a table row (run scripts/nbhyphen.py)")
        text = raw.replace("\u2060", "")
        for rid in set(RA.findall(text)):
            if rid not in ids:
                problems.append(f"{p.relative_to(ROOT)}: unknown requirement {rid}")
        for m in LINK.finditer(text):
            target = next(g for g in m.groups() if g)
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            path = target.split("#")[0]
            if path and not (p.parent / path).resolve().exists():
                problems.append(f"{p.relative_to(ROOT)}: broken link {target}")

    # the policy covers every requirement, in both languages
    for name in ("policy/remote-access-policy.md", "policy/remote-access-policy.ar.md"):
        text = (ROOT / name).read_text(encoding="utf-8").replace("\u2060", "")
        missing = sorted(ids - set(RA.findall(text)))
        if missing:
            problems.append(f"{name}: requirements not covered: {', '.join(missing)}")

    # README coverage table agrees with the data
    rev = reverse_map(reqs)
    readme = (ROOT / "README.md").read_text(encoding="utf-8").replace("\u2060", "")
    for row in re.findall(r"^\| ([\d\-, ]+) \| [^|]+ \| (RA-[^|]+) \|$", readme, flags=re.M):
        controls = [c.strip() for c in row[0].split(",")]
        listed = sorted(x.strip() for x in row[1].split(","))
        expected = sorted({rid for c in controls for rid in rev.get(c, [])})
        if listed != expected:
            problems.append(f"README coverage row {row[0]}: lists {listed}, data says {expected}")

    # pre-publish: no secrets, no personal e-mail addresses
    text_files = [p for p in ROOT.rglob("*") if p.is_file() and not SKIP & set(p.relative_to(ROOT).parts)
                  and p.suffix in {".md", ".yaml", ".yml", ".py", ".mjs", ".csv", ".txt", ".json"}]
    for p in text_files:
        text = p.read_text(encoding="utf-8", errors="ignore")
        for pat in SECRETS:
            if pat.search(text):
                problems.append(f"{p.relative_to(ROOT)}: looks like a secret ({pat.pattern})")
        for mail in EMAIL.findall(text):
            if not mail.endswith("users.noreply.github.com"):
                problems.append(f"{p.relative_to(ROOT)}: e-mail address {mail}")

    # shipped files exist
    for f in ["kit/ot-remote-access-kit.xlsx", "examples/example-water-utility.xlsx"]:
        if not (ROOT / f).exists():
            problems.append(f"missing {f}")

    if problems:
        print("Problems found:\n  " + "\n  ".join(problems))
        return 1
    print(f"OK: {len(reqs)} requirements, {len(rev)} OTCC controls, {len(md_files())} pages checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
