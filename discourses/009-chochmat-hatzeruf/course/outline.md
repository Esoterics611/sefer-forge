# חכמת הצירוף: the course (discourse 009, main track)

**The goal (Ronnie, 2026-12-07):** "Your goal is to teach me and help me practice these techniques,
understanding them and the Names and everything, to a mastery level. The teachings are in חיי
העולם הבא and ספר הצירוף and the rest of Abulafia; סולם העליה is a handy introduction; everything
else is context and more dimensions beyond the core, which is Abulafia."

**First, understand Abulafia, and keep the understanding** (Ronnie, 2026-12-07): "First you must understand Abulafia and remember your understanding, so this is key; without it anything else is going in circles." The understanding is written as it grows in `discourses/009-chochmat-hatzeruf/course/understanding.md` (each statement at an address, what is understood apart from what is not yet), read at the start of every session on the course and added to at its end. Nothing else on the course goes ahead of it.

**What the course is to be like** (Ronnie, 2026-12-07): heavy on diagrams, tables, explanations, illustrations and computational models, so he can see each technique and practise it; and finding the applications of this theory in mathematics, computer science and other fields ("there are plenty of applications, I'm sure"). **Two tracks** in discourse 009: `course/`, the main one (Abulafia, to mastery); `survey/`, the introductory survey of all the background built first (to print as one PDF, not the main deliverable).

## Steps
0. Done (2026-12-08): the sources, volume 1, in one PDF (`output/reading/009-chochmat-hatzeruf-sources.pdf`);
   the Names of חיי העולם הבא understood, computed and checked (`notes/chayei-haolam-haba-names.md`,
   `scripts/method-checks.py`); the plan for the figures and the practice tools (`plan-tools.md`); both
   printed as `output/course/009-names-and-plan.pdf`. Then the open items of the Names (`plan-tools.md`
   §4, step 3).
   Done (2026-12-08): ספר הצירוף read whole, every table computed and checked, eleven slips registered
   (`notes/sefer-hatzeruf.md`), and its part of the course written: `chapters/tz-00-intro.md` to
   `tz-05-reckonings.md` (each chapter: the text, what it says, the figure, the program, practice with
   answers, beyond the book, checked and open), printed as `output/course/009-sefer-hatzeruf.pdf`.
   **The deliverable changed (Ronnie, 2026-12-08):** "a single PDF in Hebrew, spaced and formatted, that
   explains to me in detail, with illustrations in Hebrew, and teaches the entire content and message of חיי
   העולם הבא, ספר הצירוף and סולם העליה ... and afterwards a website that shows all these combinations
   graphically." Next: סולם העליה read whole; the Hebrew book in `he/` (part 1 סולם העליה, part 2 ספר
   הצירוף, part 3 חיי העולם הבא), built by `scripts/build-course-he.py`; then the website.
   Done (2026-12-08): the Hebrew book, `output/course/009-chochmat-hatzeruf.pdf` (241 pages), part 3
   with חיי העולם הבא set in full (1.1-1.268, every paragraph, `book.yaml`), the ten names, the seals,
   the circles and the nine points of the body drawn from the text and Gross's pages; quotations checked
   by the build, student read (`notes/student-read-he-part3.md`) and proofed. **Next: the website**,
   visual demonstrations of the work in חיי העולם הבא (Ronnie: "the web app is the visual
   demonstrations of the work in the abulafia book").
   Done (2026-12-08): the website, `app/` (ten stations, `index.html`, `app.js`, `app.css`, and
   `data.js` built and checked by `python scripts/build-course-app.py`), checked in Chromium at
   desktop and phone widths and published privately as an artifact.
   Done (2026-12-08): the whole recitation as one animation, `app/hazkara.html` (the 72 by its three
   verses on the vowels, breath and head, then the five circles on the nine points of the body,
   1080 letters), checked in Chromium (playback, jumps and resume after reload). It is on the site at
   https://esoterics611.github.io/he/tzeruf/, made by `python scripts/build-course-app.py --site`.
   Done (2026-12-08): the Hebrew book's chapter `he/c09-chotamot.md` corrected. It had called the
   figures of 1.183 and 1.194 lost and read 1.194 as the body; Gross prints both, the four circles of
   יהו"ה around ל"ב ע"ב (p. עו) and the five names of the parts (p. פה), now drawn
   (`name-figures.py banners fiveways`) and 1.193 explained by the second; Gross's readings at 1.188
   (p. פב) and 1.192 (p. פד) given. Rebuilt (243 pages), student read, proofed.
1. **Understand Abulafia** (`understanding.md`, kept as it grows): read חיי העולם הבא and ספר
   הצירוף whole, then his other works (`sources/abulafia/README.md`), with the map in
   `notes/abulafia-works.md`. Compute every table and figure they give (the 54 names "from four
   corners", the six seals of יה"ו, the ways and parts of ספר הצירוף) and check it against the text.
   Done (2026-12-09): the other works mapped by where they teach practice (`notes/abulafia-works.md`);
   אור השכל part ח', the recitation of the Name, read whole in both copies, computed and checked
   (`notes/or-hasechel.md`, `method-checks.py` `or_hasechel_hazkara`, `sources/figures.yaml`
   `or-hasechel-hazkara`; understanding §4b). Next: אוצר עדן גנוז, גנוז ח' (`otzar-eden-haganuz` 30).
   Done (2026-12-09): part 4 of the Hebrew book, אור השכל: הזכרת השם (`he/o01`–`o03`, chapters
   28–30), with the vowel tables taken from סולם העליה 10.11–10.13, where they are printed pointed
   (`method-checks.py` `sulam_vowel_tables`; two slips at 10.13 registered, to be seen on the page
   image); the whole book's layout reviewed (reckonings kept left to right on one line, box lists
   ragged, headings kept with what follows, the PDF's bookmarks). Rebuilt (297 pages), student
   read (`notes/student-read-he-part4.md`), proofed.
2. **The outline of the course**, as lessons in Abulafia's own order: each technique in his words,
   explained, drawn, modelled in code, practised (an exercise and its check), and its applications
   in mathematics, computer science and other fields. סולם העליה as the introduction; the other
   works as context.
3. Check every quotation; show Ronnie the outline; then the lessons one by one.
