#!/usr/bin/env python3
"""Build a shorter booklet from a discourse's reading pack: chosen sections only, in an order made for
a reader, printed in the pack's type with its guide notes, charts and drawings.

Usage:
    python scripts/build-reading-selection.py <discourse>/selections/<name>.yaml           # md + PDF
    python scripts/build-reading-selection.py <selection> --plan    # sections, pieces, words, notes dropped
    python scripts/build-reading-selection.py <selection> --check   # every piece and quotation found, no PDF
    python scripts/build-reading-selection.py <selection> --png     # also page images for checking

The selection file (the first: discourses/008-abulafia-kohanim/selections/01-shomer-mitzvah.yaml)
gives a title, subtitle, `about` (English, for the cover), an `epigraph` (a source's exact words,
checked), `order` (English: how the booklet is ordered, printed after the contents) and `parts`, each
with a title, subtitle, intro and its `sections`. A section has a Hebrew `title`, an English `lead`,
and `pieces`: a stretch of one work each, `work` (a source id), `from` and `to` (paragraph addresses as
the pack prints them; `to` defaults to `from`), and optionally `start` / `end` (words, once in the first
/ last paragraph, the piece begins / ends with) and `note` (a guide note for a piece that begins in the
middle of a guided piece, whose own note is dropped).

The text is the pack's (scripts/build-reading-pack.py): hebrew.grimoar.cz for the typed works, Gross's
edition with sources/abulafia/gross/corrections.yaml applied for the rest; the discourse's
reading-guide.yaml breaks it and gives the notes; the words of places.yaml's `terms` are marked. Each
piece names its source and, when output/reading/<discourse>.pdf has been built, the page of the full
pack it is on.

A Hebrew edition (`lang: he`, the first: 01-shomer-mitzvah-he.yaml) names a `base:` selection and takes its
parts and pieces from it, in the same order; it gives every word that prints in Hebrew. Nothing of the
English plan prints: no line addresses, no English notes. Its sections give a Hebrew `lead`, `notes`
(each `at:` the words a passage starts with, split there if they fall inside a paragraph, and `note:`,
printed before the passage) and `glosses` (each `after:` words found once in the section's text, and
`gloss:`, a short explanation printed in brackets in smaller type right after them). `where:` names the
parts of a work by the address they start at (שומר מצוה's gates); `before:` is a page of headings and
paragraphs printed after the contents (how to read the booklet), and `after:` the same printed at the end
(its abbreviations and terms), listed in the contents with their page; `{page:<title>}` in a paragraph
prints the page an `after:` page with that title starts on. A section may also leave out what
loses the reader (`skip:` {from, to} words, `to` included; marked [...] where they were), set a list or a
parallel series one item to a line (`lines:` at, breaks or sep, end; `grid: N` for short phrases in N
columns) and put beside the text a small framed display of its own (`show:` after words, a `rows:` table
with `head:`, or `eq:` lines of a reckoning, with an optional `title:`). `back:` is the back cover, the
last page, unnumbered: the text's best lines in its own words, never a question headline or words about the
author or the book: a `lead` (the author's own words to his reader, above the heading; words left out
marked [...], each piece checked in order; `breaks:` the words that open a new line), a `list` after it (what the text says the reader gains: a
`title`, `items` and a `close`, each a quotation found at the list's `work` and `at`, and a `source`), `headline` and `subheading` (each a quotation {work, at, text}, checked, or plain words)
with a `source:` line, `blocks` (a `quote:` checked like the cover's, or a `p:` whose every ״...״ is found in
a paragraph its `from:` names), `brand`, `tagline` and a `qr:` code from templates/ (scripts/make-qr.py)
with its `qrcap`. `close:` prints under the last section, on its page, its parts in the plan's order: a `quote:`
(checked; `breaks:`, `bold: quoted`) and `verses:` a verse set as a picture, a line to each with its vowels
and cantillation, its words and letters counted by the script, their sum `equals:` a word (its gematria
checked) and a `note:` quotation under it. `end:` takes the same parts and prints them under the end
pages, on the last of them. `plates:` names drawings each set alone, larger, in the middle of its own page.
`bw: true`
sets the black-and-white look (body class `bw` in the stylesheet). `--plan` lists every passage of a
section with its first words, its Hebrew note and where the English guide had one.

Writes <discourse>/selections/<name>.md, output/reading/<discourse>-<name>.pdf and its HTML under
output/reading/html/. Rendering: Chrome's headless print-to-PDF, templates/reading-pack.css (the
selection's own rules at its end). Proof with scripts/proof-pdf.py --profile reading.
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
_spec = importlib.util.spec_from_file_location("build_reading_pack", ROOT / "scripts" / "build-reading-pack.py")
RP = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RP)
G, P, R = RP.G, RP.P, RP.R
OUT = RP.OUT


# --- the pieces ------------------------------------------------------------------------------------

def stream_for(work: str) -> "RP.Stream":
    for lo, hi, wid, _ in G.ranges():
        if wid == work:
            return RP.gross_stream(lo)
    if work in S.catalog():
        return RP.grimoar_stream(work)
    raise KeyError(f"no source {work}")


def tidy(t: str) -> str:
    """A paragraph as the pack prints it: a chart's columns as the OCR read them, outside a ⟦chart⟧."""
    return "".join(x if x.startswith("⟦") else re.sub(r"\s*\|\s*", " · ", x)
                   for x in re.split(r"(⟦.*?⟧)", t, flags=re.S))


def span_of(text: str, words: str, where: str, problems: list[str]) -> int | None:
    k = text.count(words)
    if k != 1:
        problems.append(f"{where}: found {k} times: {words}")
        return None
    return text.index(words)


