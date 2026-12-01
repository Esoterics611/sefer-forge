#!/usr/bin/env python3
"""Abulafia's works in Amnon Gross's edition (Jerusalem, Barzani, 1999-2003), as the
OCR text archive.org made of the item "Abraham Abulafia Complete Writings Hebrew".

Usage:
    python scripts/abulafia-gross.py books                 # the works in it, their ids and lines
    python scripts/abulafia-gross.py find '<regex>' [...]  # paragraphs matching, with work and lines
    python scripts/abulafia-gross.py show <from> [<to>]    # the paragraphs from line <from> (to <to>)
    python scripts/abulafia-gross.py import [--check]      # one JSON per work, for sources/ lookups
    python scripts/abulafia-gross.py fetch                 # download the OCR text again

The text is kept as downloaded in sources/abulafia/gross/gross-complete.djvu.txt (for study;
never edited). Addresses are its line numbers ("L87708"). `import` writes each work as
sources/abulafia/gross/<id>.he.json, one paragraph per address (the paragraph's first line),
running heads and page numbers left out; the works are catalogued in sources/sources.yaml
(importer: abulafia-gross), so `scripts/source-lookup.py --find` searches them and
`scripts/source-export.py` writes them as markdown.
It is OCR and not proofread: a quotation from it is checked against a scan or
against hebrew.grimoar.cz where the work is there (sources/abulafia/).
Searching ignores niqqud, quote marks and runs of spaces.
"""
from __future__ import annotations

import html
import json
import re
import sys
import urllib.request
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ITEM = "abulafiacompletewritingshebrew"
URL = f"https://archive.org/stream/{ITEM}/{ITEM}_djvu.txt"
TEXT = ROOT / "sources" / "abulafia" / "gross" / "gross-complete.djvu.txt"
OUT = TEXT.parent

# First line of each work in the OCR (its title page, the editor's preface, or the line after
# the last work's closing words); checked by reading each boundary. The id is the work's id in
# sources/sources.yaml ("-gross" where hebrew.grimoar.cz also has it; None: not imported).
BOOKS = [
    (1, "or-hasechel-gross", "אור השכל"),
    (4391, "shomer-mitzvah", "שומר מצוה"),
    (6215, "chayei-hanefesh", "חיי הנפש"),
    (12245, "matzref-lakesef", "מצרף לכסף וכור לזהב"),
    (13117, "vezot-lihuda-gross", "וזאת ליהודה"),
    (14400, "chayei-haolam-haba-gross", "חיי העולם הבא"),
    (20680, "sefer-hacheshek-gross", "ספר החשק"),
    (29450, "mafteach-haraayon", "מפתח הרעיון"),
    (31957, "hamelamed", "ספר המלמד"),
    (33430, "mafteach-hachochmot", "מפתח החכמות"),
    (36751, "mafteach-hashemot", "מפתח השמות"),
    (42630, "mafteach-hasefirot", "מפתח הספירות"),
    (45850, "mafteach-hatochachot", "מפתח התוכחות"),
    (49740, "gan-naul-gross", "גן נעול"),
    (52762, "sheva-netivot-hatorah-gross", "שבע נתיבות התורה"),
    (54490, "imrei-shefer-gross", "אמרי שפר"),
    (61780, "matzref-hasechel", "מצרף השכל (ספר המליץ, איש אדם, ספר העדות, ספר החיים, ספר הישר, ספר ההפטרה)"),
    (66540, "sefer-haot", "ספר האות"),
    (74050, "otzar-eden-haganuz-gross", "אוצר עדן גנוז"),
    (89260, "sitrei-torah", "סתרי תורה"),
    (98940, "ner-elohim", "נר אלהים"),
    (103001, "get-hashemot-gross", "גט השמות"),
    (104395, "sefer-hatzeruf", "ספר הצירוף"),
    (110368, None, "מחשבת חושב (the editor's own)"),
]
NOISE = re.compile(r"[֑-ׇ\"'״׳]")
# Lines of a volume's title page (repeated in every volume, not running heads of a work).
TITLE_PAGE = ("שחיבר", "המקובלי", "העברית בירושלים", "שסייעו", "הפצה ראשית", "אהרון ברזני", "ובנו",
              "רחוב העליה", "טל'", "כל הזכויות", "לעורך", "אמנון גרוס", "הקדמה", "הקדמת העורך")


