---
name: decode-pdf-edition
description: Bring a printed edition into sources/ from its PDF when the PDF's text layer is unreadable - a born-digital PDF whose fonts carry no Unicode map (each font subset its own cipher), an old Mac Hebrew or Windows code-page font, or a scan to OCR - and import it as a work addressed by its own sections with its printed pages marked. Set on 2026-12-07 with Amnon Gross's editions of שערי צדק, סולם העליה, ספר הצירוף, אוצר עדן גנוז, the מפתחות and שערי קדושה ח"ד (discourse 009). Use when the user brings a PDF of a sefer to add to the library, when copying text out of a PDF gives gibberish or Latin letters (äùòø), or says "OCR this book", "import this PDF", "add this edition". Argument - the PDF path and the work(s) it holds.
---

The PDF itself stays local (`sources/scans/<collection>/`, gitignored; never `git add -f`). What
enters git is the text read from it (the raw copy, never edited), its corrections, the JSON and the
markdown.

1. **Look first.** Open a few pages with PyMuPDF: `page.get_text()` and the fonts
   (`page.get_fonts()`). Real Hebrew text means no decoding is needed. Codes like \x01\x02 in
   subset fonts named TTE…t00 with no ToUnicode mean a cipher font. Latin accented letters
   (äùòø) mean a code-page font. No text at all means a scan (OCR, then proofread). Render a page
   of each kind as an image (dpi 110) and read it yourself.
2. **Decode** into the scratchpad first, never straight over a file in the repo:
   `python scripts/pdf-font-decode.py <pdf> <scratch>/<name>.decoded.txt [--pages a-b] [--jobs 4]`.
   It OCRs every page (cached in `<out>.ocr/`) and votes each glyph to the letter Tesseract reads
   there. It reads the points from the outlines, the code-page fonts by their tables, and lone
   glyphs (digits, drop caps) one by one. It writes `<name>.decode-report.txt` (CODEPAGE, THIN,
   ALONE, UNREAD).
3. **Check the report and the pages**: a table of pointed letters, a heading, a page of prose, a
   drop cap. Compare with the page image. The known weak spots:
   - display fonts (drop caps, large headings);
   - a colon or semicolon read as a digit ("זה4");
   - a hiriq where a kamatz is;
   - a space after a dotted ש;
   - a heading in a code page the decoder missed.
4. **Keep the raw copy**: `sources/<collection>/<name>.decoded.txt` and its report, never edited.
   Then **catalogue** each work in `sources/sources.yaml` with `importer: edition` and an
   `edition:` block. The block gives:
   - the PDF pages, and which PDF page is which printed page (`printed:`);
   - the running head (`head` / `head_re`);
   - `drop:` patterns;
   - the `headings:`. Find them with `python scripts/edition-import.py --headings <work>`. Give
     every heading in order; a heading that is a section's opening words takes `{at:, title:}`.
   - `corrections:` = `<raw>.corrections.yaml`, one per raw file, keyed by raw line.

   Describe the edition truly in `version:`: editor, year, what it is, and what was left out.
5. **Import and export**: `python scripts/edition-import.py <work>`, `python scripts/source-export.py
   <work>`. Then check:
   - `--check` is clean;
   - every section has its heading;
   - one ⟦עמ'⟧ mark per printed page (count with Python: grep's byte classes break on ק);
   - no mojibake is left (`[À-ÿ]{3,}`);
   - `--where <work> <address>` finds the PDF page.
6. **Correct** what the decoding misread, each against the page image: `L<line>: [[as decoded, as
   printed]]` in the corrections file; `[ALL, ""]` drops a paragraph. Tables the decoder broke are
   transcribed from the image as `⟦טבלה⟧` / `⟦שורות⟧`, and registered as figures
   (`sources/figures.yaml`).
7. **Commit** the raw copy, report, corrections, catalogue, JSON and markdown (never the PDF), and
   note the work in the collection's README.

Do not rerun a decode over a raw file already committed without diffing the new one against it in
the scratchpad first; corrections are keyed by its lines.