def chunks(st, piece: dict, guide: dict, problems: list[str], he: bool = False) -> list[dict]:
    """A piece as the chunks it prints: {addr, text, notes, first (of its paragraph), cut (dropped notes)}."""
    a0, a1 = str(piece["from"]), str(piece.get("to", piece["from"]))
    where = f"{st.sid} {a0}"
    if a0 not in st.index or a1 not in st.index:
        problems.append(f"{where}: no paragraph {a0 if a0 not in st.index else a1}")
        return []
    i0, i1 = st.index[a0], st.index[a1]
    out = []
    for i in range(i0, i1 + 1):
        a, raw, _ = st.rows[i]
        t = tidy(raw)
        s, e = 0, len(t)
        if i == i0 and piece.get("start"):
            s = span_of(t, piece["start"], f"{st.sid} {a} start", problems)
            if s is None:
                return []
        if i == i1 and piece.get("end"):
            e = span_of(t, piece["end"], f"{st.sid} {a} end", problems)
            if e is None:
                return []
            e += len(piece["end"])
        parts = RP.pieces(t, guide.get(st.sid, {}).get(a, []), f"{st.sid} {a}", problems)
        pos = 0
        for notes, text in parts:
            b = t.find(text, pos)
            pos = b + len(text)
            lo, hi = max(b, s), min(pos, e)
            if lo >= hi:
                continue
            kept = notes if b >= s else []
            out.append({"addr": a, "text": t[lo:hi].strip(), "notes": kept,
                        "cut": notes if b < s else [], "first": not any(c["addr"] == a for c in out)})
    if he:                                    # a Hebrew edition prints only its own notes
        for c in out:
            c["en"], c["notes"] = c["notes"], []
        return join_broken([c for c in out if c["text"]], [str(a) for a in piece.get("join") or []])
    for addr, note in (piece.get("notes") or {}).items():     # a guide note replaced where the cut leaves part of it
        hit = [c for c in out if c["addr"] == str(addr)]
        if not hit:
            problems.append(f"{piece['work']} notes: no paragraph {addr} in the piece")
            continue
        hit[0]["cut"] += hit[0]["notes"]
        hit[0]["notes"] = [re.sub(r"\s+", " ", note).strip()]
    if out and piece.get("note"):
        out[0]["notes"] = [re.sub(r"\s+", " ", piece["note"]).strip()] + out[0]["notes"]
    return join_broken([c for c in out if c["text"]], [str(a) for a in piece.get("join") or []])


def join_broken(cs: list[dict], join: list[str]) -> list[dict]:
    """A sentence Gross's edition breaks across two paragraphs (a line of the page) prints as one:
    "... בשמונה אצבעות לד'" + "חלקים בברכת כהנים ...", or a verse's reference left on its own line.
    The second part's notes move before the joined paragraph. Charts and figures are never joined;
    a short first part (under eight words, like a chart's row) joins only where the piece names it in `join:`."""
    out = []
    for c in cs:
        prev = out[-1] if out else None
        if (prev and c["first"] and "⟦" not in prev["text"] and not c["text"].startswith("⟦")
                and (len(prev["text"].split()) >= 8 or c["addr"] in join)
                and not re.search(r"[.:;!?]['\"”)\]]*$", prev["text"])
                and re.match(r"[(\"א-ת]", c["text"])):
            prev["text"] = f'{prev["text"]} {c["text"]}'
            prev["notes"] = prev["notes"] + c["notes"]
            prev["en"] = prev.get("en", []) + c.get("en", [])
            prev["cut"] = prev["cut"] + c["cut"]
            prev.setdefault("joined", []).append(c["addr"])
            continue
        out.append(c)
    return out


GL_OPEN, GL_CLOSE = "\ue000", "\ue001"      # a gloss's place in the text, until it is rendered
OMIT = "\ue002"                              # words of the source left out, until it is rendered


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()


def words_rx(w: str) -> re.Pattern:
    return re.compile(r"\s+".join(map(re.escape, norm(w).split(" "))))


def find_once(pcs: list, w: str, what: str, problems: list[str]):
    """The one place in a section's text where the words `w` are: (chunks, index, chunk, match)."""
    rx = words_rx(w)
    hits = [(cs, i, c, m) for _, _, cs in pcs for i, c in enumerate(cs) for m in rx.finditer(c["text"])]
    if len(hits) != 1:
        problems.append(f"{what} «{norm(w)}» found {len(hits)} times")
        return None
    return hits[0]


def omit(sec: dict, pcs: list, problems: list[str]) -> None:
    """`skip:` stretches of the source the booklet leaves out ({from: words, to: words}, `to` included;
    without `from` from the start of its paragraph, without `to` to its end), marked [...] where they were."""
    name = sec.get("title", "?")
    for sk in sec.get("skip") or []:
        if not isinstance(sk, dict) or not (sk.get("from") or sk.get("to")):
            problems.append(f"{name}: a skip without from: or to: {sk}")
            continue
        a = find_once(pcs, sk["from"], f"{name}: skip from", problems) if sk.get("from") else None
        b = find_once(pcs, sk["to"], f"{name}: skip to", problems) if sk.get("to") else None
        if (sk.get("from") and not a) or (sk.get("to") and not b):
            continue
        a = a or (b[0], b[1], b[2], None)
        b = b or (a[0], a[1], a[2], None)
        cs, i, ci, ma = a
        cs2, j, cj, mb = b
        if cs is not cs2 or j < i or (i == j and ma and mb and mb.end() < ma.start()):
            problems.append(f"{name}: skip «{sk.get('from') or sk.get('to')}»: its end is not after its start")
            continue
        head = ci["text"][:ma.start()].rstrip() if ma else ""
        tail = cj["text"][mb.end():].lstrip() if mb else ""
        if i == j:
            ci["text"] = f"{head} {OMIT} {tail}".strip()
            continue
        del cs[i + 1:j]
        if head:
            ci["text"] = f"{head} {OMIT}"
            cj["text"] = tail
        else:
            ci["text"] = ""
            cj["text"] = f"{OMIT} {tail}".strip()
    for _, _, cs in pcs:                    # a paragraph left out whole: its mark opens the next one
        out = []
        carry = False
        for c in cs:
            if not c["text"].replace(OMIT, "").strip():
                if c["text"]:
                    carry = True
                continue
            if carry and not c["text"].startswith(OMIT) and not c["text"].startswith("⟦"):
                c["text"] = f"{OMIT} {c['text']}"
            carry = False
            out.append(c)
        if carry and out and not out[-1]["text"].endswith(OMIT):
            out[-1]["text"] += f" {OMIT}"
        cs[:] = out


