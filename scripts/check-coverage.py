#!/usr/bin/env python3
"""A printed volume of a work against the work itself: every word of the source, in its order, once; what the page has
beyond it are exactly the additions of `completions:`, and what it lacks are exactly the words they replace.
Reads the built HTML, apart from the build's own bookkeeping.

    python scripts/check-coverage.py discourses/009-chochmat-hatzeruf/chayei-haolam-haba
    python scripts/check-coverage.py discourses/011-sodot-hamoreh/volume-1 --chapter 01     # one secret, letter by letter
"""
import difflib
import html
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coursebook  # noqa: E402
import sourcelib as S  # noqa: E402

BOOK = Path(sys.argv[1])
if "lang: en" in (BOOK / "book.yaml").read_text(encoding="utf-8"):      # an English edition: every piece of its Hebrew twin, in its place
    import subprocess
    sys.exit(subprocess.run([sys.executable, str(Path(__file__).with_name("build-course-en.py")), "--book", str(BOOK), "--check",
                             *(sys.argv[sys.argv.index("--chapter"):][:2] if "--chapter" in sys.argv else [])]).returncode)
book = coursebook.load(BOOK)
if book.get("also"):                                   # a volume of two works, chapter by chapter (discourse 011)
    WORKS = {"nefesh": "chayei-hanefesh-pdf", "sitrei": "sitrei-torah-pdf"}
    n = sys.argv[sys.argv.index("--chapter") + 1] if "--chapter" in sys.argv else None
    page = (Path("output/course/html") / f"{book['name']}{'-' + n if n else ''}.html").read_text(encoding="utf-8")
    letters = lambda s: re.sub(r"[^א-ת]", "", unicodedata.normalize("NFKD", s))      # noqa: E731
    paras = lambda cls: [html.unescape(re.sub(r'(?s)<p class="work">.*?</p>|<span class="pn">.*?</span>|<[^>]+>', " ", x))                      # noqa: E731
                         for d in re.findall(rf'<div (?:data-work="\w+" )?class="{cls}[^"]*"(?: data-work="\w+")?>(.*?)</div>', page, re.S)
                         for x in re.findall(r"<(?:p|td)\b[^>]*>(.*?)</(?:p|td)>", d, re.S)]      # a chart of the text: its cells
    cells = lambda t: list(zip(*[iter(re.split(r"\s+[|/]\s+", t))] * 2))                                         # noqa: E731
    for how in (book.get("charts") or {}).values():    # a list set in the order of its numbers: read back in the edition's order
        if how.get("sort"):
            for t in re.findall(r'<table class="[^"]*\blist\b[^>]*>.*?</table>', page, re.S):
                have = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", t, re.S)]
                have = [c for c in have if c]
                if sorted(zip(have[::2], have[1::2])) == sorted(cells(how["all"])):
                    page = page.replace(t, "<table>" + "".join(f"<td>{c}</td>" for p in cells(how["all"]) for c in p) + "</table>")
    pieces = paras("nusach")
    got, want, at = letters(" ".join(pieces)), "", 0
    files = [f for part in book["parts"] if part.get("numbered", True) for f in part["files"]]
    first = [0] if any((BOOK / f).exists() for p in book["parts"] if not p.get("numbered", True) for f in p["files"]) else []
    opening, after = book.get("opening_sections", [1, 2]), book.get("sections_after", 2)      # secret k is section k + `sections_after`
    if book.get("woven"):                              # the two works woven: each read by itself, what was passed over in its place
        ok = True
        for key in (book["main"], *book["also"]):
            blocks = re.findall(rf'<div (?:data-work="{key}" class="(nusach|passed)|class="(nusach|passed)[^"]*" data-work="{key}")[^>]*>(.*?)</div>', page, re.S)
            clean = lambda x: html.unescape(re.sub(r'(?s)<p class="work">.*?</p>|<[^>]+>', " ", x))                        # noqa: E731
            have = letters(" ".join(clean(x) for _, _, x in blocks))
            over = [re.sub(r"\s+", " ", clean(x)).strip() for a, b, x in blocks if "passed" in (a, b)]
            secs = (list(range(1, book["sections"] + 1)) if book.get("sections") else [int(n) + after] if n and int(n) else opening if n else         # the whole volume: its opening and its secrets
                    (opening if first else []) + [i + after for i, f in enumerate(files, 1) if (BOOK / f).exists()])
            t = letters(re.sub(r"⟦\w+:", " ", " ".join(x for j in secs for a, x in S.under(WORKS[key], str(j)) if f"{key} {a}" not in (book.get("twice") or {}))))
            i = next((i for i, (x, y) in enumerate(zip(t, have)) if x != y), min(len(t), len(have)))
            ok &= have == t
            print(f"{key} {secs if len(secs) < 4 else f'{secs[0]}-{secs[-1]}'}: {len(t)} letters,", "each once, in order" if have == t else f"DIFFER at letter {i}: {t[i:][:40]} | {have[i:][:40]}",
                  f"· passed over {sum(len(letters(x)) for x in over)} letters in {len(over)} places")
            if "--passed" in sys.argv:
                print("\n".join(f"    {x}" for x in over))
        long = [f"{len(x.split())}: {' '.join(x.split()[:3])}" for x in pieces + paras("src") if len(x.split()) > 60]
        print(f"pieces over 60 words: {len(long)}", *long)
        sys.exit(0 if ok and not long else 1)
    for k in [int(n)] if n else first + [i for i, f in enumerate(files, 1) if (BOOK / f).exists()]:
        for key in (book["main"], *book["also"]):      # the same section in both works; 0 is the opening
            t = letters(re.sub(r"⟦\w+:", " ", " ".join(x for j in ([k + after] if k else opening) for a, x in S.under(WORKS[key], str(j))
                                                                if f"{key} {a}" not in (book.get("twice") or {}))))      # printed twice in the edition
            i = next((i for i, (x, y) in enumerate(zip(t, got[at:])) if x != y), None)
            print(f"{key} {k + after if k else opening[-1]}: {len(t)} letters,", "each once, in order" if got[at:at + len(t)] == t else f"DIFFER at letter {i}: {t[i or 0:][:40]}")
            want, at = want + t, at + len(t)
    over = [f"{len(x.split())}: {' '.join(x.split()[:3])}" for x in pieces + paras("src") if len(x.split()) > 60]
    print(f"pieces over 60 words: {len(over)}", *over)
    sys.exit(0 if got == want and not over else 1)
