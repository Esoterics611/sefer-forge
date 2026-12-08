#!/usr/bin/env python3
"""Print the Hebrew book of the course (discourse 009): one A4 PDF, right to left.

Ronnie, 2026-12-08: "a single PDF in Hebrew, spaced and formatted, that explains to me in detail, with
illustrations in Hebrew, and teaches the entire content and message of חיי העולם הבא, ספר הצירוף and סולם
העליה" (docs/name-course.md §1). The book is `course/he/book.yaml` (title, parts, the chapter files in
order); each chapter is markdown in Hebrew with these marks:

    > the source's words … {{sulam 5.2}}      a quotation from the library, set in a frame; the build
    “the source's words” {{tz 3.3}}           finds the words at that address (letters only, … between
                                              pieces) and fails if they are not there
    {{chayei 1.108}}                          a pointer to a place, rendered as a citation, not checked
    ⟨4 × 6 = 24⟩                              a reckoning, set left to right
    ::: {.key} / {.practice} / {.answers} / {.compute} / {.grid}   boxes
    ![caption](../figures/x.svg)              a figure drawn by scripts/name-figures.py

Works: sulam (סולם העליה), tz (ספר הצירוף), chayei (חיי העולם הבא, the typed copy, by paragraph), maf
(מפתח השמות), sy (ספר יצירה), pardes (פרדס רמונים), or (אור השכל), otzar (אוצר עדן גנוז), st (שערי צדק).
A citation prints the book's chapter and Gross's page where the library has them.

    python scripts/build-course-he.py [--check]     → output/course/009-chochmat-hatzeruf.pdf
    python scripts/build-course-he.py --part K       → output/course/009-chochmat-hatzeruf-partK.pdf (one part, a draft)
Layout: templates/course-he.css; proof: python scripts/proof-pdf.py <pdf> --profile course-he.
"""
from __future__ import annotations

import html
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import sourcelib as S  # noqa: E402

BOOK = ROOT / "discourses" / "009-chochmat-hatzeruf" / "course" / "he"
OUT = ROOT / "output" / "course"
NAME = "009-chochmat-hatzeruf"
_spec = importlib.util.spec_from_file_location("bcp", ROOT / "scripts" / "build-course-pdf.py")
BCP = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(BCP)

WORKS = {"sulam": "sulam-haaliyah", "tz": "sefer-hatzeruf-pdf", "chayei": "chayei-haolam-haba",
         "maf": "mafteach-hashemot-pdf", "sy": "sefer-yetzirah", "pardes": "pardes-rimonim",
         "or": "or-hasechel", "otzar": "otzar-eden-haganuz-pdf", "st": "shaarei-tzedek"}
TITLES = {"sulam": "סולם העליה", "tz": "ספר הצירוף", "chayei": "חיי העולם הבא", "maf": "מפתח השמות",
          "sy": "ספר יצירה", "pardes": "פרדס רמונים", "or": "אור השכל", "otzar": "אוצר עדן גנוז",
          "st": "שערי צדק"}
REF = re.compile(r"\{\{(\w+) ([\d.]+)(?:-([\d.]+))?\}\}")
PAGE = re.compile(r'<i data-overlay="Pages" data-value="([^"]*)"></i>')
QUOTE = re.compile(r"“([^”]+)”(\s*)(\{\{\w+ [\d.]+(?:-[\d.]+)?\}\})")