def place_lines(sec: dict, pcs: list, problems: list[str]) -> None:
    """`lines:` a list or a parallel series in the source set one item to a line: from the words `at:`, a
    new line at each of `breaks:` (or after each `sep:`), until the words `end:` (or the end of the
    paragraph). `grid: N` sets the lines in N columns (a list of short phrases)."""
    name = sec.get("title", "?")
    for k, item in enumerate(sec.get("lines") or []):
        hit = find_once(pcs, item["at"], f"{name}: lines at", problems)
        if not hit:
            continue
        cs, i, c, m = hit
        t = c["text"]
        e = len(t)
        if item.get("end"):
            me = list(words_rx(item["end"]).finditer(t))
            me = [x for x in me if x.start() > m.start()]
            if len(me) != 1:
                problems.append(f"{name}: lines end «{item['end']}» found {len(me)} times after its start")
                continue
            e = me[0].start()
        body = t[m.start():e]
        if item.get("sep"):
            sep = item["sep"]
            parts = [x.strip() for x in body.split(sep)]
            items = [x + (sep if n < len(parts) - 1 and not item.get("grid") else "") for n, x in enumerate(parts)]
            items = [x for x in items if x.strip(sep + " ")]
        else:
            cuts = [0]
            for w in item.get("breaks") or []:
                mb = [x for x in words_rx(w).finditer(body) if x.start() > cuts[-1]]
                if not mb:
                    problems.append(f"{name}: lines break «{w}» not found after the one before it")
                    break
                cuts.append(mb[0].start())
            cuts.append(len(body))
            items = [body[x:y].strip() for x, y in zip(cuts, cuts[1:])]
        before, after = t[:m.start()].rstrip(), t[e:].lstrip()
        if before and not before.replace(OMIT, "").strip():        # only the mark of an omission: it opens the list
            body, before = f"{OMIT} {body}", ""
            items[0] = f"{OMIT} {items[0]}"
        new = []
        if before:
            c["text"] = before
            new.append(c)
        group = f"{name}#{k}"
        for n, x in enumerate(items):
            d = c if (not before and n == 0) else {"addr": c["addr"], "notes": [], "cut": [], "en": [], "first": False,
                                                   "brk": True}
            d.update({"text": x, "ln": group, "grid": item.get("grid")})
            new.append(d)
        if after:
            new.append({"addr": c["addr"], "text": after, "notes": [], "cut": [], "en": [], "first": False, "brk": True})
        cs[i:i + 1] = new


def place_shows(sec: dict, pcs: list, problems: list[str]) -> None:
    """`show:` a small display of the booklet's own beside the text, after the paragraph (or the list) with
    the words `after:`: `rows:` (with `head:`) a table, `eq:` lines of a reckoning, `title:` above it."""
    name = sec.get("title", "?")
    for item in sec.get("show") or []:
        hit = find_once(pcs, item["after"], f"{name}: show after", problems)
        if hit:
            hit[2].setdefault("shows", []).append(item)


def place_hebrew(sec: dict, pcs: list, problems: list[str]) -> None:
    """A Hebrew section's notes (before the passage that starts with `at:`, splitting a paragraph there)
    and glosses (after the words `after:`), each found exactly once in the section's text; before them
    its omissions, and after the notes its lists and displays."""
    name = sec.get("title", "?")
    omit(sec, pcs, problems)
    for item in sec.get("notes") or []:
        at = norm(item["at"])
        rx = re.compile(r"\s+".join(map(re.escape, at.split(" "))))
        hits = [(cs, i, c, m) for _, _, cs in pcs for i, c in enumerate(cs) for m in rx.finditer(c["text"])]
        if len(hits) != 1:
            problems.append(f"{name}: note at «{at}» found {len(hits)} times")
            continue
        cs, i, c, m = hits[0]
        t = c["text"]
        before, after = t[:m.start()].rstrip(), t[m.start():].lstrip()
        note = [norm(item["note"])] if item.get("note") else []      # no note: only a break in the text
        if not before.replace(OMIT, "").strip():
            c["notes"] += note
            continue
        if "⟦" in before and "⟧" not in before.split("⟦")[-1]:
            problems.append(f"{name}: note at «{at}» falls inside a chart")
            continue
        c["text"] = before
        cs.insert(i + 1, {"addr": c["addr"], "text": after, "notes": note, "cut": [], "en": [], "first": False,
                          "brk": True})
    place_lines(sec, pcs, problems)
    place_shows(sec, pcs, problems)
    for g in sec.get("glosses") or []:
        w = norm(g["after"])
        rx = re.compile(r"\s+".join(map(re.escape, w.split(" "))))
        hits = [(c, m) for _, _, cs in pcs for c in cs for m in rx.finditer(c["text"])]
        if len(hits) != 1:
            problems.append(f"{name}: gloss after «{w}» found {len(hits)} times")
            continue
        c, m = hits[0]
        c.setdefault("glosses", []).append(norm(g["gloss"]))
        n = len(c["glosses"]) - 1
        i = m.end()
        c["text"] = c["text"][:i] + f"{GL_OPEN}{n}{GL_CLOSE}" + c["text"][i:]


def with_glosses(s: str, c: dict, md: bool = False) -> str:
    def rep(m):
        g = c.get("glosses", [])[int(m.group(1))]
        return f" [{g}]" if md else f' <span class="gl">[{html.escape(g)}]</span>'
    s = re.sub(GL_OPEN + r"(\d+)" + GL_CLOSE, rep, s)
    if not md:                             # the mark never stands alone on a line
        s = s.replace(" " + OMIT, "\u00a0" + OMIT).replace(OMIT + " ", OMIT + "\u00a0")
    return s.replace(OMIT, "[...]" if md else '<span class="om">[...]</span>')


def show_html(item: dict) -> tuple[list[str], list[str]]:
    """A display of the booklet's own: a small table or the lines of a reckoning, framed."""
    h = ['<div class="show">']
    md = []
    if item.get("title"):
        h.append(f'<p class="sht">{html.escape(item["title"])}</p>')
        md.append(f"**{item['title']}**")
    if item.get("rows"):
        h.append("<table>")
        if item.get("head"):
            h.append("<tr>" + "".join(f"<th>{html.escape(str(x))}</th>" for x in item["head"]) + "</tr>")
            md += ["| " + " | ".join(map(str, item["head"])) + " |", "|" + "---|" * len(item["head"])]
        for r in item["rows"]:
            h.append("<tr>" + "".join(f"<td>{html.escape(str(x)).replace(chr(10), '<br>')}</td>" for x in r)
                     + "</tr>")
            md.append("| " + " | ".join(str(x).replace("\n", " ") for x in r) + " |")
        h.append("</table>")
    for line in item.get("eq") or []:
        h.append(f'<p class="eq">{html.escape(clean(line))}</p>')
        md += [clean(line), ""]
    h.append("</div>")
    return h, md + [""]


def words(cs: list[dict]) -> int:
    return sum(len(c["text"].split()) for c in cs)


# --- pages of the full pack --------------------------------------------------------------------------

def pack_pages(folder: Path) -> list[str] | None:
    pdf = OUT / f"{folder.name}.pdf"
    if not pdf.exists():
        return None
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return txt.split("\f")


