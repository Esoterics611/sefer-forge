#!/usr/bin/env python3
"""Build a reading pack of sources: every place a discourse's places.yaml lists, with a large
stretch of text before and after it, gathered work by work into one A4 PDF in large type, to
read from and record over.

Usage:
    python scripts/build-reading-pack.py discourses/008-abulafia-kohanim            # md + PDF
    python scripts/build-reading-pack.py <discourse> --plan      # the stretches and their words
    python scripts/build-reading-pack.py <discourse> --ocr <file> # the OCR paragraphs it prints,
                                                                   # by address, for correcting
    python scripts/build-reading-pack.py <discourse> --png        # also page images for checking
    python scripts/build-reading-pack.py <discourse> --check      # corrections and guide only, no PDF

Reads <discourse>/places.yaml (the places) and <discourse>/reading-pack.yaml (title, the context
around a place in words, which works print whole, the order of the works). A place from
hebrew.grimoar.cz prints from there; a place only in Gross's edition prints from its OCR with
sources/abulafia/gross/corrections.yaml applied (scripts/abulafia-gross.py stream). Stretches
that touch are joined; each opens with the places it holds (number and summary as in
places.md). The words the search looked for are marked.

<discourse>/reading-guide.yaml (optional) breaks the text up and guides the reader through it:
for a work and a paragraph's address, a list of items, each `at:` (the words a new piece starts
with, once in the paragraph) and/or `note:` (a short note, printed in small type before that
piece; with no `at`, before the paragraph). A long paragraph with no `at` of its own is broken
at sentence ends into pieces of about AUTO_PIECE words. Only what prints changes.

--lang he prints the Hebrew copy, <discourse>.he.pdf and reading-pack.he.md: the notes from
reading-guide.he.yaml, the summary from reading-summary.he.yaml, the places' summaries from
places.he.yaml (id: text), each held to the English by --check --lang he.

<discourse>/reading-summary.yaml (optional) prints after the contents: the threads that run
through the works and each work's main ideas, each with its places and their pages (--check: every
place of a work is in one of its concepts).

Writes <discourse>/reading-pack.md (the same text, for reading in the repository),
output/reading/<discourse>.pdf and its HTML under output/reading/html/. Rendering: Chrome's
headless print-to-PDF, templates/reading-pack.css (A4, Frank Ruhl Libre). The contents page's
page numbers come from a first printing (pdftotext). Proof with
scripts/proof-pdf.py --profile reading.
"""
from __future__ import annotations

import html
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import yaml

import sourcelib as S

ROOT = S.ROOT
_spec = importlib.util.spec_from_file_location("abulafia_gross", ROOT / "scripts" / "abulafia-gross.py")
G = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(G)
_spec2 = importlib.util.spec_from_file_location("build_references", ROOT / "scripts" / "build-references.py")
R = importlib.util.module_from_spec(_spec2)
_spec2.loader.exec_module(R)
_spec3 = importlib.util.spec_from_file_location("build_places", ROOT / "scripts" / "build-places.py")
P = importlib.util.module_from_spec(_spec3)
_spec3.loader.exec_module(P)

OUT = ROOT / "output" / "reading"
HEB = "אבגדהוזחטיכלמנסעפצקרשת"


