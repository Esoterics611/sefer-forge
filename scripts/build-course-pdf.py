#!/usr/bin/env python3
"""Print course documents of discourse 009 (notes, plans, the survey) as one A4 PDF.

The documents are markdown in English with Hebrew quoted at length (docs/name-course.md); each
becomes a part opening a page, behind a cover. Figures are the course's SVGs (scripts/name-figures.py),
linked from the markdown. Layout: templates/course-doc.css; proof with
`python scripts/proof-pdf.py output/course/<name>.pdf --profile course-doc`.

    python scripts/build-course-pdf.py <name> "<title>" "<subtitle>" <file.md> [<file.md> ...] [--png]
        → output/course/<name>.pdf (and html/<name>.html beside it)
"""
from __future__ import annotations

import html
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "course"
_spec = importlib.util.spec_from_file_location("build_reading_pack", ROOT / "scripts" / "build-reading-pack.py")
RP = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RP)
HEB = re.compile(r"[א-ת]")
LAT = re.compile(r"[A-Za-z]")


RUN = re.compile(r"[\u05d0-\u05ea](?:[\u05d0-\u05ea\u05b0-\u05c7\s'\"\u05f3\u05f4.,:;()\[\]\-\u2013\u2026?!]*"
                 r"[\u05d0-\u05ea\u05b0-\u05c7'\u05f3\u05f4])?")
CODE_RUN = re.compile(r"[\u05d0-\u05ea](?:(?:[\u05d0-\u05ea'\u05f3\u05f4 ]|&quot;)*[\u05d0-\u05ea])?")


def isolate(body: str) -> str:
    """Every run of Hebrew in the text (outside code) set apart as right to left, so a quotation that
    wraps keeps its order inside an English line. A run ends on a letter; a bracket it opens and the
    text closes right after is taken in."""
    out, in_code = [], False
    for piece in re.split(r"(<[^>]+>)", body):
        if piece.startswith("<"):
            if piece.startswith("<code"):
                in_code = True
            elif piece.startswith("</code"):
                in_code = False
            out.append(piece)
            continue
        if not HEB.search(piece):
            out.append(piece)
            continue
        if in_code:
            # in a program only the Hebrew itself (a string, a word in a comment) is set apart, so the
            # line keeps the program's left-to-right order: ["ק", "ר"] stays in that order
            out.append(CODE_RUN.sub(lambda m: f'<span dir="rtl">{m.group(0)}</span>', piece))
            continue
        res, i = [], 0
        for m in RUN.finditer(piece):
            j = m.end()
            while piece[m.start():j].count("(") > piece[m.start():j].count(")") and j < len(piece) and piece[j] == ")":
                j += 1
            if piece[j - 1] == "'" and piece[j:j + 1] == "s" and not piece[j + 1:j + 2].isalpha():
                j -= 1                       # an English possessive (יהוה's) stays with the English
            if m.start() < i:
                continue
            res.append(piece[i:m.start()] + f'<span dir="rtl">{piece[m.start():j]}</span>')
            i = j
        out.append("".join(res) + piece[i:])
    return "".join(out)


def raster(svg: Path, scale: int = 3) -> Path:
    """An SVG figure as a PNG at print resolution, for the PDF (the SVG stays the source the apps use)."""
    m = re.search(r'width="(\d+)" height="(\d+)"', svg.read_text(encoding="utf-8"))
    w, h = int(m.group(1)), int(m.group(2))
    import hashlib                                     # by its content: made once, and two books' figures of one name never meet
    out = OUT / "html" / "fig" / f"{svg.stem}-{hashlib.md5(svg.read_bytes() + bytes([scale])).hexdigest()[:10]}.png"
    if out.exists():
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    page = out.with_suffix(".html")
    page.write_text(f'<html><body style="margin:0;background:#fff"><img src="file://{svg.resolve()}" '
                    f'width="{w}" height="{h}" style="display:block"></body></html>', encoding="utf-8")
    subprocess.run([RP.R.chrome(), "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                    "--allow-file-access-from-files", f"--force-device-scale-factor={scale}",
                    f"--window-size={w},{h}", f"--screenshot={out.resolve()}", str(page.resolve())],
                   check=True, capture_output=True)
    page.unlink()
    return out


def part_html(md: Path) -> tuple[str, str]:
    text = md.read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)          # front matter
    body = subprocess.run(["pandoc", "-f", "markdown-smart", "-t", "html5", "--wrap=none"], input=text,
                          capture_output=True, text=True, check=True).stdout
    def src(m):
        p = (md.parent / m.group(1)).resolve()
        return f'src="file://{raster(p) if p.suffix == ".svg" else p}"'
    body = re.sub(r'src="(?!/|https?:|file:)([^"]+)"', src, body)
    # marks the house font lacks, in the generated reports and the outlines (before the direction is
    # decided, since an arrow becomes an English word)
    body = (body.replace("✓", '<span class="mk">+</span>').replace("✗", '<span class="mk">−</span>')
            .replace(" → ", " to ").replace("→", " to ").replace(" ← ", " from ").replace("←", " from "))
    # a cell, item or paragraph with Hebrew and no English is set right to left
    body = re.sub(r"<(td|li|p)>((?:(?!</\1>).)*)</\1>",
                  lambda m: (f'<{m.group(1)} dir="rtl">{m.group(2)}</{m.group(1)}>'
                             if HEB.search(m.group(2)) and not LAT.search(re.sub(r"<[^>]+>", "", m.group(2)))
                             else m.group(0)), body, flags=re.S)
    body = isolate(body)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    return (re.sub(r"<[^>]+>", "", m.group(1)) if m else md.stem), body


def build(name: str, title: str, subtitle: str, files: list[Path]) -> Path:
    parts = [part_html(f) for f in files]
    items = "".join(f"<li>{html.escape(t)}</li>" for t, _ in parts)
    # chapters that carry their own numbers ("1. The 231 gates") are listed without the list's
    own = sum(bool(re.match(r"\d+\.", t)) for t, _ in parts) > len(parts) / 2
    doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
           f'<link rel="stylesheet" href="../../../templates/course-doc.css"></head><body>'
           f'<section class="cover"><p class="t" dir="rtl">{html.escape(title)}</p>'
           f'<p class="s">{html.escape(subtitle)}</p><ol class="parts{' own' if own else ''}">{items}</ol>'
           f'<p class="proof">First proof, 2026-12-08. Each statement rests on words at an address in the '
           f'library; every number and figure is recomputed by scripts/method-checks.py, which also lists '
           f'what is still open.</p></section>'
           + "".join(f'<section class="part">{b}</section>' for _, b in parts) + "</body></html>")
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    h = OUT / "html" / f"{name}.html"
    h.write_text(doc, encoding="utf-8")
    pdf = OUT / f"{name}.pdf"
    subprocess.run([RP.R.chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-sandbox",
                    "--allow-file-access-from-files", "--generate-pdf-document-outline",
                    f"--print-to-pdf={pdf.resolve()}", str(h.resolve())], check=True, capture_output=True)
    return pdf


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) < 4:
        print(__doc__)
        return 2
    pdf = build(args[0], args[1], args[2], [ROOT / a for a in args[3:]])
    print(f"→ {pdf.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
