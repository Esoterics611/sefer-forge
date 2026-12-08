#!/usr/bin/env python3
"""Print whole works from sources/ as one PDF of the raw source material of a discourse: the
texts themselves, part by part and work by work, each section headed, each paragraph with its
address, the printed edition's pages marked in the margin, the sources' own tables set as
tables. Nothing is added to the text and nothing is left out of a work it prints (a work may
be limited to some of its sections, and the plan says so on the work's opening page).

Usage:
    python scripts/build-source-pack.py discourses/009-chochmat-hatzeruf            # PDF
    python scripts/build-source-pack.py <discourse> --plan     # the works, sections and words
    python scripts/build-source-pack.py <discourse> --png      # also page images for checking

Reads <discourse>/source-pack.yaml:

    title, subtitle, about        the cover (about: English, how the texts were gathered)
    name                          the PDF's name (default: <discourse folder>-sources)
    parts:                        in order
      - title: "חלק א: ..."       Hebrew
        lead: "..."               English, a line or two under the part's title
        works:
          - work: <id>            a work of sources/sources.yaml
            title: "..."          optional, the title printed (default: the catalogue's)
            sections: [1, 2]      optional, the sections printed (default: every one)
            note: "..."           English: what the work is and what copy is printed

Writes output/reading/<name>.pdf (and its HTML under output/reading/html/). Rendering:
Chrome's headless print-to-PDF with a document outline (the parts, works and sections as PDF
bookmarks), templates/source-pack.css (A4, Frank Ruhl Libre). The contents' page numbers come
from a first printing (pdftotext). Proof with scripts/proof-pdf.py --profile source-pack.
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

OUT = ROOT / "output" / "reading"
PAGE = re.compile(r'<i data-overlay="Pages" data-value="([^"]+)"></i>')
PAGE_MARK = "⁣P{}⁣"                    # the edition's page, kept through clean()
PAGE_TOKEN = re.compile("⁣P(.+?)⁣")
CHART = RP.CHART
KEEP_WORDS, KEEP_MOST = 50, 220                 # a heading's first words kept with it, and at most


def text_of(raw: str) -> str:
    """A paragraph as it reads, the edition's page marks kept as tokens."""
    return S.clean(PAGE.sub(lambda m: " " + PAGE_MARK.format(m.group(1)) + " ", raw))


def section_key(addr: str) -> str:
    """The section a paragraph is in: the first part of a dotted address; one section for a
    work addressed by line (Gross's OCR, L1234)."""
    return "" if addr.startswith("L") else addr.split(".")[0]


def work_rows(entry: dict) -> list[tuple[str, str, str, str]]:
    """[(address, text, section key, section title)] of what the work prints."""
    w = entry["work"]
    want = {str(s) for s in entry.get("sections") or []}
    rows = []
    for addr, raw in S.paragraphs(w).items():
        key = section_key(addr)
        if want and key not in want:
            continue
        title = S.gate_title(w, addr) if key else ""
        if key and not title and key.isdigit():          # a chapter numbered, not named
            title = f"פרק {RP.heb_num(int(key))}'"
        rows.append((addr, text_of(raw), key, title))
    return rows


def plan(folder: Path) -> dict:
    cfg = yaml.safe_load((folder / "source-pack.yaml").read_text(encoding="utf-8"))
    cat = S.catalog()
    for part in cfg["parts"]:
        for e in part["works"]:
            if e["work"] not in cat:
                sys.exit(f"source-pack.yaml: {e['work']} is not in sources/sources.yaml")
            e["rows"] = work_rows(e)
            e.setdefault("title", cat[e["work"]]["title"])
            e["words"] = sum(len(PAGE_TOKEN.sub("", t).split()) for _, t, _, _ in e["rows"])
    return cfg


def sections(e: dict) -> list[tuple[str, str]]:
    """The work's sections in order: (key, title)."""
    out = []
    for _, _, key, title in e["rows"]:
        if not out or out[-1][0] != key:
            out.append((key, title))
    return out


def tag(e: dict, key: str) -> str:
    """The searchable label printed with a section's heading (pdftotext finds its page)."""
    return f"[{e['work']}§{key}]" if key else f"[{e['work']}]"


def unread(h: str) -> str:
    """A glyph the decoding of a PDF could not read (⁇), or an accent the decoding left with no
    letter under it, shown as a boxed question mark (to be read on the page); the double bar
    some tables print between groups (‖), which the house fonts lack, as two bars."""
    h = re.sub(r"(?:(?<=\s)|(?<=^))[\u0591-\u05af]", "⁇", h)
    return h.replace("⁇", '<span class="ur">?</span>').replace("‖", "||")


