#!/usr/bin/env python3
"""A pamphlet's narration against the pamphlet, by another road than the script that made it: the pamphlet is stripped to its bare English words here, by itself, and the two are laid side by side.

    python scripts/check-word-for-word.py <narration.md> ...      # every place where they part, with the words on both sides

What may part them: the places the yaml's `as:` says in words (Hebrew letters, written sums), numbers said in words, the heads of tables. Anything else is a fault (2027-01-01: three sums lost under a picture).
"""
import difflib
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
words = lambda s: re.findall(r"[a-z0-9]+", s.lower().replace("’", "").replace("'", ""))      # noqa: E731


def pamphlet(path):
    t = path.read_text(encoding="utf-8")
    t = re.sub(r"<style>.*?</style>|<!--.*?-->", "", t, flags=re.S)
    t = "\n".join(x for x in t.split("\n") if not re.match(r"@|:::|!\[|# |\|[-|\s:]+$", x))
    t = re.sub(r"\]\{he=.*?\}", "]", t)
    t = re.sub(r"\{\{.*?\}\}", "", t)
    t = re.sub(r"\((?=[^()א-ת]*\d)[^()א-ת]*\)", " ", t)
    return words(re.sub(r"[א-ת]", " ", t))


def narration(path):
    t = path.read_text(encoding="utf-8").split("---", 2)[2]
    out = []
    for x in t.split("\n\n"):
        x = x.strip()
        if x and not x.startswith(("[picture", "[dark")):
            out.append(re.sub(r"^# |^[A-Z] [\d.]*: ", "", x))
    return words(" ".join(out))


for f in map(Path, sys.argv[1:]):
    y = yaml.safe_load(f.with_suffix(".yaml").read_text(encoding="utf-8"))
    a, b = pamphlet(ROOT / y["of"]), narration(f)
    known = [" ".join(words(re.sub(r"⟦[^⟧]*⟧", "", p[1]))) for p in y.get("as") or []] + [" ".join(words(re.sub(r"⟦[^⟧]*⟧", "", p))) for p in (y.get("tables") or {}).values()]
    n = 0
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        was, now = " ".join(a[i:j]), " ".join(b[k:l])
        around = " ".join(b[max(0, k - 3):l + 3])
        if was.isdigit() or any(now and now in q for q in known) or any(len(q.split()) > 3 and " ".join(q.split()[:3]) in around for q in known):
            continue
        n += 1
        print(f"  {f.stem}: … {' '.join(b[max(0, k - 5):k])} [{was or '-'} -> {now or '-'}] {' '.join(b[l:l + 4])} …")
    print(f"{f.name}: {len(a)} words in the pamphlet, {len(b)} said, {n} place(s) to look at")
