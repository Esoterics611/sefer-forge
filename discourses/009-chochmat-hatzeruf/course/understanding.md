# What is understood of Abulafia (discourse 009, the course)

Ronnie, 2026-12-07: "First you must understand Abulafia and remember your understanding, so this
is key; without it anything else is going in circles." This file is that memory. Read it at the
start of every session on the course; add to it at the end. Every statement rests on words at an
address (`python scripts/source-lookup.py <work> <address>`). **Understood** means read in the
text and, where it can be, computed and checked; **not yet** is said plainly.

## 1. What the wisdom is for, in his words
- **Combination is the beginning of prophecy, not prophecy.** "כן אי אפשר לדעת דבר מדרך זו עד
  שילמוד התלמיד חכמת הצירוף. ואמנם אין חכמת הצירוף נבואה ... אבל היא התחלת הכנסת הנבואה. ואחר זו
  הידיעה יעלה העולה מדרגא אל המדרגא" (`mafteach-hatochachot L49643`; Gross OCR, to check on the
  scan). Like learning letters before reading: a skill learned in order, rung by rung.
- **חיי העולם הבא is written for prophecy.** Its opening poem: "שלח יד ברואה. להשיג נבואה"
  (`chayei-haolam-haba 1.6`); its title, "פירוש השם המפורש ושמו חיי העולם הבא" (1.18).

## 2. How he reads ספר יצירה's verbs (the ground of his method)
- **One way is explained there, combination; the others follow from it.** "דע כי בספר יצירה לא
  מצאנו כי אם דרך אחת מבואר והוא הצירוף ... חקקן הורה על התחלת הכתיבה ... חצבן הורה על נתינת צורה
  בחומר ... וכל מי שקבל הצורה הראשונה הזאת שהיא צורת הצירוף קל עליו לקבל השאר כלן"
  (`or-hasechel 8.17`). Understood: combination is the first form; the rest are easy once it is held.
- **שקלן, המירן, צרפן are three operations, and weight measures equality, deficit and excess.**
  "ועל זה אמר שקלן המירן צרפן, שהן שלש פעולות. והמשקל הוא יורה על הצווי [read: השווי?] בם, בסוד
  א"ד ב"ג שמשקלם שוה. ויורה על המגרעת בסוד א"ב כנגד ג"ד. ויורה על התוספת בסוד ג"ד שהוא כנגד א"ב"
  (`otzar-eden-haganuz-pdf 3.32`). Computed: א"ד = 1+4 = 5 = 2+3 = ב"ג (equal); א"ב = 3 against
  ג"ד = 7 (deficit), and ג"ד against א"ב (excess). The word printed הצווי is to be read on the page.