def page_in_pack(pages: list[str] | None, st, addr: str) -> int | None:
    """The page of the full pack where a paragraph's address is printed (after the work's heading)."""
    if not pages:
        return None
    start = next((i for i, pg in enumerate(pages) if i > 2 and st.sid in pg.replace(" ", "")), None)
    if start is None:
        return None
    pat = re.compile(r"(?<![\w.(])" + re.escape(addr) + r"(?![\w.\-–])")   # the address label, not a range
    for i in range(start, len(pages)):
        if pat.search(pages[i]):
            return i + 1
    return None


# --- rendering -----------------------------------------------------------------------------------------

def clean(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def section_key(k: int) -> str:
    return f"§{k:02d}"


def quoted(q: dict, what: str, problems: list[str]) -> str:
    """A quotation's words, checked against the paragraph it is taken from."""
    text = clean(q["text"])
    try:
        st = stream_for(q["work"])
        para = tidy(st.rows[st.index[str(q["at"])]][1])
    except (KeyError, IndexError):
        problems.append(f"{what}: no paragraph {q.get('work')} {q.get('at')}")
        return text
    rest = clean(para)                       # words left out are marked [...]: each piece in order
    for piece in (x.strip() for x in text.split("[...]")):
        i = rest.find(piece)
        if i < 0:
            problems.append(f"{what}: not the words of {q['work']} {q['at']}: {piece}")
            break
        rest = rest[i + len(piece):]
    return text


def cover_html(sel: dict, problems: list[str]) -> list[str]:
    """The cover: בס"ד and the DRAFT stamp at the top, the headline and subheading, a drawing from the
    sources, a line of the text (checked), what the booklet holds, and the request to keep the page."""
    cv = sel.get("cover") or {}
    h = ['<section class="cover selcover">', '<div class="ctop">',
         f'<span class="bsd">{html.escape(cv.get("top", "בס״ד"))}</span>']
    if cv.get("stamp"):
        h.append(f'<span class="stamp">{html.escape(cv["stamp"])}</span>')
    h.append("</div>")
    h.append('<div class="chead">')
    if cv.get("eyebrow"):
        h.append(f'<p class="eyebrow">{html.escape(cv["eyebrow"])}</p>')
    h += [f'<h1>{html.escape(cv.get("headline", sel["title"]))}</h1>',
          f'<p class="sub">{html.escape(cv.get("subheading", sel["subtitle"]))}</p>']
    if cv.get("byline"):
        h.append(f'<p class="byline">{html.escape(cv["byline"])}</p>')
    h.append("</div>")
    if cv.get("figure"):
        f = RP.FIGURES / f'{cv["figure"]}.png'
        if not f.exists():
            problems.append(f"cover: no figure {f.relative_to(ROOT)}")
        rel = Path("../../..") / f.relative_to(ROOT)
        h.append(f'<figure class="cfig"><img src="{rel}" alt="{html.escape(cv.get("caption", ""))}">'
                 f'<figcaption>{html.escape(cv.get("caption", ""))}</figcaption></figure>')
    h.append('<div class="cbody">')
    if cv.get("quote"):
        q = cv["quote"]
        text = quoted(q, "cover quote", problems)
        h.append(f'<blockquote class="cq"><p>"{html.escape(text)}"</p>'
                 f'<p class="cqs">{html.escape(q.get("source", ""))}</p></blockquote>')
    lines = cv.get("contents") or []
    for line in [lines] if isinstance(lines, str) else lines:
        h.append(f'<p class="cline">{html.escape(clean(line))}</p>')
    h.append("</div>")
    if cv.get("footer"):
        h.append(f'<p class="kedusha">{html.escape(cv["footer"])}</p>')
    h.append("</section>")
    return h


QUOTE_RX = re.compile(r"(?:(?<=\s)|^)״([^״]+)״")


def back_html(sel: dict, problems: list[str]) -> tuple[list[str], list[str]]:
    """The back cover, its own page at the end: the text's best lines in its own words, to make the reader
    open it (Ronnie, 2026-12-03: "give me the best inner pearls"). A heading and subheading, each a
    quotation (`{work, at, text}`, checked) or plain words, with a `source:` line under them; `blocks`, each
    a `quote:` displayed (checked) or a `p:` whose every ״...״ is found in a paragraph its `from:` names;
    a `list` after the lead (`title`, `items`, `close`, `source`; an item a quotation or plain words found at
    the list's own `work` and `at`); and the brand with the QR code to the site."""
    bk = sel["back"]

    def line(x, what: str) -> str:
        return f"״{quoted(x, what, problems)}״" if isinstance(x, dict) else clean(x)

    def om(t: str, breaks: list | None = None) -> str:   # displayed: a word that opens a phrase never
        t = html.escape(t)                                # ends a line; `breaks:` words open a new line
        for b in breaks or []:
            if " " + html.escape(b) not in t:
                problems.append(f"back: no break before {b}")
            t = t.replace(" " + html.escape(b), "<br>" + html.escape(b), 1)
        t = re.sub(r"(^|\s|>)(על|אל|את|עם|מן|כי|אם|לא|או|גם|כל|כדי) ", "\\1\\2\u00a0", t)
        return t.replace("[...]", '<span class="om">[...]</span>')

    h, md = ['<section class="back">'], []
    if bk.get("lead"):                       # the opening, above the heading: the author's own words
        q = bk["lead"]
        text = quoted(q, "back lead", problems)
        lead = om(text, q.get("breaks"))
        h.append(f'<blockquote class="bklead"><p>״{lead}״</p>'
                 f'<p class="bkqs">{html.escape(q.get("source", ""))}</p></blockquote>')
        md += [f"> {text}", ">", f"> — {q.get('source', '')}", ""]
    if bk.get("list"):                       # after the lead: what the text says the one who knows gains
        lst = bk["list"]

        def item(x, what: str) -> str:       # a plain string takes the list's own work and address
            q = x if isinstance(x, dict) else {"work": lst["work"], "at": lst["at"], "text": x}
            return quoted(q, what, problems)

        h.append('<div class="bklist">')
        if lst.get("title"):
            t = item(lst["title"], "back list title")
            h.append(f'<p class="bklt">״{om(t)}״</p>')
            md += [f"**{t}**", ""]
        h.append('<ul class="bkl">')
        for x in lst.get("items") or []:
            t = item(x, "back list item")
            h.append(f"<li>{om(t)}</li>")
            md.append(f"- {t}")
        h.append("</ul>")
        md.append("")
        if lst.get("close"):
            t = item(lst["close"], "back list close")
            h.append(f'<p class="bklc">״{om(t)}״</p>')
            md += [f"> {t}", ""]
        if lst.get("source"):
            h.append(f'<p class="bkqs">{html.escape(lst["source"])}</p>')
            md += [f"— {lst['source']}", ""]
        h.append("</div>")
    head = line(bk["headline"], "back headline")
    h += ['<div class="bkhead">', f'<h2 class="bkh">{om(head)}</h2>']
    md += [f"## {head}", ""]
    if bk.get("subheading"):
        sub = line(bk["subheading"], "back subheading")
        h.append(f'<p class="bks">{om(sub)}</p>')
        md += [f"*{sub}*", ""]
    if bk.get("source"):
        h.append(f'<p class="bksrc">{html.escape(bk["source"])}</p>')
        md += [bk["source"], ""]
    h += ["</div>", '<div class="bkbody">']
    for block in bk.get("blocks") or []:
        if block.get("p"):
            t = clean(block["p"])
            paras = []
            for ref in block.get("from") or []:
                try:
                    st = stream_for(ref["work"])
                    paras.append(clean(tidy(st.rows[st.index[str(ref["at"])]][1])))
                except (KeyError, IndexError):
                    problems.append(f"back: no paragraph {ref.get('work')} {ref.get('at')}")
            for m in QUOTE_RX.finditer(t):
                if not any(m.group(1) in p for p in paras):
                    problems.append(f"back: not the words of its sources: {m.group(1)}")
            h.append(f'<p class="bkp">{html.escape(t)}</p>')
            md += [t, ""]
        if block.get("quote"):
            q = block["quote"]
            text = quoted(q, "back quote", problems)
            h.append(f'<blockquote class="bkq"><p>״{om(text, q.get("breaks"))}״</p>'
                     f'<p class="bkqs">{html.escape(q.get("source", ""))}</p></blockquote>')
            md += [f"> {text}", ">", f"> — {q.get('source', '')}", ""]
    h += ["</div>", '<div class="bkfoot">']
    if bk.get("brand"):
        h.append(f'<p class="bkbrand">{html.escape(bk["brand"])}</p>')
        md += [bk["brand"], ""]
    if bk.get("tagline"):
        h.append(f'<p class="bktag">{html.escape(bk["tagline"])}</p>')
        md += [bk["tagline"], ""]
    if bk.get("qr"):
        f = ROOT / "templates" / bk["qr"]
        if not f.exists():
            problems.append(f"back: no QR code {f.relative_to(ROOT)}")
        h.append(f'<img class="bkqr" src="{Path("../../..") / f.relative_to(ROOT)}" alt="">')
    if bk.get("qrcap"):
        h.append(f'<p class="bkcap">{html.escape(bk["qrcap"])}</p>')
        md += [bk["qrcap"], ""]
    h += ["</div>", "</section>"]
    return h, md


HEB_LETTER = re.compile(r"[א-ת]")
GEMATRIA = dict(zip("אבגדהוזחטיכלמנסעפצקרשתךםןףץ",
                    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400,
                     20, 40, 50, 80, 90]))


