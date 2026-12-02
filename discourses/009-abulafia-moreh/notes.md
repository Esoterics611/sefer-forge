# Notes — abulafia-moreh

## The aim (Ronnie, 2026-12-02)
"Start a new discourse: take the Moreh Nevuchim of the Rambam and the three works by Abulafia that
interpret the Moreh: Sitrei Torah and two others. Collect all four sources and OCR, make sure you
get the text right, then break up and in English annotate the Abulafia; then a new process: match
the explanations to the section in the Rambam, highlighting the related parts, bringing out the key
terms, and think what else you can do to highlight and bring out the interpretations and explain the
Rambam's terms based on Abulafia. Deliver the working PDFs for me to check before the final version."
It follows discourse 008 (ברכת כהנים in Abulafia's writings), which brought his works into `sources/`.

## The four sources
- **מורה נבוכים**, Ibn Tibbon's Hebrew (the translation Abulafia read), with Friedländer's English
  paragraph for paragraph: `sources/rambam/`, works `moreh-nevuchim`, `moreh-nevuchim-en`
  (address `Part 1.1.5`).
- **ספר הגאולה** (1273): R. Rafael Cohen's edition, transcribed from the scan for this discourse:
  `sources/abulafia/geulah/` (address page.line). Pages 1, 2, 7, 8 checked against the image; the
  rest is a second OCR (tesseract) to be read against the image page by page.
- **חיי הנפש** (1279) and **סתרי תורה** (1280): Gross's edition, archive.org's OCR with
  `sources/abulafia/gross/corrections.yaml` (address = OCR line). The page images and a second OCR
  of both works are local (`sources/scans/gross/`; `scripts/abulafia-ocr-check.py --fetch` gets
  them again).
- Details and how to fetch again: `sources/abulafia/README.md` §3-4.

## What the sources showed
- **All three commentaries are built on the 36 secrets** (14, 12, 10 by the Guide's parts), each
  "known from" a list of chapters. The lists are in `secrets.yaml`, read from the OCR, each to be
  checked against the page when its secret is worked.
- **Abulafia's chapter numbers.** In חיי הנפש and סתרי תורה his Part I has 75 chapters ('אונקלוס
  הגר', standard I:27, is part of his I:26): his I:N for N > 26 is standard I:N+1 (Gross says so;
  confirmed: secret 1's lists in ספר הגאולה and סתרי תורה are the same once shifted). ספר הגאולה
  counts as we do.
- **Secret 1** (צלם ודמות): ספר הגאולה and סתרי תורה give the same list, seven years apart. Geulah's
  own point is the Guide's frame (I:1 → III:54: "במה שבו החל בו סיים וגלה כל הסוד"); חיי הנפש makes
  דמות imagination and צלם intellect, and adds to אדם (I:14) a third sense, "המיוחד"; סתרי תורה gives
  its method of reading the references (רמז, גלגול שם, סבוב עניין) and צלם ודמות = 616 = התורה =
  דורות, its letters למוד מצות.
- Geulah's copy of the Guide differs from our Ibn Tibbon in small ways (התמונה → האמונה, המדובק →
  המדובר, אינו → יבינו): noted in the pieces.

## The working edition (2026-12-02)
`moreh-pack.yaml` → `python scripts/build-moreh-pack.py discourses/009-abulafia-moreh` →
`output/reading/009-abulafia-moreh.pdf` (31 pages; `moreh-pack.md` the same text). Before the
secrets: the map of all 36 (each commentary's chapters, standard numbering) and the Guide chapter by
chapter (which secrets draw on it, which Geulah pages quote it). Then each worked secret:
- where the Guide teaches it (the three lists);
- the Guide's passages, the phrases a commentary takes up highlighted, with the siglum of each
  commentary (G, C, S) and links to its pieces ("explained in"), Friedländer's English under each;
- each commentary cut into pieces (G1, C1, S1 ...), one idea or one Guide reference each, each with
  an English note and links to its Guide paragraphs; the build fails unless every word of the
  secret's stretch prints;
- key terms (the Guide's sense beside Abulafia's reading); numbers and letters, computed (a claim
  that does not hold fails the build); the three together.
Proofed: `python scripts/proof-pdf.py output/reading/009-abulafia-moreh.pdf --profile moreh`: no
errors; the warnings are the English text and dashes of the Guide at line starts.

## Next
1. Ronnie checks the working PDF (the format, the depth of the notes, the length).
2. Then secret by secret: check the commentaries' text against the pages
   (`abulafia-ocr-check.py <first line> <last line> --fetch`, then `corrections.yaml`; ספר הגאולה
   pages in `sefer-hageulah.txt`), cut, annotate, match, terms, numbers, together; rebuild and proof.
   Geulah's later secrets: secret 2 from 8.18, secret 3 (עניין כסא) from 9.23; the edition notes
   a gap "מפה חסר עד סוד ג'" (9.22).
3. The commentaries' introductions (Geulah pp. 1-6; חיי הנפש L6265-L6488; סתרי תורה L89402-L90123)
   are not yet in the edition: they say why and how he reveals the secrets.
