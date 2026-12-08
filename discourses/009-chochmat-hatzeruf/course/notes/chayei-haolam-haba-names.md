# The Names in חיי העולם הבא: what each is, how it is made, and why

Ronnie, 2026-12-08: "think and understand all the names from the text: what is he telling us by
breaking up the 72 names into 54, is it all a technique? Figure it out in your notes, and the same
for all the other names. The details are scattered throughout the work, so piece it together,
understand, explain, and make sure you got it right."

Every statement rests on words at an address (`python scripts/source-lookup.py <work> <address>`).
The typed copy is `chayei-haolam-haba` (cited by number, 1.35); Amnon Gross's edition is
`chayei-haolam-haba-gross` (cited by page, and by archive.org leaf where the figure was read from the
page image). Every number and figure below was recomputed and checked by
`python scripts/method-checks.py -v` (`knowledge/methods/CHECKS.md`), which also names what is still
**open**. A reading of mine is called a reading.

## 1. The answer in brief

**The whole book explains one Name, the four letters, through the larger ones.** The opening
says so in as many words: "שם בן ע"ב ... והוא פירוש שם בן מ"ב אותיות. וגם שם בן מ"ב אותיות, הוא פירוש
שם בן י"ב אותיות. וגם שם בן י"ב אותיות, הוא פירוש שם בן ד' אותיות, אשר הוא השורש והעיקר, ואלו כולם הם
הפירושים עליו, להודיע סוד יחודו יתברך" (1.19). The 72 explains the 42, the 42 explains the 12 and the
12 explains the 4. Each Name in the book opens the four letters by a different operation:

| Name | how it is made (computed) | where |
|---|---|---|
| 12 words | every order of יהוה, each once: 4!/2! = 12 | 1.32, 1.210; Gross p. יא |
| 42 letters | the first 42 letters of the Torah, from the ב of בראשית to the ב of ובהו | 1.33 |
| 72 names | three verses of 72 letters woven: first verse straight, second reversed, third straight | 1.34-1.35 |
| 54 names | the same 216 letters regrouped as 54 words of four, each taken from the 72's "four corners" | 1.35-1.90 |
| 6 seals | the six orders of יהו set on the six ends of space, straight and inverted (ספר יצירה) | 1.198-1.209 |
| 12 circles | the twelve orders of יהוה, then of אהיה: "שמות העצם השלמים" | 1.213-1.216 |
| 5 (and 5) circles | the 72 recombined five understood ways, five more received | 1.100, 1.183; מפתח השמות 4.19-4.26 |

**Is it all a technique? It is a technique whose results are read.** Abulafia says both things
in one breath. The combinations are to be practised: "ובצרפך ... מה שבראש עם הסוף והסוף עם הראש ראש
עם תוך והתוך עם ראש והסוף עם התוך ... יגלגל כל אות פנים ואחור בניגונים רבים ... ויתחיל בנחת וימהר עוד
וירגיל עצמו עד שיהיה בקי מאוד בחילופי הצירופים" (1.92); likewise 1.139, "יהפכם תחילה לפי המזדמן
וירגיל עצמו מאוד בהתהפכותם". And what comes out must be understood: "וצריך לו ג"כ שיהיה בקי מאוד בסתרי
תורה ובחכמתם כדי שיכיר מה שיבוא לו בגלגלי הצירוף" (1.92); "אבל צריך שיהיה המגלגל חכם ומבין מדעתו"
(1.35). The yield is stated too: "ומגלגוליו יוצאים מפלאות ... והיודע לגלגלו כשורה על כל הפנים רוח
הקודש לובשתו או שפע חכמה נשפע עליו להורות לשכלו אמיתות המציאות" (1.35).

**What the 54 tell us (my reading, resting on the computing in §3).** The 72 is the Name as three
verses, letters in threes (216 = 72 × 3). The 54 put the same 216 letters back into fours (216 = 54 ×
4), the shape of the four-letter Name, the root that all the others explain (1.19). Each four is
taken from opposite places of the written grid, head with end and top with bottom, which is the very
exercise 1.92 prescribes ("מה שבראש עם הסוף והסוף עם הראש"). And what comes up is read as language: he
names the first three as words, "שם המתחיל מדתו ואחריו מהוה ואחריו המין" (1.35), and many of the 54 are
words (המים, איים, מימי, הנהר, ישתה, הבאר, מרום, מצבא, החיה, אלהי, לדעה, אורי). So the 54 are a worked
example of the whole method on the greatest Name. It shows how to take the 72 apart, take every letter
once, join opposites, and recognise what is said in the result. Nothing in the 54 adds a letter or
leaves one out (§3).

