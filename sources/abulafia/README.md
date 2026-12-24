# sources/abulafia — R. Abraham Abulafia's writings

Taken in for discourse 008 (`discourses/008-abulafia-kohanim/`, ברכת כהנים in his writings),
2026-12-01, for study (nothing here is reprinted). Two copies of his works: nine typed and
clean, and all twenty-three as OCR. For discourse 009 (the course on the Name, `docs/name-course.md`),
2026-12-07, Gross's later editions of four of them and of his school's שערי צדק and סולם העליה, read
from their PDFs (section 3).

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
the text around every place and every clue passage). Charts the OCR could not read were transcribed from the page images (2026-12-02; the pages fetched
from archive.org into `sources/scans/gross/`, local only, by leaf number, e.g. `n2467.jpg`): letter
tables as `⟦טבלה: c | c / c | c⟧` (a grid; rows by " / ", cells by "|"), rows of letters spread
across the line as `⟦שורות: …⟧`, and drawings as `⟦ציור: <name> | caption⟧`, the figure cropped from
the page into `gross/figures/<name>.png` (black and white, committed: the kohen's hands in נר אלהים,
the wheels in ספר המלמד, the triangles in שומר מצוה, three diagrams in מצרף השכל).
`build-reading-pack.py` prints them as tables and figures. Gross prints the letters' final forms as
plain ones (עממ, דימ) and so do the tables. The table of 72 in מפתח השמות (six tables, two to a
page, n1002-n1004), which the OCR had read column by column, was read from the page and each
doubtful cell checked close up.

**The rest is OCR and not proofread.** Letters are misread (ב/כ, ה/ח, ו/ז/י, ם/ס), a sentence can
break at a page, and tables of letters come out as noise. Where a work is also in part 1, quote
it from there; otherwise check a quotation against the scan before it prints. The archive.org
data servers that serve the PDF are not reachable from the cloud sessions; the full-text page is.

## 3. Gross's later editions, read from their PDFs (`pdf/`, `school/`) — discourse 009, 2026-12-07

Amnon Gross also set four of the works again, vocalized and corrected, and printed שערי צדק with
סולם העליה. archive.org item `AbrahamAbulafiaAStarterKit` holds them (and שערי קדושה ח"ד) as
born-digital PDFs whose fonts carry no Unicode (each subset its own cipher), or an old Mac Hebrew
code page, so their text copies out as gibberish. `scripts/pdf-font-decode.py` reads them back
from the type itself (skill `decode-pdf-edition`). The PDFs are in `sources/scans/abulafia-pdf/`
(local only); the text read from each is the raw copy, never edited:

| Raw copy | Works (id) | PDF pages |
|---|---|---|
| `pdf/sefer-hatzeruf.decoded.txt` | ספר הצירוף (`sefer-hatzeruf-pdf`): הקדמה; דרך א' (הצירוף) חלקים א-ה; דרך ב' (החשבון) חלקים א-י | 3-156 |
| `pdf/otzar-eden-haganuz.decoded.txt` | אוצר עדן גנוז (`otzar-eden-haganuz-pdf`): הקדמה; אוצר, עדן, גנוז, חלקים א-י each | 5-377 |
| `pdf/mafteach-hachochmot-hashemot.decoded.txt` | מפתח החכמות (`mafteach-hachochmot-pdf`), by the parashiyot of בראשית; מפתח השמות (`mafteach-hashemot-pdf`), שמות to בשלח and the rest | 8-110; 111-276 |
| `school/shaarei-tzedek-sulam-haaliyah.decoded.txt` | שערי צדק (`shaarei-tzedek`): הקדמה, שער היוד; part 2, שער האותיות and the ten ways; סולם העליה (`sulam-haaliyah`, R. Yehuda Albotini): הקדמה and eleven chapters | 7-72; 76-188 |
| `../arizal/shaarei-kedusha.decoded.txt` | שערי קדושה, the fourth part (`shaarei-kedusha-4`), with Gross's notes | 129-185 |

`scripts/edition-import.py` makes the JSON from each work's `edition:` block in `sources.yaml`:
- the running heads and page numbers are dropped;
- a paragraph the page cut off is joined to its continuation;
- sections come from the headings, so the address is **section.paragraph** (`sulam-haaliyah 7.2`);
- the printed page is marked (⟦עמ' נה⟧ in the markdown);
- column tables become ⟦טבלה⟧, rows of letter groups ⟦שורות⟧.

Corrections, each read against the page image, are in `<raw name>.corrections.yaml`, keyed by the
raw line a paragraph starts on.

These copies are far cleaner than the OCR of section 2: quote these works from here. Still to
correct against the page images:
- the drop caps;
- the three verses and the table of the 72 names with their angels in שערי קדושה ח"ד (pages
  קלב-קלו);
- headings set on two lines, read as two paragraphs.

The decoded text of parts 1-3 of שערי קדושה is poor and not imported; Sefaria has them
(`shaarei-kedusha`). Gross prints his own notes in the text, in parentheses or after "הערות".

## 4. The exact text of Gross's whole edition (`gross/pdftext/`) — discourse 011, 2026-12-24

The PDF of the set in section 2 (`abulafiacompletewritingshebrew.pdf`, 18 MB, 2,707 pages, on ia803206.us.archive.org) was printed
from the files themselves: its fonts carry Unicode, so its text is exact, not OCR. `python scripts/pdf-text-extract.py <pdf> <first>
<last> <out.txt>` reads pages into a raw copy (never edited), `edition-import.py` makes the JSON. The editor's references and notes,
in smaller type, are kept as `<small>`. Done so far: חיי הנפש (PDF pages 179-341, `chayei-hanefesh-pdf`) and סתרי תורה (2161-2364,
`sitrei-torah-pdf`). **Quote these two from here**; in the OCR copy about one word in fifty is not as printed. The other works can be
taken the same way when a work needs them.

## Looked for and not found (2026-12-01)

Hebrew Wikisource has none of his works (its page of the Guide's commentators names סתרי תורה
and חיי הנפש without text). Other archive.org items hold the same works: the commentaries on the
prophetic books (`abraham-abulafia-prophetic-writings`), Levy's 1955 and Gross's חיי הנפש
(`chayeihanefesh`), Jellinek's ספר האות (`seferhaot`), manuscripts of אור השכל. Not online:
ספר הגאולה in Hebrew (again 2026-12-24: printed by Raphael Cohen, Jerusalem 2001; see `discourses/011-sodot-hamoreh/notes.md`), and the works Gross lists as not yet printed (his list in the גן נעול volume,
L49776-49950).
