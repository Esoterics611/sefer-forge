# sources/abulafia — R. Abraham Abulafia's writings

Taken in for discourse 008 (`discourses/008-abulafia-kohanim/`, ברכת כהנים in his writings),
2026-12-01. Two copies of his works are used: one typed and clean (nine works), one complete
but OCR (twenty-three works).

## 1. hebrew.grimoar.cz — nine works, in git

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
(`<id>.he.json`) is generated from it by `python scripts/grimoar-import.py <id>`, and the markdown
(`sources/md/<id>/<id>.md`) by `python scripts/source-export.py <id>`. The site does not mark
printed pages in these works, so the address is **section.paragraph**: section N is the Nth
heading on the page (`layout: headings` in `sources.yaml`), so `otzar-eden-haganuz 31.3` is the
third paragraph of גנוז חלק ט'. Look-ups as for every work here:

    python scripts/source-lookup.py otzar-eden-haganuz 31.3
    python scripts/source-lookup.py --find 'נשיאות כפים'

## 2. Amnon Gross's edition — all the works, OCR, local only

Amnon Gross published Abulafia's writings from the manuscripts (Jerusalem, distributed by
Aharon Barzani, Tel Aviv, 1999-2003). Archive.org holds a scan of the whole set, item
`abulafiacompletewritingshebrew` ("Abraham Abulafia Complete Writings Hebrew"), with the text
archive.org read from it by OCR. That text is kept at `sources/scans/abulafia/gross-complete.djvu.txt`,
which is **not in git**: the edition is the editor's ("כל הזכויות שמורות לעורך אמנון גרוס") and
this repository is public. A fresh clone fetches it again:

    python scripts/abulafia-gross.py fetch        # ~6 MB, from archive.org's full-text page
    python scripts/abulafia-gross.py books        # the works in it, by line
    python scripts/abulafia-gross.py find 'נשיא\S* כפ'
    python scripts/abulafia-gross.py show 87692 87721

The address is the **line** of that text (`L87692`). The works, in its order: אור השכל, שומר מצוה,
חיי הנפש, מצרף לכסף וכור לזהב, וזאת ליהודה, חיי העולם הבא, ספר החשק, מפתח הרעיון, ספר המלמד,
מפתח החכמות, מפתח השמות, מפתח הספירות, מפתח התוכחות, גן נעול, שבע נתיבות התורה, אמרי שפר,
מצרף השכל (ספר המליץ, איש אדם, ספר העדות, ספר החיים, ספר הישר, ספר ההפטרה), ספר האות,
אוצר עדן גנוז, סתרי תורה, נר אלהים, גט השמות, ספר הצירוף; and the editor's own מחשבת חושב.
Each volume opens with Gross's preface; his notes are in the text in parentheses (אמר העורך).

**It is OCR and not proofread.** Letters are misread (ב/כ, ה/ח, ו/ז/י, ם/ס), page numbers and
running heads stand between paragraphs, and a sentence can break at a page. Where a work is
also in part 1, quote it from there; otherwise a quotation is checked against the scan (or the
printed volume) before it prints. The archive.org data servers (`*.archive.org` mirrors that
serve the PDF) are not reachable from the cloud sessions; the full-text page is.

Not here: Abulafia's letters other than these two, ספר הגאולה, and the works Gross had not
yet printed (his list in the גן נעול volume, L49776-49950).