def heb(n: int, marks: bool = True) -> str:
    """A number as Hebrew letters, with geresh or gershayim (9 → ט', 15 → ט"ו, 21 → כ"א)."""
    ones, tens, hund = "אבגדהוזחט", "יכלמנסעפצ", "קרשת"
    s = ""
    while n >= 400:
        s, n = s + "ת", n - 400
    if n >= 100:
        s, n = s + hund[n // 100 - 1], n % 100
    if n in (15, 16):
        s, n = s + "ט" + ("ו" if n == 15 else "ז"), 0
    if n >= 10:
        s, n = s + tens[n // 10 - 1], n % 10
    if n:
        s += ones[n - 1]
    if not marks:
        return s
    return s + "'" if len(s) == 1 else s[:-1] + '"' + s[-1]


def addresses(work: str, a: str, b: str | None) -> list[str]:
    """The paragraph addresses from a to b (same chapter), or a alone."""
    if not b:
        return [a]
    keys = list(S.paragraphs(work))
    if "." not in b:                                   # 1.34-35
        b = a.rsplit(".", 1)[0] + "." + b
    return keys[keys.index(a):keys.index(b) + 1]


def page_of(work: str, addr: str, phrase: str = "") -> str | None:
    """Gross's page on which a paragraph (or the first words of a phrase in it) stands."""
    paras = S.paragraphs(work)
    keys = list(paras)
    last = None
    for k in keys[:keys.index(addr)]:
        for m in PAGE.finditer(paras[k]):
            last = m.group(1)
    raw = paras[addr]
    segs = PAGE.split(raw)                              # text, page, text, page, text ...
    if phrase:
        first = re.split(r"…|\.\.\.", phrase)[0]
        texts, pages, cur = [], [], last
        for i, s in enumerate(segs):
            if i % 2:
                cur = s
            else:
                texts.append(S.clean(s))
                pages.append(cur)
        for t, p in zip(texts, pages):
            if S.locate(t, first.split()[0] if first.split() else first) is not None and S.locate(t, first) is not None:
                return p
    m = PAGE.search(raw)
    return m.group(1) if m and raw.strip().startswith("<i data-overlay") else last


def cite(key: str, a: str, b: str | None, phrase: str = "") -> str:
    work, title = WORKS[key], TITLES[key]
    span = a + ("-" + b if b else "")
    if key == "sulam":
        ch = int(a.split(".")[0])
        where = "הקדמה" if ch == 1 else f"פרק {heb(ch - 1)}"
        p = page_of(work, a, phrase)
        return f"{title}, {where}" + (f", עמ' {p}" if p else "")
    if key in ("tz", "maf", "otzar", "st"):
        p = page_of(work, a, phrase)
        return f"{title}, עמ' {p}" if p else f"{title} {span}"
    if key == "chayei":
        n = a.split(".")[1] + ("-" + b.split(".")[-1] if b else "")
        return f"{title}, פסקה {n}"
    if key == "sy":
        c, m = a.split(".")[:2]
        return f"{title} {heb(int(c), False)}:{heb(int(m), False)}"
    if key == "pardes":
        g, c = a.split(".")[:2]
        return f"{title}, שער {heb(int(g))} פרק {heb(int(c))}"
    return f"{title} {span}"


PROBLEMS: list[str] = []


def check(key: str, a: str, b: str | None, quote: str, where: str) -> None:
    work = WORKS[key]
    try:
        text = " ".join(S.text(work, k) for k in addresses(work, a, b))
    except (KeyError, ValueError) as e:
        PROBLEMS.append(f"{where}: {key} {a}: {e}")
        return
    for piece in re.split(r"…|\.\.\.", quote):
        piece = re.sub(r"\[[^\]]*\]", " ", piece)            # [an insertion] is not the source's
        if len(S.letters(piece)[0].split()) < 1:
            continue
        if S.locate(text, piece) is None:
            PROBLEMS.append(f"{where}: not at {key} {a}{'-' + b if b else ''}: {piece.strip()[:80]}")


def prepare(md: Path) -> str:
    """The chapter's markdown with its quotations checked and its citations rendered."""
    text = md.read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    out, block = [], []

    def flush():
        if not block:
            return
        body = " ".join(l[1:].strip() for l in block)
        m = REF.search(body)
        if m and body.rstrip().endswith(m.group(0)):
            quote = body[:m.start()].strip()
            check(m.group(1), m.group(2), m.group(3), quote.strip("“”"), md.name)
            c = cite(m.group(1), m.group(2), m.group(3), quote.strip("“”"))
            out.append("::: {.src}\n" + REF.sub("", "\n".join(l[1:].lstrip() for l in block)).rstrip()
                       + f"\n\n[{c}]{{.cite}}\n:::\n")
        else:
            out.extend(block)
        block.clear()
    for line in text.split("\n"):
        if line.startswith(">"):
            block.append(line)
            continue
        flush()
        out.append(line)
    flush()
    text = "\n".join(out)

    def inline(m):
        r = REF.match(m.group(3))
        check(r.group(1), r.group(2), r.group(3), m.group(1), md.name)
        return f"“{m.group(1)}”{m.group(2)}[({cite(r.group(1), r.group(2), r.group(3), m.group(1))})]{{.cite}}"
    text = QUOTE.sub(inline, text)
    text = REF.sub(lambda r: f"[({cite(r.group(1), r.group(2), r.group(3))})]{{.cite}}", text)
    for q in re.findall(r"“([^”]+)”(?!\s*\[\()", text):
        if len(q.split()) >= 4 and re.search("[א-ת]", q):
            print(f"  note: {md.name}: a quotation with no address: {q[:60]}", file=sys.stderr)
    return text


def chapter_html(md: Path, n: int | None) -> tuple[str, str]:
    body = subprocess.run(["pandoc", "-f", "markdown-smart", "-t", "html5", "--wrap=none"], input=prepare(md),
                          capture_output=True, text=True, check=True).stdout

    def src(m):
        p = (md.parent / m.group(1)).resolve()
        return f'src="file://{BCP.raster(p) if p.suffix == ".svg" else p}"'
    body = re.sub(r'src="(?!/|https?:|file:)([^"]+)"', src, body)
    body = re.sub(r"⟨(.*?)⟩", r'<span class="eq" dir="ltr">\1</span>', body)
    body = body.replace("<table>", '<table dir="rtl">')
    # a line that leads into a quotation, a table or a figure (it ends with a colon) stays on its page
    body = re.sub(r'(<p>(?:(?!</p>).)*:</p>)\s*(<div class="(?:src|grid|small)">.*?</div>|<figure>.*?</figure>|<table.*?</table>)',
                  r'<div class="keep">\1\2</div>', body, flags=re.S)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    title = re.sub(r"<[^>]+>", "", m.group(1)) if m else md.stem
    if m and n is not None:
        body = body.replace(m.group(0), f'<p class="chno">פרק {n}</p>' + m.group(0), 1)
    return title, body


def motto_cite(book: dict) -> str:
    """The cover's words from a source, checked at their address like every other quotation."""
    key, addr = book["motto_ref"].split()
    check(key, addr, None, book["motto"], "book.yaml")
    return cite(key, addr, None, book["motto"])


def build(pages: dict[str, int] | None = None, only: int | None = None) -> tuple[Path, list[tuple[str, str]]]:
    """The whole book, or with `only` = K one titled part (its chapters keep their numbers in the book; the
    opening goes with the first part, the closing tables with the last) as a draft of its own."""
    book = yaml.safe_load((BOOK / "book.yaml").read_text(encoding="utf-8"))
    secs, toc, n = [], [], 0
    titled = [i for i, p in enumerate(book["parts"]) if p.get("title")]
    for i, part in enumerate(book["parts"]):
        files = part.get("files", [])
        if only is not None:
            k = titled.index(i) + 1 if i in titled else (1 if i < titled[0] else len(titled))
            if k != only:
                n += sum(1 for f in files if part.get("numbered", True))
                continue
        if part.get("title"):
            toc.append(("part", part["title"]))
            intro = "".join(f"<p>{html.escape(p)}</p>" for p in part.get("intro", []))
            secs.append(f'<section class="parttitle"><p class="pn">{html.escape(part.get("label", ""))}</p>'
                        f'<h1>{html.escape(part["title"])}</h1>{intro}</section>')
        for f in files:
            if not (BOOK / f).exists():
                print(f"  not written yet: {f}", file=sys.stderr)
                continue
            numbered = part.get("numbered", True)
            if numbered:
                n += 1
            t, b = chapter_html(BOOK / f, n if numbered else None)
            toc.append(("ch" if numbered else "un", t))
            secs.append(f'<section class="chapter">{b}</section>')
    rows = []
    k = 0
    for kind, t in toc:
        pg = (pages or {}).get(t, "")
        if kind == "ch":
            k += 1
        label = f'<span class="n">{k}</span>' if kind == "ch" else ""
        rows.append(f'<li class="{kind}">{label}<span class="t">{html.escape(t)}</span>'
                    f'<span class="dots"></span><span class="pg">{pg}</span></li>')
    cover = (f'<section class="cover"><p class="bs">בס"ד</p><p class="t">{html.escape(book["title"])}</p>'
             f'<p class="s">{html.escape(book["subtitle"])}</p>'
             + "".join(f'<p class="w">{html.escape(w)}</p>' for w in book.get("works", []))
             + (f'<p class="m">{html.escape(book["motto"])}</p>' if book.get("motto") else "")
             + (f'<p class="mc">{html.escape(motto_cite(book))}</p>' if book.get("motto_ref") else "")
             + f'<p class="d">{html.escape(book.get("draft", ""))}</p></section>')
    doc = (f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8">'
           f'<title>{html.escape(book["title"])}</title>'
           f'<link rel="stylesheet" href="../../../templates/course-he.css"></head><body>'
           + cover + f'<section class="toc"><h1 class="tt">תוכן העניינים</h1><ol>{"".join(rows)}</ol></section>'
           + "".join(secs) + "</body></html>")
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    name = NAME if only is None else f"{NAME}-part{only}"
    h = OUT / "html" / f"{name}.html"
    h.write_text(doc, encoding="utf-8")
    pdf = OUT / f"{name}.pdf"
    subprocess.run([BCP.RP.R.chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-sandbox",
                    "--allow-file-access-from-files", "--generate-pdf-document-outline",
                    f"--print-to-pdf={pdf.resolve()}", str(h.resolve())], check=True, capture_output=True)
    return pdf, toc


def main(argv: list[str]) -> int:
    only = int(argv[argv.index("--part") + 1]) if "--part" in argv else None
    pdf, toc = build(only=only)
    if PROBLEMS:
        print("Quotations not found at their address:")
        for p in dict.fromkeys(PROBLEMS):
            print("  " + p)
        return 1
    if "--check" in argv:
        print("every quotation found at its address")
        return 0
    import pymupdf
    with pymupdf.open(pdf) as d:
        outline = d.get_toc()
    pages = {}
    for _, t, p in outline:
        pages.setdefault(re.sub(r"\s+", "", t), p)      # Chrome's outline can drop a space at a line break
    want = {t: pages.get(re.sub(r"\s+", "", t)) for _, t in toc}
    missing = [t for t, p in want.items() if not p]
    PROBLEMS.clear()
    pdf, _ = build({t: p for t, p in want.items() if p}, only)
    if missing:
        print("not found in the outline (no page in the contents): " + "; ".join(missing))
    print(f"→ {pdf.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