def para_html(addr: str, t: str, problems: list[str], where: str) -> list[str]:
    """A paragraph: its address, its text with the edition's pages in the margin, and any of
    the source's tables set apart."""
    out, pos, first = [], 0, True
    parts = []
    for m in CHART.finditer(t):
        parts += [("t", t[pos:m.start()]), ("c", m)]
        pos = m.end()
    parts.append(("t", t[pos:]))
    for kind, x in parts:
        if kind == "c":
            out.append(unread(RP.chart_html(x.group(1), x.group(2), problems, where)))
            first = False
            continue
        x = x.strip()
        if not x:
            continue
        body = []
        last = 0
        for m in PAGE_TOKEN.finditer(x):
            body.append(RP.symbols(html.escape(x[last:m.start()])))
            body.append(f'<span class="pm" dir="rtl">עמ\' {html.escape(m.group(1))}</span>')
            last = m.end()
        body.append(RP.symbols(html.escape(x[last:])))
        lead = f'<span class="ad" dir="ltr">{addr}</span> ' if first else ""
        cls = "t" if first else "t cont"
        out.append(f'<p class="{cls}">{lead}{unread("".join(body).strip())}</p>')
        first = False
    return out


def render(cfg: dict, pages: dict[str, int] | None, problems: list[str]) -> str:
    def pg(key: str) -> str:
        return RP.heb_num(pages[key]) if pages and key in pages else RP.PAGE_STANDIN

    css = Path("../../../templates/source-pack.css")
    h = ['<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">',
         f'<title>{html.escape(cfg["title"])}</title><link rel="stylesheet" href="{css}"></head><body>',
         '<section class="cover">', f'<h1 class="ct">{html.escape(cfg["title"])}</h1>',
         f'<p class="sub">{html.escape(cfg["subtitle"])}</p>']
    if cfg.get("proof"):
        h.append(f'<p class="proof" dir="ltr">{RP.mixed(cfg["proof"])}</p>')
    h += [f'<p class="about" dir="ltr">{RP.mixed(re.sub(r"\s+", " ", cfg["about"]).strip())}</p>', '</section>',
          '<section class="contents"><p class="cth">תוכן</p>']
    for i, part in enumerate(cfg["parts"]):
        h.append(f'<p class="cp"><span class="w">{html.escape(part["title"])}</span></p><ol>')
        for e in part["works"]:
            h.append(f'<li class="cw"><span class="w">{html.escape(e["title"])}</span>'
                     f'<span class="cnt">{e["words"]:,} מילים</span><span class="pg">{pg(e["work"])}</span></li>')
            secs = sections(e)
            if len(secs) > 1:
                for key, title in secs:
                    h.append(f'<li class="cs"><span class="w">{html.escape(title or key)}</span>'
                             f'<span class="pg">{pg(e["work"] + "§" + key)}</span></li>')
        h.append("</ol>")
    h.append("</section>")
    for part in cfg["parts"]:
        h += ['<section class="part">', f'<h1 class="pt">{html.escape(part["title"])}</h1>']
        if part.get("lead"):
            h.append(f'<p class="plead" dir="ltr">{RP.mixed(re.sub(r"\s+", " ", part["lead"]).strip())}</p>')
        h.append("</section>")
        for e in part["works"]:
            w = e["work"]
            h += [f'<section class="work" id="{w}">', f'<h2 class="wt">{html.escape(e["title"])}</h2>',
                  f'<p class="wkey" dir="ltr">{tag(e, "")}</p>']
            if e.get("note"):
                h.append(f'<p class="wnote" dir="ltr">{RP.mixed(re.sub(r"\s+", " ", e["note"]).strip())}</p>')
            rows, i, last = e["rows"], 0, None
            while i < len(rows):
                addr, t, key, title = rows[i]
                if key != last and (title or len(sections(e)) > 1):
                    # a heading is never left at the foot of a page: it is kept with the text after
                    # it, up to KEEP_WORDS words of it (whole paragraphs), if that is not too long
                    block, words, j = [], 0, i
                    while j < len(rows) and rows[j][2] == key and words < KEEP_WORDS:
                        words += len(rows[j][1].split())
                        block += para_html(rows[j][0], rows[j][1], problems, f"{w} {rows[j][0]}")
                        j += 1
                    head = (f'<h3 class="sec">{html.escape(title or key)}'
                            f' <span class="skey" dir="ltr">{tag(e, key)}</span></h3>')
                    if words <= KEEP_MOST:
                        h += ['<div class="keep">', head, *block, '</div>']
                        i = j
                    else:                         # the short lines before a long paragraph, with
                        h += ['<div class="keep">', head]   # the heading; the paragraph's first
                        while i < len(rows) - 1 and len(rows[i][1].split()) < KEEP_WORDS \
                                and rows[i + 1][2] == key:  # lines follow it (break-after: avoid)
                            h += para_html(rows[i][0], rows[i][1], problems, f"{w} {rows[i][0]}")
                            i += 1
                        h.append('</div>')
                        h += para_html(rows[i][0], rows[i][1], problems, f"{w} {rows[i][0]}")
                        i += 1
                else:
                    h += para_html(addr, t, problems, f"{w} {addr}")
                    i += 1
                last = key
            h.append('<div class="end"></div></section>')
    h.append("</body></html>")
    return "\n".join(h)


