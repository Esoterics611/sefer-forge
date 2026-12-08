# ספר הצירוף: what each part teaches, as it is computed

Ronnie, 2026-12-08: "go on with the open items, then ספר הצירוף. Remember you are writing for me a
detailed explained course on implementing everything in חיי העולם הבא and צירוף and סולם העליה. I
want you to understand and teach me these things."

The text is Gross's edition, read from the PDF (`sefer-hatzeruf-pdf`, cited by section.paragraph;
`python scripts/source-lookup.py sefer-hatzeruf-pdf 2.3`). The book is anonymous; Gross prints it
with Abulafia's works (`sources/sources.yaml`). Everything marked *computed* is checked by
`python scripts/method-checks.py -v` (the checks headed "ספר הצירוף"). A reading of mine is called a
reading.

## 0. The plan of the book (1.45-1.81)

The book is a ladder: "כל דרך ודרך מהם הקדמה מוכרחת למה שלאחריו וכן כל חלק וחלק הקדמה מוכרחת למה
שאחריו" (1.45); "ואל תדלג אחד ותקרא אחד כי זה כסלם שיש לו מדרגות" (2.56). Its parts, in its own
words:

**Gate 1**, three ways.

- **Way 1, צירוף, five parts** (1.57-1.61):
  1. יסודי, "צרוף כלל האלפא ביתא": the whole alphabet combined.
  2. הבניין, "צרוף האותיות ג' או ד'": building words of three or four letters.
  3. החלקים, "צירוף חלק המילה": combining part of a word.
  4. השתופי, "לשתף מילה זו עם מילה זו": joining word with word.
  5. המחשבי, "הנעשה בלב להוליד מילה על פי חכמת הצירוף או להעביר מילה כפי הצירוף המהופך": the
     combining done in the mind.
- **Way 2, חשבון, eleven parts** (1.62-1.68):
  1. עגול, the alphabet counted round the circle.
  2. הכרחי, א'ב'ג'.
  3. צירופי, "א'ב'ג' א'ג'ב' ב'ג'א'": the orders of the letters.
  4. שמיי, "אל"ף בי"ת גימ"ל": the letters' spelled names.
  5. מספריי, "אחד שנים שלשה": the number words.
  6. מוספיי, "להוסיף על חשבון האותיות והמלות": adding.
  7. הקדמיי, "מספר כל האותיות הקודמות לה": the sum of all the letters before.
  8. מרובע, "ההוספה בחשבון בכח האות".
  9. כללי, "לכלול חשבון המילה עם מעט האותיות".
  10. פרטי, "לחשוב קצת אותיות המילה ואחריה השאר".
  11. שכלי, "לבנות מלות כנגד מלות במדה אחת וקצב אחד".
- **Way 3, תמורה, four parts** (1.69-1.72): exchanging letters by the alphabet, by their
  companions, by the organs of speech, and "אות מאלפא ביתא זו ואות מהסמוכה לה". Lost with the
  manuscript ("עד כאן מכתב היד וחבל על דאבדין", 16.3).

**Gate 2** (1.74-1.80): the reckoning of the names of persons, and of the names of God. Not in the
edition.

## 1. Way 1, part 1: צירוף היסודי, the whole alphabet (section 2)

What it is: "הפוך האלפא ביתא בצרופה בכל צדדי צירוף שתוכל להצטרף והוא ראש לכל הצרופים" (2.2). It is
endless ("אין שכל בחומר בעולם שיוכל להגיע עד תכליתו"), so the book gives "ראשי פרקים" (2.2, 2.31)
and asks that each be kept "משומרת בין עיניך" for later (2.31).

