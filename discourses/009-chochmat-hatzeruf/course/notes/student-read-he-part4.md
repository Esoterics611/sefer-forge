# Student read: part 4 of the Hebrew book, אור השכל, הזכרת השם (chapters 28-30)

Read 2026-12-09 in the built PDF (`output/course/009-chochmat-hatzeruf.pdf`, pp. 266-298) and its
source chapters `course/he/o01`-`o03`, as Ronnie will meet it: a reader of Hebrew who has gone
through parts 1-3 (and so has seen the Sulam's vowel tables in chapter 9 and the recitation of חיי
העולם הבא in chapter 25) and is meeting אור השכל for the first time. Written by the writer reading
deliberately as that student (`prompts/student-read.md`). Every answer to a practice question was
recomputed.

| Where | What stopped the reader | Fixed |
|---|---|---|
| Ch. 28, the four tables | the chapter called the tables' vowels lost and printed a "reconstruction" with the vowels in a fixed order and the back half as the face pairs turned over; but chapter 9 had already shown the Sulam's own pointed tables, and the Sulam (10.12-10.13) prints these four, in the passage it copies from אור השכל. The two disagree: the Sulam's second letter runs the vowels from the row's vowel on, around, and its back half puts the other letter first in the row's vowel | the Sulam's table of א with י set in, its rule stated, checked by a new `method-checks.py sulam_vowel_tables` (298 of 300 pairs as the rule gives them; the two cells of the א-ו table that print י for ו registered in `sources/figures.yaml` `sulam-vowel-tables`, to see on the page); answer 4 corrected (אֵוֵ אֵוִ אֵוֻ אֵוֹ אֵוָ); the open item now asks only whether the Sulam's tables are the lost ones |
| Ch. 28, "למה א'" | "what chapter 9 left open, why א goes with every letter, is explained here": chapter 9 had given the reason from the Sulam (10.15) | the sentence now says the reason chapter 9 quoted is this passage's own |
| Ch. 28, the ten names | a paragraph opened with the reckoning "5 × 2 = 10:", which justified across the line with wide gaps and read backwards | said in words first, the reckoning after |
| Ch. 29, the reckonings of the holam | "חלם = 8 + 30 + 40 = 78 = החכמה, …": read right to left, "= החכמה" sits next to the 8 | each word with its own reckoning, in sentences; חמשה's value (353) given, not assumed |
| Ch. 29, "והנוסף תפ"ד" | which letters are "added" was left to the reader | ת', מד, ם named before their sum |
| Ch. 29, the sums of the line, square and cube | one bullet of three chained reckonings broke a line between "=" and its word | three lines, one for each |
| Ch. 29, answers 2-3 | four bare reckonings in a row: which is קמץ and which כדור? | each labelled |
| Ch. 30, the key and answer 5 | "in each table first 25 straight, then 25 reversed": the text (9.6, a טור to a line, "אי אי אי אי אי - יא יא יא יא יא") and the Sulam read a טור at a time, five straight then five reversed | said by טור; the open question "what is a טור" settled by the text's own layout, and replaced by what is truly open (the rests are maxima, so a whole recitation has no one count of breaths) |
| Ch. 30, the rests between tables | "up to 25 between table and table, and between the other tables less than 25": contradictory | up to 25 between the י table and the ה table, less between the others, as 9.59 (Gross L3750) says |
| Throughout | references to chapters of parts 1-3 (פרק 2, 9, 20, 25) and within part 4 (28-30) | checked: each points to the chapter that teaches it |

Layout found in the same read and fixed for the whole book: a reckoning is one unit (it no longer
stretches when the line is justified, and its punctuation and a joined ב־ stay with it); the lists
in the boxes are set ragged, so lines of reckonings do not open wide gaps; the PDF's bookmarks carry
the headings' own text (Chrome had dropped the space where a heading wraps).
