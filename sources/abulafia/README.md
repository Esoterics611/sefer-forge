# sources/abulafia — R. Abraham Abulafia's writings

Taken in for discourse 008 (`discourses/008-abulafia-kohanim/`, ברכת כהנים in his writings),
2026-12-01, for study (nothing here is reprinted). Two copies of his works: nine typed and
clean, and all twenty-three as OCR.

## 1. hebrew.grimoar.cz — nine works, typed

| Work | id | Sections |
|---|---|---|
| חיי העולם הבא | `chayei-haolam-haba` | one |
| וזאת ליהודה | `vezot-lihuda` | one (the letter) |
| אור השכל | `or-hasechel` | the הקדמה and חלק א-י |
| ספר החשק | `sefer-hacheshek` | חלק א-ב, סימן א-ג |
| אמרי שפר | `imrei-shefer` | הקדמה, מאמר א-ג, שער א-ג, חלק א-ג |
| גן נעול | `gan-naul` | one |
| שבע נתיבות התורה | `sheva-netivot-hatorah` | one (the letter) |
| אוצר עדן הגנוז | `otzar-eden-haganuz` | הקדמה; אוצר, עדן, גנוז, חלק א-י each (the site leaves גנוז חלק י' unheaded) |
| גט השמות | `get-hashemot` | one |

Each page is kept as downloaded (`<id>.grimoar.htm`, windows-1255, never edited); the JSON
(`<id>.he.json`) is generated from it by `python scripts/grimoar-import.py <id>`, the markdown
(`sources/md/<id>/<id>.md`) by `python scripts/source-export.py <id>`. The site does not mark
printed pages in these works, so the address is **section.paragraph**: section N is the Nth
heading on the page (`layout: headings` in `sources.yaml`); `otzar-eden-haganuz 31.3` is the
third paragraph of גנוז חלק ט'. Sefaria's Gan Naul, Get HaShemot, Ohr HaSekhel, VeZot
LiYehuda and Sefer HaCheshek are the same text (checked 2026-12-01, word counts).

## 2. Amnon Gross's edition — all the works, OCR (`gross/`)

Amnon Gross published Abulafia's writings from the manuscripts (Jerusalem, distributed by
Aharon Barzani, Tel Aviv, 1999-2003). Archive.org holds a scan of the whole set, item
`abulafiacompletewritingshebrew` ("Abraham Abulafia Complete Writings Hebrew"), with the text
archive.org read from it by OCR. That text is kept as downloaded in
`gross/gross-complete.djvu.txt` (never edited; `python scripts/abulafia-gross.py fetch` gets it
again). `python scripts/abulafia-gross.py import` splits it into one JSON per work
(`gross/<id>.he.json`), catalogued in `sources.yaml` (`importer: abulafia-gross`); their markdown
is in `sources/md/<id>/<id>.md`.

The address is the **line** of the OCR text where a paragraph starts (`L87692`); running heads
and page numbers are left out of the JSON. The works, ids and lines:
`python scripts/abulafia-gross.py books`. In its order: אור השכל, **שומר מצוה**
(`shomer-mitzvah`), חיי הנפש (`chayei-hanefesh`), מצרף לכסף וכור לזהב (`matzref-lakesef`),
וזאת ליהודה, חיי העולם הבא, ספר החשק, מפתח הרעיון (`mafteach-haraayon`), ספר המלמד
(`hamelamed`), מפתח החכמות, מפתח השמות, מפתח הספירות, מפתח התוכחות (`mafteach-…`), גן נעול,
שבע נתיבות התורה, אמרי שפר, מצרף השכל (`matzref-hasechel`: ספר המליץ, איש אדם, ספר העדות,
ספר החיים, ספר הישר, ספר ההפטרה), ספר האות (`sefer-haot`), אוצר עדן גנוז, סתרי תורה
(`sitrei-torah`), נר אלהים (`ner-elohim`), גט השמות, ספר הצירוף (`sefer-hatzeruf`). A work also
in part 1 has the id `<id>-gross`. The editor's own מחשבת חושב, at the end, is not imported.
Each volume opens with Gross's preface; his notes are in the text (אמר העורך).

    python scripts/source-lookup.py --find 'נשיאות כפים'     # every work, both copies
    python scripts/source-lookup.py shomer-mitzvah L4618
    python scripts/abulafia-gross.py find 'נשיא\S* כפ'       # regex over the raw OCR, by line
    python scripts/abulafia-gross.py show 87692 87721