def gershayim(t: str) -> str:
    """A number or abbreviation in letters displayed with ׳ and ״ (ס' → ס׳, כה"ן → כה״ן), not quote marks."""
    t = re.sub(r'(?<=[א-ת])"(?=[א-ת])', "״", t)
    return re.sub(r"(?<=[א-ת])'(?![א-ת])", "׳", t)


def close_html(cl: dict, problems: list[str], cls: str = "close") -> tuple[list[str], list[str]]:
    """`close:` the booklet's last words, under the last section on its own page, before the end pages,
    its parts in the order the plan gives them. `quote:` a passage of the text, checked like the cover's,
    `breaks:` the words that open a new line, `bold: quoted` its ״...״ verses in bold, with its `source`.
    `verses:` a verse set as a picture, a line to a verse (`lines:`, as the Masoretic text prints them, vowels
    and cantillation), under each line its words and letters as the script counts them (the points and marks
    are not letters, a maqaf parts two words, a paseq is no word) and their sum after the last; `equals:` a
    word whose gematria the script checks against words + letters, printed at the end of the sum; `note:` a
    quotation under it (checked, with its `source`); `source:` the verses' place. `end:` takes the same parts
    and prints them after the end pages, on the last of them (class `cls`)."""
    h, md = [f'<section class="{cls}">'], []

    def quote_html(q: dict, cls: str, what: str) -> None:
        nonlocal md
        text = quoted(q, what, problems)
        lines = [text]                       # `breaks:` the words that open a new line, each found once
        for b in q.get("breaks") or []:
            last = lines[-1]
            if last.count(" " + b) != 1:
                problems.append(f"{what}: break before «{b}» found {last.count(' ' + b)} times")
                continue
            i = last.index(" " + b)
            lines[-1:] = [last[:i], last[i + 1:]]

        def show(x: str) -> str:
            x = html.escape(gershayim(x))
            if q.get("bold") == "quoted":    # the verses the passage quotes, in bold
                x = re.sub(r"&quot;([^&]+?)&quot;", r'<b>"\1"</b>', x)
            return x
        h.append(f'<blockquote class="{cls}">' + "".join(f"<p>{show(x)}</p>" for x in lines)
                 + f'<p class="cqs">{html.escape(q.get("source", ""))}</p></blockquote>')
        md += [f"> {gershayim(x)}" for x in lines] + [">", f"> — {q.get('source', '')}", ""]

    for key, item in cl.items():
        if key == "quote":
            quote_html(item, "cq", "close quote")
        elif key == "verses":
            h.append('<div class="cv">')
            tw = tl = 0
            for line in item.get("lines") or []:
                line = clean(line)
                w = len([x for x in re.split(r"[\s־]+", line) if HEB_LETTER.search(x)])
                n = len(HEB_LETTER.findall(line))
                tw, tl = tw + w, tl + n
                h += [f'<p class="cvl">{html.escape(line)}</p>', f'<p class="cvn">{w} תיבות · {n} אותיות</p>']
                md += [f"**{line}**", "", f"{w} תיבות · {n} אותיות", ""]
            if item.get("count", True) and len(item.get("lines") or []) > 1:
                total = f"{tw} תיבות + {tl} אותיות" if item.get("equals") else f"{tw} תיבות · {tl} אותיות"
                if item.get("equals"):
                    word = item["equals"]
                    val = sum(GEMATRIA.get(c, 0) for c in word)
                    if val != tw + tl:
                        problems.append(f"close verses: {word} is {val}, not {tw} + {tl} = {tw + tl}")
                    total += f" = {tw + tl} = {word}"
                h.append(f'<p class="cvt">{html.escape(total)}</p>')
                md += [total, ""]
            if item.get("note"):
                quote_html(item["note"], "cvq", "close verses note")
            if item.get("source"):
                h.append(f'<p class="cvs">{html.escape(item["source"])}</p>')
                md += [f"({item['source']})", ""]
            h.append("</div>")
        else:
            problems.append(f"close: unknown part {key}")
    h.append("</section>")
    return h, md


