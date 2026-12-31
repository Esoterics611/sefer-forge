#!/usr/bin/env python3
"""Proof a printed PDF against docs/print-standard.md before anyone reads it.

Usage:
    python scripts/proof-pdf.py output/pamphlets/003-breishis-002.pdf
    python scripts/proof-pdf.py <pdf> --profile booklet      # pamphlet | booklet | booklet-latin | references | book
    python scripts/proof-pdf.py <pdf> --no-images            # skip the spread images

The profile follows the PDF's folder (output/pamphlets → pamphlet,
output/booklets → booklet, output/booklets/en|fr → booklet-latin, the English
and French booklets, left to right; output/references → references, a
session's reading pack; otherwise book). Fonts, palette and margins come
from the profile's stylesheet, so the proof always checks the design as it
stands. Page by page it checks:

  page size        every page the profile's size
  fonts            only the house fonts; for any other, which characters fell
                   back to it (a glyph missing from the house fonts); Type 3
                   fonts (bitmap-like, poor in print)
  colours          every text and drawing colour in the stylesheet's palette
  markup leaks     {dir=  ]{  :::  **  [^  <!--  -->  \\[  >  #  UNCLEAR  TODO in the text; # and > allowed in a program (a monospace line)
  margins          body text running past the side margins; body-size text in
                   the header or footer band
  stranded heads   a heading or ביאור label in the lowest quarter of a page
                   with fewer than two lines after it there
  thin pages       blank pages; pages with a line or two; a last page of
                   one or two lines
  half-empty pages a page inside a chapter whose ink (text, tables, figures)
                   stops above 60% of the text area, the next page not
                   opening a chapter or part: a block too tall for the space
                   left was carried over (an error for course-he, a warning
                   elsewhere; the course build reports them as it builds)
  running matter   a header on every page but the first; page numbers in
                   sequence (Hebrew letters for pamphlets)
  line starts      a line beginning with a dash, comma, full stop, colon or
                   semicolon
  Latin words      in the Hebrew text (not for booklet-latin)
  self-description a line where the document describes itself, its method or
                   its reader ("each explained from beginning to end", "every
                   quotation exact": scripts/check-self-description.py,
                   prompts/no-self-description.md)

Writes <pdf without .pdf>.proof.md (findings, fonts, sizes and colours used,
and a "Visual review" section for step 2 of the proof) and, unless
--no-images, two-page spreads at proof resolution under <pdf folder>/proof/,
as the printed pamphlet opens: right page first, or left page first for a
left-to-right booklet. Prints the summary; exits 1
on any error.
"""
from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

try:
    import pymupdf
except ImportError:
    print("Missing dependency. Install with: pip install -r requirements.txt")
    sys.exit(1)