BIDI = re.compile(r"[\u200e\u200f\u202a-\u202e\u2066-\u2069\[\]]")


def find_pages(pdf: Path, cfg: dict) -> dict[str, int]:
    """The page each work and each section begins on, read from a printing: the label printed
    with its heading, its brackets and the bidi marks pdftotext adds taken away."""
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    pages = [BIDI.sub("", p) for p in txt.split("\f")]
    found: dict[str, int] = {}
    start = 3                                         # after the cover and the contents' first page
    for part in cfg["parts"]:
        for e in part["works"]:
            keys = [(e["work"], re.escape(e["work"]) + r"(?![§-])")]
            keys += [(e["work"] + "§" + k, re.escape(e["work"] + "§" + k) + r"(?!\d)") for k, _ in sections(e) if k]
            for key, pat in keys:
                rx = re.compile(pat)
                i = next((i for i in range(start, len(pages) + 1) if rx.search(pages[i - 1])), None)
                if i:
                    found[key] = i
                    start = i
    return found


def print_pdf(html_path: Path, pdf_path: Path) -> None:
    exe = RP.R.chrome()
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-sandbox",
                    "--allow-file-access-from-files", "--generate-pdf-document-outline",
                    f"--print-to-pdf={pdf_path.resolve()}", str(html_path.resolve())],
                   check=True, capture_output=True)
    if not pdf_path.exists():
        sys.exit(f"Chrome wrote no PDF for {html_path}")


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    folder = (ROOT / args[0]).resolve()
    cfg = plan(folder)
    if "--plan" in argv:
        total = 0
        for part in cfg["parts"]:
            print(part["title"])
            for e in part["works"]:
                total += e["words"]
                print(f"   {e['work']:28s} {e['words']:7,d} words  {len(e['rows']):4d} paragraphs  "
                      f"{len(sections(e)):3d} sections")
        print(f"total {total:,} words")
        return 0
    name = cfg.get("name") or f"{folder.name}-sources"
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    html_path, pdf_path = OUT / "html" / f"{name}.html", OUT / f"{name}.pdf"
    problems: list[str] = []
    html_path.write_text(render(cfg, None, problems), encoding="utf-8")
    for p in problems:
        print("✗", p)
    print_pdf(html_path, pdf_path)
    pages = find_pages(pdf_path, cfg)
    for _ in range(3):                                # until the pages printed are the pages found
        html_path.write_text(render(cfg, pages, []), encoding="utf-8")
        print_pdf(html_path, pdf_path)
        found = find_pages(pdf_path, cfg)
        if found == pages:
            break
        pages = found
    else:
        print("✗ pages: the contents did not settle on their page numbers")
    want = [e["work"] for part in cfg["parts"] for e in part["works"]]
    want += [e["work"] + "§" + k for part in cfg["parts"] for e in part["works"] for k, _ in sections(e) if k]
    missing = [k for k in want if k not in pages]
    if missing:
        print(f"✗ pages: no page found for {missing}")
    info = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout
    print(f"{pdf_path.relative_to(ROOT)}: {re.search(r'Pages:\s+(\d+)', info).group(1)} pages")
    if "--png" in argv:
        png = OUT / "png" / name
        png.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pdftoppm", "-r", "50", "-png", str(pdf_path), str(png / "p")], check=True)
    return 1 if problems or missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
