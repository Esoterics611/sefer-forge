#!/usr/bin/env python3
"""Abulafia's works in Amnon Gross's edition (Jerusalem, Barzani, 1999-2003), as the
OCR text archive.org made of the item "Abraham Abulafia Complete Writings Hebrew".

Usage:
    python scripts/abulafia-gross.py fetch                 # download the OCR text (local only)
    python scripts/abulafia-gross.py books                 # the works in it and their lines
    python scripts/abulafia-gross.py find '<regex>' [...]  # paragraphs matching, with work and lines
    python scripts/abulafia-gross.py show <from> [<to>]    # the paragraphs from line <from> (to <to>)

The text is kept in sources/scans/abulafia/ (not in git: the edition is the editor's,
"כל הזכויות שמורות"), so a fresh clone fetches it again. Addresses are its line
numbers ("L87708"), stable as long as archive.org does not re-derive the item.
It is OCR and not proofread: a quotation from it is checked against a scan or
against hebrew.grimoar.cz where the work is there (sources/abulafia/).
Searching ignores niqqud, quote marks and runs of spaces.
"""
from __future__ import annotations

import html
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ITEM = "abulafiacompletewritingshebrew"
URL = f"https://archive.org/stream/{ITEM}/{ITEM}_djvu.txt"
TEXT = ROOT / "sources" / "scans" / "abulafia" / "gross-complete.djvu.txt"

# First line of each work in the OCR (its title page, the editor's preface, or the line after
# the last work's closing words); checked by reading each boundary.
BOOKS = [
    (1, "אור השכל"), (4391, "שומר מצוה"), (6215, "חיי הנפש"), (12245, "מצרף לכסף וכור לזהב"),
    (13117, "וזאת ליהודה"), (14400, "חיי העולם הבא"), (20680, "ספר החשק"), (29450, "מפתח הרעיון"),
    (31957, "ספר המלמד"), (33430, "מפתח החכמות"), (36751, "מפתח השמות"), (42630, "מפתח הספירות"),
    (45850, "מפתח התוכחות"), (49740, "גן נעול"), (52762, "שבע נתיבות התורה"), (54490, "אמרי שפר"),
    (61780, "מצרף השכל (ספר המליץ, איש אדם, ספר העדות, ספר החיים, ספר הישר, ספר ההפטרה)"),
    (66540, "ספר האות"), (74050, "אוצר עדן גנוז"), (89260, "סתרי תורה"), (98940, "נר אלהים"),
    (103001, "גט השמות"), (104395, "ספר הצירוף"), (110368, "מחשבת חושב (the editor's own)"),
]
NOISE = re.compile(r"[֑-ׇ\"'״׳]")


def book(line: int) -> str:
    name = BOOKS[0][1]
    for start, n in BOOKS:
        if line >= start:
            name = n
    return name


def lines() -> list[str]:
    if not TEXT.exists():
        sys.exit(f"{TEXT.relative_to(ROOT)} is missing: run  python scripts/abulafia-gross.py fetch")
    return TEXT.read_text(encoding="utf-8").split("\n")


def paragraphs() -> list[tuple[int, int, str]]:
    """(first line, last line, text) for each run of non-empty lines; lines are 1-based."""
    out, cur, start = [], [], 0
    for i, l in enumerate(lines(), 1):
        if l.strip():
            if not cur:
                start = i
            cur.append(l.strip())
        elif cur:
            out.append((start, i - 1, " ".join(cur)))
            cur = []
    if cur:
        out.append((start, start + len(cur) - 1, " ".join(cur)))
    return out


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", NOISE.sub("", s))


def fetch() -> int:
    page = urllib.request.urlopen(URL, timeout=300).read().decode("utf-8", "replace")
    m = re.search(r"<pre[^>]*>(.*?)</pre>", page, re.S)
    if not m:
        sys.exit("no text found on the archive.org page")
    TEXT.parent.mkdir(parents=True, exist_ok=True)
    TEXT.write_text(html.unescape(m.group(1)), encoding="utf-8")
    print(f"{TEXT.relative_to(ROOT)}: {TEXT.stat().st_size:,} bytes")
    return 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, args = argv[0], argv[1:]
    if cmd == "fetch":
        return fetch()
    if cmd == "books":
        n = len(lines())
        for (s, name), nxt in zip(BOOKS, BOOKS[1:] + [(n + 1, "")]):
            print(f"L{s}-{nxt[0] - 1}\t{name}")
        return 0
    if cmd == "find":
        pats = [re.compile(a) for a in args]
        for a, b, t in paragraphs():
            n = norm(t)
            if any(p.search(n) for p in pats):
                print(f"--- {book(a)}  L{a}-{b}\n{n}\n")
        return 0
    if cmd == "show":
        lo = int(args[0].lstrip("L"))
        hi = int(args[1].lstrip("L")) if len(args) > 1 else lo
        for a, b, t in paragraphs():
            if b >= lo and a <= hi:
                print(f"--- {book(a)}  L{a}-{b}\n{t}\n")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
