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

## The reading pack (2026-12-01)
Ronnie: "fix the OCR as best as you can and take big chunks before and after the sections on birkas
kohanim ... arrange in big easy to read letters, give me all the sources in 1 pdf so I can review and
start recording my narrations over it." → `reading-pack.yaml`, `python scripts/build-reading-pack.py
discourses/008-abulafia-kohanim` → `output/reading/008-abulafia-kohanim.pdf` (324 A4 pages; the same
text as `reading-pack.md`). The OCR it prints corrected in `sources/abulafia/gross/corrections.yaml`.
Charts: "the charts are important, and the original Hebrew names - these are all vectors of letters"
(Ronnie): those the OCR read are printed as rows; those it could not are listed on the pack's last
page, to transcribe from the page images (archive.org's page images were refused by the session's
permission check on 2026-12-01; hebrewbooks.org refuses automated access).

## The guide and the full read (2026-12-01/02)
Ronnie: "in the pdf ... break up the run-on sentences and include in small letters your connections
or brief capture of main ideas guiding the flows ... help me connect through these many run-on
sections", and "the full read for the Names and the entire text, looking for more clues or
explanations of the current sections". → `reading-guide.yaml` (applied by `build-reading-pack.py`):
where a paragraph breaks, and a short note in small type before a piece; long paragraphs without
breaks of their own are broken at sentence ends. Notes so far: שומר מצוה, נר אלהים's section and
ספר המלמד whole (now printed whole, with the alphabet treatise its copyist adds), and every clue
passage. The full read searched every work for each Name, number and figure the three works use
(the Names of 4, 12, 22, 42, 48, 72; the 60 letters; ייי; מצפ"צ; the palms; the covenants; peace)
and added 39 places (73-111, "The Names in the blessing's words, and clues"). What they open, in
brief: the Name of 12 is three times the Name of four (one for each verse), or its twelve
arrangements (48 letters, 312 = חדש = אינו גוף ולא כח בגוף); the three yuds are the heads of the
three verses and the written substitute of the Name (30, with א = אל), each opening into 72; כף
זכות and כף חובה are ספר יצירה's two pans of the scale with the tongue deciding between, the ten
fingers five against five with the Name between, = 660 = עת קץ; אבגית"ץ = 506 = הראש = מכתב דם.

Then (2026-12-02) every place 4-72 got its note, with the paragraphs around it, and Ronnie asked
for "a summary after the table of contents with the main concepts of each of the stated sources, so
I can easily review and decide which ones to dig deeper into" → `reading-summary.yaml`, printed
after the contents: seven threads that run through the works (one Name said three times; the order
of the Names and the blessing's numbers; the hands; the scale; the Name as written or by its
substitute; the kohen who is three; the words of the frame), then each work's main ideas, every
concept with its places and their pages (`--check` holds every place to a concept). Among what the
notes found: אוצר עדן הגנוז 3.31, the three הויות are the three mothers (אש, רוח, מים) and "the
names of יצירה"; 4.8, the two messengers who contend over the Name as written or its substitute,
and the Names in numbers (שדי = רחוק = 314; אלהים = מח ולב; אדני = מזוזה; יהוה = זה והבא);
5.23, the kohanim draw שדי with their fingers as the mohel does; 29.13, the Names of 12, 42, 22,
48, 72 out of the Name of four (42 = יהו יהו; 22 = אהוי); סתרי תורה, תקיעות שופר = פירוש השם
המפורש and "join שמי with אני"; גט השמות, אמת taken out of the three rows of the alphabet leaves
בגד, כלי, שקר.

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

## The charts (2026-12-02)
Ronnie gave the go-ahead to fetch the scan from archive.org. The 22 pages that hold a chart the OCR
could not read were found by matching the OCR text into archive.org's own page index, fetched
(`sources/scans/gross/`, local only) and read close up. They now print in the pack as they stand
in Gross's edition: the kohen's two hands with the letters of the Name in the fingers (נר אלהים, the
drawing beside "ויצויר בצורה זו"); א, ב, ג with each letter of the Name under the five vowels; the
letters in two rows (ב to כ, ת back to מ, א and ל apart); the points of אב"ג; the sixty letters of
the blessing in three rows of twenty (מפתח הספירות, "מצרפת משלוש"); the twelve orders of יהוה; the
three yuds over the Name (חיי הנפש); אבגית"ץ one by one up to one word (מצרף לכסף); the wheels of
ספר המלמד; the triangles of שומר מצוה; the diagrams of מצרף השכל; the teruah; and the six tables of
72 in מפתח השמות, the first the 72 Names in order. How they are set: `sources/abulafia/README.md`.

## The Hebrew copy (2026-12-02)
Ronnie: "switch the notes and summary to Hebrew - in a new copy, so we keep the English and Hebrew".
`build-reading-pack.py --lang he` prints `output/reading/008-abulafia-kohanim.he.pdf` (and
`reading-pack.he.md`) beside the English: the summary (`reading-summary.he.yaml`) and the
passages' summaries (`places.he.yaml`) in Hebrew in full; the notes from `reading-guide.he.yaml`,
so far for the three works printed whole (שומר מצוה, נר אלהים, ספר המלמד, 171 paragraphs). Where
a paragraph has no Hebrew yet its English note prints; `--check --lang he` counts them (499) and
holds the Hebrew to the English's breaks. Stopped there at Ronnie's word (too many tokens).

## Open
- The rest of the notes in Hebrew (499 paragraphs, from חיי העולם הבא on): `reading-guide.he.yaml`, the
  same `at:` as the English, the note translated.
- A few context paragraphs (mostly short headings and verses) still have no note of their own;
  long ones are broken at sentence ends.
- Authorship of נר אלהים (Gross prints it as Abulafia's; it is often counted a work of his
  school) and of ספר הצירוף, to check before either is quoted as his.
- The OCR passages need proofing against the scan or the printed volumes before anything prints.
- Abulafia's commentaries on the Guide I:61-64 (חיי הנפש, סתרי תורה, and his ספר הגאולה, not in
  hand) at the chapters where the Rambam writes "צונו בברכת כהנים": the search finds their mentions
  by keyword only; reading them chapter by chapter may find more.
- Next for the knowledge base: the lexicon entries the index points to (ברכת כהנים, נשיאות כפים,
  שם בן י"ב, ברכה משולשת, כף זכות וכף חובה), each resting on Abulafia's words at an address here
  (skill `chassidus-context`).