- **Combination makes all speech and all creation.** "וההתחלה השניה הנקראה גלגלה התורה ושמה
  אצלנו צירוף האותיות שמתוך הצירוף נמצא כל הדיבור מצורף וכל היצור מצורף" (`chayei-haolam-haba
  1.156`), the words of ספר יצירה ב:ה ("נמצא כל היצור וכל הדבור יוצא בשם אחד") taken as his
  "second beginning".

## 3. חיי העולם הבא: the Names (understood 2026-12-08; in full in `notes/chayei-haolam-haba-names.md`)
- **The book explains one Name.** "שם בן ע"ב ... הוא פירוש שם בן מ"ב אותיות. וגם שם בן מ"ב אותיות, הוא
  פירוש שם בן י"ב אותיות. וגם שם בן י"ב אותיות, הוא פירוש שם בן ד' אותיות, אשר הוא השורש והעיקר, ואלו
  כולם הם הפירושים עליו, להודיע סוד יחודו" (1.19). Every Name in it opens the four letters by one
  operation, and each is computed and checked (`python scripts/method-checks.py -v`):
  - **12**: every order of יהוה (Gross p. יא; 1.210 "צירופם י"ב ומספרים שי"ב ואותיותיהם מ"ח").
  - **42**: the Torah's first 42 letters, "מן ב' של בראשית עד ב' של בוהו" (1.33).
  - **72**: three verses woven, first straight, second reversed, third straight (1.34-1.35). It has
    216 letters = ירו, 21 kinds, no ג, and only צ and ט once (1.101, 1.164); ×5 = 1080 = אנכי, ×10 →
    162 = בצלם (1.101-1.102). It is written 9 × 8, with 24 houses of nine letters (1.96, 1.108).
  - **54**: the same 216 letters regrouped in fours from the grid's "four corners" (1.35-1.90). Every
    letter is used once. The grid's two mirrors give 48 orbits of four letters and 6 words from the
    middle row, 54 in all; 44 of the 54 take exactly such an orbit, and 10 are not yet explained.
  - **The seals**: the six orders of יהו on the six ends of space as his ספר יצירה gives them (front
    and back exchanged against the Gra's text). Opposite ends share the first letter. The inverted form
    swaps each axis. With ה added, they are the six orders of יהוה ending in ה.
  - **The twelve circles** (Gross pp. צ-צה): the twelve-word name read row by row, turned one word
    further in each circle, a 12 × 12 cyclic square; then the same pattern for אהיה (י → א, ו → י). One
    circle has 48 letters (כוכב, יובל, חיל) and the value 312 = חדש; all twelve have 144 words =
    מוחלין and 576 letters = תקע"ו.
  - **The 42**: every letter comes by exchange from the letter facing it in the verse, and פרדס רמונים gives it letter by letter
    (21.13.2: ב→א; ר→ט→ב; א→י→ג; ש→י; י→א→ת; ת→כ→צ: בראשית, אבגיתץ). (Corrected 2026-12-30: this line had said that no source gives it,
    from "ויש בזה קצת בלבול", 21.12.5, a sentence that goes on "כאשר נכתוב".) Also the place and the count, three hands of 14 = יד,
    and the same 42 at the Torah's end (21.12.6).
  - **The ten names of 72** (understood 2026-12-08; Gross pp. מב-נא, transcribed and checked): 1.100's
    "עשרה צירופים חמש כנגד חמש … וחמשה מהם מובנים". Two steps alternate. **The understood step** (1 →
    2, 3 → 4, 5 → 6, 7 → 8) takes each house, three names one under another (1.107: "והו … הזי … לאו …
    האלוה זיוו"), and makes its nine letters into three words that read ("האלוה זיוו כללי לי אדי וטלו לי
    אסו מעלה …"); no fixed order, the words decide. **The drawn step** (2 → 3, 4 → 5, 6 → 7) writes the
    understood name in three bands and weaves them as the 72 is woven from its verses (1.109), exactly.
    The ninth is the verses straight; the tenth is the ninth from the end ("מהמילה ומהירח לילה …"). The
    understood five open with 1.183's five circle-names; מפתח השמות's circles are these names, some
    words moved "להעלים הבנתו" (4.23).
- **Technique and understanding together.** "ובצרפך ... מה שבראש עם הסוף והסוף עם הראש ... ויתחיל בנחת
  וימהר עוד וירגיל עצמו ... כדי שיכיר מה שיבוא לו בגלגלי הצירוף" (1.92). The 54 are this exercise done
  on the 72: opposites joined, every letter once, and the result read as words ("מדתו ואחריו מהוה ואחריו
  המין", 1.35). The ten names show the two halves side by side: a rule that runs by itself (the weave)
  and a combining that must be understood (the houses made into words). This is a reading resting on
  the computing.
- **Saying it** (1.167-1.181): preparation; six names in eighteen breaths, a breath being one letter
  drawn out on its vowel (1.169-1.171); five vowels dividing the 21 letters, each letter the vowel of
  its own name (1.170; Gross p. ע); the head moving with the vowel, facing east: חולם up, קמץ left to
  right, צירי right to left, חיריק down, שורוק forward (1.171-1.180); twelve sets of six make the 72
  (1.172); the bands in order (1.170, 1.181).
- **Found while setting the whole book in part 3 of the Hebrew course** (2026-12-08, chapters
  `he/c07`-`c10`, every item computed):
  - **The body is a house** (1.187-1.195). Each of head, גויה and belly has three points, "פנים שהוא
    ראש הראש ואמצע שהוא תוך הראש ואחור שהוא סוף הראש" (1.190). The letters, in the order the
    paragraphs name the points, are ה א ל ו ה ז י ו ו: the first house of the second name, as 1.195
    says, "תשעה מלכי מדע שימצא משם האלו"ה זיו"ו". The copy has ו at תוך התוך (1.192), where the house
    needs ז (`name-figures.py limbs`).
  - **The seals in the copy**: its straight form (1.195, 1.199-1.201) matches neither ספר יצירה nor
    Gross, and its two ends of an axis do not open with one letter; its inverted form (1.204-1.209) is
    exactly Gross's inverted, whose inversion is Gross's straight. So the copy's straight form is a
    copyist's slip. 6 seals × 21 = 126 = עבדים, two forms 252 = רבים (1.197).
  - **All ten names have the 72's letters exactly**, each letter as often as in the 72 (so צ and ט once
    in every name, 1.164).
  - **1.218** is 108 letters, the six orders of יהו six times each: the seals of ch. 26 again.
  - **1.236** is the 42's letters, each as often as in the Name, read as words, with one ת more.
    **1.237**'s molad remainder אי"ב תשצ"ג is the letters of אבגית"ץ, the Name's first word, and ש
    ("כי השי"ן אשר נתוספה על מחזור כל חדש"); בי"ו תקצ"ה is שקוצי"ת, its last word, without ש and with
    ב, ה.
  - **The keys of 1.160-1.166**: מקום 186 is יהוה squared letter by letter (100 + 25 + 36 + 25);
    שכינה 385 is 1² + … + 10²; פח נסי 208 = 8 × 26 = יצחק = פינחס (1.140's "מהלך ח' שמות"); זי"ן מ"ם
    נו"ן 253 = נברא, and זמן + נברא = 350 = שמי; רי"ש יו"ד וא"ו 543 = אהיה אשר אהיה, and א"ך with
    final ך = 500 is 21 and 501; the three tenses written as triangles, 32 + 64 + 110 = 206 = כ"ו +
    פנים (1.165).
- **Found while building the website** (2026-12-08, `app/`, data by `scripts/build-course-app.py`,
  which fails if any item does not hold):
  - **Every reckoning gathered from the book holds**, 33 of them from 1.18 to 1.223, each side by its
    plain value (or as the book says: אנכי with א as a thousand, 1080 = 5 × 216 (1.101); יהוה squared
    letter by letter, 186 = מקום (1.160)). Among them ויסע = חכמה ובינה = מלאך האדמה = 146 (1.163):
    ויסע is the first word of the 72's first verse, "בשם ויסע שסודו חכמה ובינה"; קמץ = כדור =
    מקיף = מפיק = 230 (1.178); מלאכתו = כל מעשיו היו = 497 (1.222); כי טוב = כח יט = כי טח = 47
    (1.223).
  - **Every combination of the same letters holds**, 12 of them: גן עדן / עד נגן (1.31), סמר אלי הוה /
    מסר אליהו ה (1.105), בקם שדי / דבקי שם (1.123), משה אליהו / שם האלוהי (1.127), אצן / צאן (1.157),
    זמן מקום / זן ממקום (1.160), כי יד על כס יה / כי יעיד הסכל / כי ידע הכסיל (1.163), צרי / יצר
    (1.178), ים יבשה / יה מיבש (1.187), ויהי ערב / ויה יערב (1.220), יהי אור / הוא ריי (1.221),
    מלאכתו / אות מלך / תו מלאך (1.222).
- **Found while building the animation of the whole recitation** (2026-12-08, `app/hazkara.html`,
  data `hz` by `scripts/build-course-app.py`, which fails if any item does not hold):
  - **The two figures of the last way are in Gross**, though the typed copy has neither: p. עו
    (1.183, "וזהו הציור") is four circles of יהו"ה around a box ל"ב ע"ב; p. פה (1.194) is a table of
    the five ways' names of the parts: הראש התוך הסוף; ראשי תוכי סופי; ראשו תוכו סופו; ראשה תוכה
    סופה; קמא מציעא בתרא. It is the key to 1.193: in the first way the added letter (ה) comes before,
    in the other four after. The three in the holy tongue end in י, ו, ה, which is יה"ו, and the last
    is Aramaic, sealed with א; 1.195 asks "והבן למה נזכרו האחרונים בלשון ארמית". Both are registered
    in `sources/figures.yaml` (`chayei-haolam-haba-banners`, `-five-ways`). The Hebrew book's
    chapter c09 had called both lost and read the 1.194 figure as the body; corrected the same day.
  - **Gross 1.188 reads "ושוב עוד להזכיר ראש הסוף"** (line L18279, p. פב); the typed copy has "ראש
    תוך הסוף". At 1.192 Gross prints the sixth point's letter ז (p. פד; the OCR has "+"), where the
    typed copy has ו; the house האל והז יוו needs ז. Gross sets each point's letter large and bold,
    with a vowel. The order of the nine points is what the paragraphs name: 1 תוך הראש, 2 תוך הסוף, 3 ראש
    הסוף, 4 סוף הסוף, 5 ראש התוך, 6 תוך התוך, 7 סוף התוך, 8 ראש הראש, 9 סוף הראש.
  - **Each of the five circles has exactly the 72's letters**: the five understood names (2, 4, 6,
    8, 10 of the ten) each open with the house 1.183 names, are 72 words of three letters, and have
    the same letters as the 72. So each circle is 24 houses × 9 letters = 216, and the five are 1080
    (1.195).
  - **Readings, not stated in the text** (the animation shows them as such): the tenth name's houses
    taken as its words three by three in the order it is listed; and in ways 2-5 each point named by
    its position word (ראש, תוך, סוף) with that way's form of the part (e.g. "תוך קמא").
- **Not yet understood**: the order of letters within the 54 and the 10 that do not take an orbit;
  the tenth name's middle band; where מפתח השמות moves its hidden words; 4.24-4.25 (the 72 in fours,
  "על דמות מלת ברא שית"); the order of אהיה's circles ה-י; 747 and the other signs of 1.213 (all the
  circles' names are 144 × 26 = 3744, and 1.213 says they come to ארים ותמים, 747); why each seal goes
  with its direction; 1.160's ח"י from מקום in full (358) and אדני + שדי = 379 against 380; 1.161's
  צ"א בת קול; 1.182's 729; the order of the letters inside the rows of 1.232 and 1.234 (§6); the
  extra ת of 1.236; why ב, ה with בי"ו תקצ"ה; 1.268's "הוי"ה בגימ' חיי" (26 against 28).

## 4. ספר הצירוף (read whole and understood 2026-12-08; in full in `notes/sefer-hatzeruf.md`, taught in `chapters/tz-00` to `tz-05`)
Anonymous in the library, of Abulafia's school; Gross prints it with his works (`sefer-hatzeruf-pdf`).
Its plan (1.47-1.51): three ways, combination in five parts, reckoning in eleven, exchange in four. The
manuscript ends in the tenth part of the reckoning: "עד כאן מכתב היד וחבל על דאבדין" (16.3).
- **Way 1, combination: making words from letters.**
  - *The whole alphabet* (2.1-2.37): the 231 gates in 21 rows of 11 pairs. Row k pairs the places that
    add to k − 1 round 22, so each row is a reflection of the circle of 22; an even row joins its two
    letters on the axis (אל במ … כת), and את"בש, the row of the sum 21, is printed apart (2.5). Ordered,
    462 (2.36); the alphabet turned, the 22 rotations (2.22-2.27).
  - *The building* (3.2-3.24): n letters build n! houses, each count from the one before ("תראה מה
    שבנתה הקודמת לה", 3.3); a letter twice lessens it (3.4). Every list runs in the order of the wheel:
    each letter heads in turn, the rest following round the circle from it; so the last is the first
    reversed, read as male and female, פשוט and מורכב (3.14-3.15).
  - *The partial, the joined, the reckoned* (4-6): a stretch of the word's circle, going down and up
    (4.9-4.12); a letter carried from word to word, יהו with אחד's א gives אהוי (5.4); a word weighed
    against one of its number and exchanged, איק for אלף, צרוף for שלום (6.2-6.3): "כף מאזנים תלויה
    באור השכל".
- **Way 2, reckoning: making numbers from words.**
  - *The round reckoning* (7.2-7.76): the alphabet as a circle of numbers whose thousand is א again;
    the pairs of ten filled to every round number; every way of ten (45); every stretch's number,
    orders and built number; the three chariots, four pairs round a mover that is half their sum
    (הנ"ך), held in "ושמר נפש"ך מא"ד".
  - *Which way the circle runs* (read 2026-12-08, Ronnie asked): the order is what matters, not
    the side; the book turns the wheel both ways, "מתחיל בתיו ומשלים באלף וזהו סוד חוזר הגלגל פנים
    ואחור" (2.27, again 7.21). On the page, the one circle of letters it draws (the chariot of the
    units, Gross p. קטז) runs from the top to the left: א above, ב ג ד down the left, ט below, ו ז ח
    down the right. That is right to left as Hebrew is written, counterclockwise as a clock is read;
    every circle of the course is drawn so, and the book says so in its opening.
  - *The reckonings of a word* (8-16): plain, of the orders (× n!), of the letters' names, of the
    numbers' names, added (letters and words), preceding (prefix sums), squared, the small kind, letter
    by letter. Before all, the return: "שאם תגיע בחשבונו עד אלף שתסבבם חלילה ותחזירם לאחד" (8.2),
    which is the remainder by 999.
  - What they are for (9.2): combine first, then reckon the whole, "ובזה הדרך יתגלה לך כל סוד שיהיה
    סתום".
- **Checked:** every table recomputed (`method-checks.py`, five checks of ספר הצירוף); eleven slips of
  the print seen on the page and registered (`sources/figures.yaml`: `sefer-hatzeruf-orders`,
  `-partial`, `-round`, `-reckonings`).
- **Not yet understood:** 12.4, "שמע ישראל מורה כי יש שם ער"; why את"בש is printed apart; the order of
  5.5's rows headed יו (ח א ד ה); 4.7's example ובגדאה; how 7.73 reads
  each mover as one moving four; the group בד of the 120 in another order.

## 4a. סולם העליה (read whole 2026-12-08; in full in `notes/sulam-haaliyah.md`)
- **A ladder, and its aim is seclusion.** "והם ג"כ כמו סולם לעלות את המעלה ... באמצעות דרכי ההתבודדות
  והפרישות המבוארים בסוף המאמר ... אשר הם תכלית הכוונה" (sulam-haaliyah 1.1). Ten chapters and one of
  reckonings (1.2-1.13): counting (n!, n!/k!), the rules of fathers and offspring, the 462 gates as a
  square cut by its diagonal, division and joining, exchange, חקקן חצבן, skipping, the vowels and the
  head, seclusion, ten reckonings.
- **It sends to חיי העולם הבא for the Names** (11.10, 11.15), and agrees with it on the vowels: each
  letter's own vowel, "ניקוד השוה לאות" (10.3), the same five classes as 1.170 of חיי העולם הבא. So the
  order of study is סולם העליה, then ספר הצירוף, then חיי העולם הבא.
- **The order of the training** (11.10): skill in combination and skipping; a verse combined in
  seclusion for a month or so; questions in dream, then waking; only then permission to say a Name.
  "כי ידע שמי ... שמע מינה שידיעת השמות מציאותם ומהותם וכוונתם הוא העקר" (10.23).
- **Not yet understood**: the second order of 2.39-2.55 is described here from its tables, not from a
  rule the book states. (Why א is paired with each letter of the Name, 10.15: answered by its source,
  אור השכל 9.29, §4b.)

## 4b. אור השכל, part ח': the recitation of the Name (read whole 2026-12-09; in full in `notes/or-hasechel.md`)
- **The Name's letters stand and its vowels move.** "ואין בו שנוי כי אם בנקוד לבד וסודו י' שמות שלמים
  נזכרים בשתי צורות, ובכולן האות הראשון עומד ומתגלגל בנקודן" (or-hasechel 9.2); "י' מתגלגל בניקודים
  אבל הו"ה עומדים" (9.61). Ten names: the י through the five root vowels חקצח"ש (9.52) × the ו with קמץ
  or סגול (9.3), the first ה always חולם. Computed; the pointed names are in neither copy (Gross p. קו
  prints their wheel, "השם העגול המעושר", empty).
- **Before the Name, א with each of its letters.** "אין גלגולה הראשון הנקרא גלגול השם כי אם הזכרת א',
  עם כל אות ואות מהשם פנים ואחור" (9.4): four tables, א with י ה ו ה, five rows of five pairs straight
  and five reversed; the 25 straight pairs of a table are the 25 pairings of the five vowels ("והנקוד
  עולה כ"ה, חשוב ה' פעמים ה'", 9.39). The א because it is "אות הייחוד", not of the Name nor of its half,
  "כדי שלא יהיה הסוד נגלה לעם" (9.29). **סולם העליה 10.15 is this passage**, nearly word for word.
- **The practice** (9.58-9.59): seclusion, white garments, tallit and tefillin, facing east; a breath
  to a letter, sung; the head with the vowel ("ולך חמש קצוות להניע בם ראשך"); the rests growing by
  level, 1 (within a pair), 2 (between pairs), 5 (after a row), 25 (between the tables: 5 × 5). What
  may come, a form or a voice, and how to answer ("דבר אדוני כי שומע עבדך"), only in Gross's copy
  (L3750); the typed copy lost those lines.
- **It reckons its own choices**: חולם first because חלם 78 = החכמה, and with ש of the three mothers
  378 = חשמל; the names ח"ת למ"ד מ"ם add תפ"ד 484 = דעת י', and the whole is 562 = ראשונה (9.39, Gross
  p. צו; the typed copy's reading there does not reckon). The line, square and cube of 1-10 (9.45-9.50):
  הכל 55, שכינה 385, 3025. All computed and checked (`method-checks.py`, `or_hasechel_hazkara`).
- **Against חיי העולם הבא**: קמץ and צרי move the head the other way (9.59 צרי "מהשמאל אל הימין", קמץ
  "מהימין אל השמאל"; חיי העולם הבא 1.178 the reverse). Each agrees with itself in both copies.
- **Not yet understood**: 9.32 ("מספרו עולה השמות א"ש, ולו ד' אלפין הרי רא"ש"); the sign of the squares
  in 9.50, שלכ"ה (Gross, the total 438 holds) or שלנ"ה (typed, the sign equals its sum); the vowels of
  the four tables (lost in both copies); what a "טור" is in the rests; how the ten names sit in the
  wheel's twenty cells.

## 5. Who he is, in his words
- He was born in Saragossa of Aragon ("נולדתי בפרקוסטה של ארגון אשר במלכות ספרד", `otzar-eden-
  haganuz-pdf 31.20`); there he names his students, among them "ר' יוסף ג"ק תיל"א ... הצליח הצלחה
  מופלאה במה שלמד לפני והוסיף מכחו ומדעתו הרבה".

## 6. Found while explaining the three works (the edition, 2026-12-09 to 2026-12-11; `course/edition/`)
Each was computed (the edition's boxes, `method-checks.py`) and is printed in the edition where the
text stands; the notes of the student read are `notes/student-read-edition.md`.
- **סולם העליה.** Its practice is חיי העולם הבא's: the preparation, the head with the vowel and the
  letters sorted by their vowel (sulam 10, its chapter ט') are chayei 1.167-1.171 nearly word for
  word, and the seclusion (sulam 11, chapter י') is chayei 1.167 again. Its ten reckonings are ספר הצירוף's second way.
  The vowel pairs of 10.11-10.13 (300 cells against the rule): two cells of 10.13 differ, registered
  (`sulam-vowel-pairs`), the page still to be seen.
- **ספר הצירוף, the first way.** The tables of 2.23 and 2.25 are the same twenty-one rotations of the
  alphabet in reverse order: at 2.23 the piece moved to the end grows from the head (א, אב, אבג), at
  2.25 the piece moved to the head grows from the end (ת, שת, רשת). The 27 letters in nine rows of three
  are units, tens and hundreds: every number to 999 is one letter at most from each column (2.47,
  "בכלל תתקצ"ט"); גימ"ל 83 = "סוד אחד" (70 + 13). א, אב, אבגד = 1, 3, 10 (2.52): each letter the sum of
  what precedes it. Set in the order of the wheel, the houses of אבג stand against the six seals of
  יה"ו (sy 1.13; tz 3.7).
- **ספר הצירוף, the round reckoning and the reckonings (7-14).** "ד' יודין סודם יו"ד יו"ד" (7.34):
  two on each side, י"י = 20 and ה"א = 6, 26; the chariot 45 = מ"ה. Three chariots give א, מ, ת: "סוד
  הכל אמ"ת" (7.56), 441 = 21². "אאךאא שסודם בכב" (7.69): two א become ב, ך is כ, בכ"ב = 24, and read as a
  word, the 22 letters (7.70). "ונמצא א' מניע ד'" (7.73): ה is א and ד, one leading four, the four
  pairs. A letter exchanged for one of its group changes the number by a multiple of nine, so the weight
  mod 9 stays: "שקולים בכף היושר" (8.6). "אלף חת דלת" (10.5) = 111 + 408 + 434 = 953 =
  שמע ישראל 951 with its two words: the beginning testifies to the end. The last number's name (11.9):
  1217, and returned, 1 + 217 = 218 = ירח; ץ the last letter, "סוד הירח" (11.10). 11.14 repeats 7.76
  nearly word for word and adds the ט: "והט' כנגד יהיה". In the sums of קדמיי, from ט on, every sum ends in 5: "הה' אינה נעלמת לעולם" (13.2).
- **חיי העולם הבא.** The Name filled, יו"ד ה"א ו"ו ה"א, is 44 = דם, and אלהים 86 = דם לבי = דן לב = נבדל =
  מבדיל = בלי דם = לב + מוח (1.134); יקרד 314 = שדי, סח 68 = חכם, and פסח, מילה are the letters of
  פי המל סח (1.136); כ"ח פעל = יצחק = פח נסי = הויה בפעל = 208, and 180 × 28 = 5040 = 7! (1.140).
  1.180: ביד יהו"ה 42, and everything it is said to be is 42: אלוה, יחידי, בם, יזכה, לבי, די די די
  (3 × 14). 1.203 is one exercise: all its fourteen readings are orderings of the thirteen letters of
  מימינו אש דת למו. 1.226-1.234: the rows of single letters are no corruption; with the readings of
  1.226 and 1.228 they are exactly the seventy letters of "אנכי … לא יה" (45) and "שמע … אחד" (25), the
  Name of seventy of 1.134; the row of 1.230 is ר + הוצאתי + נו + יהו.
- **Not yet**: the order of the letters inside 1.232 and 1.234; the stray marks in ספר הצירוף 2.47,
  2.52 and 9.9 (to be read on the page); the two cells of sulam 10.13 on the page.

## 7. How Abulafia is read (2026-12-23, from חיי העולם הבא whole, in both copies, every number computed)
Ronnie: "we teach the reader how to read and learn Abulafia." He names the tools himself: "במשלים ובשיתוף שמות ובצירוף
אותיות בנוטריקון ובגימטריאות" (1.35); "צירוף האותיות וגילגולם וצירוף תיבותיהם והתהפכותם וחשבון גימטריאות ונוטריקון שלהם" (1.130).
And he gives over in three ways, "ברמזים ... בראשי פרקים ... מפורשים" (1.141): each paragraph is read by the way it is written in.
- **גרשיים on a word: it is counted or combined, not only said.** A sentence can run in both: its grammar says one
  thing, and the number of its words says that the things named are one.
- **וסודו, סודם, בגימ', עולה: an equal number, and the equality is the claim.** What follows interprets what came before.
- **ונסתרו, והנסתר, וסתרו: another phrase of that number** (1.127 בנשמה 397; 1.134 לב ומוח 86; 1.163 מלאך האדמה 146; 1.164 ראשו
  וידיו 543; 1.186 החכמה והירח 307). In 1.121 כסהו is 91, half of what precedes it.
- **העלמת: the letters hidden in the letters' names** (1.128): מ"ם שי"ן ה"א hide ם ין א, מאין; אליהו's hide 171, אדם ומלמדו.
- **מלא has two senses**, and he uses both in one line (1.134): the words "י"ה מלא" are 86, אלהים; the letters filled, יו"ד ה"א, are 26.
- **חבר, בצירוף, חלקם: the same letters in another order** (1.123 בקם שדי, דבקי שם; 1.217 את שמי הם).
- **A dense passage carries one number from its first phrase to its last.** Find it in the first phrase and the rest opens.
  All computed: 860 (1.140, 1.154, 1.203); 669 (1.128-1.129, eleven phrases); 629 and 454 (1.161); 385 and 390 (1.160); 818, 828,
  824, 678, 445 (1.172-1.176); 230 (1.178); 476 (1.183); 307, 558 (1.186); 359, 814 (1.187); 417 (1.189); 1006, 1037, 845, 141, 211, 603
  (1.195); 105, 25, 26 = 156 = 6 × 26 (1.202-1.203); 937, 430 (1.203); 744 (1.210); 484 (1.214); 453 (1.216); 796, 703 (1.217); 235
  (1.221, a table of two columns in Gross, p. צט); 497 (1.222-1.223); 837, 506, 361 (1.237); 1126, 685 (1.240); 552, 666 (1.243).
- **The reckoning is exact.** No unit is added for the word; final letters are plain unless he says so; a thousand returns as one
  (1.121; אותיות הקדש 1232 → 233 = עץ החיים, 1.31, 1.131; 144 × 26 = 3744 → 747 = ארים ותמים, 1.213). A sum off by one is a sign of a
  slip or of a word not yet read: 1.178's 229 is 230 in Gross's אדונ"י קט"ן; 1.160's 379 is 385, אדני ושדי with its ו.
- **Spelling decides**: קדש and קודש are both his, and only one of them holds in each place (1.161 הקודש 629, 1.131 הקדש 623).
- **He explains one place by another**: שר of 1.140 is taken up at 1.154 ("כמו שרמזתי בסוד שר").
- **So these are no longer open** (§3, §6): 1.124's 999 (the text's own words, מטטרו"ן שר הפנים, are 999); 1.131's נהר and רוח הקדש;
  1.140's שי"ן ר"ש; 1.160's ח"י (מקום filled is 358, שם חי), אדני ושדי, כ"ף פ"ה (185, הפנים); 1.161's צ"א בת קול; 1.178; 1.182 (Gross: "במספר
  אבו"א", 10, the ten names); 1.183's ל"ב ע"ב (104 = 4 × 26, דגלי חמדה); 1.202-1.203 נכה"ל; 1.213's 747 and שבע (372).
- **A row of single letters is a set, and the phrases beside it are its readings** (1.224-1.235): five groups, 16 + 14 + 12 + 14 + 14 = 70 letters
  of אנכי and שמע, and every phrase uses its group's letters exactly, in Gross's readings (שכינ"ה, וצורתנ"ו, מבל"י דע"ת). 1.236 with Gross's ג"ו is
  exactly the 42 letters. So §6's "not yet" on 1.232 and 1.234, and the ת of 1.236, are solved.
- **A sum can be the whole of what came before it**: 1.195 "ובכלל צור ישראל" is 216 × 27 = 5832 → 837; then each house's letters added one by one,
  135 קהל, 189 מחנה אלהים, 234 דרכי, 243 חק הכללים.
- **More chains**: 1.183, ten phrases of 476 (Gross p. עו); 1.202-1.203, 130 = 5 × 26 = סיני, סלם; 1.181, 1490 three times (Gross p. עה, without את).
- **1.218 is the six seals six times** (Gross p. צח), a table for each day of creation, each day beginning one seal later, as the circles do.
- **The ten names**: a name that יוצא is woven from the one before it read house by house, not row by row (72 of 72).
- **Still open**: 1.34's sign; why פרוזדור equals מלך וגבור (1.186); ב and ה in 1.237's בי"ו תקצ"ה; זטכס ספקש (1.260); 1.268's הוי"ה and חיי.

## What the outside readers of חיי העולם הבא settled (2026-12-30; `../chayei-haolam-haba/notes/critic-1.md` to `critic-3.md`)
- 187: the fire is the intention, not the act: "אבל אם תכוון לשם שמים בזה אל תירא". 243 says the same.
- ירו של ים is ירושלים; the missing י is the ten names (102). יה"י אור: ישר, הפוך, ישר, the order of the three verses (ספר החשק 3.4); אור = העולם כלו, 207.
- The body is planted in the soul, as the garden in Eden (31), not the soul in the body. בעד"ן is ע"ב and נ"ד (maf 2.130).
- יראה is 216, and הר יהוה three pairs, הר יה וה (101; st 13.4). מום and אלהים, 86 (103).
- The hinderer (139): not שכל, טבע ונפש themselves; "תמצא בכל שפע שט"ן". The holy spirit hinders the satan, and only tests the righteous (140). The ruler bears God's name and says "אנ"י נבר"א" (st 8.4).
- אנכי, הייתי, ואהיה are the Name's words of itself; הוה, והיה, ויהיה man's of it (164). ברת = הוא עשירי, 602; כז = היא ששית, 1026: together רוח הקודש, 629 (161).
- What turns nature is רוח י"ה, in the Creator and created in man (189). פרידיז"ו is paradiso, the garden of Eden (186; oeg 20.23).
- אגהזטכמספקש and בדוחילנעצרת are the alphabet, every other letter (260). אי"ב תשצ"ג and בי"ו תקצ"ה: what a month leaves over four weeks, what nineteen years leave (oeg 12.35, 13.51).
- Not settled: the lists at the end of each critic's file.