MM = 72 / 25.4
SIZES = {"A5": (419.5, 595.3), "A4": (595.3, 841.9)}
PROFILES = {
    "pamphlet": {"css": "templates/pamphlet.css", "script": "scripts/build-pamphlet.py", "page": "A5", "numerals": "hebrew",
                 "fonts": {"David", "David-Bold", "GuttmanFrank", "GuttmanFrank-Bold"}, "heading": 15.5},
    "booklet": {"css": "templates/booklet.css", "script": "scripts/build-booklets.py", "page": "A5", "numerals": "decimal",
                "fonts": {"David", "David-Bold"}, "heading": 17.5},
    # The English and French booklets: booklet.css plus booklet-latin.css, EB Garamond.
    "booklet-latin": {"css": "templates/booklet.css",
                      "script": ["scripts/build-booklets.py", "templates/booklet-latin.css"],
                      "page": "A5", "numerals": "decimal", "rtl": False,
                      "fonts": {"EBGaramond-Regular", "EBGaramond-SemiBold",
                                "EBGaramond-Italic", "EBGaramond-SemiBoldIt"},
                      "heading": 16.5},
    # Word PDFs: no stylesheet; black text, and polish-docx.py's box colours.
    "book": {"css": None, "script": ["scripts/polish-docx.py", "scripts/create-template.py"],
             "palette": ["#000000"], "page": "A4",
             # Word reports line-end glyph boxes a few points into the margin.
             "margins_mm": (25, 25, 25, 25), "margin_slack": 8.0, "running_header": False,
             "numerals": "hebrew",
             "fonts": {"David", "David-Bold"}, "heading": 15.0},
    # Reading packs (scripts/build-references.py): A4, numbered from p.1, no running header.
    "references": {"css": "templates/references.css", "script": "scripts/build-references.py", "page": "A4",
                   "numerals": "hebrew", "running_header": False, "cover": False,
                   "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold"}, "heading": 20.0},
    # Reading packs of sources (scripts/build-reading-pack.py): A4, large type, a cover and a contents page.
    "reading": {"css": "templates/reading-pack.css", "script": "scripts/build-reading-pack.py", "page": "A4",
                "numerals": "hebrew", "running_header": False, "cover": True, "margin_slack": 3.0,
                # a selection's Hebrew edition sets what it adds to the text in David Libre
                "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "DavidLibre-Regular", "DavidLibre-Bold"},
                "heading": 20.0},
    # The raw source material of a discourse (scripts/build-source-pack.py): whole works, A4 at reading size,
    # a cover, a contents page with the works' sections, a page for each part; the English notes in Frank Ruhl Libre.
    "source-pack": {"css": "templates/source-pack.css", "script": "scripts/build-source-pack.py", "page": "A4",
                    "numerals": "hebrew", "running_header": False, "cover": True, "margin_slack": 3.0,
                    "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "KeterYG-Medium"},
                    "heading": 14.0},
    # The course documents of discourse 009 (scripts/build-course-pdf.py): notes, plans and the survey, English
    # with Hebrew quoted, A4 left to right, all in Frank Ruhl Libre; the figures are SVGs drawn by code.
    "course-doc": {"css": "templates/course-doc.css", "script": "scripts/build-course-pdf.py", "page": "A4",
                   "numerals": "decimal", "rtl": False, "running_header": False, "cover": True, "margin_slack": 3.0,
                   "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "LiberationMono"},
                   "heading": 13.0},
    # The Hebrew book of the course (scripts/build-course-he.py): A4 right to left, the explanation in David Libre,
    # the sources' words in Frank Ruhl Libre, framed; a cover, a contents page with pages, a page for each part.
    "course-he": {"css": "templates/course-he.css", "script": "scripts/build-course-he.py", "page": "A4",
                  "numerals": "decimal", "running_header": False, "cover": True, "margin_slack": 3.0,
                  "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "DavidLibre-Regular", "DavidLibre-Bold"},
                  # the book's text set in full (@chayei, its poems' first letters large) is a run of
                  # heading-size lines, not a heading
                  "heading": 14.0, "text_blocks": True,
                  # a page cut short inside a chapter is an error here (Ronnie, 2026-12-11)
                  "half_empty": "error"},
    # A volume of one work with a back page (`back:` in its book.yaml): the last page is the outside, unnumbered.
    "course-volume": {"css": "templates/course-he.css", "script": "scripts/build-course-he.py", "page": "A4",
                      "numerals": "decimal", "running_header": False, "cover": True, "back_cover": True,
                      "margin_slack": 3.0, "heading": 14.0, "text_blocks": True, "half_empty": "error",
                      "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "DavidLibre-Regular", "DavidLibre-Bold"}},
    # One secret of the Guide as an A5 pamphlet, its wording explained (discourses/011-sodot-hamoreh/kuntresim)
    "moreh-pamphlet": {"css": "templates/moreh-pamphlet.css", "script": "scripts/build-course-he.py", "page": "A5",
                       "margins_mm": (15, 14, 16, 14), "numerals": "decimal", "running_header": False, "cover": True, "back_cover": True,
                       "margin_slack": 3.0, "heading": 14.0, "text_blocks": True, "half_empty": "error",
                       "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "DavidLibre-Regular", "DavidLibre-Bold"}},
    "moreh-pamphlet-en": {"css": "templates/moreh-pamphlet-en.css", "script": "scripts/build-course-en.py", "page": "A5", "rtl": False,
                          "margins_mm": (15, 14, 16, 14), "numerals": "decimal", "running_header": False, "cover": True, "back_cover": True,
                          "margin_slack": 3.0, "heading": 14.0, "text_blocks": True, "half_empty": "error",
                          "fonts": {"EBGaramond-Regular", "EBGaramond-Italic", "EBGaramond-SemiBold", "FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold"}},
    # The English edition of a volume (scripts/build-course-en.py): EB Garamond, its Hebrew words in Frank Ruhl Libre. One
    # chapter, and the whole with its back page.
    "course-en": {"css": "templates/course-en.css", "script": "scripts/build-course-en.py", "page": "A4", "rtl": False,
                  "numerals": "decimal", "running_header": False, "cover": True, "margin_slack": 3.0, "heading": 15.0,
                  "text_blocks": True, "half_empty": "error",
                  "fonts": {"EBGaramond-Regular", "EBGaramond-Italic", "EBGaramond-SemiBold", "FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold"}},
    "course-volume-en": {"css": "templates/course-en.css", "script": "scripts/build-course-en.py", "page": "A4", "rtl": False,
                         "numerals": "decimal", "running_header": False, "cover": True, "back_cover": True, "margin_slack": 3.0,
                         "heading": 15.0, "text_blocks": True, "half_empty": "error",
                         "fonts": {"EBGaramond-Regular", "EBGaramond-Italic", "EBGaramond-SemiBold", "FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold"}},
    # A קיצור (scripts/build-kitzur.py): A5 folded, cover and back without numbers (`back_cover`: the last page is
    # the outside, its large lines the text's words, not headings), a page per heading; the
    # work's poems' first letters and the figures' letters are set large, not headings. English: left to right.
    "kitzur": {"css": "templates/kitzur.css", "script": ["scripts/build-kitzur.py", "scripts/kitzur-figures.py"],
               "page": "A5", "margins_mm": (12, 13, 15, 13), "numerals": "decimal", "running_header": False,
               "cover": True, "back_cover": True, "margin_slack": 3.0, "text_blocks": True,
               "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "DavidLibre-Regular", "DavidLibre-Bold"},
               "heading": 17.0},
    "kitzur-latin": {"css": "templates/kitzur.css", "script": ["scripts/build-kitzur.py", "scripts/kitzur-figures.py"],
                     "page": "A5", "margins_mm": (12, 13, 15, 13), "numerals": "decimal", "running_header": False,
                     "cover": True, "back_cover": True, "margin_slack": 3.0, "text_blocks": True, "rtl": False,
                     "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "DavidLibre-Regular", "DavidLibre-Bold",
                               "EBGaramond-Regular", "EBGaramond-Italic", "EBGaramond-SemiBold"},
                     "heading": 18.0},
    # The lexicon (scripts/build-lexicon.py): A5, a term to a heading, the subject at the top of each page.
    "lexicon": {"css": "templates/lexicon.css", "script": ["scripts/build-lexicon.py"],
                "page": "A5", "margins_mm": (17, 14, 15, 14), "numerals": "decimal", "running_header": False,
                "cover": True, "back_cover": True, "margin_slack": 3.0,
                "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "DavidLibre-Regular", "DavidLibre-Bold"},
                "heading": 15.0, "opening": 19.0},
    # A selection printed as a folded booklet (`page: A5` in its plan, scripts/build-reading-selection.py): the
    # same design zoomed onto A5, with A5's own margins (a5_style: 16 15 17 15 mm, the column measured at 15/15).
    "reading-a5": {"css": "templates/reading-pack.css",
                   "script": ["scripts/build-reading-pack.py", "scripts/build-reading-selection.py"], "page": "A5",
                   "margins_mm": (16, 15, 17, 15),
                   "numerals": "hebrew", "running_header": False, "cover": True, "margin_slack": 3.0,
                   # Keter YG: verses printed with their cantillation (templates/fonts, `close:` / `end:`)
                   "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "DavidLibre-Regular", "DavidLibre-Bold",
                             "KeterYG-Medium"},
                   "heading": 15.0, "opening": 19.0},
    # Study explanations (scripts/build-biur.py): A4, numbered from p.1, no cover, no running header.
    "biur": {"css": "templates/biur.css", "script": "scripts/build-biur.py", "page": "A4",
             "numerals": "hebrew", "running_header": False, "cover": False,
             # Justified right-to-left lines end in a space glyph whose box (no ink) sits 2pt into the margin.
             "margin_slack": 3.0,
             "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold"}, "heading": 13.4,
             # The נוסח is set at heading size (14pt bold) and a long stretch runs across pages.
             "text_blocks": True},
    # A woven explanation (build-biur.py, `woven: true`, WeasyPrint, templates/biur-woven.css): black and white,
    # the text in Frank Ruhl Libre Bold, the explanation in David Libre, footnotes at the foot, a running head
    # (the section, and the Sefer Forge brand in English), the colophon in EB Garamond.
    "biur-woven": {"css": "templates/biur.css", "script": ["scripts/build-biur.py", "templates/biur-woven.css"],
                   "page": "A4", "numerals": "hebrew", "running_header": True, "cover": False, "margin_slack": 3.0,
                   "fonts": {"Frank-Ruhl-Libre", "Frank-Ruhl-Libre-Bold", "David-Libre", "David-Libre-Bold",
                             "EB-Garamond", "EB-Garamond-Bold"}, "heading": 13.4},
    # A woven explanation printed as a folded booklet (templates/biur-booklet.css over biur-woven.css; skill
    # booklet-typography): A5 pages, printed 1:1 on A4 sheets folded and stapled; black, white and one grey.
    "biur-booklet": {"css": "templates/biur-booklet.css",
                     "script": ["scripts/build-biur.py", "templates/biur.css", "templates/biur-woven.css"],
                     "page": "A5", "numerals": "hebrew", "running_header": True, "cover": False, "margin_slack": 3.0,
                     "fonts": {"Frank-Ruhl-Libre", "Frank-Ruhl-Libre-Bold", "David-Libre", "David-Libre-Bold",
                               "EB-Garamond", "EB-Garamond-Bold"}, "heading": 12.9},
    # Its English translation (lang: en, templates/biur-woven-en.css): left to right, EB Garamond, page numbers in digits.
    "biur-woven-en": {"css": "templates/biur.css",
                      "script": ["scripts/build-biur.py", "templates/biur-woven.css", "templates/biur-woven-en.css"],
                      "page": "A4", "numerals": "decimal", "rtl": False, "running_header": True, "cover": False,
                      "margin_slack": 3.0,
                      "fonts": {"EB-Garamond", "EB-Garamond-Bold", "EB-Garamond-Italic", "EB-Garamond-Bold-Italic",
                                "Frank-Ruhl-Libre", "Frank-Ruhl-Libre-Bold"}, "heading": 14.8},
    # Class handouts (scripts/build-handout.py, WeasyPrint): A4, footnotes at the foot, numbered from p.1.
    "handout": {"css": "templates/handout.css", "script": "scripts/build-handout.py", "page": "A4",
                "numerals": "hebrew", "running_header": False, "cover": False, "margin_slack": 3.0,
                # WeasyPrint names the same faces by family for the Latin digits and punctuation.
                "fonts": {"FrankRuhlLibre-Regular", "FrankRuhlLibre-Bold", "Frank-Ruhl-Libre", "Frank-Ruhl-Libre-Bold"},
                "heading": 16.0},
    # A handout printed as a folded booklet (size: A5, fold; templates/handout-booklet.css over handout.css): one
    # A4 sheet folded, black, white and one grey; the back cover carries no page number.
    "handout-booklet": {"css": "templates/handout-booklet.css",
                        "script": ["scripts/build-handout.py", "templates/handout.css"],
                        "page": "A5", "numerals": "hebrew", "running_header": True, "cover": False,
                        "margin_slack": 3.0,
                        "fonts": {"Frank-Ruhl-Libre", "Frank-Ruhl-Libre-Bold", "David-Libre", "David-Libre-Bold",
                                  "EB-Garamond", "EB-Garamond-Bold"}, "heading": 14.0},
    # Its English or French edition (lang: en|fr): handout-latin.css between, left to right, page numbers in digits.
    "handout-booklet-latin": {"css": "templates/handout-booklet.css",
                              "script": ["scripts/build-handout.py", "templates/handout.css",
                                         "templates/handout-latin.css"],
                              "page": "A5", "numerals": "decimal", "rtl": False, "running_header": True,
                              "cover": False, "margin_slack": 3.0,
                              "fonts": {"EB-Garamond", "EB-Garamond-Bold", "EB-Garamond-Italic",
                                        "EB-Garamond-Bold-Italic", "Frank-Ruhl-Libre", "Frank-Ruhl-Libre-Bold",
                                        "David-Libre", "David-Libre-Bold"}, "heading": 14.0},
    # English and French handouts: handout.css plus handout-latin.css, EB Garamond, left to right.
    "handout-latin": {"css": "templates/handout.css", "script": ["scripts/build-handout.py", "templates/handout-latin.css"],
                      "page": "A4", "numerals": "decimal", "rtl": False, "running_header": False, "cover": False,
                      "margin_slack": 3.0,
                      "fonts": {"EB-Garamond", "EB-Garamond-Bold", "EB-Garamond-Italic", "Frank-Ruhl-Libre",
                                "Frank-Ruhl-Libre-Bold"}, "heading": 14.5},
}
MARKUP = r'\{dir|\]\{|\{\.|:::|\*\*|\[\^|<!--|-->|\\\[|\\\]|custom-style|UNCLEAR|TODO'
LEAKS = re.compile(MARKUP + r'|(?:^|\s)(?:>|#{1,4})(?:\s|$)')    # a blockquote or heading marker printed
# a line that opens in a monospace font is a program: its #, >, ** and brackets are its own
CODE_LEAKS = re.compile(r'\{dir|\]\{|:::|<!--|-->|custom-style|UNCLEAR|TODO')
LATIN = re.compile(r"[A-Za-z]{2,}")
HEB_ONES = "אבגדהוזחט"
HEB_TENS = "יכלמנסעפצ"
HEB_HUNDREDS = "קרשת"
DPI = 110


