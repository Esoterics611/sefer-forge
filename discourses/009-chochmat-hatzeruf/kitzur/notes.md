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

# השם המפורש ופירושיו: the four Names of the cover (2026-12-24)

Ronnie: "redo the 16 page booklet to use the information in your texts and knowledge to explain the names of 4, 12, 42,
72 as they are on the front page - the entire booklet should be on the" [Names]. Source `arbaah-shemot.md`, Hebrew,
16 pages; the earlier booklet (`chayei-haolam-haba.md`, `-en.md`) stays as it was, and builds the same.
Published 2026-12-24 at his word, in place of the older Hebrew booklet on the site. English: stopped at his word.

The order is the picture's, from the centre outward and back to it. חיי העולם הבא is quoted in Gross's text
(`nusach:`), as in the volume, and `@ed` points to the volume's pages.

| page | heading | rests on |
|---|---|---|
| 2 | השורש ופירושיו | 1.19; סולם העליה 10.21; אמרי שפר 10.509 |
| 3 | ד': מה אומרות ארבע אותיות | 1.32, 1.164, 1.118, 1.120; שערי אורה, First Gate, Tenth Sefirah.13 |
| 4 | ד': השם ומקומו | 1.160, 1.148; חיי הנפש L10346 |
| 5 | י"ב: כל סדר | 1.32; סתרי תורה L92856; פרדס 21.9.4. Computed: round the ring the first letters are the Name three times |
| 6 | י"ב: הזמן והמקום | פרדס 21.16.1, 21.16.9, 21.7.1-2, 21.6.1; 1.213 |
| 7 | י"ב: הברכה | הבהיר in פרדס 21.9.2; שבע נתיבות התורה 1.158; אור השכל 7.27; אוצר עדן הגנוז 31.4. Computed: 15, 20, 25 letters; 3, 5, 7 words |
| 8 | מ"ב: האותיות הראשונות | 1.33; פרדס 21.12.5; Gross p. יא |
| 9 | מ"ב: שלש ידות | פרדס 21.12.5-6; 1.180 |
| 10 | מ"ב: מה יש בו, ולמי | פרדס 21.12.4; 1.19; 1.148; גן נעול 1.222 |
| 11 | ע"ב: שלשה פסוקים | 1.34, 1.107, 1.101 |
| 12 | ע"ב: למה האמצעי הפוך | פרדס 21.5.4 (the זהר there), 21.9.4; שערי אורה, Fifth Gate, Sixth Sefirah.170 |
| 13 | ע"ב: שנים עשר פעמים ששה | הבהיר in פרדס 21.6.1; 1.169, 1.172 |
| 14 | ע"ב: איך השם נאמר | 1.162, 1.169, 1.170 |
| 15 | ד': הכל הולך אל מקום אחד | 1.165; אוצר עדן הגנוז 29.13; אור השכל 7.27; 1.243 |

Two lines of the editor's own (2, 4) were taken out the same day at Ronnie's word ("do it") and sources put in their place; the lettering
of page 14 enlarged (`headbig`). The split of the six orders beginning with ה between תמוז and טבת follows the rows of
Gross p. יא; פרדס gives only the letter of each season. How the 42 letters of the verse become the letters of the Name no
source in the library says letter by letter; page 8 says so.

Student read, 2026-12-24 (by the writer): page 13 seemed to say twelve breaths for 72 names, against page 14's eighteen for
six; it now says the equality is of number. "נקודות" opened as תנועות (9). The four boundary names that overlapped on the
house, moved (6).

## 2026-12-31: in English, and corrected

Ronnie: "publish an English translation of the Hebrew booklet to the website". `arbaah-shemot-en.md` (`base:` the Hebrew), the figures labelled in English, letters always right to left. Read by one who did not write it (`arbaah-shemot-en.critic.md`, 35 findings, all entered).
Changed in the Hebrew too: page 8 said the way from the verse to the Name of 42 is not given; פרדס רימונים 21.13.2 gives it letter by letter, and the page now does. And three lines of the editor that no source says (pages 3, 4, 8), and the order of the pupils and the handing over (page 10).
