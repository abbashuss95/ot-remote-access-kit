"""Keep identifiers such as RA-GOV-01, 2-4-1-10 and 62443-3-3 on one line in Markdown pages (outside code blocks).

Browsers may break a narrow table cell after any hyphen, which splits IDs like "RA-GOV-" / "01".
Inside table rows we put U+2060 (word joiner, invisible) after each hyphen, so the ID cannot break
but still matches when people search the page for "2-4-1-10". The YAML, CSV and workbook keep plain
hyphens, and scripts/check.py removes the joiners before checking.

    python3 scripts/nbhyphen.py FILE.md ...   # rewrite table rows in place
"""
import re
import sys

WJ = "\u2060"
ID = re.compile(r"RA-[A-Z]+-\d{2}|62443-\d-\d|\d+(?:-\d+){2,}")
LINK_TARGET = re.compile(r"\]\([^)]*\)|(?:src|href)=\"[^\"]*\"")


def fix_line(line: str) -> str:
    # leave link targets and HTML attributes alone
    parts, last, out = [], 0, []
    for m in LINK_TARGET.finditer(line):
        parts.append((line[last:m.start()], True))
        parts.append((m.group(0), False))
        last = m.end()
    parts.append((line[last:], True))
    for text, change in parts:
        out.append(ID.sub(lambda m: m.group(0).replace("-", "-" + WJ), text) if change else text)
    return "".join(out)


def fix_text(text: str) -> str:
    text = text.replace("\u2011", "-").replace(WJ, "")
    out, fenced = [], False
    for ln in text.split("\n"):
        if ln.lstrip().startswith("```"):
            fenced = not fenced
            out.append(ln)
        else:
            out.append(ln if fenced else fix_line(ln))
    return "\n".join(out)


if __name__ == "__main__":
    for name in sys.argv[1:]:
        with open(name, encoding="utf-8") as f:
            old = f.read()
        new = fix_text(old)
        if new != old:
            with open(name, "w", encoding="utf-8", newline="\n") as f:
                f.write(new)
            print("updated", name)
