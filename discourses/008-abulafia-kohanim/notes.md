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
- **The texts:** `sources/abulafia/README.md`. Nine works typed (hebrew.grimoar.cz); all
  twenty-three in Gross's edition as OCR (archive.org), each its own work in `sources/`, so
  `python scripts/source-lookup.py --find '<words>'` searches all of Abulafia. Kept for study,
  not reprinted (Ronnie, 2026-12-01: "this is just research ... we need it in the repo and build
  our knowledge base").
- **Three works given to the blessing:** שומר מצוה (the whole book, three gates on the three
  verses, 1287: `sources/md/shomer-mitzvah/shomer-mitzvah.md`), the opening section of נר אלהים
  ("עניין סוד ברכת כהנים", `sources/md/ner-elohim/`), and ספר המלמד (on the שם המפורש of the
  blessing, after the Guide I:61-64, `sources/md/hamelamed/`).

## How the search was made (two passes)
Every work searched, ignoring niqqud and quote marks, for: ברכת (ה)כהנים, ברכה משולשת, נשיאות /
נשיאת כפים, נושאים כפיהם, the words of the three verses (יברכך, יאר .. פניו, ישא .. פניו, וישם לך
שלום, ושמו את שמי, כה תברכו, אמור להם), במקדש ככתבו / במדינה בכינויו, צנועים, the 22-letter Name
(אנקתם...), and kohen near מברך / ידיהם / אצבעות; with OCR variants (ב/כ, ה/ח, נ/ג). Each hit was
read; those not about the blessing are listed at the end of `places.md`.

Second pass, the same day (Ronnie: "find more ... I think חיי העולם הבא has on ברכת כהנים, many
more - מפתח התוכחות etc."): every paragraph in every work with כהן / כהנים / כהונה, אצבע, raised
hands (נשיאה, כפיו, כפים), or a blessing within a few words of the Name (בשם, שם המפורש, שם בן...)
- 152 paragraphs, each read. It added 28 places, among them חיי העולם הבא 1.181 ("והכהן מברך את
העם בשם ומתברך מהשם"), אור השכל 7.7 (the unique Name, the unique tribe, the threefold blessing),
סתרי תורה on "הכפים לכהנים לבד", ספר החשק 3.4 (lowering the raised hands), and Abulafia's "אני כהן
מצד אשתי". Hebrew Wikisource, Sefaria and the other archive.org editions were checked for works
not in hand: none (`sources/abulafia/README.md`).

## Open
- Authorship of נר אלהים (Gross prints it as Abulafia's; it is often counted a work of his
  school) and of ספר הצירוף, to check before either is quoted as his.
- The OCR passages need proofing against the scan or the printed volumes before anything prints.
- Abulafia's commentaries on the Guide I:61-64 (חיי הנפש, סתרי תורה, and his ספר הגאולה, not in
  hand) at the chapters where the Rambam writes "צונו בברכת כהנים": the search finds their mentions
  by keyword only; reading them chapter by chapter may find more.
- Next for the knowledge base: the lexicon entries the index points to (ברכת כהנים, נשיאות כפים,
  שם בן י"ב, ברכה משולשת, כף זכות וכף חובה), each resting on Abulafia's words at an address here
  (skill `chassidus-context`).
