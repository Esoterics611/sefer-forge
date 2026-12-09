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
    @chayei 1.19                              the work's own text, set whole (a paragraph or a range,
    @chayei 1.6-1.17 שיר                      1.37-1.90); "עד: <words>" sets a paragraph only up to those
    @chayei 1.37-1.90 טורים                   words, the next @ of it goes on from there; "שיר" sets lines
    @chayei 1.160 עד: <words>                 of a poem, its first letters bold; "טורים" sets two columns.
                                              Every paragraph of a work so set must be printed whole, once,
                                              in order (the build counts it): the text is given in full.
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
         "or": "or-hasechel", "otzar": "otzar-eden-haganuz-pdf", "st": "shaarei-tzedek",
         "org": "or-hasechel-gross"}
TITLES = {"sulam": "סולם העליה", "tz": "ספר הצירוף", "chayei": "חיי העולם הבא", "maf": "מפתח השמות",
          "sy": "ספר יצירה", "pardes": "פרדס רמונים", "or": "אור השכל", "otzar": "אוצר עדן גנוז",
          "st": "שערי צדק", "org": "אור השכל"}
# a work set whole (@) only in part: the paragraphs that must be printed in full
SCOPE = {"or": "9."}
REF = re.compile(r"\{\{(\w+) (L?[\d.]+)(?:-([\d.]+))?\}\}")
PAGE = re.compile(r'<i data-overlay="Pages" data-value="([^"]*)"></i>')
QUOTE = re.compile(r"“([^”]+)”(\s*)(\{\{\w+ L?[\d.]+(?:-[\d.]+)?\}\})")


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


_GROSS: list[str] = []
_HEADS: set[str] = set()


def gross_page(addr: str, phrase: str = "") -> str | None:
    """The printed page of Gross's edition on which a phrase of the paragraph at line `addr` (L3750) stands:
    the page number printed at the foot of that page in the OCR (a line of one to three letters followed by
    the running head of the next page)."""
    if not _GROSS:
        _GROSS.extend((ROOT / "sources/abulafia/gross/gross-complete.djvu.txt").read_text(encoding="utf-8").split("\n"))
    lines, start = _GROSS, int(addr[1:]) - 1

    def norm(t):
        return " ".join(re.sub(r"[^א-ת ]", " ", t.replace("ך", "כ").replace("ם", "מ").replace("ן", "נ")
                               .replace("ף", "פ").replace("ץ", "צ")).split())
    at = start
    words = norm(re.split(r"…|\.\.\.", phrase)[0]).split()[:3] if phrase else []
    if words:
        want, joined, where = " ".join(words), "", []
        for i in range(start, min(start + 600, len(lines))):
            t = norm(lines[i])
            if t:
                where.append((len(joined), i))
                joined += t + " "
        k = joined.find(want)
        if k >= 0:
            at = max(i for o, i in where if o <= k)
    if not _HEADS:
        spec = importlib.util.spec_from_file_location("ag", ROOT / "scripts" / "abulafia-gross.py")
        ag = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ag)
        _HEADS.update(ag.running_heads())
    heads = 0
    for i in range(at + 1, min(at + 400, len(lines))):
        t = lines[i].strip()
        if t in _HEADS:
            heads += 1
        elif re.fullmatch(r"[א-ת]{1,3}", t):          # a page number at the foot of its page
            nxt = [l.strip() for l in lines[i + 1:i + 6] if l.strip()]
            if nxt and nxt[0] in _HEADS:
                val = sum({**{c: (k + 1) for k, c in enumerate("אבגדהוזחט")},
                           **{c: 10 * (k + 1) for k, c in enumerate("יכלמנסעפצ")},
                           **{c: 100 * (k + 1) for k, c in enumerate("קרשת")}}[c] for c in t)
                return heb(val - heads, marks=False)
    return None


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
    if key == "or":
        sec, n = a.split(".")[:2]
        part = "הקדמה" if sec == "1" else f"חלק {heb(int(sec) - 1)}"
        return f"{title}, {part}, פסקה {n}" + ("-" + b.split(".")[-1] if b else "")
    if key == "org":
        p = gross_page(a, phrase)
        return f"{title}, מהדורת גרוס" + (f", עמ' {p}" if p else "")
    if key == "pardes":
        g, c = a.split(".")[:2]
        return f"{title}, שער {heb(int(g))} פרק {heb(int(c))}"
    return f"{title} {span}"


PROBLEMS: list[str] = []
TEXTLINE = re.compile(r"^@(\w+) (L?[\d.]+)(?:-([\d.]+))?(?: (שיר|טורים))?(?: עד: (.+?))?\s*$")
PRINTED: dict[tuple[str, str], int] = {}               # (work key, address) → how far its text is printed
BEGUN: list[tuple[str, str]] = []                       # the order paragraphs were begun in


