#!/usr/bin/env python3
"""Page images of the website's samples (site/samples/).

    python scripts/site-samples.py            # every sample whose PDF is built
    python scripts/site-samples.py handout-he # one of them, by key in SAMPLES

The Give page (site/give.html, and the Hebrew page site/he/give.html) shows
the work page by page in one viewer. Each sample here is a printed PDF and the
pages of it the viewer shows:

    site/samples/<dir>/<prefix>-NN.webp   (+ <prefix>-NN-t.webp, the thumbnail)
    site/samples/<dir>/<pdf name>         (when the sample publishes its PDF)

The samples (2026-11-17):
- biur: chosen pages of the ביאור of 005, the morning prayer after the Arizal
  (deployed at Ronnie's word; the PDF is not published while §9-§13 are
  unwritten). Its section openings move when the text grows: check them
  against the PDF's headings before rerunning.
- pamphlet: the pamphlet of 004, the Alter Rebbe's gloss on the garments of
  the soul explained note by note (chosen pages, and the PDF). Its part
  openings move when the discourse grows: check them against the contents
  page before rerunning.
- pack: its reading pack (session 001), every page and the PDF.
- handout-he, handout-en: the four-page class handout on the garments of the
  soul (004), in Hebrew and in English, every page and the PDFs.
- padah: the פדה בשלום booklet (006), chosen pages and the PDF (Ronnie, 2026-11-25):
  python scripts/build-biur.py discourses/006-padah-beshalom/biur --pdf
  python scripts/proof-pdf.py output/biur/006-padah-beshalom.pdf --profile biur-booklet
- yichud-01: שער היחוד, chapter 1 with its ביאור (007), every page and the PDF:
  python scripts/build-biur.py discourses/007-shaar-hayichud-perushim/biur-perek-01 --pdf
  python scripts/proof-pdf.py output/biur/007-shaar-hayichud-perek-01.pdf --profile biur-woven
- ko-tevarchu: the booklet כה תברכו (008), 15 chosen pages and the PDF (Ronnie, 2026-12-06),
  featured at the top of both home pages:
  python scripts/build-reading-selection.py discourses/008-abulafia-kohanim/selections/01-shomer-mitzvah-he.yaml
  python scripts/proof-pdf.py output/reading/008-abulafia-kohanim-01-shomer-mitzvah-he.pdf
  Its pages are fixed while the booklet stays 52 pages; if it moves, check them against its contents.
- tzeruf: חכמת הצירוף (009), the edition: the three books in their full text, each cut followed by its
  explanation, 17 chosen pages and the whole PDF, in the library beside the app of the combinations.
  Ronnie, 2026-12-13: "publish the full version of the full text to the website ... the texts still
  show 243 pages not 400+": the edition took the place of the 243-page textbook, under the same PDF
  name, so links to the textbook open the edition.
  python scripts/build-course-he.py --book discourses/009-chochmat-hatzeruf/course/edition
  python scripts/proof-pdf.py output/course/009-chochmat-hatzeruf-edition.pdf
  Its pages are fixed while the edition stays 442 pages; if it moves, check them against its contents
  (and the page numbers in site/index.html, site/tzeruf.html and their Hebrew pages). The pages link
  the PDF as chochmat-hatzeruf.pdf?v=442: a browser that kept the textbook under that name showed
  its 243 pages (2026-12-13), so when the PDF changes, change the mark in every link with it.
- chayei-volume: חיי העולם הבא as its own volume (009), 140 A4 pages: seventeen chosen pages and the PDF
  (Ronnie, 2026-12-23):
  python scripts/build-course-he.py --book discourses/009-chochmat-hatzeruf/chayei-haolam-haba
  python scripts/proof-pdf.py output/course/chayei-haolam-haba.pdf --profile course-volume
  Its pages are fixed while it stays 158 pages; if it moves, check them against the captions.
- arbaah-shemot: the booklet on the four Names (009), 16 pages, every page and the PDF (Ronnie, 2026-12-24):
  python scripts/build-kitzur.py discourses/009-chochmat-hatzeruf/kitzur/arbaah-shemot.md
- kitzur-en (its Hebrew left the site on 2026-12-24): the condensed חיי העולם הבא (009), 16 pages in Hebrew and in English, every
  page and the PDFs, in the library beside the edition its pages point to (Ronnie, 2026-12-14):
  python scripts/build-kitzur.py discourses/009-chochmat-hatzeruf/kitzur/chayei-haolam-haba.md
  python scripts/build-kitzur.py discourses/009-chochmat-hatzeruf/kitzur/chayei-haolam-haba-en.md
  python scripts/proof-pdf.py output/kitzur/009-chayei-haolam-haba.pdf
  python scripts/proof-pdf.py output/kitzur/009-chayei-haolam-haba-en.pdf
  Its pages point to the edition's pages: if the edition moves, the @ed lines move with it.
- sodot-1, sodot-2, sodot-3: סודות מורה הנבוכים (011), the three volumes: chosen pages and the PDFs (Ronnie, 2026-12-25:
  "publish the three volumes to the site"), in the place of the first six secrets as booklets of their own (2026-12-24).
  Those six PDFs' addresses stay: each opens the same secret as it now stands (ALSO, below), not linked from the page.
  The printed PDFs are kept in git, in each volume's pdf/; built by
  python scripts/build-course-he.py --book discourses/011-sodot-hamoreh/volume-N
  python scripts/proof-pdf.py output/course/sodot-hamoreh-N.pdf --profile course-volume
  Their pages are fixed while the volumes stay 221, 117 and 107 pages; if one moves, check them against the captions.
- sodot-book: the same 36 secrets as one book of 443 pages, first on The texts; the three volumes above moved to a card of their own at the
  bottom (Ronnie, 2026-12-25). Kept in git, in whole/pdf/; built by
  python scripts/build-course-he.py --book discourses/011-sodot-hamoreh/whole
  python scripts/proof-pdf.py output/course/sodot-hamoreh.pdf --profile course-volume
- lexicon: the lexicon in print, 124 A5 pages, thirteen chosen pages and the PDF (Ronnie, 2026-12-25). Kept in git, in knowledge/lexicon-print/:
  python scripts/build-lexicon.py
  python scripts/proof-pdf.py output/lexicon/lexicon.pdf
  When the lexicon grows, the count stands in catalog.yaml, both home pages and both Give pages, and the captions' page numbers move.
- vayigash: the VaYigash full source (010), Torah Or and the Rebbe's maamarim on "ועבדי דוד", 23 A4 pages:
  ten chosen pages and the PDF, in the library; /vayigash forwards to its page (Ronnie, 2026-12-14):
  python scripts/build-handout.py discourses/010-vayigash/handouts/vayigash-full-source.md
  python scripts/proof-pdf.py output/handouts/vayigash-full-source.pdf
  Its pages are fixed while it stays 23 pages; if it moves, check them against the captions.

Build and proof the PDFs first (CLAUDE.md: no PDF goes out unproofed):

    python scripts/build-biur.py discourses/005-kavanot-shacharit/biur-arizal --pdf
    python scripts/proof-pdf.py output/biur/005-kavanot-shacharit-arizal.pdf --profile biur
    python scripts/build-pamphlet.py discourses/004-levushei-haneshama
    python scripts/build-references.py discourses/004-levushei-haneshama/sessions/001
    python scripts/proof-pdf.py output/pamphlets/004-levushei-haneshama.pdf
    python scripts/proof-pdf.py output/references/004-levushei-haneshama-001.pdf
    python scripts/build-handout.py discourses/004-levushei-haneshama/handouts/levushei-haneshama-mavo.md
    python scripts/build-handout.py discourses/004-levushei-haneshama/handouts/levushei-haneshama-mavo-en.md
    python scripts/proof-pdf.py output/handouts/levushei-haneshama-mavo.pdf
    python scripts/proof-pdf.py output/handouts/levushei-haneshama-mavo-en.pdf

then run this, check that the page captions still describe the pages it prints (DOCS in
the Give pages' scripts; for The texts, catalog/catalog.yaml, then
python scripts/build-catalog.py, which also redraws each work's picture), and publish
with scripts/deploy-site.sh.
Made in a cloud container, the pages show the preview fonts
(scripts/setup-cloud.sh); made at home, the house fonts.

site/samples/levushei-haneshama/pack-closeup.webp (the process section's
close-up of a reading pack) was cut from the 8 Nov reading pack and is kept as
it is.
"""
from __future__ import annotations

