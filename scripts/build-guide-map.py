#!/usr/bin/env python3
"""The map of a commentary on the Guide: which chapters each of its secrets speaks of (discourse 011).

    python scripts/build-guide-map.py discourses/011-sodot-hamoreh [--check] [-v]

Reads <discourse>/map.yaml (Abulafia's own chapter numbers), checks every number against the words at the head
of the secret in the work itself (none added; -v shows what is read there and not in the map), converts part I to our numbering (above 26: +1),
and writes <discourse>/map.md: per secret, the chapters both books name, those only one names, each with its
opening words and length in the Guide, and the length of the teaching in each book.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

import sourcelib as L

WORKS = {"chayei": ("chayei-hanefesh-pdf", "חיי הנפש"), "sitrei": ("sitrei-torah-pdf", "סתרי תורה")}
PARTS = ("I", "II", "III")
HEB = dict(zip(PARTS, ("א", "ב", "ג")))
NUM = re.compile(r"(?<![א-ת\"'])ו?ו?([קרש]?[יכלמנסע]?\"?[א-ט]?)['\"]?(?=[\s,.:]|$)")


def ours(part: str, n: int) -> int:
    return n + 1 if part == "I" and n > 26 else n


def numbers(entry: dict) -> list[int]:
    return sorted(int(x) for v in entry.values() for x in re.findall(r"\d+", v))


def heb(n: int) -> str:
    out = ""
    for v, c in ((400, "ת"), (300, "ש"), (200, "ר"), (100, "ק"), (90, "צ"), (80, "פ"), (70, "ע"), (60, "ס"), (50, "נ"),
                 (40, "מ"), (30, "ל"), (20, "כ"), (10, "י"), (9, "ט"), (8, "ח"), (7, "ז"), (6, "ו"), (5, "ה"),
                 (4, "ד"), (3, "ג"), (2, "ב"), (1, "א")):
        while n >= v:
            out, n = out + c, n - v
    return out.replace("יה", "טו").replace("יו", "טז")


def head(work: str, section: int) -> str:
    """The secret's own list of chapters: from נודע to where the teaching begins."""
    t = " ".join(x for _, x in L.under(work, str(section))[:4])
    m = re.search(r"נודע(.*?)(?=עיקר סוד|עקר סוד|עניין צלם ודמות(?! נרמז)|דע כי פעמים|עניין (?:שיתוף|כסא|פקידה|התחלה|מלאך|פנים|חיי|כנפ|שם|דבור|ממשלת|בלבול"
                  r"|השבח|שפע|שמים|קריאת|סתרי|החמר|הרעות|תכליות)|ענין אבני|סוד מעשה|סוד מים|סוד גן|סוד מועד|סוד ידיעת|סוד עבודת"
                  r"|עיקר הנבואה|וממה שזכרתיו|$)", t)
    return m[1] if m else ""


def wrote(work: str, section: int) -> set[int]:
    t = re.sub(r"חלק [אבג]'|ח\"[אבג]|י\"ג פרקים|ב' פרקים|[דגחט]' (?:ה?פרקים)|ההקדמה י'|י\"ב פרקים", " ", head(work, section))
    t = re.sub(r"([א-ת])'?\"?([א-ת])?(?=[ ,.])", lambda m: m[0], t)
    out = set()
    for w in re.findall(r"[א-ת]+[\"'][א-ת]?'?|(?<=\s)[א-ת](?=[,.])", t):
        for cut in (0, 1):                       # וי"ב = and 12; ו' = 6
            v = w[cut:] if cut and w[0] == "ו" else w if not cut else ""
            c = re.sub(r"[^א-ת]", "", v)
            if c and len(c) <= 2:
                out.add(L.numeral(c))
    return out


def words(work: str, section: str) -> int:
    return sum(len(t.split()) for _, t in L.under(work, section))


def main() -> int:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    d = Path(sys.argv[1])
    data = yaml.safe_load((d / "map.yaml").read_text(encoding="utf-8"))
    errors, left, out = [], [], ["# ל\"ו הסודות ופרקי המורה שהם נודעים מהם", "",
                       "Generated from `map.yaml` by `scripts/build-guide-map.py`; do not edit. Chapters in our numbering; "
                       "**bold**: named in both books; ח: only in חיי הנפש; ס: only in סתרי תורה.", ""]
    for s in data["secrets"]:
        for k, (w, name) in WORKS.items():
            have = wrote(w, s["section"])
            for n in numbers(s[k]):
                if n not in have:
                    errors.append(f"{s['id']} {name}: {n} ({heb(n)}) is in the map and not in his list: {head(w, s['section'])[:160]}")
            for n in sorted(have - set(numbers(s[k]))):
                left.append(f"{s['id']} {name}: {n} ({heb(n)}) read in his list and not in the map")
        by = {k: {(p, int(n)) for p in PARTS for n in re.findall(r"\d+", s[k].get(p, ""))} for k in WORKS}
        grp = {k: {(p, g) for p in PARTS for g in data["groups"] if re.search(rf"(?<!\S){g}(?!\S)", s[k].get(p, ""))} for k in WORKS}
        out += [f"## {s['id'][0]}{chr(39)}, סוד {heb(int(s['id'][1:]))}: {s['title']}", "",
                f"חיי הנפש {s['section']} ({words('chayei-hanefesh-pdf', str(s['section']))} words) · "
                f"סתרי תורה {s['section']} ({words('sitrei-torah-pdf', str(s['section']))} words)", ""]
        for p, n in sorted(by["chayei"] | by["sitrei"], key=lambda x: (PARTS.index(x[0]), x[1])):
            both = (p, n) in by["chayei"] and (p, n) in by["sitrei"]
            a = f"Part {PARTS.index(p) + 1}.{ours(p, n)}"
            ps = L.under("moreh-nevuchim", a)
            if not ps:
                errors.append(f"{s['id']}: no chapter {a} in the Guide")
                continue
            mark = "" if both else " ח" if (p, n) in by["chayei"] else " ס"
            ref = f"{HEB[p]}, {heb(ours(p, n))}"
            out.append(f"- {'**' + ref + '**' if both else ref}{mark} · {' '.join(ps[0][1].split()[:9])} … ({words('moreh-nevuchim', a)} words)")
        for p, g in sorted(grp["chayei"] | grp["sitrei"]):
            who = "" if (p, g) in grp["chayei"] & grp["sitrei"] else " ח" if (p, g) in grp["chayei"] else " ס"
            out.append(f"- {HEB[p]}, {g}{who}")
        out.append("")
    if errors:
        print("\n".join(errors))
    if "-v" in sys.argv:                          # letters that are not chapters show here too (a premise, a count)
        print("\n".join(left))
    if "--check" not in sys.argv:
        (d / "map.md").write_text("\n".join(out), encoding="utf-8")
    print(f"{len(data['secrets'])} secrets, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
