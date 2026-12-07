#!/usr/bin/env python3
"""Read the text of a born-digital Hebrew PDF whose fonts carry no Unicode map.

Some typeset editions (Amnon Gross's שערי צדק וסולם העליה, 2008) were printed to PDF
through a driver that embeds each font as a subset with its own codes (\\x01, \\x02, ...
in the order the letters were first used) and no ToUnicode table, so the PDF's text
layer is a cipher: every font subset is its own substitution of the alphabet. The page
itself is clean vector type. This script:

  1. renders every page at 300 dpi and reads it with Tesseract (Hebrew), word by word;
  2. lines up each OCR word with the PDF glyphs inside its box, right to left, and where
     the counts agree, votes code -> letter for that font subset;
  3. decodes the whole PDF from its own glyph codes with the winning letters, so the
     text is the typeset text itself, not the OCR (an OCR misreading is outvoted by the
     same glyph read right elsewhere);
  4. writes one text file, a "=== page N ===" line before each page, the lines of the
     page in reading order, an empty line where the page leaves a paragraph's space;
     and a report of every code whose vote was thin or split.

Vowel points are read from the glyph's own outline, not voted: a point is a contour below
the line or a dot above it (holam), told apart by the number and arrangement of its dots
(hiriq, tzere, segol, kubutz, kamatz, patah, shva), and set after the letter it lies
under or over; a letter and its point drawn as one glyph (אָ) are split the same way.
The PDF's own spaces are the glyphs with no outline; MuPDF's guessed spaces are turned
off (TEXT_INHIBIT_SPACES), since the driver sometimes gives a letter the code 0x20.
Check a page of every kind against its image before trusting a run (a table of pointed
letters, a heading, a page of prose).

Usage:
    python scripts/pdf-font-decode.py <pdf> <out.txt> [--pages 1-40] [--dpi 300] [--jobs 4]

Needs tesseract with the Hebrew data (apt-get install tesseract-ocr tesseract-ocr-heb)
and PyMuPDF. The OCR of each page is cached beside the output (<out>.ocr/), so a rerun
only decodes.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pymupdf

HEB = re.compile(r"[א-ת]")
MARKS = re.compile(r"[֑-ׇ]")
BIDI_LTR = re.compile(r"[0-9A-Za-z][0-9A-Za-z.,:/\-]*[0-9A-Za-z]|[0-9A-Za-z]")


def page_range(spec: str | None, n: int) -> list[int]:
    if not spec:
        return list(range(n))
    out = []
    for part in spec.split(","):
        a, _, b = part.partition("-")
        out.extend(range(int(a) - 1, int(b or a)))
    return [i for i in out if 0 <= i < n]


def upright(doc) -> list[int]:
    """Pages the PDF shows turned (/Rotate) are read as they were set: turned back, and the
    crop box opened to the whole media box, since a page turned in the PDF can also be cut by
    its crop box (סולם העליה page נג, the square of the 462 gates: turned 180° and cropped, so
    only 13 of its 21 rows were read). Returns the pages changed (0-based)."""
    changed = []
    for page in doc:
        if page.rotation:
            page.set_rotation(0)
            page.set_cropbox(page.mediabox)
            changed.append(page.number)
    return changed


def ocr_page(pdf: Path, i: int, dpi: int, cache: Path) -> list[dict]:
    """Tesseract words on page i (0-based): text and box in PDF points."""
    f = cache / f"p{i + 1:04}.json"
    if f.exists():
        return json.loads(f.read_text())
    doc = pymupdf.open(pdf)
    upright(doc)
    pix = doc[i].get_pixmap(dpi=dpi)
    png = cache / f"p{i + 1:04}.png"
    pix.save(png)
    # One thread each: several Tesseracts at once with OpenMP threads spin for minutes.
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    res = subprocess.run(["tesseract", str(png), "-", "-l", "heb", "--psm", "6", "tsv"],
                         capture_output=True, text=True, env=env)
    png.unlink()
    scale = 72.0 / dpi
    words = []
    for row in csv.DictReader(io.StringIO(res.stdout), delimiter="\t", quoting=csv.QUOTE_NONE):
        t = (row.get("text") or "").strip()
        if row.get("level") != "5" or not t:
            continue
        x, y, w, h = (int(row[k]) for k in ("left", "top", "width", "height"))
        words.append({"t": t, "box": [x * scale, y * scale, (x + w) * scale, (y + h) * scale],
                      "conf": float(row.get("conf") or 0)})
    f.write_text(json.dumps(words, ensure_ascii=False))
    return words


_GLYPHS: dict[int, dict[str, str]] = {}
GEOM: dict[str, dict] = {}     # glyph key -> outline geometry (for vowel points)


def font_glyphs(doc, xref: int) -> dict[str, str]:
    """code -> a key for the glyph's outline in the embedded font at xref.

    The same letter has the same outline in every subset of a font, whatever code the
    subset gave it, so votes are pooled by outline across the whole PDF. An empty
    outline is a space ("SPACE"). The outline's bounds and the centres of its contours
    are kept in GEOM, to tell the vowel points apart."""
    if xref in _GLYPHS:
        return _GLYPHS[xref]
    out: dict[str, str] = {}
    try:
        import logging
        from fontTools.pens.boundsPen import BoundsPen
        from fontTools.pens.recordingPen import DecomposingRecordingPen
        from fontTools.ttLib import TTFont
        logging.getLogger("fontTools").setLevel(logging.ERROR)
        name, ext, typ, buf = doc.extract_font(xref)
        f = TTFont(io.BytesIO(buf))
        gs = f.getGlyphSet()
        em = f["head"].unitsPerEm
        table = next((t for t in f["cmap"].tables if t.platformID == 1), None) or f["cmap"].tables[0]
        tops = []
        for code, g in table.cmap.items():
            pen = DecomposingRecordingPen(gs)
            gs[g].draw(pen)
            if not pen.value:
                out[chr(code & 0xFF)] = "SPACE"
                continue
            h = hashlib.sha1(repr(pen.value).encode()).hexdigest()[:12]
            key = f"g{em}:{h}"
            out[chr(code & 0xFF)] = key
            bp = BoundsPen(gs)
            gs[g].draw(bp)
            centres, parts, turns, pts = [], [], [], []
            for op, args in pen.value:
                if op in ("moveTo", "lineTo", "qCurveTo", "curveTo"):
                    pts.extend(a for a in args if a is not None)
                elif op in ("closePath", "endPath") and pts:
                    xs, ys = [x for x, _ in pts], [y for _, y in pts]
                    centres.append((sum(xs) / len(xs), sum(ys) / len(ys)))
                    parts.append((min(xs), min(ys), max(xs), max(ys)))
                    # the contour's direction: ink and holes turn opposite ways
                    area = sum(xs[k - 1] * ys[k] - xs[k] * ys[k - 1] for k in range(len(xs)))
                    turns.append(1 if area > 0 else -1)
                    pts = []
            GEOM[key] = {"b": bp.bounds, "n": len(centres), "c": centres, "parts": parts,
                         "turns": turns, "em": em}
            if bp.bounds and -0.06 * em < bp.bounds[1] < 0.06 * em:
                tops.append(round(bp.bounds[3], -1))
        # the height of the letters' bodies: the lower quartile of their tops, below the
        # crowns of a scribal face and the ascender of a lamed
        tops.sort()
        top = tops[len(tops) // 4] if tops else 0.5 * em
        # The same outline turns up in many subsets of one font; the height of its letters
        # is best judged from the subset with the most letters in it (a subset of three
        # letters, one of them a lamed, would make every vowel point look small).
        for k in set(out.values()):
            if k in GEOM and GEOM[k].get("topn", -1) < len(tops):
                GEOM[k]["top"], GEOM[k]["topn"] = top, len(tops)
    except Exception:
        pass
    _GLYPHS[xref] = out
    return out


# Vowel points, as Unicode (combining marks).
HOLAM, HIRIQ, TZERE, SEGOL, PATAH, KAMATZ, KUBUTZ, SHVA, DAGESH = (
    "\u05b9", "\u05b4", "\u05b5", "\u05b6", "\u05b7", "\u05b8", "\u05bb", "\u05b0", "\u05bc")
HATAF_SEGOL, HATAF_PATAH, HATAF_KAMATZ = "\u05b1", "\u05b2", "\u05b3"


SHIN_DOT, SIN_DOT = "\u05c1", "\u05c2"


def point_of(parts, top) -> str | None:
    """The vowel point a group of contours draws (all below the line, or one above)."""
    x0 = min(p[0] for p in parts); y0 = min(p[1] for p in parts)
    x1 = max(p[2] for p in parts); y1 = max(p[3] for p in parts)
    n, w, h = len(parts), x1 - x0, y1 - y0
    if w > 0.75 * top:
        return None
    if y0 > top * 1.01 and n == 1:          # a dot above the letters
        return HOLAM
    if y1 < -0.06 * top:                    # below the line
        dots = [p for p in parts if p[2] - p[0] < 0.3 * top and p[3] - p[1] < 0.3 * top]
        if n == 5 and len(dots) == 5:       # hataf segol: a segol and a shva beside it
            return HATAF_SEGOL
        if n == 3 and len(dots) == 2:       # a patah or kamatz with a shva beside it
            bar = next(p for p in parts if p not in dots)
            return HATAF_KAMATZ if bar[3] - bar[1] > 0.22 * top else HATAF_PATAH
        if n == 1:
            if w < 0.3 * top and h < 0.3 * top:
                return HIRIQ
            return KAMATZ if h > 0.22 * top else PATAH
        if n == 2:
            return TZERE if w > 1.5 * h else SHVA
        if n == 3:
            ys = sorted((p[1] + p[3]) / 2 for p in parts)
            # segol: two dots level, one below them; kubutz: three on a slant
            return SEGOL if abs(ys[2] - ys[1]) < 0.05 * top else KUBUTZ
    if n == 1 and w < 0.22 * top and h < 0.22 * top and 0.2 * top < y0 and y1 < 0.8 * top:
        return DAGESH
    return None


def mark_of(key) -> str | None:
    """The vowel point a glyph is, from its outline alone; None for a letter or sign."""
    g = GEOM.get(key) if key else None
    if not g or not g["b"] or not g.get("parts"):
        return None
    return point_of(g["parts"], g["top"])


def points_in(key, letter: str) -> str:
    """The vowel points drawn inside a letter's own glyph (a letter and its point set as
    one glyph, as אָ): contours wholly below the line, dots above it, a dot inside."""
    g = GEOM.get(key) if key else None
    if not g or not g.get("parts") or g["n"] < 2 or not HEB.match(letter or ""):
        return ""
    top, parts = g["top"], g["parts"]
    turns = g.get("turns") or [0] * len(parts)
    below = [p for p in parts if p[3] < -0.06 * top]
    # a dot above: its centre over the tops of the letters (a shin's dot may touch them)
    above = [p for p in parts if (p[1] + p[3]) / 2 > top * 1.02 and p[3] - p[1] < 0.3 * top]
    body = [p for p in parts if p not in below and p not in above]
    out = ""
    if body and len(body) < len(parts):
        bx0 = min(p[0] for p in body); bx1 = max(p[2] for p in body)
        for p in above:
            if letter == "ש":
                mid = (p[0] + p[2]) / 2
                out += SHIN_DOT if mid > (bx0 + bx1) / 2 else SIN_DOT
            else:
                out += HOLAM
        if below:
            out += point_of(below, top) or ""
    # a small dot inside the body: dagesh (in a vav, shuruk); never the whole body, and
    # never a hole in a letter (a hole turns the other way from the ink around it)
    if len(body) >= 2:
        bi = max(range(len(parts)), key=lambda k: (parts[k][2] - parts[k][0]) * (parts[k][3] - parts[k][1])
                 if parts[k] in body else -1)
        big = parts[bi]
        for k, p in enumerate(parts):
            if p is big or p not in body:
                continue
            w, h = p[2] - p[0], p[3] - p[1]
            ink = turns[k] == turns[bi] or not turns[k]
            if ink and w < 0.2 * top and h < 0.2 * top and 0.15 * top < p[1] and p[3] < 0.85 * top:
                out += DAGESH
                break
    return out


def page_chars(doc, i: int) -> list[dict]:
    """Every glyph on page i: its key (outline hash, or font and code), code and box."""
    page = doc[i]
    names = defaultdict(list)
    for xref, ext, typ, base, res, enc in page.get_fonts():
        short = base.split("+", 1)[-1]
        names[short].append((base, xref))
    out = []
    seen = defaultdict(list)      # glyph -> origins, to drop a glyph printed twice
    # Only the glyphs drawn: MuPDF would add spaces of its own where it sees a gap.
    flags = pymupdf.TEXTFLAGS_RAWDICT | pymupdf.TEXT_INHIBIT_SPACES
    for b in page.get_text("rawdict", flags=flags)["blocks"]:
        for line in b.get("lines", []):
            for s in line["spans"]:
                cands = names.get(s["font"]) or [(s["font"], 0)]
                font, xref = cands[0] if len(cands) == 1 else (s["font"] + "?", 0)
                glyphs = font_glyphs(doc, xref) if (xref and is_cipher(font)) else {}
                page_code = CODE_PAGES.get(LEGACY.get(s["font"], ""))
                for c in s["chars"]:
                    x0, y0, x1, y1 = c["bbox"]
                    if page_code:
                        c = {**c, "c": page_code(c["c"]) or c["c"]}
                    key = glyphs.get(c["c"])
                    if key is None and is_cipher(font):
                        key = f"{font}:{ord(c['c']):#x}"
                    # A heading set bold by printing it two to four times a hair apart.
                    ident = key or (f"{font}:{c['c']}" if c["c"].strip() else None)
                    if ident and ident != "SPACE":
                        at = seen[ident]
                        x, y = c["origin"]
                        tol = 0.05 * s["size"]
                        if any(abs(x - a) < tol and abs(y - b) < tol for a, b in at):
                            continue
                        at.append((x, y))
                    out.append({"font": font, "c": c["c"], "key": key, "box": (x0, y0, x1, y1),
                                "size": s["size"], "o": s["origin"][1], "ox": c["origin"][0],
                                "mark": mark_of(key)})
    return out


# Older Hebrew fonts carry an 8-bit code page instead of Unicode, so their letters come out
# as the Latin characters of the same codes: a Mac Hebrew font as Mac Roman (‰Ó„˜‰ is
# הקדמה, the נ at 0xF0, the Apple logo's place, moved to 0x12), a Windows one as Latin-1.
def _mac(ch: str) -> str | None:
    if ch == "\x12":
        return "נ"
    try:
        return ch.encode("mac_roman").decode("iso8859_8")
    except (UnicodeError, ValueError):
        return None


def _win(ch: str) -> str | None:
    try:
        return ch.encode("latin1").decode("cp1255")
    except (UnicodeError, ValueError):
        return None


CODE_PAGES = {"mac": _mac, "win": _win}
LEGACY: dict[str, str] = {}      # font -> code page, decided by legacy_fonts()


def legacy_fonts(doc, pages) -> dict[str, str]:
    """The fonts whose letters are a code page read as Latin: most of their characters
    beyond ASCII turn into Hebrew letters under one of the code pages."""
    count: dict[str, Counter] = defaultdict(Counter)
    for i in pages:
        for b in doc[i].get_text("rawdict")["blocks"]:
            for line in b.get("lines", []):
                for sp in line["spans"]:
                    if is_cipher(sp["font"]):
                        continue
                    for c in sp["chars"]:
                        ch = c["c"]
                        if HEB.match(ch):
                            count[sp["font"]]["unicode"] += 1
                        elif ch.strip() and (not ch.isascii() or ch == "\x12"):
                            count[sp["font"]]["high"] += 1
                            for name, f in CODE_PAGES.items():
                                if HEB.match(f(ch) or ""):
                                    count[sp["font"]][name] += 1
    for font, cnt in count.items():
        if cnt["high"] >= 20 and cnt["unicode"] < cnt["high"]:
            best = max(CODE_PAGES, key=lambda n: cnt[n])
            if cnt[best] > 0.7 * cnt["high"]:
                LEGACY[font] = best
    return LEGACY


def is_cipher(font: str) -> bool:
    # Subset TrueType fonts printed without a Unicode map (TTE...t00); the standard
    # Type 1 fonts (Times-Roman and the like) carry real characters.
    return "TTE" in font


def is_space(c) -> bool:
    return c["key"] == "SPACE" or (c["key"] is None and not c["c"].strip())


def inside(c, box, pad=1.0):
    x = (c["box"][0] + c["box"][2]) / 2
    y = (c["box"][1] + c["box"][3]) / 2
    return box[0] - pad <= x <= box[2] + pad and box[1] - pad <= y <= box[3] + pad


def vote(doc, pages, ocr) -> dict:
    votes: dict[tuple, Counter] = defaultdict(Counter)
    for i in pages:
        chars = [c for c in page_chars(doc, i) if not is_space(c) and not c["mark"]]
        for w in ocr[i]:
            # in the order the glyphs stand, right to left: digits and Latin turned around
            letters = list(BIDI_LTR.sub(lambda m: m.group(0)[::-1], MARKS.sub("", w["t"])))
            mine = [c for c in chars if inside(c, w["box"])]
            if not mine or len(mine) != len(letters):
                continue
            mine.sort(key=lambda c: -(c["box"][0] + c["box"][2]))   # right to left
            for c, ch in zip(mine, letters):
                if c["key"]:
                    votes[c["key"]][ch] += 1
    return votes


def build_map(votes):
    table, report = {}, []
    for key, cnt in votes.items():
        (best, n), *rest = cnt.most_common()
        total = sum(cnt.values())
        table[key] = best
        if total < 3 or n / total < 0.8:
            report.append((key, dict(cnt.most_common(4))))
    return table, report


def glyph_ocr(doc, pages, table, dpi=600, most=5) -> dict:
    """Glyphs no word of the OCR ever read (a drop capital, the digits of a table, a face
    used on one page): each read alone, from a few places it stands, the answer they agree
    on kept. Reported apart, to be checked against the page."""
    seen: dict[str, list] = defaultdict(list)
    for i in pages:
        for c in page_chars(doc, i):
            k = c["key"]
            if k and k != "SPACE" and not c["mark"] and k not in table and len(seen[k]) < most:
                seen[k].append((i, c))
    found = {}
    for k, where in seen.items():
        reads = Counter()
        for i, c in where:
            lo, hi = ink(c)
            sz = c["size"]
            clip = pymupdf.Rect(lo - 0.25 * sz, c["o"] - 1.0 * sz, hi + 0.25 * sz, c["o"] + 0.4 * sz)
            png = doc[i].get_pixmap(clip=clip, dpi=dpi).tobytes("png")
            for lang in ("heb", "eng"):
                r = subprocess.run(["tesseract", "stdin", "stdout", "-l", lang, "--psm", "10"],
                                   input=png, capture_output=True, env={**os.environ, "OMP_THREAD_LIMIT": "1"})
                t = MARKS.sub("", r.stdout.decode("utf-8", "replace")).strip()
                if len(t) == 1:
                    reads[t] += 1
                    break
        if reads:
            (best, n), = reads.most_common(1)
            if n >= 2 or len(where) == 1:
                found[k] = best
    return found


def ink(c):
    """The glyph's ink, left to right, in PDF points (its box where the outline is unknown)."""
    g = GEOM.get(c["key"]) if c["key"] else None
    if g and g["b"]:
        k = c["size"] / g["em"]
        return c["ox"] + g["b"][0] * k, c["ox"] + g["b"][2] * k
    return c["box"][0], c["box"][2]