def heb_num(n: int) -> str:
    ones, tens, hund = ["", *"אבגדהוזחט"], ["", *"יכלמנסעפצ"], ["", *"קרשת"]
    s = "ת" * (n // 400)
    n %= 400
    s += hund[n // 100]
    t, o = (n % 100) // 10, n % 10
    s += "טו" if (t, o) == (1, 5) else "טז" if (t, o) == (1, 6) else tens[t] + ones[o]
    return s


# --- streams: a work as an ordered list of paragraphs --------------------------------------

class Stream:
    def __init__(self, sid: str, title: str, rows: list[tuple[str, str, str]], src: str):
        self.sid, self.title, self.rows, self.src = sid, title, rows, src   # rows: (address, text, section)
        self.index = {a: i for i, (a, _, _) in enumerate(rows)}

    def words(self, i: int) -> int:
        return len(self.rows[i][1].split())


_streams: dict[str, Stream] = {}


def grimoar_stream(work: str) -> Stream:
    if work not in _streams:
        rows = [(k, S.clean(raw), S.gate_title(work, k)) for k, raw in S.paragraphs(work).items()]
        _streams[work] = Stream(work, S.catalog()[work]["title"], rows, "hebrew.grimoar.cz")
    return _streams[work]


def gross_stream(line: int) -> Stream:
    for lo, hi, wid, name in G.ranges():
        if lo <= line <= hi:
            break
    if wid not in _streams:
        rows = [(a, t, P.gross_section(int(a[1:]))) for a, t in G.stream(lo, hi)]
        _streams[wid] = Stream(wid, name.split(" (")[0], rows, "Gross's edition, OCR corrected")
    return _streams[wid]


def place_span(p: dict) -> tuple[Stream, int, int]:
    """The stream a place is in and the indexes of its first and last paragraph."""
    if p.get("grimoar"):
        work, addr = p["grimoar"].split()
        st = grimoar_stream(work)
        lo, _, hi = addr.partition("-")
        return st, st.index[lo], st.index[hi or lo]
    lo, hi = P.gross_range(p["gross"])
    st = gross_stream(lo)
    starts = [int(a[1:]) for a, _, _ in st.rows]
    first = max(i for i, s in enumerate(starts) if s <= lo) if starts[0] <= lo else 0
    last = max(i for i, s in enumerate(starts) if s <= hi)
    return st, first, last


def widen(st: Stream, i: int, j: int, words: int) -> tuple[int, int]:
    """Paragraphs added before i and after j until each side holds at least `words` words."""
    got = 0
    while i > 0 and got < words:
        i -= 1
        got += st.words(i)
    got = 0
    while j < len(st.rows) - 1 and got < words:
        j += 1
        got += st.words(j)
    return i, j


def plan(folder: Path) -> tuple[dict, list[tuple[Stream, list[dict]]]]:
    """The pack's settings and its works in order, each with its stretches:
    {"from": i, "to": j, "places": [(number, place)]}."""
    cfg = yaml.safe_load((folder / "reading-pack.yaml").read_text(encoding="utf-8"))
    data = yaml.safe_load((folder / "places.yaml").read_text(encoding="utf-8"))
    pats = [re.compile(t) for t in data["terms"]]
    numbered, n = [], 0
    for kind in P.KINDS:                      # numbered as places.md numbers them
        for p in data["places"]:
            if p["kind"] == kind:
                n += 1
                numbered.append((n, p))
    spans: dict[str, list[dict]] = {}
    streams: dict[str, Stream] = {}
    for n, p in numbered:
        ctx = cfg["context"].get(p["kind"], cfg["context"]["direct"])
        if p["kind"] == "work":
            for label, ref in p["parts"]:
                lo, hi = P.gross_range(ref)
                st = gross_stream(lo)
                idx = [i for i, (a, _, _) in enumerate(st.rows) if lo <= int(a[1:]) <= hi]
                if not idx:
                    continue
                if p["id"] in cfg.get("whole", []):
                    found = [(idx[0], idx[-1])]
                else:                          # its places: every paragraph naming the blessing
                    found = [widen(st, i, i, cfg["context"]["direct"]) for i in idx
                             if any(pt.search(G.norm(st.rows[i][1])) for pt in pats)]
                for a, b in found:
                    spans.setdefault(st.sid, []).append({"from": a, "to": b, "places": [(n, p)]})
                    streams[st.sid] = st
            continue
        st, i, j = place_span(p)
        i, j = widen(st, i, j, ctx)
        spans.setdefault(st.sid, []).append({"from": i, "to": j, "places": [(n, p)]})
        streams[st.sid] = st
    for sid, ss in spans.items():          # join stretches that overlap or touch
        ss.sort(key=lambda s: (s["from"], s["to"]))
        out = []
        for s in ss:
            if out and s["from"] <= out[-1]["to"] + 1:
                out[-1]["to"] = max(out[-1]["to"], s["to"])
                out[-1]["places"] += [x for x in s["places"] if x not in out[-1]["places"]]
            else:
                out.append(dict(s))
        spans[sid] = out
    order = cfg.get("order", [])
    rank = {sid: (order.index(sid) if sid in order else len(order)) for sid in spans}
    gross_rank = {wid: i for i, (_, wid, _) in enumerate(G.BOOKS)}
    key = lambda sid: (rank[sid], gross_rank.get(sid, gross_rank.get(sid + "-gross", 99)))
    return cfg, [(streams[sid], spans[sid]) for sid in sorted(spans, key=key)]


# --- the OCR the pack prints, for correcting -----------------------------------------------------

def ocr_dump(works: list[tuple[Stream, list[dict]]]) -> str:
    """The raw OCR paragraphs (furniture left out, corrections applied) behind every Gross stretch."""
    out = []
    for st, spans in works:
        if not st.src.startswith("Gross"):
            continue
        for s in spans:
            a0 = int(st.rows[s["from"]][0][1:])
            nxt = st.rows[s["to"] + 1][0] if s["to"] + 1 < len(st.rows) else None
            end = next(hi for lo, hi, wid, _ in G.ranges() if wid == st.sid)
            a1 = int(nxt[1:]) - 1 if nxt else end
            out.append(f"===== {st.title} L{a0}-{a1}  places {[n for n, _ in s['places']]}")
            for a, b, t in G.paragraphs():
                if a0 <= a <= a1 and not G.is_furniture(t):
                    c = G.corrected(f"L{a}", t)
                    if c:
                        out.append(f"[L{a}] {c}")
            out.append("")
    return "\n".join(out)


# --- the guide: breaks in the run-on text and notes between the pieces ----------------------------

LANG = "en"            # "he" (--lang he): the guide, the summary and the passages' summaries in Hebrew,
                       # from <name>.he.yaml beside the English, printed to <discourse>.he.pdf
LABELS = {
    "en": {"gsub": "Each work's main ideas, and the places that hold them: the number of the place, then its page.",
           "threads": "The threads that run through the works", "glance_md": "The sources at a glance",
           "gross": "Gross's edition, OCR corrected"},
    "he": {"gsub": "עיקרי כל חיבור, והמקומות שבהם: מספר המקום, ואחריו העמוד.",
           "threads": "החוטים העוברים בין החיבורים", "glance_md": "המקורות במבט אחד",
           "gross": "מהדורת גרוס, OCR מתוקן"},
}


def lang_file(folder: Path, stem: str) -> Path:
    """<stem>.yaml, or in Hebrew <stem>.he.yaml."""
    return folder / (f"{stem}.he.yaml" if LANG == "he" else f"{stem}.yaml")


LATIN_RUN = re.compile(r"[A-Za-z][A-Za-z0-9.:,'’\-]*(?:\s+[A-Za-z0-9][A-Za-z0-9.:,'’\-]*)*")


def is_hebrew(text: str) -> bool:
    letters = re.findall(r"[A-Za-z\u05D0-\u05EA]", text)
    return sum("\u05D0" <= c <= "\u05EA" for c in letters) > len(letters) / 2


def note_html(text: str) -> str:
    """A note or summary line: English with Hebrew runs isolated, or in Hebrew its Latin runs
    (an address, a book's name) isolated left to right."""
    if LANG != "he":
        return mixed(text)
    out, last = [], 0
    for m in LATIN_RUN.finditer(text):
        out += [html.escape(text[last:m.start()]), f'<bdi dir="ltr">{html.escape(m.group(0))}</bdi>']
        last = m.end()
    out.append(html.escape(text[last:]))
    return "".join(out)


AUTO_LONG, AUTO_PIECE, AUTO_TAIL = 130, 70, 25        # words: break a paragraph longer than AUTO_LONG
SENT_CUT = re.compile(r"(?<=\S\S[.:?!])\s+(?=\S)")


def load_guide(folder: Path) -> dict[str, dict[str, list[dict]]]:
    f = folder / "reading-guide.yaml"
    if not f.exists():
        return {}
    data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    he = lang_file(folder, "reading-guide")
    if LANG == "he" and he.exists():                 # the Hebrew where it is written, the English elsewhere
        for wid, paras in (yaml.safe_load(he.read_text(encoding="utf-8")) or {}).items():
            for a, items in (paras or {}).items():
                data.setdefault(wid, {})[a] = items
    return {wid: {str(a): list(items or []) for a, items in (paras or {}).items()}
            for wid, paras in data.items()}


def auto_cuts(text: str) -> list[int]:
    """Positions to break a long paragraph at: sentence ends, pieces of about AUTO_PIECE words."""
    if len(text.split()) <= AUTO_LONG:
        return []
    cuts, words, last = [], 0, 0
    charts = [(m.start(), m.end()) for m in re.finditer(r"⟦.*?⟧", text, re.S)]
    for m in SENT_CUT.finditer(text):
        if any(a < m.end() < b for a, b in charts):     # never inside a chart
            continue
        words = len(text[last:m.end()].split())
        rest = len(text[m.end():].split())
        if words >= AUTO_PIECE and rest >= AUTO_TAIL:
            cuts.append(m.end())
            last = m.end()
    return cuts


def pieces(text: str, items: list[dict], where: str, problems: list[str]) -> list[tuple[list[str], str]]:
    """The paragraph as pieces, each with the notes printed before it."""
    at_items = [it for it in items if it.get("at")]
    cuts: dict[int, list[str]] = {0: []}
    for pos in ([] if at_items else auto_cuts(text)):
        cuts[pos] = []
    for it in items:
        pos = 0
        if it.get("at"):
            k = text.count(it["at"])
            if k != 1:
                problems.append(f"{where}: at found {k} times: {it['at']}")
                continue
            pos = text.index(it["at"])
        cuts.setdefault(pos, [])
        if it.get("note"):
            cuts[pos].append(re.sub(r"\s+", " ", it["note"]).strip())
    bounds = sorted(cuts)
    return [(cuts[b], text[b:e].strip()) for b, e in zip(bounds, bounds[1:] + [len(text)])]


# --- rendering ----------------------------------------------------------------------------------

TRIANGLE = ('<svg class="sym tri" viewBox="0 0 10 9" aria-label="△"><path d="M5 .6 9.4 8.4H.6Z" fill="none" '
            'stroke="currentColor" stroke-width=".7"/></svg>')
WAVE = ('<svg class="sym wave" viewBox="0 0 40 10" aria-label="∿"><path d="M1 5q4.5-5 9 0t9 0 9 0 9 0" fill="none" '
        'stroke="currentColor" stroke-width="1.3"/></svg>')


def symbols(h: str) -> str:
    """Signs the house fonts lack, drawn: the triangle, the wave of a teruah, a letter with a small
    circle above it (U+05AF)."""
    h = re.sub("∿+", WAVE, h).replace("△", TRIANGLE)
    return re.sub("(.)\u05af", r'<span class="rg">\1</span>', h)


def marked(text: str, pats: list[re.Pattern]) -> str:
    """HTML of a paragraph, the searched words in <mark>."""
    n, idx = P.normalize(text)
    spans = sorted((m.start(), P.word_end(n, m.end())) for p in pats for m in p.finditer(n) if m.end() > m.start())
    merged: list[list[int]] = []
    for a, b in spans:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    out, last = [], 0
    for a, b in merged:
        oa, ob = idx[a], idx[b - 1] + 1
        out += [html.escape(text[last:oa]), "<mark>", html.escape(text[oa:ob]), "</mark>"]
        last = ob
    out.append(html.escape(text[last:]))
    return symbols("".join(out))


HE_GISTS: dict[str, str] = {}      # id → the place's summary in Hebrew (places.he.yaml), with --lang he


def gist(p: dict) -> str:
    g = HE_GISTS.get(p["id"]) if LANG == "he" else None
    return re.sub(r"\s+", " ", g or p["gist"]).strip()


# --- charts: transcribed from the page images, set in the text by corrections.yaml ---------------
# ⟦טבלה: c | c | c / c | c | c⟧  a grid (rows by " / ", cells by "|"; short rows padded)
# ⟦שורות: c | c / c | c | c⟧     each row's cells spread across the line (one cell: centred)
# ⟦ציור: <name> | caption⟧      a drawing, sources/abulafia/gross/figures/<name>.png

CHART = re.compile(r"⟦(טבלה|שורות|ציור): (.*?)⟧", re.S)
FIGURES = ROOT / "sources" / "abulafia" / "gross" / "figures"


def chart_rows(body: str) -> list[list[str]]:
    return [[c.strip() for c in r.split("|")] for r in re.split(r"\s+/\s+", body.strip())]


def chart_html(kind: str, body: str, problems: list[str], where: str) -> str:
    if kind == "ציור":
        name, _, cap = body.partition("|")
        f = FIGURES / f"{name.strip()}.png"
        if not f.exists():
            problems.append(f"{where}: no figure {f.relative_to(ROOT)}")
        rel = Path("../../..") / f.relative_to(ROOT)
        return f'<figure class="chart"><img src="{rel}" alt="{html.escape(cap.strip())}"></figure>'
    rows = chart_rows(body)
    wide = " wide" if max(map(len, rows)) > 10 else ""
    if kind == "טבלה":
        n = max(map(len, rows))
        trs = "".join("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r + [""] * (n - len(r))) + "</tr>"
                      for r in rows)
        return f'<table class="chart{wide}">{trs}</table>'
    return (f'<div class="chart rows{wide}">' + "".join(
        '<div class="cr">' + "".join(f"<span>{html.escape(c)}</span>" for c in r) + "</div>" for r in rows)
        + "</div>")


def chart_md(kind: str, body: str) -> str:
    if kind == "ציור":
        name, _, cap = body.partition("|")
        return f"![{cap.strip()}](../../sources/abulafia/gross/figures/{name.strip()}.png)"
    return "\n".join("    " + "   ".join(c or "·" for c in r) for r in chart_rows(body))


def piece_html(piece: str, pats: list, lead: str, cont: bool, problems: list[str], where: str) -> tuple[list[str], list[str]]:
    """A piece of a paragraph as HTML and markdown: its text, and any chart in it set apart."""
    h: list[str] = []
    md: list[str] = []
    pos = 0
    parts = []
    for m in CHART.finditer(piece):
        parts += [("t", piece[pos:m.start()]), ("c", m)]
        pos = m.end()
    parts.append(("t", piece[pos:]))
    first = True
    for kind, x in parts:
        if kind == "t":
            text = x.strip()
            if not text:
                continue
            cls = "t cont" if (cont or not first) else "t"
            h.append(f'<p class="{cls}">{lead if first else ""}{marked(text, pats)}</p>')
            md += [(lead and first and f"<sub>{re.sub(r'<[^>]+>', '', lead).strip()}</sub> " or "") + P.bold(text, pats), ""]
        else:
            if first and lead:
                h.append(f'<p class="t adl">{lead}</p>')
            h.append(chart_html(x.group(1), x.group(2), problems, where))
            md += [chart_md(x.group(1), x.group(2)), ""]
        first = False
    return h, md


# --- the sources at a glance: after the contents, each work's main ideas and their places ---------

PAGE_STANDIN = "תתת"            # printed until the pages are known: as wide as any page number


def load_summary(folder: Path) -> dict:
    f = lang_file(folder, "reading-summary")
    return (yaml.safe_load(f.read_text(encoding="utf-8")) or {}) if f.exists() else {}


def check_summary(summary: dict, works: list, problems: list[str]) -> None:
    """Every work in the pack has its entry, every place of a work is in one of its concepts, and
    every number named is a place of that work (a thread may name any place)."""
    if not summary:
        return
    owner = {n: st.sid for st, spans in works for s in spans for n, _ in s["places"]}
    sw = summary.get("works") or {}
    for wid in sw:
        if wid not in {st.sid for st, _ in works}:
            problems.append(f"reading-summary.yaml: {wid} is not a work of the pack")
    for t in summary.get("threads") or []:
        for n in t.get("places") or []:
            if n not in owner:
                problems.append(f"reading-summary.yaml: thread names place {n}, which is not in the pack")
    for st, spans in works:
        entry = sw.get(st.sid)
        if not entry:
            problems.append(f"reading-summary.yaml: no entry for {st.sid}")
            continue
        named = {n for c in entry.get("concepts") or [] for n in c.get("places") or []}
        for n in sorted(named):
            if owner.get(n) != st.sid:
                problems.append(f"reading-summary.yaml: {st.sid} names place {n}, which is not in it")
        for n in sorted({n for s in spans for n, _ in s["places"]} - named):
            problems.append(f"reading-summary.yaml: place {n} ({st.sid}) is in no concept")


def summary_html(summary: dict, works: list, pages: dict | None) -> tuple[list[str], list[str]]:
    if not summary:
        return [], []
    pages = pages or {}

    def pg(key) -> str:
        return heb_num(pages[key]) if key in pages else PAGE_STANDIN

    def refs(nums: list[int]) -> tuple[str, str]:
        h = " ".join(f'<span class="pr">{n}&nbsp;<bdi dir="rtl">{pg(n)}</bdi></span>' for n in nums)
        return h, ", ".join(f"{n} ({pg(n)})" for n in nums)

    def item(c: dict) -> tuple[str, str]:
        text = re.sub(r"\s+", " ", c["text"]).strip()
        rh, rm = refs(c.get("places") or [])
        return f'<li>{note_html(text)} <span class="refs">{rh}</span></li>', f"- {text} — {rm}"

    L = LABELS[LANG]
    d = "rtl" if LANG == "he" else "ltr"
    h = [f'<section class="glance {LANG}" dir="{d}">', '<h2 dir="rtl">המקורות במבט אחד</h2>',
         f'<p class="gsub">{html.escape(L["gsub"])}</p>']
    md = [f"## {L['glance_md']}", ""]
    if summary.get("threads"):
        h += [f'<h3 class="th">{L["threads"]}</h3>', '<ul class="threads">']
        md += [f"### {L['threads']}", ""]
        for c in summary["threads"]:
            a, b = item(c)
            h.append(a)
            md.append(b)
        h.append("</ul>")
        md.append("")
    sw = summary.get("works") or {}
    for st, _ in works:
        entry = sw.get(st.sid) or {}
        h += ['<div class="gw">', f'<p class="gt" dir="rtl"><span class="w">{html.escape(st.title)}</span>'
              f'<span class="pg">{pg(st.sid)}</span></p>']
        md += [f"### {st.title} ({pg(st.sid)})", ""]
        if entry.get("about"):
            about = re.sub(r"\s+", " ", entry["about"]).strip()
            h.append(f'<p class="ga">{note_html(about)}</p>')
            md += [f"*{about}*", ""]
        h.append("<ul>")
        for c in entry.get("concepts") or []:
            a, b = item(c)
            h.append(a)
            md.append(b)
        h += ["</ul>", "</div>"]
        md.append("")
    h.append("</section>")
    return h, md


_HEB_IN = r"(?:[\u0590-\u05FF\s'״׳,\-0-9]|(?<=[\u0590-\u05FF])\"(?=[\u0590-\u05FF]))*"   # " only as gershayim
HEB_RUN = re.compile(r"\"[\u0590-\u05FF]" + _HEB_IN + r"[\u0590-\u05FF'׳]\"(?![A-Za-z])"      # a quoted Hebrew phrase
                     r"|[\u0590-\u05FF](?:" + _HEB_IN + r"[\u0590-\u05FF])?(?:['׳](?![A-Za-z]))?")


def mixed(text: str) -> str:
    """English with Hebrew in it: each Hebrew run isolated right to left, so its quotes and
    punctuation stay with it."""
    out, last = [], 0
    for m in HEB_RUN.finditer(text):
        out += [html.escape(text[last:m.start()]), f'<bdi dir="rtl">{html.escape(m.group(0))}</bdi>']
        last = m.end()
    out.append(html.escape(text[last:]))
    return "".join(out)


def render(folder: Path, cfg: dict, works: list, pages: dict[str, int] | None,
           problems: list[str] | None = None) -> tuple[str, str]:
    data = yaml.safe_load((folder / "places.yaml").read_text(encoding="utf-8"))
    pats = [re.compile(t) for t in data["terms"]]
    guide = load_guide(folder)
    problems = [] if problems is None else problems
    printed = set()
    css = Path("../../../templates/reading-pack.css")
    h = ['<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">',
         f'<title>{html.escape(cfg["title"])}</title><link rel="stylesheet" href="{css}"></head><body>',
         '<section class="cover">', f'<h1>{html.escape(cfg["title"])}</h1>',
         f'<p class="sub">{html.escape(cfg["subtitle"])}</p>',
         (f'<p class="about he" dir="rtl">{note_html(cfg["about_he"])}</p>' if LANG == "he" and cfg.get("about_he")
          else f'<p class="about" dir="ltr">{mixed(cfg["about"])}</p>'), '</section>',
         '<section class="contents"><h2>תוכן</h2><ol>']
    md = ["---", f'title: "{cfg["title"]}"', f"generated_by: scripts/build-reading-pack.py (do not edit; edit "
          f"places.yaml, reading-pack.yaml or sources/abulafia/gross/corrections.yaml and rerun)", "---", "",
          f"# {cfg['title']}", "", cfg["subtitle"], "", cfg["about"], ""]
    for k, (st, spans) in enumerate(works, 1):
        pg = f'<span class="pg">{heb_num(pages[st.sid])}</span>' if pages and st.sid in pages else '<span class="pg"></span>'
        nplaces = sum(len(s["places"]) for s in spans)
        h.append(f'<li><span class="w">{html.escape(st.title)}</span>'
                 f'<span class="cnt">{"מקום אחד" if nplaces == 1 else f"{nplaces} מקומות"}</span>{pg}</li>')
    h.append("</ol></section>")
    summary = load_summary(folder)
    check_summary(summary, works, problems)
    sh, smd = summary_html(summary, works, pages)
    h += sh
    md += smd
    for st, spans in works:
        h += [f'<section class="work" id="{st.sid}">', f'<h2 class="wt">{html.escape(st.title)}</h2>',
              f'<p class="wsrc" dir="ltr">{html.escape(LABELS[LANG]["gross"] if LANG == "he" and st.src.startswith("Gross") else st.src)}'
              f' · <span class="key">{st.sid}</span></p>']
        md += [f"## {st.title}", "", f"*{st.src} · {st.sid}*", ""]
        for s in spans:
            rows = st.rows[s["from"]:s["to"] + 1]
            sec = rows[0][2]
            head = f'{st.rows[s["from"]][0]}–{st.rows[s["to"]][0]}'
            h.append('<div class="stretch">')
            h.append(f'<p class="where">{html.escape(sec) + " · " if sec else ""}<span dir="ltr">{head}</span></p>')
            md += [f"### {sec + ' · ' if sec else ''}{head}", ""]
            h.append(f'<ul class="places {LANG}" dir="{"rtl" if LANG == "he" else "ltr"}">')
            for n, p in s["places"]:
                h.append(f'<li><b>{n}.</b> {note_html(gist(p))}</li>')
                md.append(f"- **{n}.** {gist(p)}")
            h.append("</ul>")
            md.append("")
            last_sec = sec
            for a, t, sec in rows:
                t = "".join(x if x.startswith("⟦") else re.sub(r"\s*\|\s*", " · ", x)   # a chart's columns as the
                            for x in re.split(r"(⟦.*?⟧)", t, flags=re.S))              # OCR read them; not in a ⟦chart⟧
                if sec and sec != last_sec:
                    h.append(f'<p class="sec">{html.escape(sec)}</p>')
                    md += [f"**{sec}**", ""]
                    last_sec = sec
                printed.add((st.sid, a))
                for k, (notes, piece) in enumerate(pieces(t, guide.get(st.sid, {}).get(a, []), f"{st.sid} {a}", problems)):
                    for note in notes:
                        he_note = LANG == "he" and is_hebrew(note)
                        h.append(f'<p class="gn {"he" if he_note else "en"}" dir="{"rtl" if he_note else "ltr"}">'
                                 f'{note_html(note) if he_note else mixed(note)}</p>')
                        md += [f"> *{note}*", ""]
                    lead = f'<span class="ad" dir="ltr">{a}</span> ' if k == 0 else ""
                    ph, pmd = piece_html(piece, pats, lead, k > 0, problems, f"{st.sid} {a}")
                    h += ph
                    md += pmd
            h.append('<div class="end"></div></div>')
        h.append("</section>")
    todo = [(st.title, a, re.search(r"\[(?:טבלה|ציור)[^\]]*\]", t).group(0))
            for st, spans in works for s in spans for a, t, _ in st.rows[s["from"]:s["to"] + 1]
            if re.search(r"\[(?:טבלה|ציור)[^\]]*\]", t)]
    if todo:
        h += ['<section class="todo"><h2>טבלאות וציורים לתעתק מן הסריקה</h2>',
              '<p dir="ltr">Charts the OCR could not read, or read without a check: to be transcribed from the '
              'page images of Gross\'s edition (archive.org) and set in place of the mark.</p><ol>']
        md += ["## Charts to transcribe from the scans", ""]
        for title, a, mark in todo:
            h.append(f'<li>{html.escape(title)} <span class="ad" dir="ltr">{a}</span> {html.escape(mark)}</li>')
            md.append(f"- {title} `{a}` {mark}")
        h.append("</ol></section>")
        md.append("")
    for wid, paras in guide.items():
        for a in paras:
            if (wid, a) not in printed:
                problems.append(f"{wid} {a}: in reading-guide.yaml but not printed")
    h.append("</body></html>")
    return "\n".join(h), "\n".join(md) + "\n"


def page_of_works(pdf: Path, works: list) -> dict[str, int]:
    """The page each work's heading falls on, read from a first printing."""
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    pages = txt.split("\f")
    found: dict[str, int] = {}
    for st, spans in works:
        key = st.sid
        for i, pg in enumerate(pages, 1):
            if key in pg.replace(" ", "") and i > 2:
                found[st.sid] = i
                break
        last = found.get(st.sid, 1)                 # each stretch: the page its heading falls on
        for s in spans:
            head = f'{st.rows[s["from"]][0]}–{st.rows[s["to"]][0]}'
            i = next((i for i in range(last, len(pages) + 1) if head in pages[i - 1]), None)
            if i:
                last = i
                for n, _ in s["places"]:
                    found.setdefault(n, i)
    return found


def check_hebrew(folder: Path, works: list) -> list[str]:
    """The Hebrew copy beside the English: every note at the same break, every concept of the
    summary with the same places, every place's summary. Loads the Hebrew summaries of the places."""
    out: list[str] = []
    untranslated = 0
    en = yaml.safe_load((folder / "reading-guide.yaml").read_text(encoding="utf-8")) or {}
    he_f = folder / "reading-guide.he.yaml"
    he = yaml.safe_load(he_f.read_text(encoding="utf-8")) if he_f.exists() else {}
    for wid, paras in en.items():
        for a, items in (paras or {}).items():
            hi = ((he or {}).get(wid) or {}).get(a) or []
            shape = [(it.get("at"), bool(it.get("note"))) for it in items or []]
            if not hi:
                untranslated += 1
            elif shape != [(it.get("at"), bool(it.get("note"))) for it in hi]:
                out.append(f"reading-guide.he.yaml {wid} {a}: not the English's notes and breaks")
    for wid, paras in (he or {}).items():
        for a in paras or {}:
            if a not in ((en.get(wid) or {})):
                out.append(f"reading-guide.he.yaml {wid} {a}: not in the English")
    se = yaml.safe_load((folder / "reading-summary.yaml").read_text(encoding="utf-8")) or {}
    sh_f = folder / "reading-summary.he.yaml"
    sh = yaml.safe_load(sh_f.read_text(encoding="utf-8")) if sh_f.exists() else {}
    if [t.get("places") for t in se.get("threads") or []] != [t.get("places") for t in (sh or {}).get("threads") or []]:
        out.append("reading-summary.he.yaml: the threads are not the English's")
    for wid, e in (se.get("works") or {}).items():
        h = ((sh or {}).get("works") or {}).get(wid) or {}
        if [c.get("places") for c in e.get("concepts") or []] != [c.get("places") for c in h.get("concepts") or []] \
                or bool(e.get("about")) != bool(h.get("about")):
            out.append(f"reading-summary.he.yaml {wid}: not the English's concepts")
    g_f = folder / "places.he.yaml"
    HE_GISTS.clear()
    HE_GISTS.update({str(k): v for k, v in ((yaml.safe_load(g_f.read_text(encoding="utf-8")) or {}) if g_f.exists() else {}).items()})
    for st, spans in works:
        for s in spans:
            for n, p in s["places"]:
                if p["id"] not in HE_GISTS:
                    out.append(f"places.he.yaml: no summary for place {n} ({p['id']})")
    for p in out:
        print("✗ hebrew:", p)
    if untranslated:
        print(f"· hebrew: {untranslated} paragraphs' notes not yet in Hebrew; they print in English")
    return out


def main(argv: list[str]) -> int:
    global LANG
    args = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] not in ("--ocr", "--lang"))]
    if len(args) != 1:
        print(__doc__)
        return 2
    folder = (ROOT / args[0]).resolve()
    if "--lang" in argv:
        LANG = argv[argv.index("--lang") + 1]
        if LANG not in LABELS:
            sys.exit(f"--lang: {LANG}? (en or he)")
    cfg, works = plan(folder)
    if "--plan" in argv:
        total = 0
        for st, spans in works:
            for s in spans:
                w = sum(st.words(i) for i in range(s["from"], s["to"] + 1))
                total += w
                print(f"{st.sid:28s} {st.rows[s['from']][0]:>9s}-{st.rows[s['to']][0]:<9s} {w:6d} words  "
                      f"{'OCR ' if st.src.startswith('Gross') else '    '}places {[n for n, _ in s['places']]}")
        print(f"total {total} words")
        return 0
    if "--ocr" in argv:
        Path(argv[argv.index("--ocr") + 1]).write_text(ocr_dump(works), encoding="utf-8")
        return 0
    problems: list[str] = []
    for st, spans in works:                       # corrections that did not apply
        if st.src.startswith("Gross"):
            lo, hi = next((lo, hi) for lo, hi, wid, _ in G.ranges() if wid == st.sid)
            G.stream(lo, hi, problems)
    for p in problems:
        print("✗ correction:", p)
    name = folder.name
    suffix = "" if LANG == "en" else f".{LANG}"
    if LANG == "he":
        problems += check_hebrew(folder, works)
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    html_path, pdf_path = OUT / "html" / f"{name}{suffix}.html", OUT / f"{name}{suffix}.pdf"
    md_path = folder / f"reading-pack{suffix}.md"
    guide_problems: list[str] = []
    page_html, md = render(folder, cfg, works, None, guide_problems)
    for p in guide_problems:
        print("✗ guide:", p)
    problems += guide_problems
    if "--check" in argv:
        return 1 if problems else 0
    html_path.write_text(page_html, encoding="utf-8")
    R.print_pdf(html_path, pdf_path)
    pages = page_of_works(pdf_path, works)
    for _ in range(3):                            # until the pages printed are the pages found
        page_html, md = render(folder, cfg, works, pages)
        html_path.write_text(page_html, encoding="utf-8")
        R.print_pdf(html_path, pdf_path)
        found = page_of_works(pdf_path, works)
        if found == pages:
            break
        pages = found
    else:
        print("✗ pages: the contents and the summary did not settle on their page numbers")
    missing = [n for st, spans in works for s in spans for n, _ in s["places"] if n not in pages]
    if missing:
        print(f"✗ pages: no page found for places {missing}")
    md_path.write_text(md, encoding="utf-8")
    n = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout
    print(f"{pdf_path.relative_to(ROOT)}: {re.search(r'Pages:\s+(\d+)', n).group(1)} pages; "
          f"{md_path.relative_to(ROOT)}")
    if "--png" in argv:
        png = OUT / "png" / name
        png.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pdftoppm", "-r", "60", "-png", str(pdf_path), str(png / "p")], check=True)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