- **The 231 gates** (2.2-2.6): "סוד רל"א שערים … וזו צורתן". *Computed*: 21 rows of 11 pairs.
  - **The rule of the rows.** Row k pairs the letters whose places in the alphabet add to k − 1
    (mod 22): row 1 אל בת גש דר …, row 2 אב גת דש …, row 12 אל בכ גי ….
  - **The rows are reflections of the 22-letter circle.** Set the letters round a circle: each row
    joins the letters across one axis. An odd sum is an axis between letters: 11 pairs. An even sum
    is an axis through two letters, which have no partner; the book pairs those two together to fill
    the row (אל במ גנ דס הע ופ זצ חק טר יש כת).
  - **את"בש completes the table.** The 22nd axis, sum 21, is את"בש, printed apart in 2.5 ("את בש
    גר דק הצ ופ | זע חס טנ ימ כל … וזהו רמז אלף עם כולן וכולן עם א'"). With it every pair of letters
    stands: 231 = 22 × 21 / 2, "אלף עם כולן וכולן עם אלף בית עם כולן וכולן עם בית" (2.6).
  - The figure for the course: the 22-gon and its 22 axes.
- **Every letter with every letter, in order** (2.36): אב אג … את, בג … בת בא, … *Computed*: 22 × 21 =
  462 ordered pairs, each once, then the doubles אא בב …. Each "שרת טעם היא" (2.37).
- **The alphabet turned** (2.22-2.27, 2.38-2.42): "צירוף הולך ומתמעט כגון פרי החג" and "הולך ועולה כנגד
  מעלין בקודש". *Computed* (2.25): 21 rows, the alphabet turned one letter further back in each, "וזהו
  סוד חוזר הגלגל פנים ואחור". In pairs: "אב גד הו … / בג דה וז … / גד הו זח …" (2.41), "וכל אלפא ביתא
  סובלת כ"ב אלפא ביתות וחוזרים חלילה לעולם" (2.42).
- **Three buildings: of one letter, of two, of three** (2.40-2.49):
  - "צירוף בן אות אחת … הנקרא צירוף האותיות", the first building.
  - "צירוף בן ב' אותיות … הנקרא צירוף המילות", the second ("וכל מלה אפילו תהיה בת כ"ב אותיות אינה
    נקראת אלא מלה אחת").
  - Three: "איק בכר גלש דמת הנך וסם זען חפף טצץ", the 27 letters with the finals in nines (2.47).
    *Computed*: the head איק = 111 = אלף; the last טצץ = 999 (תתקצ"ט, the finals counted 500-900, 2.17);
    with א it is 1000 = תת"ר = אלף, "שהם אלף כשם האלף".
- **Small reckonings it reads** (2.47-2.54), *computed*:
  - גימל = 83 = סוד אחד.
  - אבגד = 10 = י; spelled יוד it is 20 = כ; with the א, 21 = אך = אהיה.
  - אבגדה = 15 = יה ("כי ביה יי' צור עולמים").
- **How it is learned** (2.28-2.29): unlike the Talmud, where a received teaching helps even if not
  understood, here "אין יכולת לאדם למסור לו זולתי המפתחות ואם לא ידע דרך פתיחתם היאך יפתחם". The
  keys are given; the opening is the student's.

## 2. Way 1, part 2: צירוף הבניין, the orders of a word (section 3)

Checked: `method-checks.py` "the building of words" (figure `sefer-hatzeruf-orders`).

- **What a building is** (3.2-3.3). One letter is a foundation (יסוד) and builds nothing alone; two
  build a word, "אב יסוד ובניין … ולא יבנה ממנו רק שני בתים אב בא". Each order of a word's letters is
  a house (בית).
- **How many** (3.3-3.4), *computed*: 2, 6, 24, 120, תש"כ = 720, "ה' אלפים מ'" = 5040, "ובזה הדרך
  הולכים ומתגברים עד סוף האלפא ביתא".
  - The rule is the recursion n! = n × (n − 1)!: "תראה מה שבנתה הקודמת לה … ד' פעמים ו' הם כ"ד".
  - Its reason: each letter heads as many houses as the word without it builds: "כל חשבון שתסבול מלת
    בת ג' אותיות … כך תסבול כל אות ואות ממלת ד' אותיות". So in a word of 7 "חשבון הא' סובלת תש"כ",
    and 7 × 720 = 5040 (3.24).
  - A letter repeated lessens the count: "לא יעלה צירופן לזה החשבון ויגרע ממנו לפי רובן ולפי מעוטן"
    (3.4). יהוה's 24 orders are 12 words, each twice (3.8: "היה היה והוה והוה יהיה יהיה"). The full rule,
    n!/k!, is taught by סולם העליה פרק ב' (checked there).
  - "ובחזרת חלילה צרוף בן ז' אותיות בניינו מה" (3.3; "או אמור מ"ה בחזרת חלילה", 3.24). *Computed*:
    with the thousands turned back into units (as שערי צדק 8.1 does), 5040 is 5 + 40 = 45 = מה.
- **The tables, all written out**, *computed and checked*:
  - The 6 of אבג (3.6), the 24 of אבגד (3.9-3.10), the 120 of אבגדה (3.11, 20 rows of six), the 720 of
    אבגדהו (3.13, a running list).
  - Above each row of אבגד the book sets the same row in יהוה's letters (א=י, ב=ה, ג=ו, ד=ה): "שמו
    מעיד על ייחודו" (3.8). The 24 orders of יהוה are the 24 of אבגד read through that map.
  - **The order of the wheel.** Every list runs as שערי צדק writes the houses of אבג"ד (namelib
    `houses`). Each letter heads in turn; after the letter just set, the letters left follow in the
    order they stand round the word's circle. So אבגד: אבגד אבדג אגדב אגבד אדבג אדגב בגדא …
  - All 720 stand in the wheel's place, none twice and none missing.
  - The 120 hold one slip, seen on page עג (row 5): בגהאד printed twice, בגהדא not printed. It is
    registered, not corrected. One group (head בד) sets its last two words the other way.
- **First and last** (3.12-3.15). The wheel's last house is its first turned back: אבגדה … הדגבא,
  אבגדהו … והדגבא. The book reads this:
  - "גדה בתחילת הגלגל ו-הדג בסופו" (3.12).
  - "אבגדהו זכר והדגבא נקבה, אבגדהו למעלה והדגבא למטה" (3.14).
  - "אבגדהו פשוט … עוגה בלי הפוכה, והדגבא מורכב מהופך … עוגה הפוכה" (3.15).
  - The first is the straight order (פשוט, the male, above). The last is the same reversed (מורכב, the
    female, below).
  - Male and female go by rank, not by the thing: "כי יש דבר שהוא זכר כנגד ערך אחד … השפלה לעולם נקראת
    נקבה ושל מעלה הימנה זכר כנגדה" (3.15). The highest of creatures is still "מורכב" beside the Cause
    of all, which alone is simple (3.17-3.23).
- **Numbers read** (3.7, 3.24), *computed*:
  - אבג = 6.
  - אבגדהו = 21 = אהיה = יהו ("ומספרם כ"א כמניין אהיה … מספרו עולה יהו").
  - "חותם יהו שהוא חותם ו' צדדים": the six orders of אבג are "סוד יהו שבו נחתמו שש פינות" (3.7).
    This is the seal of ספר יצירה א:יג, the six orders of יהו. The checks hold it under "The six seals
    of יה"ו".

## 3. Way 1, part 3: צירוף החלקי, part of the word (section 4)

Checked: "the partial, the joined and the reckoned combination" (figure `sefer-hatzeruf-partial`).

- **Why** (4.4). When the whole word is not enough, or too heavy for its many letters, or has a letter
  twice, combine a part of it. "ואפשר כי מזה הצירוף יתבאר לו מה שירצה."
- **Three ways** (4.7):
  - Combine five letters, אבגדה (120), and set the sixth at the head of each: "ויוסיף ו' בראש כל צרוף
    וצרוף כגון ואבגדה ובגדאה וגדהאב ודהאבג והאבגד". Four of these examples are the turnings of אבגדה;
    the second, בגדאה, is an order but not the turning, seen so on page צג (noted, not registered).
  - Combine four (אבגד) and set the other two at either side.
  - Cut the word in two, אבג דהו, and combine one of them or both. "וכל זה בסדר אבגדהו … ואין לו דרך
    לנטות ימין ושמאל."
- **The heads of the way** (4.8), *computed*: the six turnings of the circle אבגדהו: אבגדהו בגדהוא
  גדהואב דהואבג הואבגד ואבגדה.
- **Going down and going up** (4.9):
  - Down: אבגדהו בגדהו גדהו דהו הו ו. Each part is combined as it bears, 720, 120, 24, 6, 2, "ותשאר
    הו' שאין לה בניין".
  - Up: א אב אבג … אבגדהו.
- **The two figures** (4.10, 4.12), *computed and seen on pages צד-צה*:
  - Each row holds the six stretches of one length on the circle. Each column is one turning cut down
    from its head.
  - Going down, the first column is אבגדהו בגדהו גדהו דהו הו and the second בגדהוא גדהוא דהוא הוא וא.
  - Going up, the same rows from the pairs to the six.
  - The figure going down has two slips of the print: הואב for הואבגד, and the row of pairs lacks הו
    וא. Both are registered. The figure going up is whole.
  - Neither figure has a row of one letter, for a letter alone has no building.
- **Why so many ways** (4.13-4.16). "ואם לא תשיג בזה תשיג בזה", and in the search itself "יתחדשו לו
  עניינים שהיו נעלמים ממנו". "כי הדרכים שאני זוכר אותם אינם תכלית הדרכים … ולצרף מעצמך צירופים הרבה כי
  זהו יסוד השכל וזהו מבין דבר מתוך דבר" (4.16). The order of study is from the easy to the hard, never
  the other way: "רגליהם רגל ישרה … שאין בהם לא כפיפות ולא עקימות" (4.4).

## 4. Way 1, part 4: צירוף השתופי, two words joined (section 5)

- **What it is** (5.2), "שתעתיק אות ממלה זו ותשימנה במילה אחרת". A letter is carried from one word into
  the other, and one from that into the first; or two words are joined into one. It is the partner of
  the partial: "כמו שהוא צרוף החלקי לחלוק מילה אחת לשתיים כך זה צרוף שתופי לשתף ב' מלות כאחת".
- **The example** (5.4-5.5), *computed*:
  - אבג דהו joined to אבגד or אבגדהו. Then יהו and אחד: "שאם תשתף א' של אחד עם אותיות יהו יבוא הכל אהוי
    שאלו האותיות יש להם עניין גדול".
  - The whole, יהואחד, "יעלה תש"כ". The table prints the first 48, those headed יה (in the wheel's
    order) and יו (all 24; its rows in the order ח א ד ה, not the wheel's א ח ד ה).
  - A part, יהוא, headed by י: יהוא יהאו יואה יוהא יאהו יאוה (the wheel's order).

## 5. Way 1, part 5: צירוף המחשבי, the combination made in the mind (section 6)

- **What it is** (6.2): "הנעשה בלב להוליד מילה על פי חכמת הצרוף או להעביר מילה". Weigh a word in the mind
  against another of its number, set the first aside, bring forth the second and combine it. It closes
  the parts of combination: "שזה הצרוף כולו שכלי לעולם … והוא תכלית כוונת הצרוף". "כף מאזנים תלויה
  באור השכל לא באור ההרגש".
- **Its examples**, *computed*:
  - איק = 111 = אלף, combined: אלף אפל לפא לאף פאל פלא (the wheel's order).
  - צרוף = 376 (שע"ו) = שלום: "עושה שלו"ם במרומיו שהשלום ע"י צרוף האותיות נעשה".
  - "חשמ"ל שסודה בצרו"ף או בשלו"ם": 378, צרוף or שלום with ב.
  - From many letters to few: אבגדהו (21) to יהו (21), "ותניח לצרף אבגדהו ותצרף יהו".
- **So the first way ends where the second begins.** The fifth part of combination is already
  reckoning; way 2, the reckoning, follows (sections 7-16).

## 6. Way 2, part 1: חשבון העגול, the round reckoning (section 7)

Checked: "the round reckoning" (figure `sefer-hatzeruf-round`; five slips of the print seen on pages
קו-קיב and registered).

- **What it is** (7.2). It is to the reckonings what the whole alphabet was to the combinations: "בנין
  אב לכל החשבונות … והוא המעיין שממנו נמשכים נחלי החשבון". The units are swallowed in the tens and the
  tens in the hundreds, and at the end the count returns to א: "ולפיכך אנו משימים לעולם אלף א' בחזרת
  חלילה".
- **The numbers by their heads** (7.3-7.4), *computed*. First 1 to 10. Then the tens of every hundred:
  10 … 100, 110 … 200, … 910 … 1000.
  - The round hundreds 500-900 are written by the finals (ך ם ן ף ץ); 510 is תקי.
  - The thousand is written א: "וזהו סוד שחוזר בגלגל לעולם בחלילה", "איכה ירדוף אחד אלף" (7.5).
- **סוד א"ט ב"ח** (7.6-7.7), *computed*. The pairs that make 10, אט בח גז דו הה, filled in the middle:
  - to 20 … 100: איט ביח גיז דיו היה, … אצט בצח;
  - then to 200 … 1000: אקצט, … אתתקצט.
  - Every row is one round number, and "לעולם תכלית זה החשבון חוזר לאלף שהוא א'" (7.8).
- **Every way of writing 10** (7.11-7.13), *computed*:
  - A head letter, then the one letter or two that complete it: אט אאח אבז … אחא, בח בזא … באז, …, טא.
  - 45 ways, and "ונשאר י'", the ten itself.
  - The same with a ten or hundred set after the א (7.14-7.15): איט איאח … איחא, … אתתקט … אתתקחא, the
    nine ways of 9 after each.
  - And the next level (7.16-7.17), אקיט … אתצט, "ושורתו" each.
  - "אלה הם אורחות חיים למעלה למשכיל … ומורה נפלאות לעניין צרוף שבעל פה."
  - **For the course:** these are the ordered compositions of a number into letters. Their count, and the
    rule of the list (the second letter runs up in the row of א, down in the rest), are computable.
- **Every two and three letters in a row** (7.18-7.20), *computed*. For each of אב, אבג, בג, בגד, … שת,
  שתא, the book gives:
  - "חשבונו", its number;
  - "וצירופו", its orders;
  - "וחשבון צרופו", the number times the orders.
  - Examples: אבג 6 → ל"ו; נסע 180 → תתר"ף; רשת 900 → "ה' אלפים ת'". The circle closes on שתא: "ועיין
    תכלית כל הצרוף והחשבון ותמצא ת"א … זולתי בחזרת חלילה לא"ב … תא"ב" (7.21).
  - **For the course:** the number of a word's whole building is its number times n!, since each
    letter stands in each place equally often.
- **The three chariots** (7.21-7.73), *computed*. The alphabet in three circles, each four pairs facing
  one another round a mover in the middle ("עין העגול … שהה' מניעה את כולם"):
  - The units: א"ט ב"ח ג"ז ד"ו round ה. Each pair is 10, so "ייהיי וכלל הכל מ"ה" (45).
  - The tens: י"צ כ"פ ל"ע מ"ס round נ. Each pair is 100, so "קקנקק שסודה ת"נ" (450).
  - The hundreds: ק"ץ ר"ף ש"ן ת"ם round ך (the finals as 500-900). Each pair is 1000, so "אאךאא", four
    thousands = ד with ך: "כ"ד".
  - The movers הנ"ך are "ה' חצי י' נ' חצי ק' ך' חצי אלף" (7.72). The three are "איק מרובע": ד' יודין,
    ד' קופין, ד' אלפים, and with the next א, "סוד הכל אמ"ת" (7.55-7.56).
  - The verse that holds them, "ושמר נפש"ך מא"ד" (דברים ד:ט): נפשך = 450 = ת"ן, מאד = 45 = מ"ה; their
    last letters ך ד are כ"ד, the third chariot.
  - **For the course:** this is the magic of the circle of 9 in three scales: pairs summing to 10 round
    the middle 5, as in the 3 × 3 square, whose rows, columns and diagonals all pass through 5.
- **א with ט is י** (7.76), and ה stays in the middle: י"ה. "שם אהיה הא' ראשית והה' אמצעית והי' בולעת
  הא' והט'".

## 7. Way 2, parts 2-10: the reckonings of a word (sections 8-16)

Checked: "the ten reckonings of a word" (figure `sefer-hatzeruf-reckonings`; three slips in the list
of squares seen on page קנא and registered). One word is a different number in each reckoning; the
book's examples, *computed*:

| Part | Name | What is counted | The book's examples |
|---|---|---|---|
| 2 (8) | חשבון הכרחי | the letters as they stand; past 1000 the thousands return to units | ששה 605; ששת 1000 → א; מסתתר 1100 → אק; בראשית 913 = "במצות עשה" |
| 3 (9) | חשבון צירופי | all the word's orders together: its number × n! | בר רב 404 = ד"ת; ברא × 6 = 1218 → רי"ט = "בעב"ד נאמ"ן"; בראש × 24 → פ"ד = ידע; בראשי × 120 → תרכ"א |
| 4 (10) | חשבון שמיי | the names of the letters (אלף בית גימל …) | בראשית 1809 → תת"י; יהוה by יוד הא ואו הא = מ"ה; אלף חת דלת 953 = שמע ישראל + 2 |
| 5 (11) | חשבון מספרי | the names of the numbers (אחד שנים שלשה …) | יהוה: 26 + 53 + 887 = 966 = "ש"ם מפור"ש"; תשע מאות → 218 = ירח |
| 6 (12) | חשבון מוספי | add the letters and the words | אבג 6 + 3 + 1 = 10; יהוה 26 + 4 + 2 = 32 = כבוד = ל"ב נתיבות; אלהים + 5 = מלאך |
| 7 (13) | חשבון הקדמיי | each letter with all before it (1, 3, 6, 10, 15 …) | חיים 291 = ארץ; אחד 47 = אהיה + יהוה; אהיה 86 = אלהים |
| 8 (14) | חשבון מרובע | each letter times itself | חיים 865; אהיה 151 = אדני + אלהים; יהוה 186 = מקום; אחד 81 = כסא |
| 9 (15) | the small kind | the number gathered into few letters | אבגדהו 21 = כ"א = אך; אברהם 248 = רמ"ח, "רח"ם תזכור" |
| 10 (16) | חשבון פרטי | the word letter by letter, the one that bears least first | הכק: ה as בג, דא with כק kept (בגכק, דאכק), then כ, then ק |

- **Before all, the rule of the wheel** (8.2): "שאם תגיע בחשבונו עד אלף שתסבבם חלילה ותחזירם לאחד".
  Every reckoning past 1000 turns the thousands back into units (namelib `thousands_to_units`).
- **The ranks** (8.3-8.5). "יש מן המחשבים שחושבים א' במקום י' או במקום ק'": each unit stands for its ten,
  hundred and thousand, "א' כנגד י"ק אלף … ט' כנגד צ"ץ". These are the nines איק בכר … טצץ, "כי כולם
  שקולים בכף היושר". This is the base of the exchanges that were to come in the third way.
- **What the parts are for** (9.2). Combine first, as the word bears (or by parts, section 4). Then take
  the number of the whole and do with it what is needed: "ובזה הדרך יתגלה לך כל סוד שיהיה סתום". Every
  word is a set of numbers, one for each reckoning, and each number leads to other words of that number.
- **The orders also read as words** (8.6). בראשית: "בראת יש", "ברית אש", "אב ירשת", "בא' תשרי".
  בהבראם: "באברהם". The book notes these belong to combination, not to reckoning.
- **Gross's parentheses.** The figures in parentheses in 9.6 and 9.9 (1218, 12072) are the editor's, not
  the book's.
- **Open:** 12.4, "שמע ישראל מורה כי יש שם ער כשתוסיף המלה והאותיות". Not yet found: with its 8 letters
  and 2 words, שמע ישראל is 961.
- **Where the manuscript ends** (16.3), "עד כאן מכתב היד וחבל על דאבדין". The eleventh part of the
  reckoning is lost, and so is the third way, the exchange (תמורה, four parts, 1.51).

## 8. The book as a whole: what is now understood

- **The two ways.** Combination makes words from letters. Reckoning makes numbers from words.
  - Way 1: the whole alphabet (the 231 pairs, the 22-gon); a word's orders (n!, the wheel); part of a
    word; two words joined; a word exchanged for one of equal number.
  - Way 2: the circle of numbers (א returns as 1000, the three chariots); then ten ways of turning one
    word into numbers.
  - The fifth part of combination is already reckoning; the third way, exchange, was to join them.
- **One order everywhere: the wheel.** Every list in the book runs in the order of the wheel, as in שערי
  צדק: each letter heads in turn, the rest following round the circle from it. The last order is the
  first reversed, and the book reads them as male and female, פשוט and מורכב.
- **One rule of number everywhere: the return.** Past 1000 the count returns to א ("בחזרת חלילה"), so
  that every reckoning lands back in the alphabet.
- **The purpose** (4.13-4.16, 6.2). The ways are tools of search: "ואם לא תשיג בזה תשיג בזה". The last
  of each way is done in the mind: "כף מאזנים תלויה באור השכל".
- **For the course:** each way is an algorithm with a program (namelib), a figure (the 22-gon, the wheel,
  the circle cut down, the three chariots) and an exercise: take a word, build it, reckon it ten ways,
  and find the words of those numbers.
