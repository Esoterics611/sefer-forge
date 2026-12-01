# Notes — abulafia-kohanim

## The aim (Ronnie, 2026-12-01)
To open the teachings of R. Abraham Abulafia wherever they touch ברכת כהנים. Abulafia explains
the שם המפורש as the blessing of the priests itself, so it should come up in many places. First
step: find all of them and capture the source text; then an index of every place with its
context.

## Where things stand
- **The index:** `places.md` (built from `places.yaml` by `python scripts/build-places.py
  discourses/008-abulafia-kohanim`; `--check` checks every quotation in the summaries against
  the text).
- **The texts:** `sources/abulafia/README.md`. Nine works typed (hebrew.grimoar.cz, in git);
  all twenty-three in Gross's edition as OCR (archive.org, local only, `scripts/abulafia-gross.py`).
- **Three works given to the blessing:** שומר מצוה (the whole book, three gates on the three
  verses, 1287), the opening section of נר אלהים ("עניין סוד ברכת כהנים"), and ספר המלמד (on the
  שם המפורש of the blessing, after the Guide I:61-64). Their full text, read from the OCR, is
  written by the build to `sources/scans/abulafia/full/` (local only).

## How the search was made
Every work searched, ignoring niqqud and quote marks, for: ברכת (ה)כהנים, ברכה משולשת, נשיאות /
נשיאת כפים, נושאים כפיהם, the words of the three verses (יברכך, יאר .. פניו, ישא .. פניו, וישם לך
שלום, ושמו את שמי, כה תברכו, אמור להם), במקדש ככתבו / במדינה בכינויו, צנועים, the 22-letter Name
(אנקתם...), and kohen near מברך / ידיהם / אצבעות; with OCR variants (ב/כ, ה/ח, נ/ג). Each hit was
read; those not about the blessing are listed at the end of `places.md`.

## Open
- Authorship of נר אלהים (Gross prints it as Abulafia's; it is often counted a work of his
  school) and of ספר הצירוף, to check before either is quoted as his.
- The OCR passages need proofing against the scan or the printed volumes before anything prints.
- Abulafia's commentaries on the Guide I:61-64 (חיי הנפש, סתרי תורה, and his ספר הגאולה, not in
  hand) at the chapters where the Rambam writes "צונו בברכת כהנים": the search finds their mentions
  by keyword only; reading them chapter by chapter may find more.
- Whether to keep Gross's text of שומר מצוה (and the other works) in the repository: it is his
  edition, and the repository is public.
