# A big work, written section by section

Set by Ronnie on 2026-12-23, on the volume of חיי העולם הבא: "our rule is you dont do ANYTHING from memory -
everything is based on our knowledge base glossary terms, and you need to update it as you work ... break up the
writing into sections, make detailed tasks for yourself so you keep track - this is big and I need you focused -
and do this extra thinking and concentration into every section you write ... full focus and careful about your
wording. Writing should be in smaller sections tracked in detail so you focus on the details."
And: "we teach the reader how to read and learn Abulafia - you should know it as you do this work and base the rest
of the work on your new knowledge and understanding."

For every explanation of a text longer than a few pages. The unit is one stretch of the text with its explanation
(a cut), never a chapter at once.

## The tracker

`<work>/notes/sections.md`: one line per section, in the text's order: its paragraphs, its subject, what it draws on
(lexicon entries, understanding, teachings brought in), its state (to write · written · checked), what is left. The task
list carries one task per chapter; the tracker carries the sections. Both are kept current as the work goes, so a
session that stops can be taken up from the next line.

## Each section, in this order

1. **Read** the text's stretch, whole, slowly, from the source (with its completions), not from an earlier explanation.
2. **Load what is known**: `python scripts/lexicon.py <term>` for its terms, the work's understanding file, the notes.
   A thing not found there is looked up in `sources/` (`scripts/source-lookup.py --find`). **Nothing from memory**: not a
   meaning, not a verse's place, not a word in another language, not a date. What no source in hand says is left out.
3. **Understand, in one sentence**: what does the stretch say, and what would stop the student? If the stretch counts or
   permutes, compute it, all of it.
4. **Write** only what the student would not get alone, in few and exact words; each word chosen. Straight to the teaching, directly under the
   words it explains (Ronnie, 2026-12-24: "cut to the chase"): no preface, no summary, no apparatus on the page (CLAUDE.md, Guard, 9). Where the stretch uses a
   way of reading for the first time, say how it is read, so the next one can be read without help.
5. **Read back** as the student: every sentence true at an address or by a reckoning, nothing said twice, no word there
   for its sound, no line about the document itself.
6. **Check** by script (quotations, reckonings, self-description), and mark the section in the tracker.
7. **Give back**: a term the section explained enters the lexicon with its proof; what was newly understood enters the
   understanding file, at its address.
8. **Save**: `python scripts/section-done.py <work> <section> --note "..."` checks, marks, commits and pushes. What was found and
   is not yet used goes into the work's `notes/knowledge.md` the moment it is found, never kept in the head (Ronnie, 2026-12-23:
   "write frequently to disk so ... you don't lose intelligence and knowledge"). Then the next section.

## The text itself is broken up

A paragraph of the source over 60 words is set in pieces, cut where its thought turns (Ronnie, 2026-12-23). In a volume built by
`scripts/build-course-he.py`: `@chayei 1.N עד: <last words>` opens it, `@| <last words>` carries it on, `@.` sets its rest; pieces
with nothing between them stand as paragraphs along one rule. Between two pieces a line stands only where the reader needs one:
the step the text leaves out, what a word points back to, what a number has just said, why the next thing follows. It rests on the
text, does not repeat it, and is not put there to fill. `scripts/check-coverage.py` refuses a longer piece.

## Several works on one text: woven

Where one work explains another (Abulafia on the Guide, discourse 011), the two are woven (`woven: true` in `book.yaml`; model:
`discourses/011-sodot-hamoreh/volume-2/01-koach-ufoal.md`): a topic opens with the words explained (`> … {{moreh …}}`, only the sentences the
teaching speaks of), and right under them the teaching, each work in its own order, its name in small type at the end of its stretch (set by the
build). The topic's heading says its thought in a few words. Words of the author about his book and not about the matter are passed over with
`@- <last words>` (`@- .` the rest, `@- nefesh 18.1` a whole paragraph): `scripts/check-coverage.py <book> --chapter NN --passed` proves that every
letter is either printed or passed over, and lists what was passed.

## The look, at the end

While the sections are written, nothing stops for the look: a fault seen in passing (a break, a size, a caption) is a line in the
work's `notes/fixes.md` (Ronnie, 2026-12-23). After the last section, the whole is printed, every page is looked at against
`docs/print-standard.md`, and the list is done together with what the pages show.