def book(line: int) -> str:
    name = BOOKS[0][2]
    for start, _, n in BOOKS:
        if line >= start:
            name = n
    return name


def ranges() -> list[tuple[int, int, str | None, str]]:
    """(first line, last line, id, name) of each work."""
    n = len(lines())
    return [(s, nxt[0] - 1, wid, name) for (s, wid, name), nxt in zip(BOOKS, BOOKS[1:] + [(n + 1, None, "")])]


@lru_cache(None)
def _lines() -> tuple[str, ...]:
    if not TEXT.exists():
        sys.exit(f"{TEXT.relative_to(ROOT)} is missing: run  python scripts/abulafia-gross.py fetch")
    return tuple(TEXT.read_text(encoding="utf-8").split("\n"))


def lines() -> list[str]:
    return list(_lines())


@lru_cache(None)
def _paragraphs() -> tuple[tuple[int, int, str], ...]:
    out, cur, start = [], [], 0
    for i, l in enumerate(_lines(), 1):
        if l.strip():
            if not cur:
                start = i
            cur.append(l.strip())
        elif cur:
            out.append((start, i - 1, " ".join(cur)))
            cur = []
    if cur:
        out.append((start, start + len(cur) - 1, " ".join(cur)))
    return tuple(out)


def paragraphs() -> list[tuple[int, int, str]]:
    """(first line, last line, text) for each run of non-empty lines; lines are 1-based."""
    return list(_paragraphs())


@lru_cache(None)
def running_heads() -> frozenset[str]:
    """Lines repeated on many pages: the running heads (and the volumes' title pages)."""
    c = Counter(l.strip() for l in _lines() if 3 < len(l.strip()) < 45)
    return frozenset(l for l, n in c.items() if n >= 8)


def is_furniture(t: str) -> bool:
    """A running head or a bare page number standing as a paragraph of its own."""
    t = t.strip()
    return t in running_heads() or bool(re.fullmatch(r"[א-ת]{1,3}|\d{1,3}", t))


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


def build(wid: str, name: str, lo: int, hi: int) -> dict:
    text = {f"L{a}": t for a, b, t in paragraphs() if lo <= a <= hi and not is_furniture(t)}
    return {
        "title": wid,
        "heTitle": name,
        "language": "he",
        "versionTitle": "Amnon Gross's edition (Jerusalem, 1999-2003), archive.org OCR, not proofread",
        "versionSource": f"https://archive.org/details/{ITEM}",
        "generated_by": "scripts/abulafia-gross.py import (do not edit; rerun the script)",
        "generated_from": f"{TEXT.relative_to(ROOT)} lines {lo}-{hi}",
        "schema": {"nodes": []},
        "text": text,
    }


def do_import(check: bool) -> int:
    bad = 0
    for lo, hi, wid, name in ranges():
        if not wid:
            continue
        path = OUT / f"{wid}.he.json"
        out = json.dumps(build(wid, name, lo, hi), ensure_ascii=False, indent=1) + "\n"
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != out:
                print(f"stale or missing: {path.relative_to(ROOT)}")
                bad += 1
            continue
        path.write_text(out, encoding="utf-8")
        print(f"{wid}: L{lo}-{hi} → {path.relative_to(ROOT)}")
    return 1 if bad else 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, args = argv[0], argv[1:]
    if cmd == "fetch":
        return fetch()
    if cmd == "import":
        return do_import("--check" in args)
    if cmd == "books":
        for lo, hi, wid, name in ranges():
            print(f"L{lo}-{hi}\t{wid or '-'}\t{name}")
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
