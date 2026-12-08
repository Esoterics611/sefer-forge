# The plan: the illustrations code and the learning and practice tools

Ronnie, 2026-12-08: "I need ... your plans for making the illustrations code and learning and
practice tools for this mission." The mission (2026-12-07): "to teach me and help me practice these
techniques, understanding them and the Names and everything, to a mastery level. The teachings are in
חיי העולם הבא and ספר הצירוף and the rest of Abulafia; סולם העליה is a handy introduction; everything
else is context." So every figure and every tool below opens one of Abulafia's techniques or Names,
rests on his words at an address, and is computed by the same code that checks it against his tables.
Nothing is drawn or taught that the computing has not reproduced; what is not yet reproduced is
marked **open**.

## 1. What stands today

- **The sources, volume 1**: `output/reading/009-chochmat-hatzeruf-sources.pdf`, 376 A4 pages:
  Abulafia first (חיי העולם הבא, ספר הצירוף, אור השכל, ספר החשק, גט השמות, ספר המלמד), then סולם העליה
  and שערי צדק, then ספר יצירה and שערי קדושה ח"ד. Every paragraph carries its address and the edition's
  page; the sources' tables are set as tables. Built by `scripts/build-source-pack.py` from
  `source-pack.yaml`.
- **The computational core**: `scripts/namelib.py`, each operation with the address that teaches it.
  New today: the weaving of three verses (1.34-1.35), the 9 × 8 grid and its houses (1.96, 1.108), the
  circles' rules (מפתח השמות 4.20-4.23), the orders of a word.
- **The checks**: `python scripts/method-checks.py -v` reproduces each printed table and reckoning and
  lists what agrees, what differs and what is open (`knowledge/methods/CHECKS.md`). Today it has 16
  checks, 9 of them on the Names of חיי העולם הבא (in full in the next part of this document).
- **The figures registry**: `sources/figures.yaml`, the sources' own tables and figures. New today:
  the twelve-word and 42-letter figures and the seals table, lost or scrambled in the typed copy and
  read from Gross's pages (crops in `sources/abulafia/gross/figures/`), and the 54 with the slip seen
  on the page.
- **The course's figures by code**: `scripts/name-figures.py`, drawing into `course/figures/`. The five
  drawn today are below.

## 2. The illustrations code

**Principles.** A figure is a function of `namelib` and of the sources' registered tables, so it
cannot show what the computing does not. It is black and white (it prints), it names its address, and
the same SVG serves the printed textbook and the apps. The sources' own figures are kept as crops
beside it, so the student sees Abulafia's page and the computed drawing together.

![The 72 in its grid (1.108): a house outlined (1.96); shaded, the corner names of the first words of the 54](figures/grid72.svg)

![The three verses woven (1.34-1.35): heads straight, middles reversed, ends straight](figures/weave.svg)

![The 54 from the four corners (1.35): the letters of מדתו, מהוה, בכמו in the 9 × 24 letter grid](figures/corners54.svg)

