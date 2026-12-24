#!/usr/bin/env python3
"""Where a work quotes the Rambam's Guide: every run of words it shares with Ibn Tibbon's text.

    python scripts/guide-quotes.py sitrei-torah-pdf [section]      # e.g. 3 = part I, secret 1
    python scripts/guide-quotes.py chayei-hanefesh-pdf 3 --min 5

Each line: the work's paragraph, the Guide's address, how many words, and the words as the Guide has them.
A run may skip one word that differs in the work's copy (shown by its length only). Verses both quote are
marked (verse) when the run is all inside quotation marks in the Guide. Used to set the Rambam's own words
beside the teaching that speaks of them (discourse 011).
"""
from __future__ import annotations

import re
import sys

import sourcelib as L

FINAL = str.maketrans("ךםןףץ", "כמנפצ")
WORD = re.compile(r"[א-ת][א-ת\"'׳״]*")


def words(t: str):
    t = L.NIQQUD.sub("", L.clean(t))
    return t, [(re.sub(r"[^א-ת]", "", m[0]).translate(FINAL), m.start(), m.end()) for m in WORD.finditer(t)]


def runs(work: str, section: str, least: int):
    n = 4
    index: dict = {}
    guide = {}
    for a, raw in L.paragraphs("moreh-nevuchim").items():
        t, w = words(raw)
        guide[a] = (t, w)
        for i in range(len(w) - n + 1):
            index.setdefault(tuple(x[0] for x in w[i:i + n]), []).append((a, i))
    for a, t in L.under(work, section) if section else [(a, L.clean(t)) for a, t in L.paragraphs(work).items()]:
        _, w = words(t)
        best = {}
        i = 0
        while i <= len(w) - n:
            top = None
            for ga, gi in index.get(tuple(x[0] for x in w[i:i + n]), []):
                gw = guide[ga][1]
                j, k, same, miss = i, gi, 0, 0
                while j < len(w) and k < len(gw):
                    if w[j][0] == gw[k][0] or (len(w[j][0]) > 3 and w[j][0][:3] == gw[k][0][:3]):
                        same += 1
                        end = (j, k)
                        miss = 0
                    else:
                        miss += 1
                        if miss > 1:
                            break
                    j, k = j + 1, k + 1
                if top is None or same > top[0]:
                    top = (same, ga, gi, end)
            if top and top[0] >= least:
                same, ga, gi, (j, k) = top
                gt, gw = guide[ga]
                s = gt[gw[gi][1]:gw[k][2]]
                yield a, ga, same, s
                i = j + 1
            else:
                i += 1


def main() -> int:
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    least = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 6
    args = [x for x in args if x != str(least) or "--min" not in sys.argv]
    if not args:
        sys.exit(__doc__)
    for a, ga, n, s in runs(args[0], args[1] if len(args) > 1 else "", least):
        print(f"[{a}] ← {ga} ({n}) {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
