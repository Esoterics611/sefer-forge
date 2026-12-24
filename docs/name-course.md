# The wisdom of the Name: a textbook and a training course (discourse 009)

Working plan, begun 2026-12-07. This file is the compass for every session that works on the
course. Read it before touching discourse 009, its sources, its figures or its apps. It records
what Ronnie asked for, the shape agreed so far, what has been found in the texts (each finding at
an address), and the steps still ahead. Change it when he changes the plan; never let a session
drift from it.

## 1. What Ronnie asked for (his words, 2026-12-07)

- After ברכת כהנים (discourse 008), **a new discourse on the ways of knowing the Holy Name**:
  Abulafia's science of letter permutation (צירוף) and the secrets of the ineffable Name. The main
  course of knowledge is Abulafia; פרדס רמונים is a reference.
- **סולם העליה** (R. Yehuda Albotini) is critical: "the best primary instructional text for
  prophets". **שערי צדק** as well. Gikatilla checked (his גינת אגוז is not critical). **שערי קדושה
  part 4** "is the one with the real methods". Other authentic sources found along the way.
- **Full texts** of everything. The language is poetic and esoteric: it conceals more than it
  reveals, and much is between the lines. Understand it all and keep it in mind while proceeding.
- **"You need to understand it (all) and explain it to me. But you need to check yourself that
  you really understand it. Not easy."** Every explanation is checked: computed, set against the
  tables the sources print, tied to exact words at an address, and its doubts stated.
- **A special document connecting all the sources**, their context and content. "In our works we
  will include the entire layout of how these teachings are brought down in different sources."
- **Not a regular discourse.** "It will be an entire textbook, and before that it will be MY
  training method for understanding and practicing and building this." Teaching it is like taking
  someone from programming all the way to systems architect.
- **Mathematics and code** that show the teachings visually, and **programs (web apps) for
  practice**, all according to a **rigorous academic textbook** that encompasses all the sources.
- **ספר יצירה is the mother text.** The other sources elaborate and elucidate it.
- **The goal (Ronnie, 2026-12-07):** "Your goal is to teach me and help me practice these techniques, understanding them and the Names and everything, to a mastery level. The teachings are in חיי העולם הבא and ספר הצירוף and the rest of Abulafia; סולם העליה is a handy introduction; everything else is context and more dimensions beyond the core, which is Abulafia." So the work is measured by his mastery: each technique and each Name understood, practised and checked, from Abulafia's own texts; the textbook, the apps and the figures serve that.
- **First, understand Abulafia, and keep the understanding** (Ronnie, 2026-12-07): "First you must understand Abulafia and remember your understanding, so this is key; without it anything else is going in circles." The understanding is written as it grows in `discourses/009-chochmat-hatzeruf/course/understanding.md` (each statement at an address, what is understood apart from what is not yet), read at the start of every session on the course and added to at its end. Nothing else on the course goes ahead of it.
- **What the course is to be like** (Ronnie, 2026-12-07): heavy on diagrams, tables, explanations, illustrations and computational models, so he can see each technique and practise it; and finding the applications of this theory in mathematics, computer science and other fields ("there are plenty of applications, I'm sure"). **Two tracks** in discourse 009: `course/`, the main one (Abulafia, to mastery); `survey/`, the introductory survey of all the background built first (to print as one PDF, not the main deliverable).
- **The weighting (Ronnie, 2026-12-07, correcting the first outline):** "You're missing חיי העולם הבא and ספר הצירוף from Abulafia. This is the main body of knowledge we are interested in, NOT ספר יצירה, which is the mother context but not very practical. The Sulam is the key and opening, but most of the discourse is Abulafia, with all the rest as background." So: **Abulafia's works are the body** (חיי העולם הבא and ספר הצירוף first among them); **סולם העליה is the key and the opening**; ספר יצירה is the context the methods come from, cited where a method begins, not the frame of each chapter; שערי צדק, the פרדס, שערי אורה, שערי קדושה ח"ד and the commentaries are background.
- **The deliverable (Ronnie, 2026-12-08):** "Your deliverables are not what I want. I want a single PDF in Hebrew, spaced and formatted, that explains to me in detail, with illustrations in Hebrew, and teaches the entire content and message of חיי העולם הבא, ספר הצירוף and סולם העליה, in Hebrew, detailed explanations; and afterwards I want you to build a website that shows all these combinations graphically." So the course is **one Hebrew book** (`course/he/`, built by `scripts/build-course-he.py` to `output/course/009-chochmat-hatzeruf.pdf`), its figures labelled in Hebrew, covering the three works whole; the English chapters (`course/chapters/`) are working material, not the deliverable. Then **the website of the combinations**.
- **Images, charts and illustrations are critical.** Make a special effort and a special place for
  them. Create many as the methods are explained. Retain, mark and reuse the sources' own forms,
  tables, illustrations and diagrams.
