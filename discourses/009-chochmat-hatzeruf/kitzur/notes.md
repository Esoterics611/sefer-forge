# קיצור חיי העולם הבא — notes

## The request (Ronnie, 2026-12-14)

> lets make a condensed summary of the chayei haolam habah - keep it to under 20 pages, capure th coolest
> parts,bring out the mainpoin shw something youthink is amazing (no ai slop don inroduce your words, you are
> the editor), and direct to th details in h big book. Usemany graphics llustrations and coklstuff,jhave a nce
> firstpage wih the warning to keep the kedusha of the pamphlet (wording is in kohyevorchu) and hen gie me the
> entire pamhlet alsoin english.

> youre basingont he big full edition of course

## What it is

- **16 A5 pages** (four sheets folded): cover, 14 pages of the text, back cover.
- **Abulafia's words carry it.** Every quotation is checked at its paragraph in `sources/` (חיי העולם הבא,
  1.N); the build refuses one it cannot find. The editor's words are only the headings, the captions, the
  reckonings (each computed and checked by the build) and the pointers.
- **Every page points to the full edition**, `output/course/009-chochmat-hatzeruf-edition.pdf` (on the site:
  samples/chochmat-hatzeruf/chochmat-hatzeruf.pdf), by its page numbers (`@ed`), and the back cover carries
  its QR (`templates/qr-chochmat-hatzeruf.svg`).
- **Cover**: the 231 gates as rings, the book's own words on its name (1.91), and at the foot
  נא לשמור על קדושת הגליון — the wording of the כה תברכו booklet
  (`discourses/008-abulafia-kohanim/selections/01-shomer-mitzvah-he.yaml`, `cover.footer`). English:
  "Please preserve the sanctity of this booklet."
- **Back cover** (the house rule for outside pages): at the top the author to his reader (1.246); the five
  gains of whoever knows the Name and keeps it in purity (1.19); 1.246 "ואם באתה לטהר"; the headline 1.248
  "והצדיקים יאירו באור החיים"; under a rule the QR and Sefer Forge.

## The pages and why

| page | heading | from | edition |
|---|---|---|---|
| 2 | באתי להזהיר | 1.1, 1.2; the two acrostic poems (יהוה; סודות חיי העולם הבא) | 324–325 |
| 3 | השורש ופירושיו | 1.19 the chain 72 → 42 → 12 → 4; who receives it; 1.150, 1.243 not to use the Name | 328–329 |
| 4 | הנבואה באותיות | 1.24; גן עדן / עד נגן; 541 (1.31) | 330–335 |
| 5 | שנים עשר וארבעים ושנים | 1.32, 1.210, 1.213, 1.33 | 336–339 |
| 6 | שם בן ע"ב: שלשה פסוקים | 1.34, 1.35, 1.107, the three verses woven | 340 |
| 7 | שבעים ושנים שמות, מאתים ושש עשרה אותיות | the table; 216 → 1080 = אנכי, 2160 → בצלם (1.18, 1.101, 1.102) | 341–342, 355 |
| 8 | נ"ד שמות מארבע הזוויות | 1.35, 1.37, the corners and their symmetry (54) | 343–349 |
| 9 | איך מצרפים | 1.92 ×3, from the method to what rises from it | 350–351 |
| 10 | שם מתוך שם | 1.105 סמר אלי הוה / אליהו מסרה; 1.107 three names at a time | 352–358 |
| 11 | האבות; הלב והמוח | 1.122–1.123 בקם / שדי / דבקי שם; 1.134 the 86 fan | 363–371 |
| 12 | שלש ההתחלות, והשם והמקום | 1.157 letters, combination, vowels; 1.160 מקום, שכינה squared | 387–392 |
| 13 | ההזכרה: ההכנה והנשימה | 1.167–1.169 | 398–401 |
| 14 | ההזכרה: הניגון והראש | 1.170 the head's movement; the first six names voweled; 1.180 = 42 | 402–404 |
| 15 | מימינו אש דת למו | 1.203 and every reading of the verse's thirteen letters in it | 422–423 |

The "amazing" pages chosen: the chain of the Names (3), the 216 letters becoming אנכי and בצלם (7), the 54
names out of the corners with their symmetry (8), Elijah inside the Name (10), the fathers' letters becoming
דבקי שם (11), the head moving with the vowels (14), and fifteen readings of one verse (15).

Left out for room: the limbs and the seals (figures `limbs`, `seals` exist in `scripts/kitzur-figures.py`,
unused).

## Student read (Hebrew), and what was changed

- A quotation on שלש סעודות needed context the page does not give: replaced by 1.243 (not to use the Name).
- The symmetry of the 54: "192" stood unexplained; the reckoning now shows (216 − 24) ÷ 4 = 48.
- 1.160 was cut before the words the squares figure shows; extended to "והנה י' בחשבון מרובע שכינה עם כל
  המספר אשר לפניו".
- 1.203: the cryptic opening cut; the quotation starts at "והסוד מימינ"ו".
- The voweled names: a caption saying what the arrow is.
- Left: השכל הפועל (1.24, 1.31) is not glossed: there is no lexicon entry for it and nothing goes in from
  memory; the edition (p. 330) explains it.

## English

`chayei-haolam-haba-en.md` (`base:` the Hebrew): the same pages, figures, addresses and reckonings (the build
refuses any difference of skeleton), translated faithfully under `prompts/render-english.md`'s terms. The
Names, the words that are reckoned and the vowel names stay in Hebrew letters, each followed by its English in
parentheses where it has a meaning. Hebrew runs inside English are isolated (`<bdi>`, and U+200E in the
figures' labels), so every line reads in its order; checked by the character order in the PDF.

## Build and check

```bash
python scripts/build-kitzur.py discourses/009-chochmat-hatzeruf/kitzur/chayei-haolam-haba.md --png
```

```bash
python scripts/build-kitzur.py discourses/009-chochmat-hatzeruf/kitzur/chayei-haolam-haba-en.md --png
```

```bash
python scripts/proof-pdf.py output/kitzur/009-chayei-haolam-haba.pdf
```

```bash
python scripts/proof-pdf.py output/kitzur/009-chayei-haolam-haba-en.pdf
```

2026-12-14: both 16 pages, every quotation found and every reckoning holding; proof 0 errors, 0 warnings
(profiles `kitzur`, `kitzur-latin`); every spread looked at.
