# Print standard

Every PDF that leaves this repo for a reader (a session or discourse pamphlet,
a Shivchei HaBesht booklet, a book page proof) meets this standard. A PDF is
handed over for acceptance testing only after it has passed the proof below;
the hand-over names what was checked.

## The page: the text with its explanation

Every session prints its text and its explanation together: a cut of the
original text, and below a thin rule what the speaker says about that passage,
then the next cut and its explanation. The cuts follow the reading (the speaker
reads a passage, then explains it; the same words are in both), snapped to
sentence or clause ends. The explanation is plain text, never framed in a box.
`scripts/build-section.py` pairs (skill `paired-layout`).

The pairs **flow** (the default since 2026-11-09, when the page-per-cut layout
was given up for its half-empty pages): a cut begins wherever the page has room,
is kept with the first lines of its explanation, and may run over a page with
three lines at least on either side; a source's label stays with its passage; a
note of the teaching text stays with its paragraph; the key points follow the
explanation; each part opens on a new page. The old layout, each cut opening its
own page group with a "המשך הביאור על" line where an explanation runs on, is
still there (`layout: paired` in meta.yaml's `pamphlet:`, or `--paired`).
A discourse may also print an **addendum** (נספח) after all its parts:
`addendum:` sessions in its meta.yaml print there whole, the speaker's long
writing on a passage, with the basics in its place (the session's `inline.md`,
ending with a quiet line pointing to the addendum); `pamphlet: notes: addendum`
moves the teaching text's notes there too, numbered as in the text; `keys: end`
gathers the key points of every part into one list at the very end, a heading
for each part, instead of after each part, and `keys: none` leaves them out
(scripts/assemble-discourse.py).
Voice-only lessons pair the same way: each topic heading and the passage read
(the transcript's `>` quotes), then the explanation that follows. The Word book
flows likewise (each cut over a rule, its explanation after it).

## House style: pamphlets (`templates/pamphlet.css`)

| | |
|---|---|
| Page | A5, margins 18 mm top, 16 mm sides, 19 mm bottom |
| Source text (נוסח, quoted passages) | Guttman Frank 13 pt, line height 1.62, justified, paragraphs indented 5 mm |
| Explanation | David 11.8 pt, line height 1.55, justified, plain (no box) |
| Titles and section headings | Guttman Frank bold: cover 30 pt, part openers 20 pt, sections 16 pt |
| Running matter | header: series · title, David 9.5 pt; page numbers in Hebrew letters, David 10.5 pt; none on the cover |
| Ornaments | ◆ in Guttman Frank, rule colour |
| Fonts in the PDF | David, David-Bold, GuttmanFrank, GuttmanFrank-Bold, and nothing else |

Palette (the stylesheet's `:root` tokens; nothing else appears on the page):

| Token | Colour | Use |
|---|---|---|
| `--ink` | `#1b1b1b` | text |
| `--soft` | `#5a5246` | running header, page numbers, secondary lines |
| `--rule` | `#8c7a5b` | rules, ornaments, the cover frame |
| `--box-fill` | `#f6f2e9` | (older layouts only) |
| `--box-edge` | `#b9a77f` | (older layouts only) |

Booklets follow `templates/booklet.css` (David only, black and greys); the
English and French booklets add `templates/booklet-latin.css` (EB Garamond
Regular, SemiBold and their italics, shipped in `templates/fonts/`; left to
right; glossary in two columns) and are proofed with the `booklet-latin`
profile.
Reading packs (a session's text with the passages it cites, read from while
recording: `scripts/build-references.py`) follow `templates/references.css`: A4;
Frank Ruhl Libre Regular and Bold only (static cuts shipped in `templates/fonts/`);
the pamphlet palette plus `--mark` `#f3df8f` for the highlighted words; page numbers
in Hebrew letters from page 1, no running header. Proofed with the `references`
profile; the source's web address on page 1 is the one expected warning.
Typography changes go in the stylesheet, never in a PDF or the generated HTML.
A glyph missing from both fonts makes Chrome pull in a third font; that is a
defect, fixed in the stylesheet's font stacks.

## House style: a volume of a work with its explanation (`templates/course-he.css`)
Ronnie, 2026-12-23: "make sure the font, format, layout and readability is up to our high standards - they should be written and
I shouldn't have to remind you." For the course's books and חיי העולם הבא (`scripts/build-course-he.py`), A4, black and one grey:

- **Three voices, told apart at a glance.** The work's text: Frank Ruhl Libre 13.6 pt, line 1.85, a rule at its right, its paragraph
  number small in the margin side. The explanation: David Libre 13 pt, line 1.72. Another work's words: Frank Ruhl Libre 13 pt on a
  pale ground, its address below. A teaching brought from another work stands between two rules.
- **Broken for reading.** No long run of the text without a stop where a student needs one; an explanation paragraph says one
  thing; what is a list is a list, what is compared is a table, what is counted stands in the reckoning box, one number to a line.
- **Headings** say the subject in a few words, in Frank Ruhl Libre bold, and never stand at the foot of a page.
- **Figures and tables**: whole on one page, near the words they serve, their letters readable at the printed size, a caption that
  adds. A long table may run on with its head repeated.
- **Pages**: no half-empty page inside a chapter; no line of a paragraph alone at the top or foot of a page.
- **When**: after the last section is written, never during the writing (`prompts/section-by-section.md`): the whole is printed, every
  page looked at, the list of `notes/fixes.md` done, then the proof (below). A PDF goes to him only after its proof stands at 0 errors and was made after the PDF
  itself (the guard hook holds this).

## The proof

1. **Automatic:** `python scripts/proof-pdf.py <pdf>` must report no errors.
   It checks, page by page: page size; that only the house fonts are used
   (and which characters fell back to another font); that every text and
   drawing colour is in the palette; markup leaking into print (`{dir=`,
   `:::`, `**`, `[^`, `<!--`, UNCLEAR, TODO); text running into the margins;
   a heading or box label stranded at the foot of a page; blank and
   near-empty pages; the running header and the page-number sequence; Latin
   words in the Hebrew text; a line where the document describes itself, its
   method or its reader (`prompts/no-self-description.md`). It writes `<pdf>.proof.md` and two-page spread
   images (right-to-left, as the printed pamphlet opens) for step 2.

2. **By eye:** read every spread at proof resolution against this list.
   - **Cover:** balanced and centred; the title breaks where the phrase
     breaks; series, author and date present and right.
   - **Hierarchy:** source text, key points and commentary are told apart at
     a glance; headings of one level look alike everywhere.
   - **Text:** justified without rivers or stretched lines; no line starts
     with punctuation; brackets, quotes and maqaf face the right way in
     right-to-left text; niqqud does not collide; abbreviations (ע"י, בחי')
     are never split.
   - **Pairing:** every page's explanation is about the passage above it; a
     continued explanation opens with its "המשך" line; no page ends with a
     passage and no explanation of it.
   - **Pages:** no heading alone at a foot; no page with a line or two; no
     single widowed line at a page top where a reflow can avoid it; **no
     half-empty page inside a chapter** (Ronnie, 2026-12-11): a page whose
     ink stops above 60% of the text area, the next page not opening a
     chapter or part, means a table, figure or box too tall for the space
     left was carried over. Let it break (a long table runs on, its header
     repeated), make it smaller, or move it. `proof-pdf.py` flags every
     such page (an error in the course book and its edition, a warning
     elsewhere), and the course build reports them as it builds. A page
     that ends a chapter may end short.
   - **Running matter:** header on every page but the cover; page numbers in
     sequence; the header text right for every part.
   - **Readability:** comfortable line length and density; white space
     enough that the page breathes; nothing that reads as a mistake.

3. **Fix and repeat:** fix each finding in the stylesheet or the source
   (plan, transcript, meta.yaml), rebuild, and proof again until clean.
   Record what was found and fixed under "Visual review" in the proof report.

   **Readability pass** (`prompts/readability-pass.md`): read the explanation
   through as its reader will; correct or remove each short segment Whisper
   garbled, as `edits:` in the session plan, or in `transcript.md`'s
   frontmatter for a voice-only lesson (the transcript keeps what was
   heard), then rebuild and proof again.

   **Style pass** (`prompts/style-pass.md`), last: the explanation read once
   more and its spoken Hebrew made written (speech markers, self-corrections,
   false starts and restatements out; meaning, sources, order and the
   readings untouched), as `style:` beside `edits:`; rebuild, proof, read
   every spread.

4. **Hand over** for acceptance testing with: the PDF path and page count,
   the proof summary line, the visual findings fixed, and anything left as it
   is with the reason.