def a5_style(sel: dict) -> str:
    """`page: A5`: the booklet's own page, so that it prints 1:1 on A4 sheets folded in half and stapled
    (as פדה בשלום, templates/biur-booklet.css) instead of an A4 page shrunk by the printer's booklet mode.
    The whole A4 design is scaled by `zoom:` (default 0.765: the 17pt body prints at 13pt); the margins
    and the page number are A5's own."""
    z = float(sel.get("zoom", 0.765))
    # The zoom is on <body>, so that the @page margins and the page number stay as given: פדה בשלום's own
    # (templates/biur-booklet.css: 16mm 15mm 17mm 15mm, the number 10.5pt). Zooming <html> scaled the
    # margins too. Chrome sets the text column 2.8mm left of centre on this page (measured from the ink,
    # 2026-12-05), so the sides are given 2.8mm apart to print the column at 15mm and 15mm.
    t, sd, bt = 16, 15, 17
    return ('<style>@page { size: A5; '
            f'margin: {t}mm {sd - 2.8}mm {bt}mm {sd + 2.8}mm; @bottom-center {{ font-size: 10.5pt; }} }} '
            f'body {{ zoom: {z}; }} '
            # the cover and the back fill one page: A5's height in the zoomed units, less a hair
            f'.selcover {{ height: {(210 - t - bt) / z - 2:.0f}mm; }} .opening {{ padding-top: 10mm; }} '
            f'.back {{ zoom: 0.93; height: {((210 - t - bt) / z - 2) / 0.93:.0f}mm; }}</style>')