import io
import shutil
import sys
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
THUMB_WIDTH = 220

# key -> (PDF, folder under site/samples, file prefix, pages (None = all),
#         width of the full-size image, published name of the PDF or None)
SAMPLES = {
    "biur": (ROOT / "output/biur/005-kavanot-shacharit-arizal.pdf", "kavanot-shacharit", "biur",
             [1, 2, 11, 18, 25, 39, 53, 57], 1240, None),
    "pamphlet": (ROOT / "output/pamphlets/004-levushei-haneshama.pdf", "levushei-haneshama", "pamphlet",
                 [1, 2, 3, 8, 10, 13, 16, 19], 1240, "levushei-haneshama-pamphlet.pdf"),
    "pack": (ROOT / "output/references/004-levushei-haneshama-001.pdf", "levushei-haneshama", "pack",
             None, 1500, "levushei-haneshama-reading-pack.pdf"),
    "handout-he": (ROOT / "output/handouts/levushei-haneshama-mavo.pdf", "levushei-haneshama",
                   "handout-he", None, 1240, "levushei-haneshama-handout.pdf"),
    "handout-en": (ROOT / "output/handouts/levushei-haneshama-mavo-en.pdf", "levushei-haneshama",
                   "handout-en", None, 1240, "levushei-haneshama-handout-en.pdf"),
    # Published at Ronnie's word, 2026-11-25: the פדה בשלום booklet (chosen pages, and the
    # whole PDF) and the first chapter of שער היחוד with its ביאור (every page, and the PDF).
    "padah": (ROOT / "output/biur/006-padah-beshalom.pdf", "padah-beshalom", "booklet",
              [1, 2, 4, 5, 8, 15, 19, 35, 57, 67, 68, 72], 1240, "padah-beshalom.pdf"),
    "yichud-01": (ROOT / "output/biur/007-shaar-hayichud-perek-01.pdf", "shaar-hayichud", "perek-01",
                  None, 1240, "shaar-hayichud-perek-01.pdf"),
    # Published at Ronnie's word, 2026-12-06 ("put it on the website, prominently"): the booklet
    # כה תברכו (008), chosen pages and the whole PDF, featured at the top of the home pages.
    "ko-tevarchu": (ROOT / "output/reading/008-abulafia-kohanim-01-shomer-mitzvah-he.pdf", "ko-tevarchu",
                    "booklet", [1, 2, 3, 6, 22, 23, 26, 36, 40, 41, 43, 46, 49, 51, 52], 1240,
                    "ko-tevarchu.pdf"),
    # Published at Ronnie's word (the textbook 2026-12-08; the edition in its place 2026-12-13):
    # discourse 009's three books in full with the explanation after each cut; chosen pages (the
    # form, and each part's figures and findings) and the whole PDF, under the textbook's name.
    "tzeruf": (ROOT / "output/course/009-chochmat-hatzeruf-edition.pdf", "chochmat-hatzeruf", "edition",
               [1, 2, 3, 9, 21, 65, 122, 164, 198, 274, 308, 324, 347, 369, 407, 416, 422], 1240,
               "chochmat-hatzeruf.pdf"),
    # Published at Ronnie's word, 2026-12-24 ("yes update the website, replace the old one"): חיי העולם הבא as a volume of its own (009),
    # chosen pages and the whole PDF; read again by outside readers and published anew at his word, 2026-12-30.
    "chayei-volume": (ROOT / "output/course/chayei-haolam-haba.pdf", "chayei-haolam-haba-full", "volume",
                      [1, 2, 3, 4, 8, 23, 27, 32, 46, 63, 77, 86, 90, 108, 129, 138, 140], 1240,
                      "chayei-haolam-haba-full.pdf"),
    # Published at Ronnie's word, 2026-12-14: the condensed חיי העולם הבא, 16 pages in Hebrew and in
    # English, every page and both PDFs, each page pointing to its pages in the edition above.
    # The Hebrew one gave its place to the booklet on the four Names, at Ronnie's word, 2026-12-24 ("publish to the site").
    "arbaah-shemot": (ROOT / "output/kitzur/009-arbaah-shemot.pdf", "arbaah-shemot", "names",
                      None, 1240, "arbaah-shemot.pdf"),
    # In English, 2026-12-31 (Ronnie: "publish an English translation of the Hebrew booklet to the website").
    "arbaah-shemot-en": (ROOT / "output/kitzur/009-arbaah-shemot-en.pdf", "arbaah-shemot", "en",
                         None, 1240, "arbaah-shemot-en.pdf"),
    "kitzur-en": (ROOT / "output/kitzur/009-chayei-haolam-haba-en.pdf", "chayei-haolam-haba", "kitzur-en",
                  None, 1240, "chayei-haolam-haba-en.pdf"),
    # Published at Ronnie's word, 2026-12-25 ("one single work ... 1 book that includes all of them"; "publish a new lexicon"): the 36 secrets
    # as one book, twenty chosen pages and the whole PDF, first on The texts; the lexicon in print, thirteen pages and the PDF;
    # with his explanations from the shiurim the same day ("Publish and merge").
    "sodot-book": (ROOT / "discourses/011-sodot-hamoreh/whole/pdf/sodot-hamoreh.pdf", "sodot-hamoreh", "book",
                   [1, 2, 4, 15, 22, 49, 58, 89, 113, 182, 195, 250, 255, 330, 356, 371, 400, 432, 441, 443], 1240,
                   "sodot-hamoreh.pdf"),
    # Published at Ronnie's word, 2026-12-26 ("publish the finished book to the site when it's done"): חיי הנפש (012), the whole book, in Hebrew and
    # in English, in the place of its drafts (2026-12-25, 2026-12-26). Build and proof first:
    #   python scripts/build-course-he.py --book discourses/012-chayei-hanefesh/he
    #   python scripts/build-course-en.py --book discourses/012-chayei-hanefesh/en
    # When a page moves: the numbers here and in the catalog's captions, and the ?v= marks in the catalog with them.
    "nefesh-he": (ROOT / "discourses/012-chayei-hanefesh/he/pdf/chayei-hanefesh.pdf", "chayei-hanefesh", "he",
                  [1, 2, 3, 17, 19, 67, 87, 94, 100, 110, 124, 164, 224, 232, 244, 261, 275, 285, 303, 314, 317], 1240, "chayei-hanefesh.pdf"),
    "nefesh-en": (ROOT / "discourses/012-chayei-hanefesh/en/pdf/chayei-hanefesh-en.pdf", "chayei-hanefesh", "en",
                  [1, 2, 3, 20, 23, 87, 112, 121, 130, 143, 160, 213, 289, 298, 314, 337, 352, 365, 389, 403, 407], 1240, "chayei-hanefesh-en.pdf"),
    # Published at Ronnie's word, 2026-12-30 ("publish the 2 existing moreh kuntresim"; "keep these as individual kuntresim, not a single book"; the third, and the
    # shorter print of all three, at "let's publish everything we have", "fix them all and republish"):
    # the secrets of the Guide explained, each its own pamphlet and PDF: chosen pages. Build and proof first:
    #   python scripts/build-course-he.py --book discourses/011-sodot-hamoreh/kuntresim --chapter N
    **{f"sod-{n}": (ROOT / f"discourses/011-sodot-hamoreh/kuntresim/pdf/sod-hamoreh-{n:02d}.pdf", "sodot-hamoreh-kuntresim",
                    f"sod-{n:02d}", pages, 1240, f"sod-hamoreh-{n:02d}.pdf")
       for n, pages in ((1, [1, 2, 4, 7, 9, 11, 13, 16]), (2, [1, 2, 4, 8, 15, 16, 24]), (3, [1, 3, 9, 15, 17, 23, 25, 30, 32]),
                        (4, [1, 2, 5, 22, 26, 36, 38, 42, 45, 52]), (5, [1, 2, 5, 6, 9, 13, 14, 16]), (6, [1, 2, 3, 5, 8, 9, 12, 16]))},
    # The same four in English, at Ronnie's word, 2026-12-31 ("let's do a careful English translation for the 4 pamphlets we have"; "deploy everything when
    # done, then keep going to the next secret"): scripts/build-course-en.py --book discourses/011-sodot-hamoreh/kuntresim-en --chapter N
    **{f"sod-{n}-en": (ROOT / f"discourses/011-sodot-hamoreh/kuntresim-en/pdf/sod-hamoreh-en-{n:02d}.pdf", "sodot-hamoreh-kuntresim",
                       f"sod-{n:02d}-en", pages, 1240, f"sod-hamoreh-en-{n:02d}.pdf")
       for n, pages in ((1, [1, 2, 4, 8, 11, 14, 17, 20]), (2, [1, 2, 4, 11, 13, 19, 22, 24, 32]), (3, [1, 3, 4, 14, 19, 22, 29, 35, 42, 44]),
                        (4, [1, 2, 5, 30, 34, 46, 50, 54, 58, 68]))},
    "lexicon": (ROOT / "knowledge/lexicon-print/lexicon.pdf", "lexicon", "lexicon",
                [1, 2, 4, 9, 24, 35, 44, 69, 74, 85, 98, 131, 136], 1240, "lexicon.pdf"),
    # Published at Ronnie's word, 2026-12-25 ("publish the three volumes to the site"): סודות מורה הנבוכים (011), whole:
    # chosen pages of each volume (the opening pages, the figures and findings, the back page) and the three PDFs.
    **{f"sodot-{v}": (ROOT / f"discourses/011-sodot-hamoreh/volume-{v}/pdf/sodot-hamoreh-{v}.pdf", "sodot-hamoreh",
                      f"vol-{v}", pages, 1240, f"sodot-hamoreh-{v}.pdf")
       for v, pages in ((1, [1, 2, 13, 17, 20, 47, 53, 56, 87, 106, 111, 138, 164, 180, 193, 221]),
                        (2, [1, 2, 13, 29, 34, 43, 66, 94, 97, 103, 108, 109, 112, 117]),
                        (3, [1, 2, 5, 15, 20, 27, 33, 35, 54, 64, 65, 81, 83, 96, 105, 107]))},
    # Published at Ronnie's word, 2026-12-14 ("publish just the full doc to the site ... for now publish the
    # big one"): the VaYigash full source (010), ten chosen pages and the whole PDF.
    "vayigash": (ROOT / "output/handouts/vayigash-full-source.pdf", "vayigash", "full",
                 [1, 2, 3, 4, 5, 6, 7, 8, 13, 19], 1240, "vayigash.pdf"),
    # Published at Ronnie's word, 2026-12-14 ("publish to website ... after English edition"): the
    # VaYigash booklet as three ideas (010), four pages folded, in Hebrew and in English, every page and both PDFs.
    "vayigash-he": (ROOT / "output/handouts/vayigash.pdf", "vayigash", "booklet-he",
                    None, 1240, "vayigash-booklet.pdf"),
    "vayigash-en": (ROOT / "output/handouts/vayigash-en.pdf", "vayigash", "booklet-en",
                    None, 1240, "vayigash-booklet-en.pdf"),
}