if book["main"] == "nefesh":                           # חיי הנפש alone (discourse 012): section by section, letter by letter
    n = sys.argv[sys.argv.index("--chapter") + 1] if "--chapter" in sys.argv else None
    page = (Path("output/course/html") / f"{book['name']}{f'-{int(n):02}' if n else ''}.html").read_text(encoding="utf-8")
    letters = lambda s: re.sub(r"[^א-ת]", "", unicodedata.normalize("NFKD", s))      # noqa: E731
    pieces = [html.unescape(re.sub(r'(?s)<span class="pn">.*?</span>|<[^>]+>', " ", x))
              for d in re.findall(r'<div class="nusach[^"]*">(.*?)</div>', page, re.S) for x in re.findall(r"<(?:p|td)\b[^>]*>(.*?)</(?:p|td)>", d, re.S)]
    files = [int(Path(f).name[:2]) for part in book["parts"] for f in part["files"] if (BOOK / f).exists()]
    got, want = letters(" ".join(pieces)), ""
    for k in [int(n)] if n else files:
        want += letters(re.sub(r"⟦\w+:", " ", " ".join(x for a, x in S.under("chayei-hanefesh-pdf", str(k)) if f"nefesh {a}" not in (book.get("twice") or {}))))
    i = next((i for i, (x, y) in enumerate(zip(want, got)) if x != y), min(len(want), len(got)))
    print(f"{len([n] if n else files)} section(s), {len(want)} letters,", "each once, in order" if got == want else f"DIFFER at letter {i}: {want[i:][:40]} | {got[i:][:40]}")
    long = [f"{len(x.split())}: {' '.join(x.split()[:3])}" for x in pieces if len(x.split()) > 60]
    print(f"pieces over 60 words: {len(long)}", *long)
    sys.exit(0 if got == want and not long else 1)