def render(folder: Path, sel: dict, built: list, pats: list, pages: dict | None,
           pack: list[str] | None, problems: list[str]) -> tuple[str, str]:
    css = Path("../../../templates/reading-pack.css")
    he = sel.get("lang") == "he"
    body = "sel" + (" he" if he else "") + (" bw" if sel.get("bw") else "")
    h = ['<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">',
         f'<title>{html.escape(sel["title"])}</title><link rel="stylesheet" href="{css}">'
         + (a5_style(sel) if sel.get("page") == "A5" else "") + f'</head><body class="{body}">']

    def prose(t: str, cls: str) -> str:
        """A paragraph of the booklet's own: Hebrew as it is, English set left to right."""
        return f'<p class="{cls}">{html.escape(clean(t))}</p>' if he else \
            f'<p class="{cls}" dir="ltr">{RP.mixed(clean(t))}</p>'

    def part_of(st, addr: str) -> str:
        """The part of a work a passage is in (שומר מצוה's gates), from the plan's `where:`."""
        marks = (sel.get("where") or {}).get(st.sid) or []
        num = lambda a: float(re.sub(r"[^\d.]", "", str(a)) or 0)
        name = ""
        for a, label in marks:
            if num(addr) >= num(a):
                name = label
        return name
    h += cover_html(sel, problems)
    md = ["---", f'title: "{sel["title"]}"', f'subtitle: "{sel["subtitle"]}"',
          "generated_by: scripts/build-reading-selection.py (do not edit; edit the selection's yaml and rerun)",
          "---", "", f"# {sel['title']}", "", sel["subtitle"], "", clean(sel.get("about")), ""]

    def pg(key) -> str:
        return RP.heb_num(pages[key]) if pages and key in pages else ""

    h.append('<section class="contents"><h2>תוכן</h2>')
    md += ["## תוכן", ""]
    for part in built:
        h.append(f'<p class="cpart">{html.escape(part["title"])}</p><ol>')
        md.append(f"**{part['title']}**")
        for sec in part["sections"]:
            h.append(f'<li><span class="n">{RP.heb_num(sec["n"])}</span><span class="w">{html.escape(sec["title"])}</span>'
                     f'<span class="cnt">{html.escape(sec["sources"])}</span><span class="pg">{pg(sec["key"])}</span></li>')
            md.append(f"{sec['n']}. {sec['title']} ({sec['sources']})")
        h.append("</ol>")
        md.append("")
    ends = [pa for pa in sel.get("after") or [] if pa.get("title")]
    if ends:
        h.append('<ol class="ends">')
        for pa in ends:
            h.append(f'<li><span class="n"></span><span class="w">{html.escape(pa["title"])}</span>'
                     f'<span class="cnt"></span><span class="pg">{pg("after:" + pa["title"])}</span></li>')
            md.append(f"{pa['title']}")
        h.append("</ol>")
        md.append("")
    h.append("</section>")

    def at_page(t: str) -> str:
        """`{page:<title>}`: the page an `after:` page starts on (blank on the first pass)."""
        return re.sub(r"\{page:([^}]*)\}", lambda m: pg("after:" + m.group(1).strip()), t)

    def extra_pages(plan_pages: list, cls: str) -> None:
        """Pages of the booklet's own, before the text (how to read it) or after it (its terms)."""
        nonlocal md
        for page in plan_pages:
            h.append(f'<section class="{cls}">')
            if page.get("title"):
                h.append(f'<h2 class="bt">{html.escape(page["title"])}</h2>')
                md += [f"## {page['title']}", ""]
            for block in page.get("blocks") or []:
                if block.get("h"):
                    h.append(f'<h3 class="bh">{html.escape(block["h"])}</h3>')
                    md += [f"### {block['h']}", ""]
                if block.get("p"):
                    h.append(prose(at_page(block["p"]), "bp"))
                    md += [clean(at_page(block["p"])), ""]
                if block.get("terms"):
                    h.append('<dl class="terms">')
                    for term, expl in block["terms"]:
                        h.append(f'<div><dt>{html.escape(term)}</dt><dd>{html.escape(clean(expl))}</dd></div>')
                        md.append(f"- **{term}**: {clean(expl)}")
                    h.append("</dl>")
                    md.append("")
            h.append("</section>")

    extra_pages(sel.get("before") or [], "before")

    if any(sel.get(k) for k in ("epigraph", "order", "about")):
        h.append('<section class="opening">')
    if sel.get("epigraph"):
        ep = sel["epigraph"]
        st = stream_for(ep["work"])
        text = quoted(ep, "epigraph", problems)
        h += [f'<blockquote class="epi"><p>{html.escape(text)}</p>',
              f'<p class="epis">{html.escape(st.title)}</p></blockquote>']
        md += [f"> {text}", ">", f"> — {st.title}", ""]
    if sel.get("order"):
        h.append(prose(sel["order"], "order"))
        md += [clean(sel["order"]), ""]
    if sel.get("about"):
        h.append(prose(sel["about"], "about"))
    if any(sel.get(k) for k in ("epigraph", "order", "about")):
        h.append("</section>")

    for part in built:
        h += ['<section class="part">', f'<h2 class="pt">{html.escape(part["title"])}</h2>']
        md += [f"## {part['title']}", ""]
        if part.get("subtitle"):
            h.append(f'<p class="pts">{html.escape(part["subtitle"])}</p>')
            md += [f"*{part['subtitle']}*", ""]
        if part.get("intro"):
            h.append(prose(part["intro"], "pti"))
            md += [clean(part["intro"]), ""]
        for sec in part["sections"]:
            h += [f'<section class="ssec" id="s{sec["n"]}">',
                  f'<h2 class="st"><span class="sn">{RP.heb_num(sec["n"])}</span>{html.escape(sec["title"])}</h2>']
            md += [f"### {sec['n']}. {sec['title']}", ""]
            if sec.get("points"):                  # the bottom line, in points, before the text
                h.append('<div class="sum">' + (f'<p class="suml">{html.escape(sel.get("points_label", ""))}</p>'
                                                 if sel.get("points_label") else "") + '<ul>')
                for pt in sec["points"]:
                    h.append(f"<li>{html.escape(clean(pt))}</li>")
                    md.append(f"- {clean(pt)}")
                h.append("</ul></div>")
                md.append("")
            if sec.get("lead"):
                key = "" if he else f' <span class="key">{sec["key"]}</span>'
                h.append(prose(sec["lead"], "lead").replace("</p>", f"{key}</p>"))
                md += [f"*{clean(sec['lead'])}*", ""]
            prev_where = None
            for k, (st, piece, cs) in enumerate(sec["pieces"]):
                if not cs:
                    continue
                last = (cs[-1].get("joined") or [cs[-1]["addr"]])[-1]     # a joined paragraph ends the range
                rng = cs[0]["addr"] + ("" if last == cs[0]["addr"] else f"–{last}")
                ppage = page_in_pack(pack, st, cs[0]["addr"])
                if he:
                    gate = part_of(st, cs[0]["addr"])
                    where = "מתוך " + html.escape(st.title) + (f" · {html.escape(gate)}" if gate else "")
                else:
                    where = html.escape(st.title) + f' · <span dir="ltr">{rng}</span>'
                    if ppage:
                        where += f'<span class="pp">בחבילה המלאה עמ׳ {RP.heb_num(ppage)}</span>'
                same = he and k > 0 and (st.sid, where) == prev_where
                if k > 0 and (same or not he):    # a skip within one gate: the mark alone; else the new heading
                    h.append('<p class="gap">*  *  *</p>')
                if not same:
                    h.append(f'<p class="where">{where}</p>')
                prev_where = (st.sid, where)
                md += [f"**{st.title} · {rng}**" + (f" (full pack p. {ppage})" if ppage else ""), ""]
                group, waiting = None, []          # an open list of lines, and displays waiting for its end

                def close_group():
                    nonlocal group, waiting
                    if group:
                        h.append("</div>")
                    group = None
                    for item in waiting:
                        sh, smd = show_html(item)
                        h.extend(sh)
                        md.extend(smd)
                    waiting = []
                for c in cs:
                    if c.get("ln") != group:
                        close_group()
                    for note in c["notes"]:
                        h.append(prose(note, "gn"))
                        md += [f"> *{note}*", ""]
                    if c.get("ln") and c["ln"] != group:
                        group = c["ln"]
                        cols = c.get("grid")
                        h.append(f'<div class="ls{" grid" if cols else ""}"'
                                 + (f' style="column-count:{int(cols)}"' if cols else "") + ">")
                    lead = f'<span class="ad" dir="ltr">{c["addr"]}</span> ' if c["first"] and not he else ""
                    ph, pmd = RP.piece_html(c["text"], pats, lead, not c["first"] and not c.get("brk"), problems,
                                            f"{st.sid} {c['addr']}")
                    if len(c["text"].split()) <= 12 and c["text"].startswith("השער"):   # a gate's heading
                        ph = [x.replace('<p class="t', '<p class="t hd', 1) for x in ph]
                    if c.get("ln"):
                        ph = [x.replace('<p class="t cont"', '<p class="t ln"', 1) for x in ph]
                        pmd = [("- " + x) if x.strip() else x for x in pmd]
                    h += [with_glosses(x, c) for x in ph]
                    md += [with_glosses(x, c, md=True) for x in pmd]
                    waiting += c.get("shows") or []
                    if not group:
                        close_group()
                close_group()
            h += ['<div class="end"></div>', "</section>"]
        h.append("</section>")
    if sel.get("close"):                     # under the last section, on its page
        ch, cmd = close_html(sel["close"], problems)
        h += ch
        md += cmd
    extra_pages(sel.get("after") or [], "before after")
    if sel.get("end"):                       # under the end pages, on the last of them
        ch, cmd = close_html(sel["end"], problems, "close tail")
        h += ch
        md += cmd
    if sel.get("back"):
        bh, bmd = back_html(sel, problems)
        h += bh
        md += bmd
    h.append("</body></html>")
    page = "\n".join(h)
    for name in sel.get("plates") or []:     # a drawing set alone, centred, on its own page
        tag = f'<figure class="chart"><img src="../../../sources/abulafia/gross/figures/{name}.png"'
        if page.count(tag) != 1:
            problems.append(f"plates: {name} found {page.count(tag)} times")
        page = page.replace(tag, tag.replace('class="chart"', 'class="chart plate"'))
    return page, "\n".join(md) + "\n"