def attach(bases, marks):
    """Each vowel point to the letter it belongs to: the letter its ink lies over or under;
    a holam, which sits at a letter's upper left, to the nearest letter on its right."""
    owner = defaultdict(list)
    for m in marks:
        lo, hi = ink(m)
        mid = (lo + hi) / 2
        best, dist = None, 1e9
        for j, b in enumerate(bases):
            b0, b1 = ink(b)
            if m["mark"] == HOLAM:
                d = abs(b0 - mid) + (0 if b0 >= mid - 0.5 else 3)
            else:
                d = 0 if b0 - 0.3 <= mid <= b1 + 0.3 else min(abs(b0 - mid), abs(b1 - mid)) + 1
            if d < dist:
                best, dist = j, d
        if best is not None:
            owner[best].append(m["mark"])
    return owner


def decode_page(doc, i, table, unknown: Counter) -> list[str]:
    chars = page_chars(doc, i)
    # Lines by baseline: chars whose origins lie within a third of the type size.
    lines: list[list[dict]] = []
    for c in sorted(chars, key=lambda c: c["o"]):
        if lines and abs(lines[-1][0]["o"] - c["o"]) <= max(2.0, c["size"] * 0.33):
            lines[-1].append(c)
        else:
            lines.append([c])
    # A paragraph break where the space between baselines is well beyond the usual.
    base = [ln[0]["o"] for ln in lines]
    steps = sorted(b - a for a, b in zip(base, base[1:]) if b - a > 2)
    usual = steps[len(steps) // 3] if steps else 0
    # The page's margins, from its full lines: a line that stops well short of the left
    # margin ends a paragraph, one set in from the right begins one (or is centred).
    ext = []
    for ln in lines:
        ink_ = [c for c in ln if not c["mark"] and not is_space(c)]
        sz = sorted(c["size"] for c in ink_)[len(ink_) // 2] if ink_ else 10
        ext.append((min((c["box"][0] for c in ink_), default=0), max((c["box"][2] for c in ink_), default=0),
                    len(ink_), sz))
    full = [e for e in ext if e[2] >= 20]
    left = sorted(e[0] for e in full)[len(full) // 5] if len(full) >= 3 else None
    right = sorted(e[1] for e in full)[len(full) * 4 // 5] if len(full) >= 3 else None
    out = []
    for k, ln in enumerate(lines):
        if k and usual and base[k] - base[k - 1] > usual * 1.4:
            out.append("")
        lo, hi, n_ink, sz = ext[k]
        if right is not None and n_ink and hi < right - 1.5 * sz and out and out[-1]:
            out.append("")
        marks = [c for c in ln if c["mark"]]
        ln = [c for c in ln if not c["mark"]]
        ln.sort(key=lambda c: -(c["box"][0] + c["box"][2]))
        owner = attach(ln, marks)
        text, prev = [], None
        for j, c in enumerate(ln):
            if is_space(c):
                ch = " "
            elif c["key"]:
                ch = table.get(c["key"])
                if ch is None:
                    unknown[c["key"]] += 1
                    ch = "\u2047"   # a glyph the OCR never read
                else:
                    # the OCR read a bracket as it reads (logical), but the line is turned
                    # round below as if every bracket were the shape on the page: undo that
                    ch = {"(": ")", ")": "(", "[": "]", "]": "["}.get(ch, ch)
                    ch += points_in(c["key"], ch)
            else:
                ch = c["c"]
                if unicodedata.category(ch) == "Cc":
                    continue        # a symbol font's codes (a running head's ornament)
            if prev is not None and ch != " ":
                # the gap from the last glyph inked, less the advance of vowel points in it
                g0, g1 = c["box"][2], prev["box"][0]
                gap = g1 - g0
                for m in marks:
                    a, b = max(g0, m["box"][0]), min(g1, m["box"][2])
                    if b > a:
                        gap -= b - a
                if gap > c["size"] * 1.2:
                    text.append("\t")      # a column's gap, in a table
                elif gap > c["size"] * 0.25 and text and text[-1] != " ":
                    text.append(" ")
            text.append(unicodedata.normalize("NFC", ch + "".join(owner.get(j, []))))
            if ch != " ":
                prev = c
        s = re.sub(r" {2,}", " ", "".join(text)).strip()
        s = re.sub(r" *\t[ \t]*", "\t", s)
        # Runs of digits and Latin were laid out left to right: turn them back.
        s = BIDI_LTR.sub(lambda m: m.group(0)[::-1], s)
        s = s.replace("(", "\0").replace(")", "(").replace("\0", ")")
        s = s.replace("[", "\0").replace("]", "[").replace("\0", "]")
        if s:
            out.append(s)
            if left is not None and lo > left + 2.5 * sz:
                out.append("")
    while out and not out[-1]:
        out.pop()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--pages")
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    doc = pymupdf.open(a.pdf)
    turned = upright(doc)
    pages = page_range(a.pages, doc.page_count)
    cache = a.out.with_suffix(".ocr")
    cache.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(lambda i: (i, ocr_page(a.pdf, i, a.dpi, cache)), pages))
    ocr = dict(res)
    legacy = legacy_fonts(doc, pages)
    votes = vote(doc, pages, ocr)
    table, thin = build_map(votes)
    alone = glyph_ocr(doc, pages, table)
    table.update(alone)
    unknown: Counter = Counter()
    with a.out.open("w", encoding="utf-8") as f:
        for i in pages:
            f.write(f"=== page {i + 1} ===\n")
            for s in decode_page(doc, i, table, unknown):
                f.write(s + "\n")
    rep = a.out.with_suffix(".decode-report.txt")
    with rep.open("w", encoding="utf-8") as f:
        for font, cp in sorted(legacy.items()):
            f.write(f"CODEPAGE {font}  {cp}\n")
        for i in turned:
            f.write(f"TURNED page {i + 1}: read as set (rotation undone, crop box opened)\n")
        f.write(f"codes mapped: {len(table)}; thin or split votes: {len(thin)}; "
                f"glyphs never read: {sum(unknown.values())} ({len(unknown)} codes)\n\n")
        for key, cnt in sorted(thin, key=str):
            f.write(f"THIN  {key}  {cnt}\n")
        for key, ch in sorted(alone.items()):
            f.write(f"ALONE {key}  {ch}   (read as a single glyph: check against the page)\n")
        for key, n in unknown.most_common():
            f.write(f"UNREAD {key}  x{n}\n")
    print(f"{a.out}: {len(pages)} pages; {len(table)} codes; {len(thin)} thin; "
          f"{sum(unknown.values())} glyphs unread -> {rep}")


if __name__ == "__main__":
    main()