# PDFs published beside a sample's own, at addresses once given out: key -> [(PDF, published name)]
ALSO = {
    "nefesh-he": [(ROOT / "discourses/012-chayei-hanefesh/he/pdf/chayei-hanefesh.pdf", "chayei-hanefesh-draft.pdf")],
    "nefesh-en": [(ROOT / "discourses/012-chayei-hanefesh/en/pdf/chayei-hanefesh-en.pdf", "chayei-hanefesh-draft-en.pdf")],
    **{f"sodot-{v}": [(ROOT / f"discourses/011-sodot-hamoreh/volume-{v}/pdf/sodot-hamoreh-{v}-{n:02d}.pdf", f"sodot-hamoreh-{v}-{n:02d}.pdf")
                     for n in range(1, last + 1)] for v, last in ((1, 14), (2, 12), (3, 10))},      # each secret by itself, on the Guide's page
}


def render(page: pymupdf.Page, width: int) -> Image.Image:
    zoom = width / page.rect.width
    pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))
    return Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")


def build(key: str) -> bool:
    pdf, folder, prefix, pages, width, published = SAMPLES[key]
    if not pdf.exists():
        print(f"{key}: build this first (see the header of this script): {pdf.relative_to(ROOT)}")
        return False
    out = ROOT / "site" / "samples" / folder
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob(f"{prefix}-[0-9][0-9]*.webp"):   # page images only, not pack-closeup.webp
        old.unlink()
    doc = pymupdf.open(pdf)
    chosen = pages or list(range(1, doc.page_count + 1))
    for n, page_no in enumerate(chosen, 1):
        im = render(doc[page_no - 1], width)
        im.save(out / f"{prefix}-{n:02d}.webp", "WEBP", quality=82, method=6)
        thumb = im.copy()
        thumb.thumbnail((THUMB_WIDTH, THUMB_WIDTH * 2))
        thumb.save(out / f"{prefix}-{n:02d}-t.webp", "WEBP", quality=72, method=6)
    if published:
        shutil.copyfile(pdf, out / published)
    for other, name in ALSO.get(key, []):
        shutil.copyfile(other, out / name)
    print(f"{key}: {len(chosen)} of {doc.page_count} pages"
          + (f", PDF as {folder}/{published}" if published else ""))
    return True


def main(argv: list[str]) -> int:
    keys = argv or list(SAMPLES)
    unknown = [k for k in keys if k not in SAMPLES]
    if unknown:
        print("unknown sample(s): " + ", ".join(unknown) + "; known: " + ", ".join(SAMPLES))
        return 2
    ok = [build(k) for k in keys]
    print("Now check the page captions (DOCS) in site/give.html, site/he/give.html, and in catalog/catalog.yaml;")
    print("then python scripts/build-catalog.py.")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