def hebrew_numeral(n: int) -> str:
    out = ""
    while n >= 400:
        out += "ת"
        n -= 400
    if n >= 100:
        out += HEB_HUNDREDS[n // 100 - 1]
        n %= 100
    if n in (15, 16):
        return out + ("טו" if n == 15 else "טז")
    if n >= 10:
        out += HEB_TENS[n // 10 - 1]
        n %= 10
    if n:
        out += HEB_ONES[n - 1]
    return out


def css_palette(css: str) -> set[tuple[int, int, int]]:
    cols = {(255, 255, 255)}
    for h in re.findall(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b|[\"']([0-9A-F]{6})[\"']", css):
        h = h[0] or h[1]
        h = "".join(c * 2 for c in h) if len(h) == 3 else h
        cols.add(tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)))
    return cols


def css_margins(css: str) -> tuple[float, float, float, float] | None:
    """@page margin: top right bottom left, in points."""
    m = re.search(r"@page\s*\{[^}]*?margin:\s*([\d.]+)mm\s+([\d.]+)mm\s+([\d.]+)mm\s+([\d.]+)mm", css, re.S)
    return tuple(float(x) * MM for x in m.groups()) if m else None


def near(c: tuple[int, int, int], palette: set) -> bool:
    return any(all(abs(a - b) <= 3 for a, b in zip(c, p)) for p in palette)


def rgb(v) -> tuple[int, int, int]:
    if isinstance(v, int):
        return (v >> 16 & 255, v >> 8 & 255, v & 255)
    if len(v) == 1:                      # grey
        g = round(v[0] * 255)
        return (g, g, g)
    if len(v) == 4:                      # CMYK
        c, m, y, k = v
        return tuple(round(255 * (1 - x) * (1 - k)) for x in (c, m, y))
    return tuple(round(x * 255) for x in v)


def hexs(c) -> str:
    return "#%02x%02x%02x" % c


def snippet(s: str, n: int = 40) -> str:
    s = " ".join(s.split())
    return s if len(s) <= n else s[:n] + "…"


def line_starts(page, top: float, bottom: float, rtl: bool = True) -> list[tuple[str, str]]:
    """(first glyph, line text) for each body line, where "first" is the
    rightmost glyph: a right-to-left line starts at its right edge. (Text
    order from the PDF puts a line-final full stop first, so it can't be used.)
    For a left-to-right booklet, the leftmost glyph of a line with Latin
    letters. A "..." snapshot marker is not punctuation out of place."""
    out = []
    # The PDF splits one printed line where the font changes (a woven explanation: the text's words in
    # one face, the explanation in another, at slightly different heights). Spans whose vertical middles
    # lie within 3pt are one line.
    rows: list[list] = []
    for block in page.get_text("rawdict")["blocks"]:
        for line in block.get("lines", []):
            chars = [c for s in line["spans"] for c in s["chars"] if not c["c"].isspace()]
            if not chars or line["bbox"][1] < top or line["bbox"][3] > bottom:
                continue
            mid = (line["bbox"][1] + line["bbox"][3]) / 2
            text = "".join(c["c"] for s in line["spans"] for c in s["chars"])
            for row in rows:
                if abs(row[0] - mid) <= 3:
                    row[1] += chars
                    row[2] += " " + text
                    break
            else:
                rows.append([mid, chars, text])
    for _, chars, text in rows:
        if True:
            right = sorted(chars, key=lambda c: -c["bbox"][2]) if rtl else \
                sorted(chars, key=lambda c: c["bbox"][0])
            if not re.search("[א-ת]" if rtl else "[A-Za-z]", text):
                continue
            if "".join(c["c"] for c in right[:3]) == "...":
                continue
            out.append((right[0]["c"], text.strip()))
    return out


FULL = 0.6     # a page inside a chapter whose ink stops above this share of the text area is half-empty


def ink_reach(page, top: float, bottom: float) -> float:
    """How far down the text area the page's ink reaches (text, tables, figures, boxes), as a share of it."""
    W, H = page.rect.width, page.rect.height
    top, bottom = (top, bottom) if top or bottom else (0.06 * H, 0.10 * H)
    clip = pymupdf.Rect(0.06 * W, top, 0.94 * W, H - bottom)
    pix = page.get_pixmap(dpi=24, clip=clip, colorspace=pymupdf.csGRAY)
    rows = [pix.samples[y * pix.stride: y * pix.stride + pix.width] for y in range(pix.height)]
    inked = [y for y, r in enumerate(rows) if min(r, default=255) < 200]
    return (inked[-1] + 1) / pix.height if inked else 0.0


def opens_unit(page, top: float, bottom: float, size: float) -> tuple[bool, str]:
    """Whether a page opens a chapter or a part (a title at `size` or larger in the upper part of its text
    area), and its first line."""
    H = page.rect.height
    limit = top + 0.4 * (H - top - bottom)
    first, opens = "", False
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            spans = [s for s in line["spans"] if s["text"].strip()]
            if not spans or line["bbox"][3] <= top + 1 or line["bbox"][1] >= H - bottom - 1:   # header, footer
                continue
            first = first or "".join(s["text"] for s in line["spans"]).strip()
            if line["bbox"][1] < limit and max(s["size"] for s in spans) >= size:
                opens = True
    return opens, first


def half_empty(pdf: Path, profile_name: str) -> list[tuple[int, float, str]]:
    """Pages inside a chapter that stop short (under FULL of the text area): a table, figure or box too tall
    for the space left was carried to the next page and left a gap. A page before a new chapter or part, the
    cover and the last page are free to end short. Returns (page, share filled, the next page's first line)."""
    prof = PROFILES[profile_name]
    css = Path(prof["css"]).read_text(encoding="utf-8") if prof["css"] else ""
    margins = tuple(m * MM for m in prof["margins_mm"]) if prof.get("margins_mm") else \
        (css_margins(css) if css else None)
    top, _, bottom, _ = margins or (0, 0, 0, 0)
    size = prof.get("opening", 1.4 * prof["heading"])
    out = []
    with pymupdf.open(pdf) as doc:
        for i in range(1, doc.page_count - 1):
            reach = ink_reach(doc[i], top, bottom)
            if reach >= FULL or reach == 0:
                continue
            opens, first = opens_unit(doc[i + 1], top, bottom, size)
            if not opens:
                out.append((i + 1, reach, first))
    return out


def proof(pdf: Path, profile_name: str) -> tuple[list, list, dict]:
    prof = PROFILES[profile_name]
    css = Path(prof["css"]).read_text(encoding="utf-8") if prof["css"] else ""
    # The build script adds styles of its own (running header, box fill): its colours count too.
    scripts = prof.get("script") or []
    scripts = [scripts] if isinstance(scripts, str) else scripts
    extra = "".join(Path(s).read_text(encoding="utf-8") for s in scripts)
    extra += " ".join(prof.get("palette", []))
    palette = css_palette(css + extra) if (css or extra) else None
    margins = tuple(m * MM for m in prof["margins_mm"]) if prof.get("margins_mm") else \
        (css_margins(css) if css else None)    # a profile's own margins first: an A5 edition of an A4 sheet
    doc = pymupdf.open(pdf)
    errors: list[str] = []
    warns: list[str] = []
    stats = {"fonts": Counter(), "sizes": Counter(), "colors": Counter(), "fills": Counter(),
             "pages": doc.page_count}
    fallback: dict[str, dict] = defaultdict(lambda: {"chars": set(), "pages": set()})
    bad_text_col: dict[str, set] = defaultdict(set)
    bad_draw_col: dict[str, set] = defaultdict(set)
    want_w, want_h = SIZES[prof["page"]]

    for pno, page in enumerate(doc, 1):
        W, H = page.rect.width, page.rect.height
        if abs(W - want_w) > 2 or abs(H - want_h) > 2:
            errors.append(f"p.{pno}: page is {W:.0f}×{H:.0f} pt, not {prof['page']}")
        top, right, bottom, left = margins or (0, 0, 0, 0)
        body_lines, header, footer = [], [], []
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                spans = [s for s in line["spans"] if s["text"].strip()]
                if not spans:
                    continue
                text = "".join(s["text"] for s in line["spans"])
                size = max(s["size"] for s in spans)
                x0, y0, x1, y1 = line["bbox"]
                for s in spans:
                    font = s["font"]
                    stats["fonts"][font] += 1
                    stats["sizes"][round(s["size"], 1)] += 1
                    col = rgb(s["color"])
                    stats["colors"][hexs(col)] += 1
                    if font not in prof["fonts"]:
                        fb = fallback[font]
                        fb["chars"].update(ch for ch in s["text"] if not ch.isspace())
                        fb["pages"].add(pno)
                    if palette and not near(col, palette):
                        bad_text_col[hexs(col)].add(f"p.{pno} “{snippet(s['text'], 20)}”")
                mono = "Mono" in spans[0]["font"] or "Courier" in spans[0]["font"]   # a program's line
                if (CODE_LEAKS if mono else LEAKS).search(text):
                    errors.append(f"p.{pno}: markup in the print — “{snippet(text, 60)}”")
                entry = (y0, y1, x0, x1, size, text, spans)
                if margins and y1 <= top + 1:
                    header.append(entry)
                elif margins and y0 >= H - bottom - 1:
                    footer.append(entry)
                else:
                    body_lines.append(entry)
        if palette:
            for d in page.get_drawings():
                for key in ("fill", "color"):
                    if d.get(key) is not None:
                        col = rgb(d[key])
                        stats["fills"][hexs(col)] += 1
                        if not near(col, palette):
                            bad_draw_col[hexs(col)].add(f"p.{pno}")

        # Margins and bands.
        if margins:
            for y0, y1, x0, x1, size, text, _ in body_lines:
                slack = prof.get("margin_slack", 1.5)
                if x0 < left - slack or x1 > W - right + slack:
                    errors.append(f"p.{pno}: line runs into the side margin — “{snippet(text)}”")
            for y0, y1, x0, x1, size, text, _ in header + footer:
                if size > 11.5:
                    errors.append(f"p.{pno}: body-size text in the {'header' if y1 <= top + 1 else 'footer'} "
                                  f"band — “{snippet(text)}”")
        body_lines.sort()
        # Chrome PDFs only: Word places punctuation after a footnote mark at odd positions.
        for first, text in (line_starts(page, top, H - bottom if margins else H, prof.get("rtl", True))
                            if css else []):
            if first in "—–,.:;":
                warns.append(f"p.{pno}: a line starts with “{first}” — “{snippet(text, 30)}”")
        latin = sorted({w for *_, text, _ in body_lines for w in LATIN.findall(text)}) \
            if prof.get("rtl", True) else []
        if latin:
            warns.append(f"p.{pno}: Latin words in the text — {', '.join(latin[:8])}")

        # Thin pages and stranded headings (the cover page is free-form).
        if pno > 1:
            n = len(body_lines)
            if n == 0:
                errors.append(f"p.{pno}: blank page")
            elif pno == doc.page_count and n <= 2:
                warns.append(f"p.{pno}: the last page holds only {n} line(s)")
            elif pno < doc.page_count and n < 4:
                warns.append(f"p.{pno}: holds only {n} line(s)")
            body_top, body_bottom = (top, H - bottom) if margins else (0, H)
            sizes = Counter(round(e[4]) for e in body_lines)
            body_size = sizes.most_common(1)[0][0] if sizes else 0
            for i, (y0, y1, x0, x1, size, text, spans) in enumerate(body_lines):
                is_head = size >= prof["heading"]
                if is_head and prof.get("text_blocks"):
                    # A run of 3+ heading-size lines is a block of text (a biur's נוסח), not a heading:
                    # it may run on across the page.
                    run, j = 1, i - 1
                    while j >= 0 and body_lines[j][4] >= prof["heading"]:
                        run, j = run + 1, j - 1
                    j = i + 1
                    while j < len(body_lines) and body_lines[j][4] >= prof["heading"]:
                        run, j = run + 1, j + 1
                    if run >= 3:
                        is_head = False
                is_label = text.strip().startswith("ביאור") and any("Bold" in s["font"] for s in spans)
                if not (is_head or is_label):
                    continue
                # Footnotes and other small print below don't count as the heading's text.
                after = sum(1 for e in body_lines[i + 1:] if e[0] >= y1 - 1 and e[4] >= 0.9 * body_size)
                low = (y1 - body_top) / max(1, body_bottom - body_top) > 0.75
                if low and after < 2 and not (prof.get("back_cover") and pno == doc.page_count):
                    msg = f"p.{pno}: {'heading' if is_head else 'box label'} at the foot of the page " \
                          f"with {after} line(s) after it — “{snippet(text)}”"
                    (errors if is_head else warns).append(msg)

        # Running matter.
        if pno > 1 and prof["numerals"] and not (prof.get("back_cover") and pno == doc.page_count):
            nums = [t.strip() for *_, t, _ in footer]
            want = hebrew_numeral(pno) if prof["numerals"] == "hebrew" else str(pno)
            if want not in nums:
                warns.append(f"p.{pno}: page number should read “{want}”, found {nums or 'none'}")
            if not header and prof.get("running_header", True):
                warns.append(f"p.{pno}: no running header")
        if pno == 1 and footer and prof["numerals"] and prof.get("cover", True):
            warns.append("p.1: the cover carries a page number")

    # Half-empty pages inside a chapter (Ronnie, 2026-12-11: "look out for half-empty pages").
    for pno, reach, first in half_empty(pdf, profile_name):
        msg = (f"p.{pno}: half-empty page ({reach:.0%} of the text area) inside a chapter; the next page opens "
               f"“{snippet(first)}” — a table, figure or box too tall for the space left was carried over: "
               "let it break across the page, make it smaller, or move it")
        (errors if prof.get("half_empty") == "error" else warns).append(msg)

    for font, fb in sorted(fallback.items()):
        chars = " ".join(f"“{c}” U+{ord(c):04X}" for c in sorted(fb["chars"])[:8])
        kind = "Type 3 (bitmap-like) font" if font.startswith("Type3") else f"font {font}"
        errors.append(f"{kind} outside the house fonts, for {chars} on p. "
                      f"{', '.join(map(str, sorted(fb['pages'])[:10]))}: a glyph the house fonts lack — "
                      "fix the stylesheet's font stack")
    for col, where in sorted(bad_text_col.items()):
        errors.append(f"text colour {col} is not in the palette: {', '.join(sorted(where)[:4])}")
    for col, where in sorted(bad_draw_col.items()):
        errors.append(f"drawing colour {col} is not in the palette: {', '.join(sorted(where)[:6])}")
    # A line where the document describes itself (Ronnie, 2026-12-15: "a normal person would never explain
    # the deliverable to match the original prompt ... we always have this in one or few places in every doc").
    for pno, ctx in self_description(pdf):
        errors.append(f"p.{pno}: the document describes itself — “{ctx}”: cut it (prompts/no-self-description.md)")
    return errors, warns, stats


def self_description(pdf: Path) -> list[tuple[int, str]]:
    import importlib.util
    spec = importlib.util.spec_from_file_location("check_self_description",
                                                  Path(__file__).with_name("check-self-description.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.scan_pdf(pdf)


def spreads(pdf: Path, rtl: bool = True) -> list[Path]:
    """Two-page spreads, right page first, as a right-to-left pamphlet opens
    (left page first for a left-to-right booklet): the cover alone, then
    (2,3), (4,5), ..."""
    from PIL import Image
    doc = pymupdf.open(pdf)
    out = pdf.parent / "proof"
    out.mkdir(exist_ok=True)
    for old in out.glob(f"{pdf.stem}-*.png"):
        old.unlink()
    pages = []
    for p in doc:
        pix = p.get_pixmap(dpi=DPI)
        pages.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
    groups = [[0]] + [[i, i + 1] if i + 1 < len(pages) else [i] for i in range(1, len(pages), 2)]
    files = []
    for g in groups:
        w, h = pages[0].size
        sheet = Image.new("RGB", (w * 2 + 12, h), (120, 120, 120))
        # Right-to-left: the lower page number on the right; left to right, on the
        # left, and a page alone on its own side (odd pages on the right).
        first, second = ((w + 12, 0), (0, 0)) if rtl else ((0, 0), (w + 12, 0))
        if not rtl and len(g) == 1 and g[0] % 2 == 0:
            first = (w + 12, 0)
        sheet.paste(pages[g[0]], first)
        if len(g) > 1:
            sheet.paste(pages[g[1]], second)
        name = out / (f"{pdf.stem}-{g[0] + 1:02d}" + (f"-{g[1] + 1:02d}" if len(g) > 1 else "") + ".png")
        sheet.save(name)
        files.append(name)
    return files


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if "--profile" in argv:
        profile = argv[argv.index("--profile") + 1]
        args = [a for a in args if a != profile]
    else:
        profile = None
    if len(args) != 1:
        print("Usage: python scripts/proof-pdf.py <pdf> [--profile pamphlet|booklet|booklet-latin|references|reading|reading-a5|source-pack|course-doc|course-he|course-volume|biur|handout|handout-latin|book] [--no-images]")
        return 1
    pdf = Path(args[0])
    if not pdf.exists():
        print(f"No such PDF: {pdf}")
        return 1
    if not profile and "handouts" in pdf.parts:   # a handout folded into an A5 booklet
        with pymupdf.open(pdf) as d:
            if abs(d[0].rect.width - SIZES["A5"][0]) < 2:
                profile = "handout-booklet-latin" if pdf.stem.endswith(("-en", "-fr")) else "handout-booklet"
    if not profile and "reading" in pdf.parts:     # a selection's A5 booklet, or the A4 pack
        with pymupdf.open(pdf) as d:
            profile = "reading-a5" if abs(d[0].rect.width - SIZES["A5"][0]) < 2 else "reading"
    profile = profile or ("lexicon" if pdf.stem == "lexicon" else ("kitzur-latin" if pdf.stem.endswith("-en") else "kitzur") if "kitzur" in pdf.parts else
                          "reading" if "reading" in pdf.parts else "pamphlet" if "pamphlets" in pdf.parts else
                          "references" if "references" in pdf.parts else
                          ("handout-latin" if pdf.stem.endswith(("-en", "-fr")) else "handout") if "handouts" in pdf.parts else
                          "biur" if "biur" in pdf.parts else
                          "moreh-pamphlet-en" if pdf.stem.startswith("sod-hamoreh-en-") else "moreh-pamphlet" if pdf.stem.startswith("sod-hamoreh-") else
                          ("course-volume" if pdf.stem in ("chayei-haolam-haba", "chayei-hanefesh") else "course-volume-en" if pdf.stem == "chayei-hanefesh-en" else
                           "course-en" if re.fullmatch(r"chayei-hanefesh-en-\d\d", pdf.stem) else "course-he" if re.fullmatch(r"chayei-hanefesh-\d\d", pdf.stem) else "course-he" if pdf.stem == "009-chochmat-hatzeruf" or "-edition" in pdf.stem else "course-doc") if "course" in pdf.parts else
                          "booklet-latin" if "booklets" in pdf.parts and pdf.parent.name in ("en", "fr") else
                          "booklet" if "booklets" in pdf.parts else "book")
    errors, warns, stats = proof(pdf, profile)
    images = [] if "--no-images" in argv else spreads(pdf, PROFILES[profile].get("rtl", True))

    summary = (f"{pdf.name}: {stats['pages']} pages · profile {profile} · "
               f"{len(errors)} error(s) · {len(warns)} warning(s)")
    lines = [f"# Proof — {pdf}", "", summary, "",
             "## Errors", ""] + [f"- {e}" for e in errors] + (["none"] if not errors else []) + \
            ["", "## Warnings", ""] + [f"- {w}" for w in warns] + (["none"] if not warns else []) + \
            ["", "## In the PDF", "",
             "Fonts: " + ", ".join(f"{f} ({n})" for f, n in stats["fonts"].most_common()),
             "",
             "Text sizes (pt): " + ", ".join(f"{s} ({n})" for s, n in sorted(stats["sizes"].items())),
             "",
             "Text colours: " + ", ".join(f"{c} ({n})" for c, n in stats["colors"].most_common()),
             "",
             "Drawing colours: " + (", ".join(f"{c} ({n})" for c, n in stats["fills"].most_common()) or "none"),
             "", "## Spreads for the visual review", ""] + \
            [f"- {p}" for p in images] + (["(not rendered)"] if not images else []) + \
            ["", "## Visual review", "",
             "(Step 2 of docs/print-standard.md: findings per spread, and what was fixed.)", ""]
    report = pdf.with_suffix(".proof.md")
    report.write_text("\n".join(lines), encoding="utf-8")
    print(summary)
    for e in errors:
        print(f"  ✗ {e}")
    for w in warns:
        print(f"  ! {w}")
    print(f"-> {report}" + (f"  ·  {len(images)} spreads in {images[0].parent}" if images else ""))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
