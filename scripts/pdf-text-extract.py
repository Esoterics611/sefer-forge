#!/usr/bin/env python3
"""Read a printed edition's text from a PDF whose fonts do carry Unicode, into the raw copy
scripts/edition-import.py reads ("=== page N ===", lines in reading order, an empty line where a
paragraph ends, a tab between cells set apart).

    python scripts/pdf-text-extract.py <pdf> <first> <last> <out.txt>      # PDF pages, 1-based

(scripts/pdf-font-decode.py is for PDFs whose text copies out as gibberish; try this one first.)
What the page sets apart is kept, so that an author's words are never mixed with his editor's:
  <small>…</small>   type smaller than the page's body: the editor's references and notes
  <b>…</b>           bold inside a paragraph: words the edition sets as quotations
A drop capital is joined to the line it opens. The raw copy is never edited; corrections go in a
corrections file (edition-import.py).
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

import pymupdf

LTR = re.compile(r"[0-9A-Za-z][0-9A-Za-z.,:/+\-=]*[0-9A-Za-z]|[0-9A-Za-z]")
MIRROR = str.maketrans("()[]{}<>", ")(][}{><")
ORDER = lambda m: "\u05c1\u05c2\u05bc".find(m) if m in "\u05c1\u05c2\u05bc" else 9      # noqa: E731  (shin dot, dagesh, vowel)


def chars(page):
    for b in page.get_text("rawdict", flags=pymupdf.TEXT_PRESERVE_WHITESPACE)["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                bold = "Bold" in s["font"]
                for c in s["chars"]:
                    yield {"c": c["c"], "x0": c["bbox"][0], "x1": c["bbox"][2], "y": c["origin"][1],
                           "size": round(s["size"], 1), "bold": bold}


def rows(cs):
    """Characters on one baseline, right to left."""
    out: list[list[dict]] = []
    for c in sorted(cs, key=lambda c: (c["y"], -c["x1"])):
        if out and abs(out[-1][0]["y"] - c["y"]) <= 2.5:
            out[-1].append(c)
        else:
            out.append([c])
    return [sorted(r, key=lambda c: -(c["x0"] + c["x1"]) / 2) for r in out]


def text_of(row, body, bold_marks=True) -> str:
    """The row in reading order, with <small> and <b> runs, tabs at wide gaps."""
    runs: list[list] = []
    prev = None
    row = [c for c in row if not c["c"].isspace()]          # a space is a gap on the page, not a character
    marks = [c for c in row if "\u0591" <= c["c"] <= "\u05c7" and c["c"] != "\u05be"]
    if marks:                                                # a vowel point belongs to the letter it stands under
        row = [dict(c, pts=[]) for c in row if c not in marks]
        for m in marks:                                      # it has no width, and is set at the letter's right edge
            letters = [c for c in row if "א" <= c["c"] <= "ת"]
            base = min(letters, key=lambda c: abs(c["x1"] - m["x0"]), default=None)
            if base is not None and abs(base["x1"] - m["x0"]) <= 2:
                base["pts"].append(m["c"])                   # (a point beside no letter is a leftover of the typist: left out)
    for c in row:
        kind = "small" if c["size"] < body - 1.5 else "b" if (c["bold"] and bold_marks) else ""
        d = 0 if prev is None else prev["x0"] - c["x1"]
        gap = "\t" if d > 24 else " " if d > 0.13 * c["size"] else ""
        if not runs or runs[-1][0] != kind:
            if runs:
                runs[-1][1] += gap
            runs.append([kind, ""])
            gap = ""
        runs[-1][1] += gap + c["c"].translate(MIRROR) + "".join(sorted(c.get("pts", []), key=ORDER))
        prev = c
    out = ""
    for kind, t in runs:
        t = LTR.sub(lambda m: m[0][::-1], t)
        lead, core, tail = re.match(r"^(\s*)(.*?)(\s*)$", t, re.S).groups()
        out += lead + (f"<{kind}>{core}</{kind}>" if kind and core else core) + tail
    return re.sub(r" *\t[\t ]*", "\t", re.sub(r" +", " ", out)).strip(" ")


def page_lines(page) -> list[tuple[str, dict]]:
    cs = [c for c in chars(page)]
    ink = [c for c in cs if not c["c"].isspace()]
    if not ink:
        return []
    body = Counter(c["size"] for c in ink).most_common(1)[0][0]
    caps = [c for c in ink if c["size"] > body * 1.7]           # drop capitals (two lines deep)
    cap_rows = rows(caps)
    rest = rows([c for c in cs if c["size"] <= body * 1.7])
    lines = []
    for r in rest:
        inked = [c for c in r if not c["c"].isspace()]
        if not inked:
            continue
        big = Counter(c["size"] for c in inked).most_common(1)[0][0]
        lines.append({"y": r[0]["y"], "left": min(c["x0"] for c in inked), "right": max(c["x1"] for c in inked),
                      "head": big > body * 1.15, "text": text_of(r, body, bold_marks=big <= body * 1.15), "cap": False,
                      "size": big})
    for cr in cap_rows:                                          # the capital opens the line beside its top
        word = text_of(cr, 0, bold_marks=False)
        left = min(c["x0"] for c in cr)
        near = [l for l in lines if l["right"] <= left + 3 and cr[0]["y"] - 26 <= l["y"] <= cr[0]["y"] + 3]
        if near:
            l = min(near, key=lambda l: l["y"])
            l["text"], l["right"], l["cap"] = word + " " + l["text"], max(c["x1"] for c in cr), True
        else:
            lines.append({"y": cr[0]["y"], "left": left, "right": max(c["x1"] for c in cr), "head": True,
                          "text": word, "cap": False, "size": cr[0]["size"]})
    return sorted(lines, key=lambda l: l["y"]), body


def extract(pdf: Path, first: int, last: int) -> str:
    doc = pymupdf.open(pdf)
    out = []
    for n in range(first, last + 1):
        out.append(f"=== page {n} ===")
        got = page_lines(doc[n - 1])
        if not got:
            continue
        lines, body = got
        wide = max(l["right"] for l in lines) - min(l["left"] for l in lines)
        for l in lines:                                          # a full line of a larger face is a quotation, not a heading
            if l["head"] and l["size"] < body * 1.45 and l["right"] - l["left"] > 0.7 * wide:
                l["head"] = False
        full = [l for l in lines if not l["head"]]
        margin = min((l["left"] for l in full), default=0)
        steps = sorted(b["y"] - a["y"] for a, b in zip(lines, lines[1:]))
        pitch = steps[len(steps) // 2] if steps else body * 1.7
        for i, l in enumerate(lines):
            if out[-1] and not out[-1].startswith("===") and (l["head"] or l["cap"]):
                out.append("")
            t = l["text"]
            if i in (0, len(lines) - 1) and re.fullmatch(r"<small>(?:[א-ת\"']{1,5}|\d{1,3})</small>", t):
                t = re.sub(r"</?small>", "", t)                   # the page number, not a note
            out.append(t)
            nxt = lines[i + 1] if i + 1 < len(lines) else None
            ends = re.search(r"[.:!?][\"”]?(</\w+>)*$", t)          # a paragraph's last line ends a sentence
            short = l["left"] > margin + (14 if ends else 110)
            if nxt is not None and (l["head"] or short or (ends and nxt["y"] - l["y"] > pitch * 1.45)):
                out.append("")
    return "\n".join(out) + "\n"


def main() -> int:
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    pdf, first, last, out = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
    t = extract(pdf, first, last)
    out.write_text(t, encoding="utf-8")
    print(f"{out}: pages {first}-{last}, {len(re.findall('[א-ת]+', t))} Hebrew words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
