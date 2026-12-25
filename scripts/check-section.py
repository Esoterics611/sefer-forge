#!/usr/bin/env python3
"""Check a chapter of a volume built by scripts/build-course-he.py, as each section is written.

    python scripts/check-section.py <chapter.md> [...]

- every quotation with an address stands at it (“…” {{chayei 1.24}}, > … {{sulam 5.4}}), and every @ text line is right;
- every "…" of three words or more, without an address, stands in the volume's own work (book.yaml `main:`): words
  given as the book's must be the book's;
- a sentence that leans on a source, a language, a year or on what "is known", and gives no address, is handed back:
  it was written from memory or its address is missing;
- every reckoning holds (scripts/check-reckonings.py).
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


def check(path: Path) -> list[str]:
    book = yaml.safe_load((path.parent / "book.yaml").read_text(encoding="utf-8"))
    if book.get("lang") == "en":                       # an English edition: against its Hebrew twin
        return module("build-course-en").check(path)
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
    out = list(dict.fromkeys(b.PROBLEMS))
    if book.get("main"):
        work = b.WORKS[book["main"]]
        whole = " ".join(b.S.text(w, k) for w in [work] + [b.WORKS[x] for x in book.get("also", [])] for k in b.S.paragraphs(w))
        text = re.sub(r"“[^”]*”|^>.*$|\{\{[^}]*\}\}|<!--.*?-->|⟨[^⟩]*⟩", " ", path.read_text(encoding="utf-8"), flags=re.M | re.S)
        if book.get("by_file"):                        # discourse 012: ״…״ is a quotation too; a verse with its place is looked up there
            sys.path.insert(0, str(ROOT / "scripts"))
            import tanakh
            text = re.sub(r"(?m)^@.*$", " ", text.replace("״", '"'))
            out += [f"{path.name}: {x}" for ln in text.splitlines() for x in tanakh.wrong_places(ln)]
            text = re.sub(r'"[^"]*"\s*\([^()]*[א-ת], [א-ת][^()]*\)', " ", text)
        # gershayim stand inside a word; a quotation's marks stand at its edges
        for q in re.findall(r'(?<![א-ת])"([^"\n]*(?:(?<=[א-ת])"(?=[א-ת])[^"\n]*)*)"(?![א-ת])', text):
            for piece in re.split(r"…|\.\.\.", q):
                if len(b.S.letters(piece)[0].split()) >= 3 and b.S.locate(whole, piece) is None:
                    out.append(f"{path.name}: not in the work: \"{piece.strip()[:70]}\"")
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith((">", "@", "|", "#")):
            continue
        for sent in re.split(r"(?<=[.:;])\s", line):
            if LEANS.search(sent) and "{{" not in sent and not re.search(r"פסק(?:ה|אות) \d", sent):
                out.append(f"{path.name}: leans on something with no address: {sent.strip()[:90]}")
    return out + r.check(path, None)[2]


if __name__ == "__main__":
    bad = [x for a in sys.argv[1:] for x in check(Path(a).resolve())]
    print("\n".join(bad) or "every quotation and reckoning holds")
    sys.exit(1 if bad else 0)
