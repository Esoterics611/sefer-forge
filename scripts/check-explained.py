#!/usr/bin/env python3
"""The explanation of a hard text, held to its words (Ronnie, 2026-12-30: "you need to explain the wording in the original ... stick
to the literal meaning"; "your words are only to elaborate or explain, make sure you are not repeating the previous sentence but
explaining it").

    python scripts/check-explained.py <chapter.md> [--all]
    python scripts/check-explained.py --sheet <chapter.md>                   # text and explanation side by side, for the critic who did not write it
    python scripts/check-explained.py --proofs <work>/notes/milim-01.md      # the words each meaning rests on, looked up at their address

A chapter whose explanation stands in `::: {.biur}` blocks under the text (scripts/build-course-he.py). In a block the words explained
are bold, taken from the text, and what follows them is their meaning:

    @nefesh 3.3 עד: ומהם תכירהו

    ::: {.biur}
    **מחוץ**: העומד מולך. **מקריו**: מה שקורה בו ואינו הוא עצמו.
    :::

Refused (exit 1; run by the guard hook through check-section.py):
- bold words that do not stand in the text above the block, letter by letter (since the block before it, or in its section);
- a gloss of three content words or more, with no source, half of whose words already stand in the text it explains: it repeats;
- a piece of the text with nothing of it explained: no block under it before the next heading, or a block it shares with another
  piece in which none of its own words are opened (`<!-- plain -->` under it says it was decided).
Listed with --all: every gloss, and how much of the text's words the explanation takes up.
It cannot judge a repetition in other words: that is the reading (the passes, in the work's notes).
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def module(name: str):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


R = module("check-restatement")
letters = lambda s: re.sub("[^א-ת]", "", s)      # noqa: E731


def pieces(path: Path) -> list[tuple[str, str]]:
    """[(kind, text)]: head, text (the Rambam's or the work's own words, as printed), biur, plain, in the chapter's order."""
    import contextlib
    import io
    import yaml
    from lxml import html as H
    b = module("build-course-he")
    book = yaml.safe_load((path.parent / "book.yaml").read_text(encoding="utf-8"))
    b.MAIN[0], b.WOVEN[0] = book.get("main"), bool(book.get("woven"))
    b.UNPOINTED[0] = book.get("points") == "drop"
    b.load_rows(book)
    with contextlib.redirect_stderr(io.StringIO()):
        doc = b.chapter_html(path, 1, book.get("label"))[1]
    out: list[tuple[str, str]] = []

    def walk(e):
        cl = (e.get("class") or "").split() if isinstance(e.tag, str) else []
        if not isinstance(e.tag, str):
            if "plain" in (e.text or ""):
                out.append(("plain", ""))
            return
        if "passed" in cl:
            return
        if e.tag in ("h1", "h2", "h3"):
            out.append(("head", e.text_content().strip()))
        elif "src" in cl or "nusach" in cl:
            for x in e.xpath('.//*[@class="cite" or @class="work"]'):
                x.text = ""
            ps = [t for t in (" ".join(p.text_content().split()) for p in e.iter("p")) if letters(t)]
            out.extend(("text", t) for t in ps or [" ".join(e.text_content().split())])      # two passages running on print as one block: each paragraph is asked about
        elif "biur" in cl:
            for p in (y for x in e.iter("p", "li") for y in (x.xpath('./span[@class="mila"]') or [x])):      # glosses run on in one paragraph, a span each
                s = "".join(f"**{x.text_content()}**{x.tail or ''}" if x.tag in ("strong", "b") else x.text_content() + (x.tail or "") for x in p)
                out.append(("biur", " ".join(((p.text or "") + s).split())))
            out.append(("end", ""))
        else:
            for x in e:
                walk(x)
    walk(H.fromstring(f"<div>{doc}</div>"))
    return out