work = {"chayei": "chayei-haolam-haba"}.get(book["main"], book["main"])
# (a word the typed copy splits before its last letter, "בגלגוליה ם", is one word)
W = lambda s: re.findall(r"[א-ת]+", re.sub(r"(?<=[א-ת]{3}) ([םןץףך])(?![א-ת\"'])", r"\1", re.sub(r"[\"״'׳\u0591-\u05c7]", "", s)))
page = (Path("output/course/html") / f"{book['name']}.html").read_text(encoding="utf-8")
page = re.sub(r'<div class="chart[^>"]*rows[^>]*>(.*?)</div>\s*</div>',  # a chart in lines: its cells are words of the text
              lambda m: "<p>" + re.sub(r"</div>|<div[^>]*>", " ", m[1]).replace("</span>", "</span> ") + "</p>", page, flags=re.S)
got: dict[str, list[str]] = {}
order, now = [], None
for d in re.findall(r'<div class="nusach[^"]*">(.*?)</div>', page, re.S):
    for x in re.split(r'(<span class="pn">.*?</span>)', d, flags=re.S):
        m = re.match(r'<span class="pn">(.*?)</span>', x)
        if m:
            if m[1] != "…":
                now = f"1.{m[1]}"
                order.append(now)
            continue
        x = re.sub(r"</?(?:b|span|i|em|strong)[^>]*>", "", x)
        words = W(html.unescape(re.sub(r"<[^>]+>", " ", x)))
        if words:
            got.setdefault(now, []).extend(words)
comp = {}
if book.get("completions"):
    for e in yaml.safe_load((BOOK / book["completions"]).read_text(encoding="utf-8"))["completions"]:
        comp.setdefault(str(e["at"]), []).append((Counter(W(e.get("instead", ""))), Counter(W(e.get("add", "")))))
if book.get("nusach"):                                 # the text the volume prints, in place of the library's copy
    NUSACH = dict(re.findall(r"^\[([\d.]+)\] (.+)$", (BOOK / book["nusach"]).read_text(encoding="utf-8"), re.M))
    S.text = lambda w, k: re.sub(r"⟦\w+:|⟧", " ", NUSACH[k])
keys = list(S.paragraphs(work))
bad = 0
want = [k for k in keys if W(S.text(work, k))]
if order != want:
    bad += 1
    print("  the paragraphs are not each once, in order:", [k for k in want if order.count(k) != 1][:10])
for k in keys:
    src, page_words = W(S.text(work, k)), got.get(k, [])
    net, want = Counter(), Counter()
    for op, a, b, c, e in difflib.SequenceMatcher(None, src, page_words, autojunk=False).get_opcodes():
        if op != "equal":
            net.subtract(Counter(src[a:b]))
            net.update(Counter(page_words[c:e]))
    for gone, add in comp.get(k, []):
        want.subtract(gone)
        want.update(add)
    diff = {w: net[w] - want[w] for w in set(net) | set(want) if net[w] != want[w]}
    if diff or (k not in comp and src != page_words):
        bad += 1
        print(f"  {k}: {diff or 'the words are not in their order'}")
src = [w for k in keys for w in W(S.text(work, k))]
got = [w for v in got.values() for w in v]
LONG = 60          # words: a piece of the text longer than this is a block the reader is lost in (Ronnie, 2026-12-23)
long = []
for d in re.findall(r'<div class="nusach">(.*?)</div>', page, re.S):
    for x in re.findall(r"<p[^>]*>(.*?)</p>", d, re.S):
        n = len(re.sub(r"<[^>]+>", " ", x).split())
        m = re.search(r'class="pn">(\d+)', x)
        now = m[1] if m else now
        if n > LONG:
            long.append(f"{now} ({n})")
print(f"pieces over {LONG} words: {len(long)}" + (": " + ", ".join(long) if long else ""))
bad += len(long)
print(f"{len(S.paragraphs(work))} paragraphs, {len(src)} words of the source, {len(got)} printed; {bad} paragraph(s) differ "
      "from the source with its completions")
sys.exit(1 if bad else 0)
