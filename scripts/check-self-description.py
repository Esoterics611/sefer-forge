#!/usr/bin/env python3
"""Find the lines where a printed document describes itself (prompts/no-self-description.md).

A document says things; it does not say what it is, how it was made, or how well it meets the request
it was made for ("כל אחד מבואר מתחילתו ועד סופו, ולשון המאמרים בתוכו": Ronnie, 2026-12-15, "a normal
person would never explain the deliverable to match the original prompt"). The known forms are in
prompts/self-description.yaml; the words of the texts (quotations, `>` blocks, he= attributes, the bold
text of a woven ביאור) are taken out before matching.

Usage:
    python scripts/check-self-description.py [file.md | file.yaml | file.pdf ...]

With no file: every handout, ביאור, קיצור and reading selection under discourses/. Exit 1 on a find.
scripts/proof-pdf.py runs scan_pdf() on every PDF; .claude/hooks/check-self-description.py runs
scan_file() after an edit of a document's source.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FORMS = ROOT / "prompts" / "self-description.yaml"

NIQQUD = re.compile(r"[֑-ׇ]")
QUOTED = re.compile(r"“[^”]*”|„[^“”]*[“”]|«[^»]*»")
ATTRS = re.compile(r"\{[^{}]*\}")
BOLD = re.compile(r"\*\*[^*]+\*\*")
# Keys whose values are the words of a text (anchors, quotations) or notes that do not print.
UNPRINTED = {"from", "to", "start", "end", "at", "after", "join", "quote", "lead", "words", "match",
             "translation_of", "why", "request", "base", "source", "sources", "address", "ref", "file",
             "pdf", "css", "lang", "size", "pages", "fold", "glossary", "slug"}
KEY = re.compile(r"^\s*(?:-\s+)?([A-Za-z_][\w-]*)\s*:\s*(.*)$")
NOT_DOCS = ("notes", "review", "student-read", "handoff", "comparison", "lean-decisions", "proof")


def load_forms() -> tuple[list[tuple[re.Pattern, str]], list[re.Pattern]]:
    data = yaml.safe_load(FORMS.read_text(encoding="utf-8"))
    forms = [(re.compile(p), p) for p in data.get("he") or []]
    forms += [(re.compile(p, re.IGNORECASE), p) for p in data.get("en") or []]
    allow = [re.compile(p, re.IGNORECASE) for p in data.get("allow") or []]
    return forms, allow


_FORMS = None


def find(text: str) -> list[str]:
    """The self-describing phrases in one stretch of a document's own words, each with its context."""
    global _FORMS
    if _FORMS is None:
        _FORMS = load_forms()
    forms, allow = _FORMS
    text = NIQQUD.sub("", text)
    text = QUOTED.sub(" … ", text)
    text = re.sub(r"\s+", " ", text)
    spans = []
    for rx, _ in forms:
        for m in rx.finditer(text):
            if not any(al.search(text[max(0, m.start() - 25):m.end() + 25]) for al in allow):
                spans.append([m.start(), m.end()])
    merged: list[list[int]] = []
    for s, e in sorted(spans):            # one find per place, however many forms meet there
        if merged and s <= merged[-1][1] + 40:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    finds = []
    for s, e in merged:
        a, b = max(0, s - 45), min(len(text), e + 45)
        finds.append(("…" if a else "") + text[a:b].strip() + ("…" if b < len(text) else ""))
    return finds


def own_words(line: str, bold_is_text: bool) -> str:
    line = ATTRS.sub("", line)
    if bold_is_text:
        line = BOLD.sub(" … ", line)
    return line


def scan_md(path: Path) -> list[tuple[int, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    bold_is_text = path.name.endswith(".src.md")     # in a woven ביאור the text itself is set bold
    out, in_front, in_comment, in_code = [], False, False, False
    for n, line in enumerate(lines, 1):
        s = line.strip()
        if n == 1 and s == "---":
            in_front = True
            continue
        if in_front:
            if s in ("---", "..."):
                in_front = False
                continue
            if s.startswith("#"):
                continue
            m = KEY.match(line)
            if m and m.group(1) in UNPRINTED:
                continue
            text = m.group(2) if m else s
        else:
            if s.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if in_comment:
                if "-->" in s:
                    in_comment = False
                continue
            if s.startswith("<!--"):
                in_comment = "-->" not in s
                continue
            if s.startswith((">", "@")):
                continue
            text = re.sub(r"<!--.*?-->", "", line)
        for f in find(own_words(text, bold_is_text)):
            out.append((n, f))
    return out


def scan_yaml(path: Path) -> list[tuple[int, str]]:
    out = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        m = KEY.match(line)
        if m and m.group(1) in UNPRINTED:
            continue
        for f in find(own_words(m.group(2) if m else s, False)):
            out.append((n, f))
    return out


def scan_pdf(path: Path) -> list[tuple[int, str]]:
    import pymupdf
    out = []
    with pymupdf.open(path) as doc:
        for pno, page in enumerate(doc, 1):
            text = page.get_text("text")
            text = re.sub(r"(\w)[-\u2010\u00ad]\n(\w)", r"\1\2", text)   # a word broken at the line's end
            for f in find(text.replace("\n", " ")):
                out.append((pno, f))
    return out


def scan_file(path: Path) -> list[tuple[int, str]]:
    suf = path.suffix.lower()
    return scan_pdf(path) if suf == ".pdf" else scan_yaml(path) if suf in (".yaml", ".yml") else scan_md(path)


def is_document(path: Path) -> bool:
    """A document's source: a handout, a ביאור, a קיצור or a reading selection (not its notes)."""
    p = path.as_posix().lower()
    if any(f"/{w}" in p for w in NOT_DOCS) or "-notes." in p or "/notes/" in p:
        return False
    return bool(re.search(r"discourses/[^/]+/(handouts/[^/]+\.md|biur[^/]*/[^/]+\.src\.md|"
                          r"kitzur/[^/]+\.md|selections/[^/]+\.ya?ml)$", p))


def documents() -> list[Path]:
    return sorted(p for p in (ROOT / "discourses").rglob("*")
                  if p.is_file() and is_document(p.relative_to(ROOT)))


def main(argv: list[str]) -> int:
    files = [Path(a) for a in argv] or documents()
    total = 0
    for f in files:
        finds = scan_file(f)
        where = "p." if f.suffix.lower() == ".pdf" else ""
        for n, ctx in finds:
            shown = f.relative_to(ROOT) if f.resolve().is_relative_to(ROOT) and f.is_absolute() else f
            print(f"{shown}:{where}{n}: {ctx}")
        total += len(finds)
    print(f"{total} line(s) where a document describes itself, in {len(files)} file(s)"
          + ("" if not total else " — prompts/no-self-description.md"))
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