def check(path: Path, show: bool = False) -> list[str]:
    bad, rows = [], []
    above, section, bare, taken, said = "", "", [], 0, 0
    closed = True
    bolds: list[str] = []
    for kind, t in pieces(path):
        if kind == "head":
            bad += [f"no explanation under: {x[:70]}…" for x in bare]
            above, section, bare, closed = "", "", [], True
        elif kind == "text":
            if closed:
                above, closed = "", False
            above, section = above + " " + t, section + " " + t
            said += len(R.words(t))
            bare.append(t)
        elif kind == "plain":
            bare = []
        elif kind == "end":                            # pieces that share a block: each of them must have something opened in it
            bad += [f"nothing in it is explained: {x[:70]}…" for x in bare if not any(b in letters(x) for b in bolds)]
            bare, bolds, closed = [], [], True
        elif kind == "biur":
            bolds += [letters(y) for x in re.findall(r"\*\*(.+?)\*\*", t) for y in x.split("…") if letters(y)]
            pool = set().union(*[R.stem(w) for w in R.words(above)] or [set()])
            for bold, gloss in re.findall(r"\*\*(.+?)\*\*([^*]*)", t):
                n = len(R.words(bold))
                taken += n
                if any(letters(x) not in letters(section) for x in bold.split("…")):
                    bad.append(f"bold, and not in the text above it: {bold}")
                own = re.sub(r"“[^”]*”[^“]*?(?=[.;:]|$)|\"[^\"]{12,}\"", " ", gloss)
                cw = R.content(R.words(own))
                share = sum(1 for w in cw if R.stem(w) & pool) / len(cw) if cw else 0
                if len(cw) >= 3 and share >= 0.5:
                    bad.append(f"repeats the text ({share:.0%} of its words stand in it): {bold} → {gloss.strip(' :.')[:90]}")
                rows.append(f"  {share:4.0%}  {bold} → {gloss.strip(' :.')[:110]}")
    bad += [f"no explanation under: {x[:70]}…" for x in bare]
    if show:
        print("\n".join(rows))
        print(f"{len(rows)} wordings explained; {taken} of the text's {said} words taken up ({taken / max(said, 1):.0%})")
    return [f"{path.name}: {x}" for x in bad]


def proofs(path: Path) -> list[str]:
    """The words a work's notes/milim-NN.md rests its meanings on, each looked up at its address."""
    b, bad, n = module("build-course-he"), [], 0
    b.MAIN[0] = "nefesh"
    bare = lambda t: letters(re.sub("[\u0591-\u05c7]", "", b.S.clean(t)))      # noqa: E731
    for words, key, at in re.findall(r"“([^”]+)”\s*\{\{(\w+) (L?[\d.]+)\}\}", path.read_text(encoding="utf-8")):
        n += 1
        name = b.BAVLI_NAMES.get(key, key.capitalize()) + "." if key in b.BAVLI else ""
        try:
            there = "".join(bare(b.S.text(b.WORKS[key], x)) for x in b.addresses(b.WORKS[key], name + at, None))
        except KeyError:
            bad.append(f"no such place: {key} {at}")
            continue
        if letters(words) not in there:
            bad.append(f"not at {key} {at}: {words[:80]}")
    print(f"{n} proofs looked up, {len(bad)} not found")
    return bad


def sheet(path: Path) -> str:
    """The chapter for its critic: each piece of the text, and under it every wording with what was said of it."""
    out, n = [], 0
    for kind, t in pieces(path):
        if kind == "head":
            out.append(f"\n## {t}")
        elif kind == "text":
            n += 1
            out.append(f"\n[{n}] {t}")
        elif kind == "biur":
            out.append(f"    - {t}")
    return "\n".join(out)


if __name__ == "__main__":
    if "--sheet" in sys.argv:
        print("\n".join(sheet(Path(a).resolve()) for a in sys.argv[1:] if not a.startswith("--")))
        sys.exit(0)
    if "--proofs" in sys.argv:
        out = [x for a in sys.argv[1:] if not a.startswith("--") for x in proofs(Path(a).resolve())]
        print("\n".join(out))
        sys.exit(1 if out else 0)
    out = [x for a in sys.argv[1:] if not a.startswith("--") for x in check(Path(a).resolve(), "--all" in sys.argv)]
    print("\n".join(out) or "every wording explained stands in the text, none repeats it, no piece is left bare")
    sys.exit(1 if out else 0)
