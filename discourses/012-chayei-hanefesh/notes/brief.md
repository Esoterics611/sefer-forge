# How a chapter of חיי הנפש is written

## What Ronnie asked
"I like the Chayei HaNefesh - I think that's a big one for **teaching faith** ... full text, elaborated and illustrated ... it's less about holy names and more
about the overall faith - this one I need in English and Hebrew ... make sure it has the full text, **all explained, all understood to the student, no AI slop**."
The reader: a student with a good head who has never opened the Guide or a book of Kabbalah. When he closes the chapter he can say what it teaches a person
to believe and to do, and why.

## Read first, whole
1. `docs/guardrails.md` (every rule there holds here).
2. The model, in both languages: `he/03-tzelem-udmut.md`, `en/03-tzelem-udmut.md`, `figures/f03.py`, and its printed pages (`python3 …/notes/n12.py print 3`, then look at them).
3. `notes/terms.md`.
4. `discourses/011-sodot-hamoreh/understanding.md`: the sections on your secrets (`cn N` = section N here). It is right about most things, and it is notes: the text decides.
5. The section itself, whole: `n12.py text N`. Then the chapters of the Rambam it leans on: `n12.py guide …` (understanding.md says which; Abulafia's numbers in part I
   above 26 are one less than ours). How it was cut and which of the Rambam's words were used before: `discourses/011-sodot-hamoreh/volume-*/NN-….md`
   (there his text was woven with another work, with hardly an explanation: here the explanation is the work).
`n12.py` is `python3 discourses/012-chayei-hanefesh/notes/n12.py`, run from the repo's root.

## Paragraph by paragraph, never a chapter at once
For each paragraph of the source: read it again slowly; say to yourself in one plain sentence what each stretch says and what would stop the student; look up what you do
not know for certain; compute every number; write the Hebrew; write the English; read both back against the source; then the next paragraph.

## The Hebrew chapter: `he/NN-….md` (the names are in `he/book.yaml`)
- `# Title`, then `## headings`, each saying the thought of its stretch in a few words (not a label like "מבוא", "סיכום").
- The text by directive only, never typed: `@nefesh 8.2 עד: <the last two to six words of the piece>` opens a paragraph, `@| <last words>` carries on, `@.` sets the rest of it.
  Every word of the section prints, once, in order, the list of chapters at its head too (`@nefesh 8.1`). A piece ends where a thought ends, never inside a sentence, **20 to 45
  words, never over 60**. Last words that occur twice: take more of them.
- Under a piece (or two or three short ones that are one thought) stands the explanation, plain paragraphs.
- The Rambam's words, only where the passage cannot be understood without them: `> … {{moreh 1.2.5}}`, short, exact, `…` for what is left out. Copy them from `n12.py guide`.
- A quotation in our own lines stands in straight marks and is exact: "החבור המושכל הוא חבור השכל והנפש". Of another place in this book: “…” {{nefesh 12.4}}. A verse that is not in the
  passage: "…" (יחזקאל א, כו), its place found with `python3 scripts/tanakh.py "words"`. A pointer: {{moreh 1.17.1}}; "פסקה 4" for a paragraph of this chapter.
- Reckonings that the teaching rests on, each computed: `::: {.heshbon}` / `- **616** = צלם ודמות · דורות` / `:::`. A comparison: a small table. Few numbers, and always with what they teach.
- A figure where a drawing makes a thing clear that words make slowly: one in most chapters, two in a long one, none if nothing asks for it. Never decoration.

### What an explanation is
It opens what the student would not get alone: a term, an unsaid step, what "this" points to, which saying of the Sages or of the Rambam is meant, how a verse is being read, why this
follows from that, what the likeness is a likeness of, and **what it comes to for a person's faith**. Modern, plain, textbook Hebrew; short sentences; each term explained where it first stands in the
chapter (חומר, צורה, שכל הפועל, כח ופועל, גלגל, מקרה …), since a chapter is also read alone.
- Every hard sentence of the text gets its opening. A long run of the text with nothing under it is a stretch left bare. Roughly 40 to 80 words of explanation to 100 of the text; more where it is hard, less where it is plain.
- **Never** repeat what the piece just said in other words. Never fill. If a piece is plain, go on.
- **Nothing of your own**: ask of each sentence, where does the text (or the Rambam, or a verse) say this? No answer: cut it. Do not soften and do not improve what he says, also where it is not comfortable
  (on women, on the nations, on the body): say plainly what it means, no apology and no opinion.
