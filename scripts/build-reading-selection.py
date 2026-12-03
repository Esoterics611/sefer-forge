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


def chunks(st, piece: dict, guide: dict, problems: list[str]) -> list[dict]:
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
            prev["cut"] = prev["cut"] + c["cut"]
            prev.setdefault("joined", []).append(c["addr"])
            continue
        out.append(c)
    return out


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
    if text not in clean(para):
        problems.append(f"{what}: not the words of {q['work']} {q['at']}: {text}")
    return text


def cover_html(sel: dict, problems: list[str]) -> list[str]:
    """The cover: בס"ד and the DRAFT stamp at the top, the headline and subheading, a drawing from the
    sources, a line of the text (checked), what the booklet holds, and the request to keep the page."""
    cv = sel.get("cover") or {}
    h = ['<section class="cover selcover">', '<div class="ctop">',
         f'<span class="bsd">{html.escape(cv.get("top", "בס״ד"))}</span>']
    if cv.get("stamp"):
        h.append(f'<span class="stamp" dir="ltr">{html.escape(cv["stamp"])}</span>')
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


def render(folder: Path, sel: dict, built: list, pats: list, pages: dict | None,
           pack: list[str] | None, problems: list[str]) -> tuple[str, str]:
    css = Path("../../../templates/reading-pack.css")
    h = ['<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">',
         f'<title>{html.escape(sel["title"])}</title><link rel="stylesheet" href="{css}"></head><body class="sel">']
    h += cover_html(sel, problems)
    md = ["---", f'title: "{sel["title"]}"', f'subtitle: "{sel["subtitle"]}"',
          "generated_by: scripts/build-reading-selection.py (do not edit; edit the selection's yaml and rerun)",
          "---", "", f"# {sel['title']}", "", sel["subtitle"], "", clean(sel["about"]), ""]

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
    h.append("</section>")

    h.append('<section class="opening">')
    if sel.get("epigraph"):
        ep = sel["epigraph"]
        st = stream_for(ep["work"])
        text = quoted(ep, "epigraph", problems)
        h += [f'<blockquote class="epi"><p>{html.escape(text)}</p>',
              f'<p class="epis">{html.escape(st.title)}</p></blockquote>']
        md += [f"> {text}", ">", f"> — {st.title}", ""]
    if sel.get("order"):
        h.append(f'<p class="order" dir="ltr">{RP.mixed(clean(sel["order"]))}</p>')
        md += [clean(sel["order"]), ""]
    if sel.get("about"):
        h.append(f'<p class="about" dir="ltr">{RP.mixed(clean(sel["about"]))}</p>')
    h.append("</section>")

    for part in built:
        h += ['<section class="part">', f'<h2 class="pt">{html.escape(part["title"])}</h2>']
        md += [f"## {part['title']}", ""]
        if part.get("subtitle"):
            h.append(f'<p class="pts">{html.escape(part["subtitle"])}</p>')
            md += [f"*{part['subtitle']}*", ""]
        if part.get("intro"):
            h.append(f'<p class="pti" dir="ltr">{RP.mixed(clean(part["intro"]))}</p>')
            md += [clean(part["intro"]), ""]
        for sec in part["sections"]:
            h += [f'<section class="ssec" id="s{sec["n"]}">',
                  f'<h2 class="st"><span class="sn">{RP.heb_num(sec["n"])}</span>{html.escape(sec["title"])}</h2>',
                  f'<p class="lead" dir="ltr">{RP.mixed(clean(sec["lead"]))} <span class="key">{sec["key"]}</span></p>']
            md += [f"### {sec['n']}. {sec['title']}", "", f"*{clean(sec['lead'])}*", ""]
            for k, (st, piece, cs) in enumerate(sec["pieces"]):
                if not cs:
                    continue
                last = (cs[-1].get("joined") or [cs[-1]["addr"]])[-1]     # a joined paragraph ends the range
                rng = cs[0]["addr"] + ("" if last == cs[0]["addr"] else f"–{last}")
                ppage = page_in_pack(pack, st, cs[0]["addr"])
                where = html.escape(st.title) + f' · <span dir="ltr">{rng}</span>'
                if ppage:
                    where += f'<span class="pp">בחבילה המלאה עמ׳ {RP.heb_num(ppage)}</span>'
                if k > 0:
                    h.append('<p class="gap">*  *  *</p>')
                h.append(f'<p class="where">{where}</p>')
                md += [f"**{st.title} · {rng}**" + (f" (full pack p. {ppage})" if ppage else ""), ""]
                for c in cs:
                    for note in c["notes"]:
                        h.append(f'<p class="gn" dir="ltr">{RP.mixed(note)}</p>')
                        md += [f"> *{note}*", ""]
                    lead = f'<span class="ad" dir="ltr">{c["addr"]}</span> ' if c["first"] else ""
                    ph, pmd = RP.piece_html(c["text"], pats, lead, not c["first"], problems, f"{st.sid} {c['addr']}")
                    if len(c["text"].split()) <= 12 and c["text"].startswith("השער"):   # a gate's heading
                        ph = [x.replace('<p class="t', '<p class="t hd', 1) for x in ph]
                    h += ph
                    md += pmd
            h += ['<div class="end"></div>', "</section>"]
        h.append("</section>")
    h.append("</body></html>")
    return "\n".join(h), "\n".join(md) + "\n"


def page_of_sections(pdf: Path, built: list) -> dict[str, int]:
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    pages = txt.split("\f")
    found = {}
    for part in built:
        for sec in part["sections"]:
            i = next((i for i, pg in enumerate(pages, 1) if i > 2 and sec["key"] in pg), None)
            if i:
                found[sec["key"]] = i
    return found


def build(sel_path: Path) -> tuple[Path, dict, list, list[str]]:
    folder = sel_path.parent.parent
    sel = yaml.safe_load(sel_path.read_text(encoding="utf-8"))
    guide = RP.load_guide(folder)
    problems: list[str] = []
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
                pcs.append((st, piece, chunks(st, piece, guide, problems)))
            titles = []
            for st, _, _ in pcs:
                if st.title not in titles:
                    titles.append(st.title)
            bp["sections"].append({"n": n, "key": section_key(n), "title": sec["title"], "lead": sec["lead"],
                                   "pieces": pcs, "sources": ", ".join(titles)})
        built.append(bp)
    return folder, sel, built, problems


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    sel_path = (ROOT / args[0]).resolve()
    folder, sel, built, problems = build(sel_path)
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
    pages = page_of_sections(pdf_path, built)
    for _ in range(3):
        page_html, md = render(folder, sel, built, pats, pages, pack, [])
        html_path.write_text(page_html, encoding="utf-8")
        R.print_pdf(html_path, pdf_path)
        found = page_of_sections(pdf_path, built)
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