**Corrections.** `gross/corrections.yaml` puts the OCR's misreadings right by reading (references
restored, misread letters, garbled running heads and page numbers dropped, a paragraph the page cut
off joined to its continuation, chart rows kept as rows); `import` applies it, so the JSON and the
markdown carry the corrected text. 552 corrections so far, made for discourse 008's reading pack
(every stretch it prints: all of שומר מצוה, נר אלהים's section on the blessing, all of ספר המלמד, and
the text around every place and every clue passage). Charts the OCR could not read are marked "[טבלה ... לתעתק מן הסריקה]" until they are
transcribed from the page images.

**The rest is OCR and not proofread.** Letters are misread (ב/כ, ה/ח, ו/ז/י, ם/ס), a sentence can
break at a page, and tables of letters come out as noise. Where a work is also in part 1, quote
it from there; otherwise check a quotation against the scan before it prints. The archive.org
data servers that serve the PDF are not reachable from the cloud sessions; the full-text page is.

## 3. ספר הגאולה — R. Rafael Cohen's edition, transcribed (`geulah/`)

Abulafia's first commentary on the Guide (1273). Archive.org item `AbrahamAbulafiaAStarterKit`,
file `sefergeula.pdf`: R. Rafael Cohen, *ספר גאולה, מהדורה מדעית ... על פי כתב יד ירושלים 8°1303 וכתב
יד לייפציג 39*, pp. 1-48 of the text and the edition's indexes (52 page images; its OCR is useless,
read as Latin). Pages 1-6 are MS Jerusalem (the opening), 7-48 MS Leipzig, built secret by secret
like the later commentaries (סוד א' צלם ודמות from 7.3). `geulah/sefer-hageulah.txt` is the hand
transcription, line for line, the address page.line; each page marked `checked` (read against the
image, every line) or `tesseract` (a second OCR, not yet read against the image);
`python scripts/geulah-import.py` writes the JSON, `--status` lists what is checked. The page images
(local only, `sources/scans/geulah/`) come from `https://dn801204.us.archive.org/BookReader/
BookReaderImages.php?zip=/0/items/AbrahamAbulafiaAStarterKit/sefergeula_jp2.zip&file=sefergeula_jp2/
sefergeula_NNNN.jp2&id=AbrahamAbulafiaAStarterKit&scale=1` (host allowed in the sefer-forge
environment, 2026-12-02). The edition's index of Guide quotations numbers its pages one lower than
the scan (its "ספר הגאולה 6" is page 7 here).

## 4. Checking Gross's OCR against the printed page (2026-12-02)

The page images of Gross's edition are reachable from the cloud sessions after all
(`ia903206.us.archive.org`, allowed in the sefer-forge environment). `sources/abulafia/gross/
leaf2line.json` maps each leaf of the scan to the OCR lines it holds. `python scripts/
abulafia-ocr-check.py <first> <last> --fetch` downloads the pages a stretch needs
(`sources/scans/gross/`, local only), reads them a second time with tesseract, and lists every
word where the two readings disagree, to be settled against the image and recorded in
`corrections.yaml`. Read so far: סתרי תורה and חיי הנפש whole (about 560 and 760 disagreements
listed); settled: the first secret of each (discourse 009). חיי הנפש prints its running head as
"חל הנפש", dropped by the corrections as each stretch is checked.

## Looked for and not found (2026-12-01)

Hebrew Wikisource has none of his works (its page of the Guide's commentators names סתרי תורה
and חיי הנפש without text). Other archive.org items hold the same works: the commentaries on the
prophetic books (`abraham-abulafia-prophetic-writings`), Levy's 1955 and Gross's חיי הנפש
(`chayeihanefesh`), Jellinek's ספר האות (`seferhaot`), manuscripts of אור השכל. Not online then: ספר הגאולה (found 2026-12-02, §3), and the works Gross lists as not yet printed (his list in the גן נעול volume,
L49776-49950).
