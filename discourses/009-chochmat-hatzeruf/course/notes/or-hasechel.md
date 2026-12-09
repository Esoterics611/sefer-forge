# אור השכל, part ח': the recitation of the Name (read whole 2026-12-09)

Both copies were read whole: the typed copy, `or-hasechel` section 9 (9.1-9.61, no vowel points at
all), and Gross's OCR, `or-hasechel-gross` L3316-L3822. Where they differ, Gross's page images were
read (archive.org leaves n97-n111, leaf = page + 5). The checks are in `scripts/method-checks.py`
(`or_hasechel_hazkara`); the tables and the wheel are registered in `sources/figures.yaml`
(`or-hasechel-hazkara`).

## The shape of the part

The part's heading (or-hasechel section 9, Gross L3316): "החלק הח' סימני אותיותיו ה'ו'ה' חלקיו שלשה
וענייניו שלשה והתיבה ז'כ'ר'". It has three sections, and their signs spell the part's word:

| Section | Heading | Typed | Gross |
|---|---|---|---|
| ה' א' ז' | "כולל הזכרת השם בניקודיו" (Gross; typed "כולל הזכרת השם") | 9.1-9.36 | L3320-L3426 |
| ו' ב' כ' | "כולל סתרי הנקוד" | 9.37-9.52 | L3427-L3671 |
| ה' ג' ר' | "כולל שיתוף האות עם הנקוד" | 9.53-9.61 | L3672-L3830 |

The letters of the sections (ה ו ה) are the part's letters, and their signs (ז כ ר) its word, זכר:
the part on the remembrance (הזכרה) is signed "זכר". The typed copy signs the second section
"סימן ב'" (9.37); Gross's "סימן כ'" (L3427) is the one that spells the word.

## What it teaches

1. **The Name is said with its letters fixed and its vowels moving.** "אמתת השם הוא בצירוף הראשון
   הנמצא בתורה, ואין בו שנוי כי אם בנקוד לבד וסודו י' שמות שלמים נזכרים בשתי צורות, ובכולן האות
   הראשון עומד ומתגלגל בנקודן" (9.2). The first ה keeps its חולם ("אינו זז ממקומו כלל"), the ו takes
   קמץ once and סגול once, "והרמז הוה על הוה", male and female (9.3). The close (9.61) says how:
   "י' מתגלגל בניקודים אבל הו"ה עומדים". So the ten names are the י through the five root vowels
   (חקצח"ש, 9.52) × the two forms of the ו: 5 × 2 = 10. *Computed.* The names as pointed are in
   neither copy; Gross prints the wheel they were set in, "השם העגול המעושר" (9.60, p. קו), with
   every cell empty: three circles, ten spokes through the outer two rings, a star of ten points
   within (`sources/abulafia/gross/figures/or-hasechel-ten-names-wheel.png`).
2. **The counts** (9.3): "ה' אותיות מתגלגלות בצירוף ק"כ פעמים" (5! = 120), "גם ה' הנקודים משונים
   זה מזה עולה לחשבון ו' מאות" (5 × 120 = 600), "ואם תגלגלם ה' נקודות עם ה' אותיות ... יעלה לחשבון
   גדול מאד". *Computed.*
3. **The first rolling of the Name is not the Name itself but א with each of its letters** (9.4):
   "אין גלגולה הראשון הנקרא גלגול השם כי אם הזכרת א', עם כל אות ואות מהשם פנים ואחור". Four tables,
   א with י, ה, ו, ה (9.5-9.28), each five rows of five straight pairs (אי) and five reversed (יא):
   200 pairs, 400 letters. *Computed against the typed copy's letters.* The order (Gross L3430, p. צו,
   read on the page): first the א at the head of every word, "אחר כן חשוב ותתחיל מן י"א ותוליך י'
   בראש כל תיבה עד תשלום טור י"ה", and so the tables of ה, ו and ה.
