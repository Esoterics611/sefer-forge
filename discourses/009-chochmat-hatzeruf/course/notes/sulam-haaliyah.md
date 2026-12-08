# סולם העליה, read whole (2026-12-08)

R. Yehudah Albotini (the library's catalogue: exiled from Portugal, in Jerusalem from 1509), Gross's
edition with שערי צדק (`sulam-haaliyah`, cited by chapter.paragraph as the library numbers them: chapter
1 is the author's introduction, so the book's פרק א is 2, פרק יא is 12). Ronnie: "a handy
introduction"; in the Hebrew book it is part 1. Every statement below is at its address.

## What it is for, in its words
- "בענין דרכי הצירופים וגלגוליהם ... והם ג"כ כמו סולם לעלות את המעלה ... להביא ולהמשיך שפע ... לידי
  רוה"ק ולמדרגת הנבואה, באמצעות דרכי ההתבודדות והפרישות המבוארים בסוף המאמר ... אשר הם תכלית הכוונה"
  (1.1). The ways of combination are the ladder; seclusion at the end is the aim.
- For whom: "למתחילים ליכנס בפרד"ס החכמה כמוני היום" (1.1).
- It ends by sending the reader to חיי העולם הבא: "ומכאן ואילך שים לבך להזכיר ולדעת השמות הקדושים
  הכתובים בספר "חיי העולם הבא"" (11.15); "ואופן ידיעת קריאת השמות ... כתובים בספר חיי העולם הבא" (11.10).

## Its plan (1.2-1.13): ten chapters and a chapter of reckonings
| Book's chapter | Library | Subject |
|---|---|---|
| א | 2 | the necessary combination of different letters: n! (ספר יצירה 4.12), the tables to 6 letters, בראשית's 720 |
| ב | 3 | the same with letters repeated: n!/k!, each case worked |
| ג | 4 | the rules: fathers and offspring (אבות, תולדות), each father ends where the next begins reversed |
| ד | 5 | ספר יצירה ב:ד-ה, the 231 gates, 462 straight and reversed, drawn as a square cut by its diagonal |
| ה | 6 | division and joining: a letter written as letters of its number; joining many into one; gematria, notarikon |
| ו | 7 | exchange: other alphabets (את"בש ...), the letter before and after, אי"ק בכ"ר; the filling (מילוי) |
| ז | 8 | חקקן חצבן: hewing (division seen in vision), engraving (fixed in the soul) |
| ח | 9 | skipping and leaping: all the ways together, from word to word |
| ט | 10 | the vowels: five sounds, the head moving with each; אדני and the Name with א, two by two |
| י | 11 | seclusion and cleaving: preparation, equanimity, the act, asking, permission |
| יא | 12 | ten reckonings: round, necessary, of combination, of names, of number-names, added, preceding, general, particular, square |

## Chapter by chapter
- **א (2.1-2.58).** "אבן אחת ... לא תבנה דבר, ב' אותיות בונות ב' בתים ..." (2.2), the count built by
  "ערוך" each number on the one before. Tables for 2-5 letters (2.6-2.18), בראשית's 720 written out (2.19-2.37). "מה יעלה צירוף פסוק ... וכ"ש ... מכל התורה כולה ... שכולה תיבה א' ושם אחד משמותיו" (2.38).
  A second order, "היותר מובחר" (2.39), whose heads read the word downward and whose last letters
  read it upward: "נקרא פנים ואחור אבגד"ה מלמעלה למטה בראשי התיבות, ומלמטה למעלה בסופי התיבות" (2.58).
  *Computed*: the first order is the order of the wheel (as ספר הצירוף); in the second, for five letters,
  the head is fixed, then the last letter by rows going back round the circle, the middle in the
  wheel's order.
- **ב (3.1-3.29).** A doubled letter halves, three alike leave a third of the half, four a quarter of
  that (3.3-3.5); pairs halve again each (3.6). *Computed and checked* (`method-checks.py`, "Houses of a
  word with a letter repeated"): every count and every list, four slips registered.
- **ג (4.1-4.54).** The fathers: אבג's three, "אב"ג בג"א גא"ב שראשי אלו הג' תיבות אב"ג" (4.3); אבגד's four
  (4.4); each father builds (n−1)! houses; "שהתיבה שהשלמת בה צירוף אות אחת בההיא תיבה עצמה מהופכת תתחיל
  בראש צירוף האות השניה" (4.8). Offspring: a father divides into n−1 offspring by its second letter
  (4.13-4.19, בראשית). "תפוס זה בידך כי הוא המובחר והיותר קל" (4.22). Doubled letters by the same
  fathers (4.23-4.54).
- **ד (5.1-5.12).** "עשרים ושתים אותיות יסוד קבועות בגלגל ברל"א שערים וחזר הגלגל פנים ואחור" (5.2);
  231 straight = פנים, mercy; 231 reversed, from ת, = judgment; ענג / נגע (5.4). All from one Name,
  יהו"ה (5.5). The square of 462 cut by its diagonal, the right triangle the straight gates, the left the
  reversed, "ובשיטה ובשורה שמימין מאריך מקצר השמאל" (5.7). *Checked* (method-checks "The square of the 462
  gates"). The same square on every letter (5.11-5.12).
- **ה (6.1-6.90).** Division: units, tens, hundreds, thousands (6.1), each letter written every way as
  letters of its number, no letter more than three times (6.24-6.73; *checked*, "A letter divided into
  letters of equal number"). The count by rank: "אי"ק אינו בונה דבר, בכ"ר כל אות בונה בית אחת, גל"ש ... ב'
  ... טצ"ץ ... כ' (כ"א לפי שערי צדק) ... יק"א ... כ"ו (כ"ח לפי שערי צדק) ... רמז ... שם הוי"ה שעולה כ"ו"
  (6.84). The one and number (6.77-6.80): "האחד הוא עיקר החשבון והתחלתו ... וחוזר ומתהפך אליו כחזרת
  העגולה על התחלתה" (6.77). Joining, the reverse (6.86-6.88): א to י 55, כ to ת 1440 → אמת; נ"ה → כ"ל →
  "הכל אמת"; all 4995, the thousands returned: 999 (6.88). Gematria 86 = אלהים = הטבע = הכסא ... (6.89);
  notarikon, the letters as matter and the meaning as form (6.90).
- **ו (7.1-7.4).** Exchange in two ways: another alphabet (את"בש: בראשית → שגתבמא; יהוה → מצפ"ץ), or the
  letter before or after in the same one ("כי האותיות גלגל הם", 7.1); יהו"ה אלהינ"ו יהו"ה → כוז"ו במוכס"ז
  כוז"ו (7.2); אי"ק: ג"ל → ל"ש. "וזהו ענין אומרו בספר יצירה המירן" (7.2). The filling (7.3): יו"ד ה"א וא"ו
  ה"א; שי"ן דל"ת יו"ד → "תוליד דין"; full and lacking (7.4).
- **ז (8.1-8.10).** חציבה: "חילוק אות א' או אותיות רבות במראה הנבואה" (8.2), as division of ch. ה but in
  vision; the example: אשמ"ר → ישראל (8.3). חקיקה: "שקיעת האותיות הנחצבות בנפש" (8.5), two kinds,
  through the senses (forgotten) and the intellectual (never) (8.8).
- **ח (9.1-9.20).** Skipping and leaping, "תכלית ואחרית לכל הדרכים" (9.1): heads, middles and ends of
  words, filling, gematria, leaping from verse to verse (9.3-9.16, a worked chain on דילוג, צירוף, אהבה,
  החכמה ...). Practise in writing until "משוננים בפיו", then in thought alone, as the high priest did
  (9.20). The letters "הם הם המלאכים הנדמים אל הנביאים" (9.17).
- **ט (10.1-10.23).** Five vowels, "אֹ אַ אֵ אִ אֻ וסימנם נוֹטַרֵיִקֻן ... פִתוּחֵי חוֹתַם" (10.2); each letter's
  own vowel, "ניקוד השוה לאות" (10.3): יוד קוף holam; א ד ו ז כ ל ס ע צ ת kamatz; ב ה ח ט מ פ ר tzere; ש ג hirik;
  נ shuruk (the same five classes as חיי העולם הבא 1.170). The head: holam up (10.4), kamatz left to
  right then bow (10.5), tzere right to left (10.6), hirik down (10.7), shuruk front to back (10.8); the
  six ends (10.9). The table: two letters with the five vowels, each in five turnings, straight and
  reversed, 50 (10.10-10.13: "כ"ה ישרים וכ"ה הפוכים"): אד, ני (אדני), then א with י, ה, ו, ה (the Name).
  Breaths (10.17-10.19). The warning (10.21-10.23): not to use the Names; "כי ידע שמי ... ידיעת השמות ...
  הוא העקר".
- **י (11.1-11.16).** The preparations of the body, the qualities, השתוות (11.4: "תיקון הגוף ... מביאה
  לידי ... ההשתוות, וההשתוות מביאה לידי התבודדות ... רוח הקודש ... לנבואה"); the act (11.5-11.6:
  combining in writing quickly, then the image, then the Name with its vowel and the head); the oath not
  to depart (11.8); the order of training (11.10: combination and skipping, then a verse for a month, then
  questions in dream and waking, then permission); the letters are the angels (11.11).
- **יא (12.1-12.15).** Ten reckonings with examples: אב"ג = 6, in combination 36 (12.9), by names 606
  (12.10), by number-names 1048 → 49 (12.11), added 7, 9, 10 (12.12), preceding (12.13), general אבגד"ה →
  י"ה (12.13), particular (12.14), square (12.15). The same ways as ספר הצירוף part 2.

## How it stands to the other two
סולם העליה teaches the craft in order (counting, rules, gates, numbers, exchange, vision, leaping,
vowels, seclusion), and sends to חיי העולם הבא for the Names. ספר הצירוף is the same craft at length
(gates, building, parts, round reckoning, reckonings). חיי העולם הבא is the Names and their saying. So the
Hebrew book's order: סולם העליה (the ladder), ספר הצירוף (the craft in full), חיי העולם הבא (the Names).