def page_of_sections(pdf: Path, built: list, he: bool = False, ends: tuple = ()) -> dict[str, int]:
    if he:          # no key prints in a Hebrew edition: find each section's title among the headings
        import fitz
        doc, found = fitz.open(str(pdf)), {}
        heads = []
        lim = 20 * (0.765 if doc[0].rect.width < 500 else 1)     # an A5 page (`page: A5`) is zoomed down
        for i, page in enumerate(doc, 1):
            spans = [sp["text"] for b in page.get_text("dict")["blocks"] for ln in b.get("lines", [])
                     for sp in ln["spans"] if sp["size"] >= lim]
            heads.append((i, re.sub(r"\s+", "", "".join(spans))))
        for part in built:
            for sec in part["sections"]:
                t = re.sub(r"\s+", "", sec["title"])
                i = next((i for i, hd in heads if i > 2 and t in hd), None)
                if i:
                    found[sec["key"]] = i
        for title in ends:                      # an `after:` page: its title's last place among the headings
            t = re.sub(r"\s+", "", title)
            i = next((i for i, hd in reversed(heads) if i > 3 and t in hd), None)
            if i:
                found["after:" + title] = i
        return found
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    pages = txt.split("\f")
    found = {}
    for part in built:
        for sec in part["sections"]:
            i = next((i for i, pg in enumerate(pages, 1) if i > 2 and sec["key"] in pg), None)
            if i:
                found[sec["key"]] = i
    return found


def load_plan(sel_path: Path, problems: list[str]) -> dict:
    """A selection; a Hebrew edition takes its base's pieces, part by part and section by section."""
    sel = yaml.safe_load(sel_path.read_text(encoding="utf-8"))
    if not sel.get("base"):
        return sel
    base = yaml.safe_load((sel_path.parent / sel["base"]).read_text(encoding="utf-8"))
    parts = sel.get("parts") or []
    if len(parts) != len(base["parts"]):
        problems.append(f"{sel_path.name}: {len(parts)} parts, the base has {len(base['parts'])}")
    for bpart, part in zip(base["parts"], parts):
        secs = part.get("sections") or []
        if len(secs) != len(bpart["sections"]):
            problems.append(f"{part.get('title')}: {len(secs)} sections, the base has {len(bpart['sections'])}")
        for bsec, sec in zip(bpart["sections"], secs):
            sec.setdefault("title", bsec["title"])
            sec["pieces"] = bsec["pieces"]
        part["sections"] = [s for s in secs if not s.get("drop")]   # `drop: true`: left out of this edition
    return sel


def build(sel_path: Path) -> tuple[Path, dict, list, list[str]]:
    folder = sel_path.parent.parent
    problems: list[str] = []
    sel = load_plan(sel_path, problems)
    he = sel.get("lang") == "he"
    guide = RP.load_guide(folder)
    built, n = [], 0
    for part in sel["parts"]:
        bp = {k: part.get(k) for k in ("title", "subtitle", "intro")}
        bp["sections"] = []
        for sec in part["sections"]:
            n += 1
            pcs = []
            for piece in sec["pieces"]:
                try:
                    st = stream_for(piece["work"])
                except KeyError as e:
                    problems.append(str(e))
                    continue
                pcs.append((st, piece, chunks(st, piece, guide, problems, he)))
            if he:
                place_hebrew(sec, pcs, problems)
            titles = []
            for st, _, _ in pcs:
                if st.title not in titles:
                    titles.append(st.title)
            bp["sections"].append({"n": n, "key": section_key(n), "title": sec["title"], "lead": sec.get("lead"),
                                   "points": sec.get("points"), "pieces": pcs, "sources": ", ".join(titles)})
        built.append(bp)
    return folder, sel, built, problems


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    sel_path = (ROOT / args[0]).resolve()
    folder, sel, built, problems = build(sel_path)
    if sel.get("lang") == "he" and "--plan" in argv:
        print("■ a Hebrew note before it, □ the English guide had one there, † a gloss")
    if "--plan" in argv:
        total = 0
        for part in built:
            print(f"== {part['title']}")
            for sec in part["sections"]:
                w = sum(words(cs) for _, _, cs in sec["pieces"])
                total += w
                print(f"  {sec['n']:2d}. {sec['title']}  ({w} words)")
                for st, piece, cs in sec["pieces"]:
                    rng = f"{cs[0]['addr']}–{cs[-1]['addr']}" if cs else "?"
                    print(f"        {st.sid:20s} {rng:20s} {words(cs):5d} words, {sum(len(c['notes']) for c in cs)} notes")
                    for c in cs:
                        if sel.get("lang") == "he":
                            mark = "■" if c["notes"] else ("□" if c.get("en") else " ")
                            t = re.sub(GL_OPEN + r"\d+" + GL_CLOSE, "†", c["text"]).replace(OMIT, "[...]")
                            print(f"          {mark} {len(t.split()):3d}w  {t[:70]}")
                            continue
                        for d in c["cut"]:
                            print(f"          note dropped at {c['addr']}: {d[:90]}")
        print(f"total {total} words")
        for p in problems:
            print("✗", p)
        return 1 if problems else 0
    data = yaml.safe_load((folder / "places.yaml").read_text(encoding="utf-8"))
    pats = [re.compile(t) for t in data["terms"]]
    pack = pack_pages(folder)
    if pack is None:
        print(f"note: output/reading/{folder.name}.pdf not built; no pages of the full pack are given")
    page_html, md = render(folder, sel, built, pats, None, pack, problems)
    for p in problems:
        print("✗", p)
    if "--check" in argv:
        return 1 if problems else 0
    name = f"{folder.name}-{sel_path.stem}"
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    html_path, pdf_path = OUT / "html" / f"{name}.html", OUT / f"{name}.pdf"
    html_path.write_text(page_html, encoding="utf-8")
    R.print_pdf(html_path, pdf_path)
    he = sel.get("lang") == "he"
    ends = tuple(pa["title"] for pa in sel.get("after") or [] if pa.get("title"))
    pages = page_of_sections(pdf_path, built, he, ends)
    for _ in range(3):
        page_html, md = render(folder, sel, built, pats, pages, pack, [])
        html_path.write_text(page_html, encoding="utf-8")
        R.print_pdf(html_path, pdf_path)
        found = page_of_sections(pdf_path, built, he, ends)
        if found == pages:
            break
        pages = found
    missing = [sec["key"] for part in built for sec in part["sections"] if sec["key"] not in pages]
    if missing:
        print(f"✗ pages: no page found for sections {missing}")
    sel_path.with_suffix(".md").write_text(md, encoding="utf-8")
    info = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout
    print(f"{pdf_path.relative_to(ROOT)}: {re.search(r'Pages:\s+(\d+)', info).group(1)} pages; "
          f"{sel_path.with_suffix('.md').relative_to(ROOT)}")
    if "--png" in argv:
        png = OUT / "png" / name
        png.mkdir(parents=True, exist_ok=True)
        for f in png.glob("p-*.png"):
            f.unlink()
        subprocess.run(["pdftoppm", "-r", "60", "-png", str(pdf_path), str(png / "p")], check=True)
    return 1 if problems or missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