**Some of it is hidden on purpose.** Of the circles that recombine the 72, מפתח השמות says: "עם היות
בהם מקצת בלתי מסודרים בכוונה" and "והרביעי ישר יורד עד טור ו' ומשם יפרד להעלים הבנתו עד בוא יומו"
(4.23). The computing confirms it: in the fourth and fifth circles some names are moved from the
place the rule gives them, and only those (§8).

## 2. The 72 (שם ע"ב)

- **Made from three verses.** "יוצא מן הפסוק ויסע ישר ומן פסוק ויבא הפוך ומן פסוק ויט ישר" (1.34);
  "ר"ת מן השמות הוא ישר מן ויסע. אמצע אמצע אותיות מהשמות הוא הפוך מן ויבא סופי תיבות ... ישר" (1.35).
  *Computed* (`namelib.weave`/`unweave`): the 72 names of מפתח השמות unwoven give three strings of 72
  letters, and woven back give the 72. The first verse can be read off the heads of the names:
  ויסעמלאכהאלהימההלכלפנימח… (the verses themselves are not in the library; this is their reading
  from the names).
- **216 letters, ירו.** "עולים כולם יחד רי"ו אותיות" (1.101). Five times 216 = 1080 = אנכי with א as
  a thousand ("ה' פעמים ... עולה הכל אנכי פי' אלף נכ"י", 1.101); ten times = 2160, its thousands
  counted as units 2 + 160 = 162 = בצלם ("יוד פעמים רי"ו סודם בצלם", 1.102). The ten are the ten
  combinations, "חמש כנגד חמש" (1.100), and the "ten arrangements" of 1.101 ("שהם עשר מערכות לשם יר"ו").
- **21 kinds of letter, no ג; only צ and ט once.** "אין בכל אותיותיו אות ג' אבל יש בו כ"א אותיות ...
  ב' האותיות לבד לא נכפלו והם צ"ט" (1.164). *Computed*: 21 kinds, no ג, and only ט and צ stand once.
- **Written in a grid.** Eight names to a row, nine rows, in three bands of three rows ("שמונה שמות
  בשורה אחת ... ויבדיל בין השלש שורות הראשונות לשלש שורות השניות", 1.108): a 9 × 8 grid of names, a
  9 × 24 grid of letters. The **house** is three names one under another in a column of a band, nine
  letters ("מט' אותיות הבית", 1.96); 24 houses. *Computed*: the 24 houses are those מפתח השמות 4.20
  prints.

## 3. The 54 (from the four corners)

- **The text.** "וממנו יוצא בד' זוויותיו שם המתחיל מדתו ואחריו מהוה ואחריו המין" (1.35), then 54
  lines, each a word of four with the name of the 72 each letter comes from: "מדתו יוצא מ' של מומ ד' של
  דמב ת' של כהת ו' של והו" (1.37-1.90; Gross pp. יב-טז).
- **Computed** (check "The 54 names from the four corners"):
  - Every one of the 216 letters of the 72 is taken once and once only: 54 × 4 = 216 = 72 × 3.
  - 38 of the 54 draw on four names standing at the corners of one rectangle about the centre of the
    9 × 8 grid (rows r and 8−r, columns c and 7−c). The first, מדתו, is drawn from the grid's own four
    corners: והו (first name), כהת (eighth), דמב (65th), מומ (72nd). The four names of a rectangle hold
    twelve letters, which make three words of the 54 (מדתו, מהוה, בכמו from the four corner names).
  - 5 draw on four names of the middle row, two and two about its centre.
  - **The count.** The grid has two mirrors (top to bottom, right to left). Under them every letter
    off the middle row has an orbit of four (192 / 4 = 48), and the middle row's 24 letters pair two by
    two (12 pairs, which make 6 words): 48 + 6 = 54. At the level of letters, 44 of the 54 take exactly
    such an orbit (38 rectangles, all 6 of the middle row). So the number 54 is the number the grid's
    symmetry gives, and most of the words follow it exactly.
  - **Open**: 11 draw on another figure (10 at the level of letters) (the two middle names of the rows pair rows other than r and
    8−r; two words pair columns c and c+4; זיוי takes two letters each from ייז and יחו). The order of
    the four letters within a word, and the order of the 54 in the list, are not yet found.
- **The copies.** Three slips of the typed copy are read right in Gross and fit the rule: איימ from
  אכא (typed ארא), וחיי from ייי (typed והו), אעלכ from לכב (typed אעלב from לכד). Both copies name רה"ם
  in החיה and חמרי where the 72 has רהע, seen on Gross p. טז (leaf n421); the letters taken, ה and ר,
  are in both (`sources/figures.yaml` chayei-haolam-haba-54).

## 4. The name of twelve words

- "שם בן י"ב אותיות זה רצה לומר י"ב תיבות. וזהו צירופו" (1.32): the figure is lost in the typed copy.
  Gross p. יא prints it: three columns of four, יהוה יההו יוהה / הוהי הויה ההיו / והיה וההי ויהה /
  היהו היוה ההוי (read from the page, figure chayei-haolam-haba-12).
- *Computed*: these are every order of the four letters, each once (4!/2! = 12): "אלו השמות התחייבו
  לפי צירופם מן השם המיוחד" (1.33). "צירופם י"ב ומספרים שי"ב ואותיותיהם מ"ח" (1.210): 12 × 26 = 312,
  48 letters.

## 5. The name of 42 letters

- "ויוצא מן פסוק ראשון שבתורה והוא מן ב' של בראשית עד ב' של בוהו" (1.33). *Computed*: from the ב of
  בראשית to the ב of ובהו is 42 letters exactly. The verse is quoted, regrouped, in פרדס רמונים 21.12.3
  from the תיקונים ("בראשית ברא אלה ימאת הש מימואת הארצוה ארצהית התהווב"), with the name
  "אבגיתץ קרע שטן נגדיכש בטרצתג חקבטנע יגלפזק שקוצית".
- Gross p. יא prints the 42 as seven rows of six large letters, each the head of a word in small type:
  "אנא בכח גדלת ימינך תתיר צרורה ..." (figure chayei-haolam-haba-42). The heads are the 42 letters
  פרדס רמונים gives.
- **Open**: how the 42 letters of the name come from the 42 of the verse. Abulafia says only "נודע
  מצירופו"; פרדס רמונים 21.12 discusses it (to read).

## 6. The six seals of יה"ו

- **The source.** ספר יצירה as Abulafia quotes it (Gross p. פז, leaf n492): "חמש חתם רום ופנה למעלה
  וחתמו ביה"ו, שש ... למטה ... ביו"ה, שבע ... מזרח ופנה לפניו ... בהו"י, שמנה ... מערב ופנה לאחריו ...
  בהי"ו, תשע ... דרום ופנה לימינו ... בוי"ה, עשר ... צפון ופנה לשמאלו ... בוה"י".
- *Computed* (figure chayei-haolam-haba-seals):
  - The six seals are the six orders of יהו.
  - The two ends of each axis begin with the same letter and swap the other two: י for up and down,
    ה for front and back, ו for right and left. Each axis is named by its first letter.
  - "צורת ההפך" puts each seal at the other end of its axis.
  - The six sum 6 × 21 = 126 = עבדים, and both forms 252 = רבים ("וסימן מספר אלה עבדי"ם ואלה עבדי"ם
    ושניהם רבי"ם", Gross p. פח).
  - With ה added to each ("צייר עתה ו' פעמים ה' לפני השמות הששה להשלים שם המיוחד") the seals become
    six of the twelve orders of יהוה, those ending in ה. The seals are thus the half of the twelve-word
    name that ends in ה.
- **The recensions.** Abulafia's ספר יצירה agrees with the Gra's text in the library (sefer-yetzirah
  1.13) in four directions. Front and back are exchanged: his east is הו"י, the Gra's היו. This is a
  difference of recensions. The typed copy's straight form (1.199-1.201) has the seals in other
  places, a slip of that copy; its inverted form agrees with Gross.
- **Open**: 1.202-1.203's reckonings (נכה"ל, על"ה); why each seal goes with its direction beyond
  ספר יצירה's assignment.

## 7. The twelve circles

- "אלה הם י"ב עיגולים של שם עליון הכולל י"ב שמות בכל עיגול ... מספר כל עיגול מצירוף שלם לפי אותיותיו
  מ"ח וסודו כוכ"ב והוא יוב"ל ושמו חי"ל" (1.213). *Computed*: a circle of the twelve orders of יהוה has
  48 letters = כוכב = יובל = חיל. Each word is 26 ("ותיבותיהם מיוחדת הן כ"ו") and a circle 312 = חדש
  ("כל אחד סודו י"ב חודש"). Twelve circles are 576 letters = תקע"ו (Gross; the typed copy breaks off
  before it).
- The second twelve are of אהיה, which also has twelve orders: "שני שמות הקדושים האלה הם לבדם שמות
  העצם השלמים" (1.216).
- **Open**: the other signs of 1.213 (ברכת כהנים, שב"ע, ארי"ם ותמי"ם); the circles' figures ("עיין
  בציור בגוף הספר", 1.212, 1.215), to read on Gross's pages.

## 8. The five circles (and five received)

- "הכתובה והמצורפת בעשרה צירופים חמש כנגד חמש ... הדרכים החמשה יוצאים מן החמשה וחמשה מהם מובנים"
  (1.100). 1.183 names the five understood circles by their openings, "שם הא"ל וה"ז יו"ו ושם הו"ד מה"ל
  לי"ו ושם סל"ה וו"ז כה"ו ושם סמרא"ל יהו"ה ושם מה"מ יל"ה ומ"ה יר"ח", each "כולל כ"ד בתי"ם". מפתח
  השמות prints five (4.20-4.22) and explains them (4.23).
- *Computed* (check "The five understood circles"):
  - **First**: the lower half's names each beside the upper half's ("בשתוף ראש התחתונים שהוא אנ"י עם
    ראש העליונים שהוא וה"ו", 4.23). One name differs: printed עדי for ערי at place 19 (**open**, to see
    on the page).
  - **Second**: each house's nine letters made into three new words, 24 of 24. It opens הא"ל וה"ז
    יו"ו, 1.183's first circle-name; 4.23 reads it "האלוה זיוו כללי לי". **Open**: the order of the
    nine letters (no one order fits every house).
  - **Third**: "הנולד מן השני", opening מה"מ יל"ה ומ"ה יר"ח, 1.183's last circle-name. It reads as
    phrases ("מהמילה ומהירח לילה"). **Open**: how it is born from the second. It has the 216 letters of
    the Name but one ד for one ר.
  - **Fourth**: the 72 taken a name from each third in turn (1, 25, 49, 2, 26, …), then read by the
    rule of the verses (first letters straight, middles reversed, lasts straight). 62 names stand in
    place; the other 10 are the same names moved among places 12-26: "ישר יורד עד טור ו' ומשם יפרד
    להעלים הבנתו".
  - **Fifth**: "הוא בעצמו השני אלא שהוא מסודר בצורה שנית": the second's 216 letters taken as three
    verses of 72 and woven by the same rule. 50 names stand in place; the other 22 are the same names
    moved among places 26-47 ("וסדרו נשתנה במקומו להעלימו").
- **The five received**: "ועוד יש אתנו חמשה אחרים מקובלים ולא נגלה מהם עתה כי אם אחד מהם" (4.23):
  the tables of 4.24-4.26 (ברא שית, את"ב ש). Not yet worked.
- **Open**: 1.183's three other openings (הו"ד מה"ל לי"ו, סל"ה וו"ז כה"ו, סמרא"ל יהו"ה) are not in
  מפתח השמות's tables as printed.

## 9. Saying the Names (the practice the Names are for)

- **Preparation**: alone, at night or in a darkened room, in טלית and תפילין, white clothes, the
  thoughts cleared (1.167); what the student will feel and how to bear it (1.168).
- **Six names in eighteen breaths.** "והחל להזכיר ... בניגון ישר ונחמד ונעים בניקוד האמיתי (הטבעי) של
  כל אות ואות ... והו ילי סיט עלמ מהש ללה ... ששה ששה שמות ... בשמונה-עשר נשימות" (1.169): six names of
  three letters, a breath to each letter. If no speech comes from the first verse, go on to the
  second, "נת"ה הא"א יר"ת ..." (1.170). *Computed*: these are names 25-32, so the "verse" of the
  practice is a third of the 72, a band of three rows.
- **Five vowels for the 21 letters** (1.170): י ק; א ד ו ז כ ל ס ע צ ת; ב ה ח ט מ פ ר; ש (and ג, which is
  not in the Name); נ. *Computed*: 2 + 10 + 7 + 1 + 1 = 21; the classes divide the Name's letters, each
  letter in one. **A reading to test**: each letter takes the vowel of its own name (יוד, קוף; אלף,
  דלת …; בית, הא …; שין with גימל; נון). The classes fit it letter for letter, but the text's sign
  "פיתחי חותם קודש לה'" lost its points in the typed copy; read it on Gross's page.
- **The head moves with the vowel** (1.170-1.171): "ונענע ראשך בציור הנקודה אשר באות שאתה מזכירה". For
  the חולם, the one point above, the head starts level and then rises "כנגד השמים" (1.171).
- **Twelve breaths, the 72**: "סוד י"ב נשימות הוא ע"ב שמות" (1.172): the 72 said six at a time are
  twelve sets. Twelve and a house of six more make ח"י (1.176). **Open**: what one "breath" is
  throughout 1.172-1.176.

## 10. The order of study this gives

1. The 72 as three verses and as a grid (§2): write it, find the verses in it.
2. The houses, then the 54 (§3): take every letter once, corner with corner, and read what comes up.
3. The 12, the seals, the twelve circles (§§4, 6, 7): the four letters in all their orders, fixed to
   space and to time (חדש, the months).
4. The 42 (§5): the Torah's first letters as a Name.
5. The circles (§8): the 72 recombined, with what is hidden.
6. The practice (§9): the vowels, the head, the breaths, six names at a time.