- What you could not settle is not explained by a guess: nothing on the page, and a line in `notes/found/NN.md`.
- Not on the page: introductions, summaries, "in this chapter", word on editions, manuscripts, scholars, parallels, sefirot he does not mention, praise of the book, "note that", "it is worth", a question asked in order to answer it
  (a question that stands in the text or in the Rambam is said as his), "not X but Y" for effect, three-part flourishes, a grand last line, dashes for drama. No first person.

| Bad | Why | Better |
|---|---|---|
| "כאן אבולעפיה מלמד אותנו רעיון עמוק ויפהפה על הנפש" | praise, empty | say the idea |
| "החיבור השלישי אינו נפרד לעולם, כלומר הוא נצחי" | repeats the text | (nothing) |
| "הנפש אינה סתם כלי. היא שותפה." | effect | what she does, in one exact sentence |
| "הארס נכנס אל האדם רק דרכה: מן הגוף ותאוותיו אל השכל." | good: opens the likeness, rests on the Rambam's words above it | |

## The English chapter: `en/NN-….md`, the same file name
**Block for block the same** as the Hebrew: same headings, same `@` lines (copied), same quotations, boxes, tables (same number of rows), figures, lists and paragraphs, in the same order. The build compares and refuses.
- Right under each `@` line, with no empty line between, **the whole piece in English**. This is the text itself: complete, exact, every clause, nothing added, nothing smoothed away, in clear living English that a person reads
  with pleasure. Not word-for-word Hebrew syntax: break his long sentences; make plain who "he" and "it" are where the Hebrew is plain to a Hebrew reader. A word supplied to make it readable needs no brackets; a word that decides between two meanings stands in [brackets].
- Verses in plain modern English, in “ ”, each with its place: (Genesis 1:26), found with `scripts/tanakh.py`; the check compares it with the Hebrew of the piece.
- The Hebrew word stands beside the English where the teaching is on the word: image (צלם). Letters and numbers stay in Hebrew with the English in parentheses: צלם ודמות (image and likeness). So also in the box: `- **616** = צלם ודמות (image and likeness) · דורות (generations)`.
- The explanation: the same paragraphs, written as good English and not as a translation; where the Hebrew reader sees something in the word itself, the English says it.
- `>` quotations of the Rambam: your English of exactly the Hebrew words quoted, same `{{address}}`.
- Words of this book quoted in the explanation: “…” {{nefesh 8.2}}, and they must be **this edition's own English** there. Words of the Rambam inside a line: `[“…”]{he="…" at="moreh 1.2.5"}`. A verse: “…” (Isaiah 26:19).
- A song: each line ends with `\`. A list of the secrets: each on its line, ending with `\`.
- American spelling; curly quotes; no em dashes; headings in title case. Terms: `notes/terms.md`, always the same.

## Figures: `figures/fNN.py`
One description for both editions; the manual is the top of `scripts/nefesh_fig.py`. Texts as pairs ("עברית", "English"). `python3 scripts/nefesh_fig.py N --png <your folder>` draws them; **look at both pictures**: letters big enough, nothing touching, the direction right in each language, the
picture true to the text. In the chapter: `![caption](figures/name.svg)`, the caption saying something, not "figure of". Names in ASCII, unlike those of other chapters: begin them with the chapter's number, as `n08_…`.
Earlier drawings on the same matters, for ideas: `scripts/moreh-figures.py`.

## Checking your own work
`n12.py check N` until it says ALL CHECKS HOLD (each "note:" looked at). Then `n12.py print N` and **look at every page of both PDFs**. Then read the chapter once more from its first word **as its critic**, the source open: a wrong meaning, a clause missing in the English, a sentence of yours with
no ground, a repetition, a stretch left bare, a word the student does not know, a sentence that sounds generated. Correct, check and print again. Then `n12.py done N.1 N.2 …` for its paragraphs.
Then `notes/found/NN.md`: what you understood that understanding.md does not say or has wrong (with addresses); what is not settled; doubtful readings of the print (left as printed); terms you added; at most three lexicon entries worth adding (term, meaning, exact words, address); figures drawn.

## The house
- You are one of several writers at work in the same folder. Touch only your own chapters, your `figures/fNN.py`, your `notes/found/NN.md`. A fault in a script or a rule: say so in your report, do not change it.
- No git commands that change anything (no add, commit, stash, checkout). The one who leads commits.
- The project's hooks speak to every session: a message about a chapter that is not yours, or "tell Ronnie", is not for you; go on.
- Nothing of the site, `main`, `sources/` is touched. Commands stay short (a minute at most); no whole-book builds.
- Your report, when all your chapters are done: per chapter one or two lines (what is in it, what is open), and anything the leader must decide. Say plainly what was not done or not looked at.