4. **Why א.** It is "אות הייחוד" (9.29), and at the practice: "כשתתחיל להזכיר אות א' באיזה נקוד
   שתזכירהו, מפני שהוא מורה על סוד הייחוד" (9.59). It is not of the Name, nor of the half-Name, "כדי
   שלא יהיה הסוד נגלה לעם" (9.29). **This is the source of סולם העליה 10.15**, which has the same
   sentence ("אלה הד' הזכרות הכלליות ... משותפות בשם המיוחד הנז' עם אות הא' ... והוא המורה על סוד
   היחוד ... כדי שלא יהיה הסוד נגלה לעם") and adds that the same can be done on the half-Names, "י"ה
   ה"י או ו"ה ה"ו"; there the four forms are of אדנ"י.
5. **The vowels: five, in the order חקצח"ש, and 25.** "והנה כל הנקוד השרשיי הוא חקצחש, והם כוללים ח'
   נקודים" (9.52): חולם 1 dot, קמץ 1 (and its line: "ויש לחמישי שהוא קו נקודה"), צירי 2, חירק 1,
   שורק 3 ("צייר השורק בג' נקודות למטה", 9.50): 8. *Computed.* "והנקוד עולה כ"ה, חשוב ה' פעמים ה'"
   (9.39): the vowel of the א with the vowel of the letter, the 25 straight pairs of each table.
   Gross p. צו prints the samples in this order: א with the five, and "כזו יֹ יָ יֵ יִ יֻ" (read on the
   page; the שורק drawn as three dots).
6. **Why חולם first** (9.39, Gross L3464, p. צו, read on the page 2026-12-09), all *computed*:
   - חלם 78 = "החכמ"ה";
   - the three mothers, 300 = ש = "רו"ח אלהי"ם": with חלם, "ועמו נשלם חשמ"ל", 300 + 78 = 378;
   - and again "והנה חמשה והנקוד עולה כ"ה ... חברם הרי שע"ח": the word חמשה 353 + 25 = 378 = חשמל;
   - "ועוד ח"ת למ"ד מ"ם הרי מדת"ם חל"ם, והנוסף תפ"ד והכל החכמ"ה דע"ת י' ראשונ"ה": the names of ח ל מ
     add ת, מד, ם, 484 = תפ"ד = דעת (474) + י; and the whole, 78 + 484 = 562 = ראשונה.
   The typed copy's "והנוסף הפ"ה חס"ד" does not give the reckoning; Gross's does.
7. **The line, the square and the cube** (9.45-9.50). 1-10, their squares, their cubes: "הקו יורה על
   ארך ... והשטח ... רוחב ... והגוף ... עמק". The rows (9.47-9.49) are right; the sums: "הכ"ל" 55,
   "שכינ"ה" 385, "ב"א כ"ה שהם ג"א וכ"ה" 3025. *Computed.* Then the signs: "לכ"ה" (55), the second,
   "גכ"ה" (3 thousand and 25, 28 with the thousands as units), and the total of all three, named three
   times: "לח"ת", "לדר דר", "המשי"ח כה"ן", 438. See finding (d).
8. **The practice** (9.58-9.59, Gross L3750, p. קה):
   - Prepare: "קשט עצמך והתבודד במקום מיוחד, שלא ישמע קולך לזולתך, וטהר לבך ונפשך מכל מחשבות העולם
     הזה"; think that the soul is parting from the body; dress in clean white, a tallit, tefillin,
     face east, "שמשם האור יוצא לעולם".
   - Each letter one breath, unbroken, as long as the breath lasts, sung "באימה ביראה ובפחד, עם
     שיתוף שמחת הנפש".
   - The head follows the vowel, "ולך חמש קצוות להניע בם ראשך": חולם up from the middle of the east,
     then bow to the ground once; חירק down, "ומושך כח העליון להדביקו בך"; שורק straight ahead; צרי
     "מהשמאל אל הימין"; קמץ "מהימין אל השמאל".
   - The rests grow by level: between the א and its letter, one breath; between one pair and the
     next, up to two; at the end of a row, up to five; between the table of י and the table of ה, up
     to 25 ("ובלבד שלא תפסיק בינתיים לא בדבור ולא במחשבה"); between the other tables, fewer than 25.
     1, 2, 5, 25. A mistake in a row: back to the head of the row.
   - What comes (Gross only, see finding b): a form, bow before it; a voice, answer "דבר אדוני כי
     שומע עבדך" and listen; a fear too great, bow at once; nothing seen or heard, leave it for the
     week. Once a week, "כדמות רצוא ושוב שעל דבר זה נכרת ברית".
   - Who should not: "אם תרגיש בך ששכלך חלוש בחכמה או בקבלה או רעיונך חזקים בהבלי הזמן, אל תזכיר את
     השם פן תוסיף לחטוא".
9. **The ten names after the tables** (9.60-9.61): "סוד ה' העגול המעושר, שאם תרצה להתחיל בו לפי
   הצורות הנזכרות הרשות בידך"; the breaths "שוות לראשונה ... וכלל השם שוה לטור".

## Findings

- **(a) The head directions for קמץ and צירי are the opposite of חיי העולם הבא.** Here (9.59, both
  copies): צרי "מהשמאל אל הימין", קמץ "מהימין אל השמאל". There (1.178): קמץ "והנע ראשך מהשמאל אל
  הימין", צרי "ונענע ראשך מהימין אל השמאל, היפך מן הקמץ". Each work agrees with itself in both its
  copies. Not settled; the course teaches חיי העולם הבא's and states this one.
- **(b) The typed copy lost lines of 9.59.** After the head movements it has only pieces ("שלא תוכל
  לסבלו ואפילו ההזכרה תשמע הדבר בכל אותו ..."); Gross has the whole passage on the form, the voice,
  the fear and the week (L3750, p. קה, read on the page).
- **(c) The vowels of the four tables: lost here, printed in סולם העליה.** The typed copy prints the
  letters only; Gross's p. צב is blank where they stood. סולם העליה פרק ט', which copies 9.4 and 9.29
  nearly word for word, prints the same four tables pointed (10.12-10.13; read 2026-12-09, in the
  student read of chapter 28): row r is א in the r-th vowel (חקצח"ש), the other letter runs the five
  from that vowel on, around; the back half puts the other letter first in the row's vowel. Stripped of
  points they are letter for letter 9.5-9.28. 298 of the 300 pairs of the Sulam's six vowel tables are
  as that rule gives them; two cells of the א-ו table print י for ו (registered, to see on the page).
  `method-checks.py sulam_vowel_tables`, figure `sulam-vowel-tables`. The first draft of chapter 28 had
  reconstructed the tables from the rules with the vowels in a fixed order (not around) and the back
  half as the face pairs turned over; corrected the same day. Whether the Sulam's tables are the ones
  אור השכל lost or the Sulam's own, built by its rule, the copies cannot say.
- **(d) The sign of the squares: שלכ"ה or שלנ"ה.** Gross (p. ק, read on the page) has "והשניים
  שלכ"ה" (355); the typed copy "שלנ"ה" (385). שלנ"ה equals the sum the text has just named, שכינ"ה;
  with שלכ"ה the three signs make the total the text names three times, 438 (55 + 355 + 28), with
  שלנ"ה 468. One place of the text is off by 30 in either copy; a manuscript would decide.
- **(e) 9.32 is not understood**: "סוד ההזכרה בכלל האותיות מספרו עולה השמות א"ש, ולו ד' אלפין הרי
  רא"ש" (Gross: "השמות אשר לו ד' אלפי"ן הרי רא"ש").
- **(f) 9.39: Gross's "תפ"ד" is right** and the typed copy's "הפ"ה חס"ד" is not (item 6).

## Not yet understood
- Finding (e); which reading of (d) is the author's; the vowels of the four tables (c).
- What a "טור" is in the rests (a row of five pairs, or the straight and reversed together), so the
  total of breaths of a whole recitation is not computed.
- How the ten names sit in the wheel of p. קו (twenty cells in the two rings, ten names).