![The six seals of יה"ו on the six ends (Gross pp. פז-פח), with the inverted form](figures/seals.svg)

![The twelve-word name (Gross p. יא) as the circle of 1.213](figures/twelve.svg)

**To make next, in this order** (each from a check that already passes, or after the open item it
waits for):

| figure | shows | source | waits for |
|---|---|---|---|
| houses into the second circle | each house's nine letters into three words, house by house | 1.96; מפתח השמות 4.20-4.21 | the order of the nine (open) |
| fourth and fifth circles | the rule's places and the moved names marked | 4.22-4.23 | nothing |
| the 54, all | every word's four cells, the 44 symmetric and the 10 others | 1.37-1.90 | nothing |
| the 42 | the verse's 42 letters beside the name's | 1.33; פרדס רמונים 21.12.3 | the derivation (open) |
| vowels and head | the five classes, the point above or below, the movement | 1.170-1.180 | the signs on Gross's page |
| a breath line | six names, eighteen breaths, a time line | 1.169-1.176 | what a "breath" is (open) |
| the twelve circles | of יהוה and of אהיה | 1.213-1.216 | the figures on Gross's pages |
| ספר הצירוף | its tables of combination and reckoning | (to read) | the reading |

## 3. The learning and practice tools

Small web apps, one per technique, generated from the same data as the checks (namelib exports
JSON; the apps read it), so an app cannot teach a rule the checks have not reproduced. They are
static pages that work offline, published on the site or as private pages. Each has three modes:
**see** (the figure, step by step, with Abulafia's words), **do** (the student performs the
operation; the app checks every step) and **recall** (drills, timed, with a record of mastery per
technique).

1. **The 72 explorer.** The grid of 1.108: touch a name to see its three letters' places in the three
   verses, its house, its value. Drills: write the 72 from the verses; find a name's house; recite a
   band. (1.34-1.35, 1.96, 1.108)
2. **The 54 workshop.** Choose a corner; the app lights the four names, the student takes a letter from
   each, and the app checks that every letter of the 216 is used once. Then read the word that came up:
   "כדי שיכיר מה שיבוא לו בגלגלי הצירוף" (1.92). (1.35-1.92)
3. **Orders and seals.** Every order of a word (יהו 6, יהוה 12, אהיה 12) generated before the eyes; the
   six seals on a turning cube; drills: name the seal of an end, its inverse, its full form with ה.
   (1.32, 1.198-1.216; ספר יצירה 1.13)
4. **The circles.** The five ways built step by step from the 72, the moved names shown; the received
   ways once worked. (1.100, 1.183; מפתח השמות 4.19-4.26)
5. **The recitation trainer.** The practice as the text gives it: preparation (1.167), six names at a
   time, a breath to each letter (1.169), each letter shown with its vowel class (1.170) and the head's
   movement (1.170-1.171), the pace set by the student and raised as he masters it ("ויתחיל בנחת וימהר
   עוד וירגיל עצמו", 1.92). It records sessions; it does not invent a sound the text does not give.
6. **Reckonings.** The sums Abulafia prints beside his figures (216, 1080, 2160 as 162; 312, 48, 576;
   126, 252), worked by the student and checked.
7. **The daily set.** A short daily round over everything learned, the weakest first, until each
   technique is held.

## 4. The order of work

1. Done: The sources, volume 1, first proof (this delivery).
2. Done: The Names of חיי העולם הבא understood, computed and checked (this delivery, next part).
3. The open items of the Names, in this order: the vowel signs and the twelve circles' figures on
   Gross's pages; the 42's derivation (פרדס רמונים 21.12); the third circle; the order within the 54;
   the received ways.
4. The figures of §2 and the apps 1, 3 and 2, then 5, then 4 and 6; each app tried on Ronnie before
   the next.
5. ספר הצירוף read whole, its ways computed and checked like the Names, its figures and drills.
6. The sources, volume 2: מפתח השמות and the other מפתחות, אוצר עדן גנוז, and the rest of Abulafia.
7. The textbook, level by level, its chapters made of the checked understanding, the figures and the
   drills.

## 5. Where the techniques meet mathematics and computer science

- **Orders of a word**: permutations of a multiset, n!/k! (יהוה 4!/2! = 12; יהו 3! = 6). The seals are
  the six permutations of three, set on three axes: each axis is named by its first letter, and the
  inverted form is a reflection of each axis.
- **The weave of three verses** is a transposition of a 3 × 72 matrix with its middle row reversed.
  The circles are permutations of 72 places built from the same moves (interleaving the thirds, reversal).
- **The 54 and symmetry.** The written grid has two mirrors (top to bottom, right to left). Under them
  every letter off the middle row has an orbit of four: 192 / 4 = 48. The middle row's letters pair
  two by two: 24 / 2 = 12 pairs, which make 6 words. 48 + 6 = 54. The number of the 54 is the
  number the grid's symmetry gives. 44 of the 54 take exactly these orbits, letter by letter; 10 do not (open).
- **Check-sums.** Abulafia prints the count and the sum beside a figure ("צירופם י"ב ומספרים שי"ב
  ואותיותיהם מ"ח", 1.210). These worked as check-sums: they found the slips of the typed copy and let
  each figure be confirmed. That is the principle of the self-check this course is built on.

## 6. Open (from the checks)

The third circle; the order within the 54 and the 10 that do not follow the mirrors; how the 42 comes
from the verse; the five received ways; the twelve circles' figures and signs; the vowel signs of
1.170; what one "breath" is throughout 1.172-1.176; the first circle's place 19 (עדי for ערי) to see on
the page.
