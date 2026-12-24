# סודות מורה הנבוכים: Abulafia's three books on the Guide (discourse 011)

Ronnie, 2026-12-24: "take the 3 works of abulafia that explain the moreh nevuchim ... step 1 find the 3 books, read and understand
them and find the original text in the guide and the text and concepts abulafia was referring to. Then print the original text from
the rambam (guide) and after it the related abulafia teachings. All spaced and explained using the same tools and standards we did
in the recent abulafia works." And: "make sure you have the full text and all relevant writings for the section you are writing.
make sure everything is complete ... [no] making things up and follow the rails we did until now." And: "we don't care about
english anything - this is all in hebrew."

## The books

| | Work | In the library | State |
|---|---|---|---|
| 1 | ספר הגאולה, his first commentary | **no** | Gross did not print it: one manuscript, "רק כמה עמודים ואיכותם גרועה" (`sitrei-torah-pdf` 0, his preface). Printed in Hebrew by Raphael Cohen, Jerusalem 2001, from ms. Jerusalem 8° 1303 and ms. Leipzig 39 (the National Library's catalogue, 990021761220205171). Not found as a Hebrew text online. An article of its name in פעמים 93 (files.ybz.org.il) refuses automated reading: not seen, so what it holds is not known. |
| 2 | חיי הנפש, his second | `chayei-hanefesh-pdf` | whole: 160 printed pages, exact text |
| 3 | סתרי תורה, his third | `sitrei-torah-pdf` | whole: 198 printed pages, exact text |
| | מורה נבוכים, in Ibn Tibbon's Hebrew | `moreh-nevuchim` | whole: 76 + 48 + 54 chapters; the version Abulafia quotes |

A second Hebrew witness of חיי הנפש: Shimon Levy's edition from ms. Munich 408 (1955, archive.org `chayeihanefesh`, CHNText; its
OCR is rough), with his notes on the Guide. For checking a doubtful reading; not in the library.

**The exact text.** Until today these two books were here only as OCR (1.8 and 2.2 words in a hundred not as printed). The PDF of Gross's
whole edition (archive.org `abulafiacompletewritingshebrew`, 2,707 pages, all 23 works) carries its text in Unicode; its server was
closed to earlier sessions. `scripts/pdf-text-extract.py` reads it; Gross's references and notes are kept apart (`<small>`).
The other 21 works can be taken the same way (`scripts/edition-import.py`).

## How his books are built

- 36 secrets, "ואשר ישים דעתו עליהם להבינם בעיון ולהשיג הכוונה מהם, גאולה תהיה לו" (`sitrei-torah-pdf` 1): 14 known from part I of
  the Guide, 12 from part II, 10 from part III, in the same order in both books.
- At the head of each secret he names the chapters it is known from: "וגם אעירך על הפרקים שנרמזו ונשרשו בהם הסודות, ואכתבם
  במספרם על כל סוד וסוד" (`chayei-hanefesh-pdf` 1). So which passage of the Rambam a teaching speaks of is **his** word: `map.yaml`, `map.md`.
- How a chapter points to a secret, he says himself (`sitrei-torah-pdf` 3.3): sometimes one word in the whole chapter, sometimes many,
  sometimes nothing at first sight.
- His numbers in part I above 26 are one lower than ours. Checked against his own list of the opening words of the chapters: of 162
  that could be read in the OCR, 157 are the chapter we expect; the other five were OCR noise or a heading.

## Tools made for this

- `scripts/pdf-text-extract.py`, `scripts/guide-quotes.py <work> [section]` (where he quotes the Guide, word for word),
  `scripts/build-guide-map.py` (the map, checked both ways against his words).

## How a secret is made (2026-12-24)
`volume-1/src/NN.src` holds the chapter with the Guide's passages as directives (`@@ 1.2.5 ; cut words | cut words ; from=… ; to=…`);
`python3 notes/tools/gen.py <src> > volume-1/NN-….md` writes them out in the library's exact words. The `.md` is what builds; a change goes
into the `.src` and is generated again (secrets א and ב have only their `.md`). `notes/tools/pieces.py <md>` lists pieces over 60 words and pieces that
break mid-sentence; `notes/tools/spreads.py <pdf> <folder>` draws the pages for reading. Every build keeps its PDF in `volume-1/pdf/`.
