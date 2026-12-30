#!/usr/bin/env python3
"""The desk for writing and reviewing an explanation: open a source, find words in the library, correct many places at once, compare two prints.

    python scripts/review-desk.py show moreh:1.7 crescas:2.30-20,27 nefesh:4        # passages: work:chapter, or work:chapter-first,last paragraph
    python scripts/review-desk.py find moreh,nefesh,bavli "כמאה עדים" [--ctx 90] [--max 8]    # a regular expression, points ignored; each hit with its address
    python scripts/review-desk.py find abulafia "כל ואינה חלק|הנפש כל"             # all his works at once (also: guide, rambam): the author on his own words, before any commentator
    python scripts/review-desk.py verse "גדול עוני"                                # where a verse stands, letters only
    python scripts/review-desk.py sum "בנים אתם" "מתנבאים"                          # the number of each
    python scripts/review-desk.py gloss <chapter.md> < edits.json                 # whole explanations replaced: [[bold words, which one, new paragraph or ""], ...]
    python scripts/review-desk.py swap <file> < edits.json                        # [[old, new], ...], each old text found exactly once, or nothing is written
    python scripts/review-desk.py compare <before.pdf> <after.pdf>                # which pages changed, in words and in lines

Works by the keys of scripts/build-course-he.py (moreh, nefesh, sitrei, efodi, crescas, shemtov, higayon, prakim, otzar, maf, or, chayei ...) and bavli.
Why it exists: a correction to 50 places by hand loses one; a search that finds nothing is only as good as the works it looked in. "כ' הוויות" was written down as
"not found" while he explains the words beside it in חיי העולם הבא: search also for the words next to the hard one (2026-12-30; docs/critical-review.md).
"""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import sourcelib as S  # noqa: E402

POINTS = re.compile("[\u0591-\u05c7]")
GUIDE = {"moreh", "efodi", "crescas", "shemtov"}           # their addresses open with "Part "
GROUPS = {"abulafia": "nefesh,sitrei,otzar,maf,or,chayei,tz", "guide": "moreh,efodi,shemtov,crescas", "rambam": "moreh,higayon,prakim"}      # `find abulafia "..."`: the author on his own words, first
VALUES = dict(zip("אבגדהוזחטיכלמנסעפצקרשתךםןףץ", [*range(1, 11), *range(20, 100, 10), 100, 200, 300, 400, 20, 40, 50, 80, 90]))


def works() -> dict[str, str]:
    spec = importlib.util.spec_from_file_location("b", ROOT / "scripts" / "build-course-he.py")
    b = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    return {**b.WORKS, "bavli": "bavli", "rashi": "rashi"}


def show(args: list[str]) -> None:
    w = works()
    for a in args:
        key, at = a.split(":", 1)
        at, _, span = at.partition("-")
        lo, hi = (int(x) for x in span.split(",")) if span else (0, 10 ** 6)
        pre, found = ("Part " if key in GUIDE else "") + at, False
        for p in S.paragraphs(w[key]):
            if p == pre or p.startswith(pre + "."):
                if not span or lo <= int(p.split(".")[-1]) <= hi:
                    found = True
                    print(f"[{key} {p}] {S.clean(S.text(w[key], p))}\n")
        if not found:
            print(f"nothing at {a}")


def find(args: list[str], ctx: int, most: int) -> None:
    w, rx = works(), re.compile(args[1])
    for key in ",".join(GROUPS.get(k, k) for k in args[0].split(",")).split(","):
        n = 0
        for p in S.paragraphs(w[key]):
            t = POINTS.sub("", S.clean(S.text(w[key], p)))
            for m in rx.finditer(t):
                n += 1
                if n <= most:
                    print(f"[{key} {p}] …{t[max(0, m.start() - ctx):m.start()]}【{m[0]}】{t[m.end():m.end() + ctx]}…")
        print(f"   {key}: {n} in all" if n else f"   {key}: none")


def verse(args: list[str]) -> None:
    import tanakh
    bare = lambda s: re.sub(" +", " ", re.sub("[^א-ת ]", "", POINTS.sub("", s.replace("־", " "))))      # noqa: E731
    vs = list(tanakh.verses())
    for a in args:
        hits = [v for v in vs if bare(a) in bare(v[-1])]
        print(f"{a}: " + ("; ".join(f"{v[0]} {v[1]}:{v[2]} {bare(v[-1])}" for v in hits[:4]) or "no such words"))


def gloss(path: Path) -> int:
    t, bad = path.read_text(encoding="utf-8"), 0
    for bold, n, new in json.load(sys.stdin):
        ms = list(re.finditer(r"(?m)^\*\*" + re.escape(bold) + r"\*\*:.*$", t))
        if len(ms) < n:
            print(f"not found ({len(ms)}): {bold}")
            bad = 1
            continue
        if n == 1 and len(ms) > 1:
            print(f"note: it stands {len(ms)} times, the first was taken: {bold}")
        t = t[:ms[n - 1].start()] + (new or "\0") + t[ms[n - 1].end():]
    t = re.sub(r"\n*\0\n*", "\n\n", t)
    t = re.sub(r"\n+(\n:::\n)", r"\1", t)
    t = re.sub(r"(::: \{\.biur\}\n)\n+", r"\1", t)
    if bad:
        print("nothing written")
        return 1
    path.write_text(re.sub(r"\n{3,}", "\n\n", t), encoding="utf-8")
    print("written")
    return 0


def swap(path: Path) -> int:
    t, bad = path.read_text(encoding="utf-8"), 0
    for old, new in json.load(sys.stdin):
        if t.count(old) != 1:
            print(f"found {t.count(old)} times: {old[:80]}")
            bad = 1
        t = t.replace(old, new)
    if bad:
        print("nothing written")
        return 1
    path.write_text(t, encoding="utf-8")
    print("written")
    return 0


def compare(a: str, b: str) -> None:
    pages = lambda f: subprocess.run(["pdftotext", "-layout", f, "-"], capture_output=True, text=True, check=True).stdout.split("\f")[:-1]      # noqa: E731
    words = lambda s: Counter(re.sub("[\\s\u200e\u200f\u202a-\u202e]", "", s))      # noqa: E731
    x, y = pages(a), pages(b)
    print(f"{len(x)} pages before, {len(y)} after")
    print("words differ on:", [i for i, (p, q) in enumerate(zip(x, y), 1) if words(p) != words(q)] or "no page")
    print("lines differ on:", [i for i, (p, q) in enumerate(zip(x, y), 1) if p != q] or "no page")


def main() -> int:
    a = sys.argv[1:]
    opt = {k: int(a[a.index(k) + 1]) for k in ("--ctx", "--max") if k in a}
    for k in opt:
        i = a.index(k)
        del a[i:i + 2]
    if len(a) < 2:
        print(__doc__)
        return 2
    match a[0]:
        case "show": show(a[1:])
        case "find": find(a[1:], opt.get("--ctx", 90), opt.get("--max", 8))
        case "verse": verse(a[1:])
        case "sum": print("\n".join(f"{sum(VALUES.get(c, 0) for c in x)} = {x}" for x in a[1:]))
        case "gloss": return gloss(Path(a[1]))
        case "swap": return swap(Path(a[1]))
        case "compare": compare(a[1], a[2])
        case _:
            print(__doc__)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