- Proposed names first; Ronnie chooses; then the discourse is created, with a full outline of its
  sections and the מהלך, one PDF of all the sources, and a plan for the computational and animated
  tools.
- Keep the work for future sessions (this file, CLAUDE.md, skills). "Don't go off rails."

## 2. What the texts say about their own shape

These findings decide the course's shape. Each rests on words at an address (`python
scripts/source-lookup.py <work> <address>`).

1. **ספר יצירה ב:ב names the operations.** "עשרים ושתים אותיות חקקן חצבן שקלן והמירן צרפן וצר
   בהם נפש כל כל היצור" (`sefer-yetzirah 2.2`). The later works read these five verbs as the ways of
   the wisdom:
   - Abulafia: "בספר יצירה לא מצאנו כי אם דרך אחת מבואר והוא הצירוף ... חקקן הורה על התחלת הכתיבה
     ... חצבן הורה על נתינת צורה בחומר ... וכל מי שקבל הצורה הראשונה הזאת שהיא צורת הצירוף קל
     עליו לקבל השאר כלן" (`or-hasechel 8.17`).
   - "שקלן המירן צרפן, שהן שלש פעולות. והמשקל הוא יורה על השווי בם, בסוד א"ד ב"ג שמשקלם שוה"
     (`otzar-eden-haganuz-pdf 3.32`).
   - "וזהו ענין המירן כלומר החליפן אות באות" (`shaarei-tzedek 9.1`; again `sulam-haaliyah 7.2`).
   - סולם העליה gives a whole chapter to "ב' תיבות הבאות בספר יצירה שהם חקק"ן חצב"ן" (`sulam-haaliyah 1.9`, chapter 7).
   So each method of the course opens from a word of ספר יצירה: the mother text and its
   elaborations, as Ronnie said.
2. **ספר יצירה ד:יב and ב:ד-ה give the combinatorics.** "שתי אבנים בונות שני בתים ... שבע בונות
   חמשת אלפים וארבעים בתים" (`sefer-yetzirah 4.12`); "קבועות בגלגל ברל"א שערים ... אל"ף עם כלם
   וכלם עם אל"ף" (2.4-2.5). שערי צדק turns the houses into an algorithm, each count from the one
   before: "ערוך ב' על א' יצא ב' ... ערוך ג' על ב' יצא ו' ... ערוך ז' על תש"כ יצא ה' אלפים ומ'"
   (`shaarei-tzedek 5.1`), that is n! = n·(n-1)!.
3. **סולם העליה is a ladder by its own words**, and a curriculum. "והם ג"כ כמו סולם לעלות את המעלה
   ... המביא את האדם לידי רוה"ק ולמדרגת הנבואה, באמצעות דרכי ההתבודדות והפרישות" (`sulam-haaliyah
   1.1`). Its eleven chapters (1.3-1.13):
   1. permutation of distinct letters;
   2. permutation of repeated letters;
   3. the rules for doing every permutation without error;
   4. the mishnah of the alphabet's gates (תס"ב שערים);
   5. division and separation, composition, gematria, notarikon and weight;
   6. exchange and substitution of letters (חילוף ותמורה) and something of pronunciation (מבטא);
   7. חקקן חצבן;
   8. skipping and leaping (דילוג וקפיצה), "תכלית ואחרית לכל הדרכים" (1.10, 9.1);
   9. the vowels and their movements, the pronouncing of the Name;
   10. seclusion and cleaving (התבודדות ודבקות), "תכלית זה המאמר";
   11. the ten kinds of reckoning (חשבונות) the kabbalists use.
4. **שערי צדק has nearly the same order** (its part 2, `shaarei-tzedek` sections 5-14):
   1. צירוף;
   2. חילוק ופירוד;
   3. חילוק בעשרות;
   4. חיבור;
   5. חילוף ותמורה;
   6. מבטא;
   7. משקל וגימטריא;
   8. חציבה וחקיקה;
   9. נקוד;
   10. דלוג וקפיצה.

   Gross's notes in סולם העליה compare its tables with שערי צדק ("כך הוא בשערי צדק",
   `sulam-haaliyah 6.23`, 6.84). How the two works stand to each other (which drew on which) is
   to be settled from the texts, not assumed.
5. **ספר הצירוף** divides the wisdom into ways and parts: way 1, צירוף (יסודי, חלקי, שתופי,
   מחשבי); way 2, חשבון (הכרחי, צירופי, שמיי, מספרי, מוספי, הקדמיי, מרובע, פרטי); and a way of
   תמורה. Its first gate opens "דרכיך יי' הודיעני ארחותיך למדני".
6. **The ladder is Abulafia's own image of learning.** "כמו שאי אפשר לדעת דבר מכל מה שכתוב
   בספרים עד שילמוד התלמיד האותיות וחבור התיבות, כן אי אפשר לדעת דבר מדרך זו עד שילמוד התלמיד
   חכמת הצירוף. ואמנם אין חכמת הצירוף נבואה ... אבל היא התחלת הכנסת הנבואה. ואחר זו הידיעה יעלה
   העולה מדרגא אל המדרגא" (`mafteach-hatochachot L49643`, Gross OCR: check against the scan before
   it prints). This is the "programmer to architect" of the course in his words.
7. **The practice texts point to each other.** סולם העליה sends the reader to חיי העולם הבא for
   the reading of the Names (`sulam-haaliyah 11.10`, 11.15). שערי קדושה ח"ד quotes חיי העולם הבא
   (the 72-letter Name on ויסע ויבא ויט, its vowels by the letters' pronunciation,
   `shaarei-kedusha-4 2.2`), ספר החשק (2.20-2.24, "ראש הראש", "תוך התוך"), and the פרדס,
   שער הצירוף פ"ג (2.3). Gikatilla was Abulafia's student by Abulafia's own account (`otzar-eden-haganuz-pdf 31.20`).

## 3. The shape of the course: levels, like programmer to architect

The textbook climbs as סולם העליה climbs, each level opening from its word in ספר יצירה, each
method shown in every source that teaches it (the lineage), computed, drawn, and practised. A first
mapping, to be confirmed by the reading (task: understand the methods):

| Level | Method | Mother text | Computing analogue |
|---|---|---|---|
| 0 | The letters as a system: 22 = 3 אמות + 7 כפולות + 12 פשוטות; five places in the mouth; the 10 ספירות; 32 paths | ס"י א:א-ב, ב:א-ג | data types, the alphabet as a structure |
| 1 | צירוף: houses (n!), repeated letters (multiset permutations), the 231 gates and the wheel forward and back (462) | ס"י ד:יב, ב:ד-ה | permutations, combinations, enumeration algorithms |
| 2 | חשבון / שקלן: gematria and its kinds (absolute, final letters to 900, ordinal, small, squares, full spelling); weight (משקל) | שקלן | number systems, encodings, hashing |
| 3 | חילוק ופירוד, חיבור: a letter into many of equal number, many into one | (with שקלן) | integer partitions, decomposition and composition |
| 4 | חילוף ותמורה / המירן: את"ב ש, אל"ב ם, אי"ק בכ"ר, the 22 alphabets, exchange by the mouth's organs | המירן | substitution ciphers, mappings |
| 5 | חקקן חצבן: engraving and hewing, the letter formed in the mind | חקקן חצבן | rendering: from data to form |
| 6 | דילוג וקפיצה: every way at once, initials, middles and ends, leaping from way to way | "תכלית לכל הדרכים" | composition of functions, the full system |
| 7 | נקוד ומבטא: the vowels, their movements, breath, the pronouncing of the Names | ס"י ב:ג (the five places) | the runtime: performance in time |
| 8 | The Names: יהו"ה and its permutations, אהי"ה, the 12, 42 and 72-letter Names, the 216 letters | | the architecture the methods serve |
| 9 | התבודדות ודבקות: preparation, conditions, the degrees of attainment (סולם העליה ch. 10, שערי קדושה ח"ד gates 2-3) | | the architect: whole practice, and why each element is there |

## 4. Each chapter of the textbook

1. **The mother text**: the mishnah of ספר יצירה, entered by directive (exact), in the common
   recension and the Gra's where they differ.
2. **How it comes down**: the lineage table. For the method, every source that teaches it, by
   address, in order:
   - ספר יצירה and its commentaries (רס"ג, ראב"ד, רמב"ן, הגר"א, פרי יצחק);
   - Abulafia (אור השכל, אוצר עדן גנוז, חיי העולם הבא, ספר החשק, the מפתחות, גט השמות, and
     the others);
   - ספר הצירוף, שערי צדק, סולם העליה;
   - Gikatilla (שערי אורה);
   - פרדס רמונים (its gates 12, 19-21, 27-30; gate 25, "שער התמורות", is on the shells by its
     own index, not on exchanging letters);
   - שערי קדושה ח"ד.

   What each adds, in its own words.
3. **The explanation**: from the sources only, Claude's reading marked as such.
4. **The computation and the figure**: the method as code; its output set beside the table the
   source prints; the figure drawn (and the source's own figure, from the registry).
5. **Practice**: the exercise, and the app that drills it.
6. **Checks and doubts**: what the computation confirmed, where a source differs (a printing error,
   a different rule, a recension), what is not settled.

## 5. The self-check (Ronnie: "check yourself that you really understand it")

- Every method is implemented in code, and the code must reproduce **the sources' own printed
  tables**: the houses of שערי צדק and סולם העליה, the divisions of a number into letters, the
  substitution alphabets, the gates, the 72 names from the three verses.
- A difference is never smoothed over. It is a finding: an error of the print or of the decoding
  (checked against the page image), a rule not yet understood, or a different tradition.
- **The tools.** `scripts/namelib.py` holds each operation as a function with the address where
  it is taught (the houses in the order of the wheel, n!/k!, the gates, the divisions,
  אי"ק / את"ב / אל"ב, gematria with the great finals, the thousands returned to units).
  `python scripts/method-checks.py [-v] [--write]` reads each table by its address, recomputes it
  and writes `knowledge/methods/CHECKS.md`. Every slip of the print is registered in
  `sources/figures.yaml` (`print_errors`, with the date the page image was seen), and the checks
  count a difference as known only if it was registered so; anything else is new. A test that
  injects slips into the text in memory showed that each kind is caught.
- **Checked so far (2026-12-07), all agreeing but for slips seen on the page:**
  - the houses: ספר יצירה ד:יב and the reckoning of שערי צדק 5.1; the 24 of אבג"ד and the 120 of
    אלהי"ם written out (5.5, 5.8-5.15), heads and second letters in the order of the wheel;
  - the houses of words with repeated letters, סולם העליה פרק ב' (3.8-3.27): every count, and
    every list written out (one kind of slip throughout: ב set where ג belongs, 48 times);
  - the square of the 462 gates, סולם העליה 5.9: row r is the wheel at step r; the 231 straight in
    the right triangle and the 231 reversed, upside down, in the left are every ordered pair once
    (5 slips, all in the upright part);
  - דרך החילוק, שערי צדק 6-7: every letter from ב to the thousand divided in its own rank, every
    way but one, **no division with one letter four times or more** (the rule the author follows,
    found by the check: 102 divisions left out, none printed); the first of each rank is divided
    in the rank below (7.2), so every rank counts 1, 2, 3, 5, 8, 11, 15, 21, 28;
  - the reckonings of שערי צדק 8.1 (נ"ה, 1440 → אמ"ת, 999 = טצ"ץ = מטטרו"ן ש"ר הפנ"ים = שכב"ת עז"ר)
    and אי"ק in 9.1.
- **Open:** the order of the last letters in seven groups of the אלהי"ם list (registered as the
  list's order, its rule not yet found); the 72 names (שערי קדושה ח"ד) once their table is
  corrected; the methods of the other works.

## 6. Figures: a special place for them

- **The sources' figures** are registered in `sources/figures.yaml`. Each entry gives:
  - the work, address, printed page and PDF page;
  - the kind (a table of letters, a wheel, a diagram, a form of the body);
  - the transcription (`⟦טבלה⟧` / `⟦שורות⟧` in the text, or a data file);
  - a black-and-white crop of the page (committed, like `sources/abulafia/gross/figures/`);
  - the code that recomputes it, and the result of that check.

  First to enter:
  - the 72-letter Name with its angels (שערי קדושה ח"ד, pages קלב-קלו);
  - the 72 names in threes, "א' ט' וי"ז" (2.27-2.28);
  - the form of the א (שערי צדק, page כז);
  - the houses of 4 and 5 letters (שערי צדק, סולם העליה);
  - the gates of the alphabet (סולם העליה ch. 4);
  - the wheels of ספר המלמד;
  - the table of 72 in מפתח השמות.
- **The course's own figures** are drawn from the code (SVG): wheels, trees, grids, timelines of
  breath and vowel. A figure is never drawn by hand where the code can make it, so it can be checked.

## 7. The apps (practice)

Static web pages (HTML, JS, SVG, no build step), one shared core. The core mirrors the Python
library and is tested against the same fixtures, generated by Python from the sources' tables.
They may be published on the site (`site/`) when Ronnie wants. First list, one per level:

- the letters: groups and places of the mouth;
- the house builder (n! and repeated letters, animated);
- the wheel of 231 gates, forward and back;
- a gematria workbench, every system side by side;
- the partition explorer (חילוק, חיבור);
- the substitution wheels (את"ב ש, אל"ב ם, אי"ק בכ"ר);
- the leaping explorer (initials, middles, ends);
- a vowel, breath and head-movement trainer, after חיי העולם הבא and שערי קדושה ח"ד, with a
  timer;
- the 72-name generator from the three verses (straight, reversed, straight);
- a session builder that composes a practice from the levels below;
- drills with spaced repetition.

## 8. The library for the course (`sources/sources.yaml`)

- **Mother text**: `sefer-yetzirah`, `sefer-yetzirah-gra`; commentaries `rasag-on-sefer-yetzirah`,
  `raavad-on-sefer-yetzirah`, `ramban-on-sefer-yetzirah`, `gra-on-sefer-yetzirah`,
  `pri-yitzhak-on-sefer-yetzirah`, and Abulafia's own commentary, אוצר עדן גנוז.
- **Abulafia**: nine typed works (grimoar) and all twenty-three in Gross's edition (OCR, 008). From
  Gross's later PDFs, read from their own type (009):
  - `sefer-hatzeruf-pdf`;
  - `otzar-eden-haganuz-pdf`;
  - `mafteach-hachochmot-pdf`;
  - `mafteach-hashemot-pdf`.
- **His school**: `shaarei-tzedek`, `sulam-haaliyah`.
- **Reference works**:
  - `pardes-rimonim`;
  - `shaarei-orah` (Gikatilla);
  - `shaarei-kedusha`, and its part 4 whole as `shaarei-kedusha-4`.
- **Still to come in**: טוגרמי's מפתחות הספירות and מגילת סתרים (OCR from the typewritten scans,
  not proofread); ליקוטי שכחה ופאה is too poor to read. Not found online: the commentary of
  R. Eleazar of Worms and the other early commentaries on ספר יצירה (to look for).
- How the PDFs were read: `scripts/pdf-font-decode.py`, `scripts/edition-import.py`, skill
  `decode-pdf-edition`.

## 9. Steps

1. ✅ Find the sources; bring them in whole.
2. ◻ Correct what the decoding misread in the display fonts, against the page images (the 72
   table and the verses of שערי קדושה ח"ד; drop-caps).
3. ◻ The sources map: one document that connects every source, its context and content, and lays
   out for every method how it comes down from ספר יצירה through each work (data:
   `knowledge/methods/`, one file per method, each statement at an address, checked by script).
4. ◻ Read and understand every method; explain each to Ronnie, self-checked (section 5).
5. ✅ Names proposed; **Ronnie chose חכמת הצירוף** (2026-12-07, from מפתח התוכחות).
6. ✅ Discourse 009 created (`discourses/009-chochmat-hatzeruf/`), in two tracks: `course/` (main:
   Abulafia; steps in `course/outline.md`, the understanding in `course/understanding.md`) and
   `survey/` (the first outline, kept as the introductory survey, printed: `output/course/009-survey.pdf`).
   **Refocus (Ronnie, 2026-12-08):** "we should have focused on Abulafia as the main source and teach
   his ways of knowing the ineffable Name and the mastery of the letter techniques, with insights and
   background from סולם העליה and other sources. Keep the stuff we did (maybe put it in a PDF I can
   read, but it's not the deliverable)."
7. ◐ The sources in PDF: volume 1, first proof (2026-12-08), `output/reading/009-chochmat-hatzeruf-sources.pdf`:
   Abulafia first, then סולם העליה and שערי צדק, then ספר יצירה and שערי קדושה ח"ד
   (`scripts/build-source-pack.py`, `discourses/009-chochmat-hatzeruf/source-pack.yaml`, proof profile
   `source-pack`). Volume 2 (מפתח השמות and the other מפתחות, אוצר עדן גנוז, the rest of Abulafia) to come.
8. ◐ The computational core and its tests from the sources' tables (`scripts/namelib.py`,
   `scripts/method-checks.py`; section 5 says what is checked and what is open).
9. ◐ The figures registry (`sources/figures.yaml`, begun) and the course's figures, drawn by code
   (`scripts/name-figures.py` → `course/figures/*.svg`; five of the Names and five of ספר הצירוף so far).
10. ◻ The apps, level by level: planned in `discourses/009-chochmat-hatzeruf/course/plan-tools.md`
   (printed with the Names: `output/course/009-names-and-plan.pdf`, by `scripts/build-course-pdf.py`,
   proof profile `course-doc`).
11. ◐ The textbook, chapter by chapter, each with its student read and proof. Done (2026-12-08): the part on
   ספר הצירוף, `course/chapters/tz-00-intro.md` to `tz-05-reckonings.md`, printed as
   `output/course/009-sefer-hatzeruf.pdf` (student read: `course/notes/student-read-sefer-hatzeruf.md`).
   A chapter on one work follows the work's own order and opens with its own words; each has the text,
   what it says, the figure, the program, practice with computed answers, beyond the book (mathematics
   and computing), and what is checked and what is open. **Superseded as the deliverable (Ronnie,
   2026-12-08, §1):** the textbook is one Hebrew book on the three works, `course/he/` →
   `output/course/009-chochmat-hatzeruf.pdf`; the English chapters are its working material.
12. ✓ The website of the combinations (2026-12-08): `discourses/009-chochmat-hatzeruf/app/`, ten
   stations in the order of חיי העולם הבא (the twelve orders of יהו"ה, the weave of the 72 from three
   verses, the 54 from the four corners, the tablet and its houses, the ten names, the recitation with
   vowels, head and breath, the nine points of the body, the six seals, the twelve circles, the
   reckonings and combinations), each beside the book's own words at their paragraph. Its data
   (`data.js`) is computed and asserted by `python scripts/build-course-app.py` (`--check`) from
   `scripts/method-checks.py` (`fifty_four_data()` and the rest) and `sources/figures.yaml`; every
   quotation is found in its paragraph and every reckoning's sides are equal, or the build fails.
   Published privately as an artifact ("צירופי חיי העולם הבא").
   ✓ The whole recitation as one animation (Ronnie, 2026-12-08: "go through that entire meditation
   showing each letter on the screen with the vowel and head movement etc and progress through
   them"): `app/hazkara.html` (`hazkara.js`, `hazkara.css`), 1308 steps. The first way is the 72
   by its three verses, each letter on its vowel with its breath, the head's movement (1.171-1.179)
   and the rest between letters. The last way is the five circles of 1.183, 24 houses each, every
   letter on its point of the body (1.187-1.195), 5 × 216 = 1080. The data (`hz` in `data.js`, 37
   quotations found at their paragraphs) is asserted by `build-course-app.py`. Gross's two figures
   of the chapter, p. עו and p. פה, are registered in `sources/figures.yaml` and drawn on its cards.
   ✓ On the site (Ronnie, 2026-12-08: "publish this webpage and your new animation in a github
   page"): `python scripts/build-course-app.py --site` copies the app to `site/he/tzeruf/`, with a
   card in both library pages, at https://esoterics611.github.io/he/tzeruf/.
13. ◐ The edition (Ronnie, 2026-12-10: "go section by section and explain it to me ... include the full
   text of the original, broken up nicely into paragraphs, with your explanation ... use your text as the
   introduction"): `discourses/009-chochmat-hatzeruf/course/edition/`, built by
   `python scripts/build-course-he.py --book discourses/009-chochmat-hatzeruf/course/edition [--part K]`.
   Each section: its opening (מבוא), the course chapter as overview with its figures, the work's text in
   full in cuts, each followed by its explanation (what the text does not say, tied to the whole system;
   never a restatement), and a summary (סיכום). Findings of the checks (slips of the print, parallels,
   computed tables) go into the explanation. The weight is on explaining and illustrating the teaching
   (tables, diagrams, the meaning) over word-by-word checking, the claims kept correct (Ronnie,
   2026-12-11). **No questions and answers** in the edition or any later version: they add nothing
   and throw the pages off (Ronnie, 2026-12-11). **No half-empty page inside a chapter**: every build
   reports them, the proof refuses them (`docs/print-standard.md`, Pages). Part 1 (סולם העליה) done.
14. ◐ **חיי העולם הבא as a volume of its own** (Ronnie, 2026-12-23; on the site, `read/chayei-haolam-haba-full.html`: the 158-page version with Gross's text, front and back pages since 2026-12-24, at his word): `discourses/009-chochmat-hatzeruf/chayei-haolam-haba/`,
   → `output/course/chayei-haolam-haba.pdf`. Chayei is the main work, the other two only serve it: a teaching of theirs is
   set just before the passage that needs it. Its text is the typed copy completed from Gross's edition (Ronnie's choice, 2026-12-23):
   the typed copy is a shortened text, and where Gross has more of Abulafia's words, or reads clearly where the copy slips, his
   words stood in square brackets; since 2026-12-23 the text is Gross's, whole (`nusach.txt`, `notes/nusach.md`). Every explanation is written anew, section by
   section (`prompts/section-by-section.md`, tracker `notes/sections.md`), and the volume **teaches how to read Abulafia**
   (`course/understanding.md` §7). After Ronnie approves the PDF it goes on the site as its own work.

## 10. Rules for every session on the course

- **The goal is Ronnie's mastery** of the techniques and the Names, taught and practised. **The
  core is Abulafia** (חיי העולם הבא, ספר הצירוף, the rest of his works); סולם העליה is a handy
  introduction; everything else is context and further dimensions (§1, his words).
  Do not wander into general Kabbalah.
- **Nothing from memory.** A claim about a text rests on its words at an address; a claim about
  authorship or dates is made only from what the library holds, or marked as not settled.
- **Section by section, from the knowledge base** (Ronnie, 2026-12-23): `prompts/section-by-section.md`; the terms in the
  lexicon and the understanding file are read before a section is written and added to after it.
- **Teach how to read him** (Ronnie, 2026-12-23): `course/understanding.md` §7, the signs of his writing and what each asks.
- **Understand before writing, and check by computing.** Where the code and the source disagree,
  find out why before going on.
- **The sources' figures are kept, marked and reused**; new figures come from code.
- **Full texts**: never a summary in place of the text.
- **No questions and answers** in the printed edition (Ronnie, 2026-12-11), and no half-empty pages
  inside a chapter: the build reports them, the proof refuses them.
- What prints follows the house rules for any work that prints (`prompts/biur-rules.md`, the
  print standard); the course's working notes stay apart from what prints.