def text_block(key: str, a: str, b: str | None, mode: str | None, upto: str | None, where: str) -> str:
    """The work's own words, from where the last @ of it stopped, set as the text (not a quotation)."""
    work = WORKS[key]
    try:
        addrs = addresses(work, a, b)
    except ValueError as e:
        PROBLEMS.append(f"{where}: @{key} {a}: {e}")
        return ""
    paras = []
    for k in addrs:
        t = S.text(work, k)
        start = PRINTED.get((key, k), 0)
        if start >= len(t):
            PROBLEMS.append(f"{where}: @{key} {k} is set twice")
            continue
        end = len(t)
        if upto and k == addrs[-1]:
            span = S.locate(t, upto, start)
            if span is None:
                PROBLEMS.append(f"{where}: @{key} {k}: “{upto}” not found after what is already set")
                continue
            end = span[1]
        if start == 0:
            BEGUN.append((key, k))
        PRINTED[(key, k)] = end if re.search("[א-ת]", t[end:]) else len(t)
        piece = t[start:end].strip()
        paras.append((k, start == 0, piece if start == 0 else piece.lstrip(".,:; ")))
    cls = "nusach" + {"שיר": " shir", "טורים": " cols"}.get(mode or "", "")
    out = []
    for k, first, piece in paras:
        body = html.escape(piece, quote=False)
        body = re.sub(r"\(([^()]*)\)", r'<span class="paren">(\1)</span>', body)
        if mode == "שיר":
            body = f"<b>{body[0]}</b>{body[1:]}"
        num = f'<span class="pn">{k.split(".")[-1]}</span>' if first else '<span class="pn">…</span>'
        short = ' class="short"' if not out and len(piece) < 160 and len(paras) > 1 else ""
        out.append(f"<p{short}>{num}{body}</p>")    # a short first line stays with what follows it
    return f'\n<div class="{cls}">\n' + "\n".join(out) + "\n</div>\n"


def coverage(key: str, complete: bool) -> None:
    """Every paragraph of the work set whole, once, in its order."""
    if not any(k == key for k, _ in PRINTED):
        return
    work = WORKS[key]
    keys = [a for a in S.paragraphs(work) if a.startswith(SCOPE.get(key, ""))]
    missing = [a for a in keys if PRINTED.get((key, a), 0) < len(S.text(work, a))]
    order = [a for k, a in BEGUN if k == key]
    if order != sorted(order, key=keys.index):
        PROBLEMS.append(f"@{key}: paragraphs set out of order")
    if missing:
        runs, prev = [], None
        for a in missing:
            i = keys.index(a)
            if prev is not None and i == prev + 1:
                runs[-1][1] = a
            else:
                runs.append([a, a])
            prev = i
        msg = f"@{key}: not yet set in full: " + ", ".join(x if x == y else f"{x}-{y}" for x, y in runs)
        if complete:
            PROBLEMS.append(msg)
        else:
            print("  " + msg, file=sys.stderr)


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
        m = TEXTLINE.match(line)
        if m:
            out.append(text_block(*m.groups(), md.name))
            continue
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
    # a reckoning is one unit, set left to right; the word joined to it before (ב־) and the
    # punctuation after it stay on its line
    body = re.sub(r"([^\s<>⟩]*)⟨(.*?)⟩([.,:;)\]]*)",
                  r'<span class="eqw">\1<span class="eq" dir="ltr">\2</span>\3</span>', body)
    body = body.replace("<table>", '<table dir="rtl">')
    # a line that leads into a quotation, a table or a figure (it ends with a colon) stays on its page
    body = re.sub(r'(<p>(?:(?!</p>).)*:</p>)\s*(<div class="(?:src|grid|small)">.*?</div>|<figure>.*?</figure>|<table.*?</table>)',
                  lambda m: f'<div class="keep{"" if m.group(2).startswith(("<table", "<div class=\"small")) else " whole"}">'
                  f'{m.group(1)}{m.group(2)}</div>', body, flags=re.S)
    # (a line leading into a quotation, a grid or a figure, which cannot break, goes with it whole; one
    # leading into a long table keeps only its first rows)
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
    PRINTED.clear()
    BEGUN.clear()
    unwritten = False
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
                unwritten = True
                continue
            numbered = part.get("numbered", True)
            if numbered:
                n += 1
            t, b = chapter_html(BOOK / f, n if numbered else None)
            toc.append(("ch" if numbered else "un", t))
            secs.append(f'<section class="chapter">{b}</section>')
    for key in WORKS:
        coverage(key, complete=not unwritten)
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


def nospace(t: str) -> str:
    t = re.sub(r"\s+", "", t)
    if len(t) % 2 == 0 and t[:len(t) // 2] == t[len(t) // 2:]:
        t = t[:len(t) // 2]
    return t


def fix_outline(pdf: Path) -> None:
    """Chrome's outline drops the space where a heading wraps, and can give its text twice:
    write each entry with the heading's own text, as the HTML has it."""
    import pymupdf
    h = OUT / "html" / (pdf.stem + ".html")
    heads = {}
    for m in re.finditer(r"<h[1-3][^>]*>(.*?)</h[1-3]>", h.read_text(encoding="utf-8"), re.S):
        t = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        heads.setdefault(nospace(t), re.sub(r"\s+", " ", t))
    d = pymupdf.open(pdf)
    toc = [[lvl, heads.get(nospace(t), t), p] for lvl, t, p in d.get_toc()]
    d.set_toc(toc)
    tmp = pdf.with_suffix(".tmp.pdf")
    d.save(tmp, garbage=3, deflate=True)
    d.close()
    tmp.replace(pdf)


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
        t = re.sub(r"\s+", "", t)                       # Chrome's outline can drop a space at a line break,
        if len(t) % 2 == 0 and t[:len(t) // 2] == t[len(t) // 2:]:
            t = t[:len(t) // 2]                          # and can give a heading's text twice
        pages.setdefault(t, p)
    want = {t: pages.get(re.sub(r"\s+", "", t)) for _, t in toc}
    missing = [t for t, p in want.items() if not p]
    PROBLEMS.clear()
    pdf, _ = build({t: p for t, p in want.items() if p}, only)
    if missing:
        print("not found in the outline (no page in the contents): " + "; ".join(missing))
    fix_outline(pdf)
    print(f"→ {pdf.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
