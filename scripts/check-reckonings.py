#!/usr/bin/env python3
"""Check every reckoning in a chapter: the phrases said to be equal, and the sums written out.

    - **818** = י"ב נשימות · ע"ב שמות · חותם השטן        every phrase between the dots is that number (plain
                                                         value, final letters as ordinary ones)
    ⟨5 × 216 = 1080⟩                                     every side of a sum is equal (× ÷ + − and parentheses)

    python scripts/check-reckonings.py <file.md> [...] [--text <work>]    # --text: also list the phrases whose
                                                         words do not stand together in the work (completions of
                                                         the file's book.yaml set in), to be looked at
Exits 1 on any line that does not hold. A phrase's part in parentheses is a remark, not counted.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import sourcelib as S  # noqa: E402

LINE = re.compile(r"^\s*(?:- |\| )?\*\*(\d+)\*\* = (.+?)\s*$", re.M)
SUM = re.compile(r"⟨([^⟩]*=[^⟩]*)⟩")


def value(s: str) -> int:
    return sum(S.VALUES.get(c, 0) for c in s)


def bare(s: str) -> str:
    return re.sub(r"\([^()]*\)", "", s)


def check(path: Path, corpus: str | None) -> tuple[int, int, list[str], list[str]]:
    t = path.read_text(encoding="utf-8")
    bad, far, phrases, sums = [], [], 0, 0
    for m in LINE.finditer(t):
        want = int(m.group(1))
        for ph in m.group(2).split(" · "):
            p = bare(ph).strip(" .,;:")
            phrases += 1
            if value(p) != want:
                bad.append(f"{path.name}: {p} is {value(p)}, not {want}")
            elif corpus is not None and re.sub(r"[^א-ת]", "", p) not in corpus:
                far.append(f"{path.name}: {want}: {p}")
    for m in SUM.finditer(t):
        sides = [x.strip() for x in m.group(1).split("=")]
        try:
            vals = [eval(re.sub(r"[^\d+\-*/(). ]", "", x.replace("×", "*").replace("÷", "/").replace("−", "-"))) for x in sides]
        except (SyntaxError, ZeroDivisionError):
            continue                                    # a side in words, or a dotted series
        if "…" in m.group(1):
            continue
        sums += 1
        if any(abs(v - vals[0]) > 1e-9 for v in vals):
            bad.append(f"{path.name}: ⟨{m.group(1)}⟩: {vals}")
    return phrases, sums, bad, far


def main(argv: list[str]) -> int:
    work = argv[argv.index("--text") + 1] if "--text" in argv else None
    files = [Path(a) for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--text")]
    corpus = None
    if work:
        spec = importlib.util.spec_from_file_location("course_he", ROOT / "scripts" / "build-course-he.py")
        b = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(b)
        comp = files[0].parent / "completions.yaml"
        b.load_completions(comp if comp.exists() else None)
        whole = files[0].parent / "nusach.txt"
        b.load_nusach(whole if whole.exists() else None, work)
        marks = files[0].parent / "pointing.txt"
        b.load_pointing(marks if marks.exists() else None, work)
        corpus = "".join(re.sub(r"[^א-ת]", "", bare(S.text(work, k))) for k in S.paragraphs(work))
    n = m = 0
    failed, distant = [], []
    for f in files:
        a, c, bad, far = check(f, corpus)
        n, m = n + a, m + c
        failed += bad
        distant += far
    for x in failed:
        print("ERROR " + x)
    for x in distant:
        print("  not found as written: " + x)
    print(f"{n} phrases and {m} sums checked, {len(failed)} wrong")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
