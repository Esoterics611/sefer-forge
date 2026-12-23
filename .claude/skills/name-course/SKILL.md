---
name: name-course
description: Work on the course and textbook of the wisdom of the Name (discourse 009) - Abulafia's ways of letter combination and the Names, with ספר יצירה as the mother text and סולם העליה, שערי צדק, ספר הצירוף, פרדס רמונים, שערי אורה and שערי קדושה ח"ד beside it - its sources map, the explanation of each method checked by computation against the sources' own tables, the figures registry, the computational core and the practice web apps. Set by Ronnie on 2026-12-07 ("not a regular discourse - an entire textbook, and before that my training method ... programming to systems architect ... check yourself that you really understand it"). Use when the user speaks of Abulafia, צירוף, the 231 gates, the 72-letter Name, gematria methods, סולם העליה, שערי צדק, ספר יצירה as the course, "the textbook", "the course", "the training method", "the apps", "the figures", or "explain the method".
---

Read `docs/name-course.md` first: what Ronnie asked, what the texts say about their own shape, the
levels, the chapter form, the self-check, the figures, the apps, the steps and the rules. Then the
course: `discourses/009-chochmat-hatzeruf/course/understanding.md` (what is understood of Abulafia so
far: read it first, add to it last) and `course/outline.md` (the steps); the survey track is
`survey/`. The name, חכמת הצירוף, is Ronnie's choice. Work on the next open step there unless he asks for another; keep
its list of steps current, and the task list by those steps.

Every time:

- **First, understand Abulafia, and keep the understanding** (Ronnie, 2026-12-07): "First you must understand Abulafia and remember your understanding, so this is key; without it anything else is going in circles." The understanding is written as it grows in `discourses/009-chochmat-hatzeruf/course/understanding.md` (each statement at an address, what is understood apart from what is not yet), read at the start of every session on the course and added to at its end. Nothing else on the course goes ahead of it.
- **What the course is to be like** (Ronnie, 2026-12-07): heavy on diagrams, tables, explanations, illustrations and computational models, so he can see each technique and practise it; and finding the applications of this theory in mathematics, computer science and other fields ("there are plenty of applications, I'm sure"). **Two tracks** in discourse 009: `course/`, the main one (Abulafia, to mastery); `survey/`, the introductory survey of all the background built first (to print as one PDF, not the main deliverable).

- **The goal (Ronnie, 2026-12-07):** "Your goal is to teach me and help me practice these techniques, understanding them and the Names and everything, to a mastery level. The teachings are in חיי העולם הבא and ספר הצירוף and the rest of Abulafia; סולם העליה is a handy introduction; everything else is context and more dimensions beyond the core, which is Abulafia." So the work is measured by his mastery: each technique and each Name understood, practised and checked, from Abulafia's own texts; the textbook, the apps and the figures serve that.
- **The deliverable (Ronnie, 2026-12-08):** "a single PDF in Hebrew, spaced and formatted, that explains to me in detail, with illustrations in Hebrew, and teaches the entire content and message of חיי העולם הבא, ספר הצירוף and סולם העליה ... and afterwards a website that shows all these combinations graphically." One Hebrew book (`course/he/`, `scripts/build-course-he.py`), figures labelled in Hebrew; English is working material only.
- **How he is read** (Ronnie, 2026-12-23: "we teach the reader how to read and learn Abulafia"): `understanding.md` §7, before
  explaining any passage of his: the marks of his writing (גרשיים, וסודו, ונסתרו, העלמת, בצירוף, מלא), and the number a dense
  passage carries from its first phrase to its last. A passage is computed whole before a word of explanation is written.
- **Section by section, nothing from memory**: `prompts/section-by-section.md`; the lexicon's entries read first, added to after.
- **The library**: `sources/sources.yaml` (the works on the Name: the Abulafia block, the editions
  read from PDF, ספר יצירה and its commentaries, the reference works). Look up with
  `python scripts/source-lookup.py <work> <address>` and `--find '<words>'`. Quote nothing from
  memory, and no authorship or date the library does not show.
- **Understand, then check by computing.** Each method is code that must reproduce the tables the
  sources print: `scripts/namelib.py` (each operation, with the address that teaches it) and
  `python scripts/method-checks.py -v --write` (each table by its address → 
  `knowledge/methods/CHECKS.md`). A difference is a finding, settled against the page image
  (render the PDF page, crop the line at 300-500 dpi and read it) or stated as open, never
  smoothed over. A slip of the print, once seen, is registered in `sources/figures.yaml`
  (`print_errors`, with the date seen) and never corrected in the text; the checks count a
  difference as known only if it is registered. Explain to Ronnie what was found and how it was
  checked.
- **Lineage**: for every method, every source that teaches it, by address and in its own words,
  from ספר יצירה down (`knowledge/methods/`).
- **Figures**: the sources' tables and diagrams are registered and kept (`sources/figures.yaml`,
  crops in black and white); the course's figures are made by code, never drawn by hand where code
  can draw them.
- **Lexicon**: terms the work meets enter `knowledge/lexicon/` (skill `chassidus-context`).
- A PDF edition to bring in: skill `decode-pdf-edition`.
- **The edition** (`course/edition/`, §1 item 13 of the plan): the three works in full, section by
  section, each cut followed by its explanation; no questions and answers (Ronnie, 2026-12-11: "they're
  unnecessary and they throw off pages"); no half-empty page inside a chapter (the build reports them,
  `proof-pdf.py` refuses them); weight on explaining and illustrating, the claims correct.
- Commit as Esoterics611 on the session's branch after each step.
