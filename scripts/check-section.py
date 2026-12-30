#!/usr/bin/env python3
"""Check a chapter of a volume built by scripts/build-course-he.py, as each section is written.

    python scripts/check-section.py <chapter.md> [...]

- every quotation with an address stands at it (“…” {{chayei 1.24}}, > … {{sulam 5.4}}), and every @ text line is right;
- every "…" of three words or more stands at the address after it; without one, in the volume's own work (book.yaml `main:`) or
  in the library (the Guide, the Talmud's pages, the Tanakh); words of a book the library does not have, opened and read
  elsewhere, are listed in book.yaml `outside:` with where they were read;
- a sentence that leans on a source, a language, a year or on what "is known", and gives no address, is handed back:
  it was written from memory or its address is missing;
- every pointer leads to a place that is in the library ({{moreh 1.99.2}}: there is no such chapter);
- every reckoning holds (scripts/check-reckonings.py);
- where the explanation stands in `::: {.biur}` blocks: its bold words are the text's, no gloss repeats the text, and what is
  explained is not more than a reader needs (scripts/check-explained.py; a plain passage may stand with nothing under it).
Exits 1 on any of these. Run by the guard hook (.claude/hooks/guard.py) after each change of a chapter.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


LEANS = re.compile(r"כידוע|ידוע ש|מקובל ש|נהוג ל|חז\"ל|בגמרא|בתלמוד|במדרש|בזוהר|רמב\"[םן]|בלשון (?:יון|יוונית|לטינית|ערבית)|"
                   r"ביוונית|בלטינית|בערבית|בשנת \d|במאה ה|היסטורי|חוקרים|במחקר")


def module(name: str):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def dead_pointers(b, path: Path) -> list[str]:
    """The {{work address}} of a chapter that lead nowhere. (A planted {{moreh 1.99.2}} passed every check, 2026-12-26.)"""
    out = []
    for m in b.REF.finditer(path.read_text(encoding="utf-8")):
        key, first, last = m.groups()
        if first.startswith("L"):                      # a line of Gross's OCR
            continue
        if key not in b.WORKS:
            out.append(f"{path.name}: {m[0]}: no such work")
            continue
        if key in b.BAVLI:
            name = b.BAVLI_NAMES.get(key, key.capitalize()) + "."
            first, last = name + first, last and (name + last if "." in last else last)
        paras = b.S.paragraphs(b.WORKS[key])
        try:
            there = all(a in paras or any(k.startswith(a + ".") for k in paras) for a in b.addresses(b.WORKS[key], first, last))
        except ValueError:                             # one end of a range is not there
            there = False
        if not there:
            out.append(f"{path.name}: {m[0]}: there is no such place")
    return list(dict.fromkeys(out))


_LIBRARY: list[str] = []


def bare(b, s: str) -> str:
    return re.sub("[^א-ת]", "", re.sub(r"(?<![א-ת])ה['׳](?![א-ת])", "יהוה", b.S.clean(s)))


def library(b) -> str:
    """The letters of the texts a volume quotes beside its own work."""
    if not _LIBRARY:
        sys.path.insert(0, str(ROOT / "scripts"))
        import tanakh
        _LIBRARY.append("|".join([bare(b, t) for w in ("moreh-nevuchim", "bavli", "sitrei-torah-pdf") for t in b.S.paragraphs(w).values()]
                                 + [bare(b, v[-1]) for v in tanakh.verses()]))
    return _LIBRARY[0]


def misquoted(b, path: Path, whole: str, outside: list[str]) -> list[str]:
    """Words between "…" in the explanation that are not at the address after them, or, without one, in no text of the library."""
    text = path.read_text(encoding="utf-8").replace("״", '"')
    text = re.sub(r"<!--.*?-->|“[^”]*”|⟨[^⟩]*⟩", " ", text, flags=re.S)
    text = re.sub(r"(?m)^[>@][^\n]*$", " ", text)       # line by line: with re.S a `.` here ran to the end of the chapter, and all below the first `>` went unread (found 2026-12-26)
    text = re.sub("[\u0591-\u05c7]", "", text)          # points would split a word in the count below
    own, out = bare(b, whole) + "|" + bare(b, whole.replace('ב"ד', "בית דין")), []
    # gershayim stand inside a word; a quotation's marks stand at its edges
    for m in re.finditer(r'(?<![א-ת])"([^"\n]*(?:(?<=[א-ת])"(?=[א-ת])[^"\n]*)*)"(?![א-ת])(?:\s*\{\{(\w+) ([\d.]+)(?:-([\d.]+))?\}\})?', text):
        at = None
        if m[2] and m[2] in b.WORKS:
            name = b.BAVLI_NAMES.get(m[2], m[2].capitalize()) + "." if m[2] in b.BAVLI else ""
            with contextlib.suppress(ValueError, KeyError):   # a dead address is told by dead_pointers
                at = "".join(bare(b, b.S.text(b.WORKS[m[2]], a)) for a in b.addresses(b.WORKS[m[2]], name + m[3], m[4] and (name + m[4] if "." in m[4] else m[4])))
        for piece in re.split(r"…|\.\.\.", m[1]):
            q = bare(b, piece)
            if len(re.findall("[א-ת]+", piece)) < 3 or any(q in bare(b, x) for x in outside):
                continue
            if at is not None and q not in at:
                out.append(f'{path.name}: not at {m[2]} {m[3]}: "{piece.strip()[:70]}"')
            elif at is None and q not in own and q not in library(b):
                out.append(f'{path.name}: in no text of the library: "{piece.strip()[:70]}"')
    return out


def check(path: Path) -> list[str]:
    book = yaml.safe_load((path.parent / "book.yaml").read_text(encoding="utf-8"))
    if book.get("lang") == "en":                       # an English edition: against its Hebrew twin
        return module("build-course-en").check(path) + dead_pointers(module("build-course-he"), path)
    b, r = module("build-course-he"), module("check-reckonings")
    b.MAIN[0] = book.get("main")
    b.UNPOINTED[0] = book.get("points") == "drop"
    b.WOVEN[0] = bool(book.get("woven"))
    b.load_completions(path.parent / book["completions"] if book.get("completions") else None)
    b.load_nusach(path.parent / book["nusach"] if book.get("nusach") else None, b.WORKS[book["main"]] if book.get("main") else "")
    b.load_pointing(path.parent / book["pointing"] if book.get("pointing") else None, b.WORKS[book["main"]] if book.get("main") else "")
    b.load_rows(book)
    with contextlib.redirect_stderr(io.StringIO()):
        b.prepare(path)
    out = list(dict.fromkeys(b.PROBLEMS)) + dead_pointers(b, path)
    if book.get("main"):
        work = b.WORKS[book["main"]]
        whole = " ".join(b.S.text(w, k) for w in [work] + [b.WORKS[x] for x in book.get("also", [])] for k in b.S.paragraphs(w))
        out += misquoted(b, path, whole, list(book.get("outside") or {}))
        if book.get("by_file"):                        # discourse 012: a verse with its place is looked up there
            sys.path.insert(0, str(ROOT / "scripts"))
            import tanakh
            text = re.sub(r"(?m)^[>@][^\n]*$", " ", path.read_text(encoding="utf-8").replace("״", '"'))
            out += [f"{path.name}: {x}" for ln in text.splitlines() for x in tanakh.wrong_places(ln)]
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith((">", "@", "|", "#")):
            continue
        for sent in re.split(r"(?<=[.:;])\s", line):
            if LEANS.search(sent) and "{{" not in sent and not re.search(r"פסק(?:ה|אות) \d", sent):
                out.append(f"{path.name}: leans on something with no address: {sent.strip()[:90]}")
    if "::: {.biur}" in path.read_text(encoding="utf-8"):       # an explanation held to the text's words (Ronnie, 2026-12-30)
        out += module("check-explained").check(path)
    return out + r.check(path, None)[2]


if __name__ == "__main__":
    bad = [x for a in sys.argv[1:] for x in check(Path(a).resolve())]
    print("\n".join(bad) or "every quotation and reckoning holds")
    sys.exit(1 if bad else 0)
