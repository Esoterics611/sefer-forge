# Notes — vayigash

**The aim** (Ronnie, 2026-12-14): a 4-page booklet that prints on one sheet (A4 folded, four A5
pages), in the house look. Its content: the kabbalistic concept of Yehuda's coming close to Yosef,
distilled, from Torah Or set beside its parallels in the other Rebbeim's maamarim on VaYigash.

**Step 1, done 2026-12-14: the sources for review.** `handouts/vayigash-sources-review.md`
→ `python scripts/build-handout.py discourses/010-vayigash/handouts/vayigash-sources-review.md`
→ `output/handouts/vayigash-sources-review.pdf` (11 A4 pages, proofed). 32 numbered explanations,
each a line or two and the passage it rests on, taken from the files in `sources/` by script
(word for word; the reference under each quotation gives the page as the site heads it, Torah Or
by Sefaria's paragraph). A maamar that repeats an earlier one word for word is not quoted again
(the Maharash 5629 "ויגש אליו יהודה" repeats the Tzemach Tzedek 5615).

**Step 2, waiting on Ronnie:** he marks which explanations go into the booklet and in what order.

**The spine, as the sources run:** Torah Or sets it (Yosef = יסוד ז"א, צומח; Yehuda = מלכות,
דומם; now Yosef above, in the future Yehuda, סוף מעשה במחשבה תחלה, אשת חיל עטרת בעלה).
Everything after builds on it: the Zohar's סמיכת גאולה לתפלה (Tzemach Tzedek on); "שוה", the
two equal (Tzemach Tzedek; the Rebbe 5725: דעת עליון and דעת תחתון); Yehuda's coming close
already carrying the future in hiding (Torat Chaim; the Rebbe 5725, 5732, 5736); כי כמוך כפרעה,
Pharaoh = כתר (Maharash 5627; the Rebbe 5732); who is to be the servant (Rashab 5670); the cup
(Maharash 5629, Rashab, the Rebbe 5736).

**Step 2, given 2026-12-14 (Ronnie): the spine is the Rebbe's "ועבדי דוד / ודוד עבדי"**, from 5752 back,
traced to Torah Or; the rest as its context. Then three deliverables:

- **The full source** (Hebrew, to be published digitally): `handouts/vayigash-full-source.md` (written from working
  templates that set every quotation by script; from now on edit this file itself, and rebuild: the build checks
  every quotation and figure label against the files named) → `output/handouts/vayigash-full-source.pdf`
  (23 A4 pages): ראשי הדברים with five figures of the structures, Torah Or VaYigash in passages with a bridge between
  them, under each passage the Rebbe's maamarim and those they cite, and מילון המונחים (20 terms from the lexicon,
  each with its proof). Lean pass done: no summary that repeats its quotation, nothing from memory (the audit's
  removals are in the session log).
- **The booklet, Hebrew**: `handouts/vayigash.md` → `output/handouts/vayigash.pdf`, one A4 sheet folded. Since
  2026-12-14 three ideas, each from its question to its end (Ronnie, on the collection of eight: "mention less
  things but explain them in complete ideas understandable to an uninitiated student ... better to take 2-3 ideas
  to completion"): א. הצומח והדומם (Torah Or, with the Rebbe's דיוק in ד"ה ודוד עבדי תשל"ב), ב. הגביע הטמון (the
  Rebbe, תשכ"ט and תשל"ו), ג. ועבדי דוד: מלך ונשיא (לקוטי שיחות חל"ה; the Rebbe Rayatz as the Rebbe brings him in ד"ה ודוד עבדי
  תשל"ב); 11pt. Read as a scholar would before print on 2026-12-16 (the notes below); the back page's foot sits at
  the foot of the page.
- **The booklet, English**: `handouts/vayigash-en.md` → `output/handouts/vayigash-en.pdf`, the three ideas sentence by
  sentence, 10.5pt (the lines a little closer than other English handouts, `.flowq p` in
  `templates/handout-booklet-latin.css`); the Hebrew of every quotation and quoted phrase checked by the build.
- Student reads: `handouts/notes/vayigash-student-read.md`. Both booklets' QR goes to
  esoterics611.github.io/vayigash, which forwards to the full source on the library page.

**Published 2026-12-14 (Ronnie: "publish just the full doc to the site, I don't like the short pamphlets, we need
to think how to bring out the main points clearly and in full in 4 pages; for now publish the big one")**: the full
source on `library.html` / `he/library.html` (ten pages in the viewer and the whole PDF, `site-samples.py vayigash`),
and `/vayigash` forwarding to it. The booklets, as three ideas, were added beside it the same day (Ronnie: "publish to
website ... after English edition").

**Lexicon**: 17 new terms from these maamarim, each meaning as the maamar explains it, with the words that prove
it (the rule and its hook: `knowledge/README.md`, rule 3).
