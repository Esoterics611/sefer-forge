# 1. The 231 gates: every letter with every letter

## The text

The first part of combination is the whole alphabet: "החלק הא' צירוף היסודי והוא צירוף כלל האלפא
ביתות" (2.1-2.2).

- **It is the source of all the others:** "כי החלק הזה הוא בניין אב לכל הבניינים ויסוד לכל היסודות
  … והוא הפוך האלפא ביתא בצרופה בכל צדדי צירוף שתוכל להצטרף" (2.2).
- **No one reaches its end:** "שלוקחין ממנו ראשי פרקים ובונים עליהם בניינים איש לפי כוחותיו וזהו
  כדמות הבור שמימיו עמוקים דולים ממנו מעט מעט ושותין" (2.2).
- **The table.** 2.3-2.4 print it, "סוד רל"א שערים … וזו צורתן": 21 rows of 11 pairs.
- **The 22nd row** is printed apart, 2.5: "את בש גר דק הצ ופ | זע חס טנ ימ כל", with "וזהו רמז אלף עם
  כולן וכולן עם א'".
- **What it means:** "וזהו אלף עם כולן וכולן עם אלף בית עם כולן וכולן עם בית גימל עם כולן וכולן עם
  גימל. נמצאת כל אות ואות קבועה בגלגל ברל"א שערים על דרך זה" (2.6).

## What it says

**Two letters are a gate, and there are 231 of them.** 22 letters make 22 × 21 / 2 = 231 unordered
pairs; this is ספר יצירה's "רל"א שערים". The book does not list them one by one. It lays them out in
rows, each row a perfect matching of the 22 letters.

**The rule of the rows.** Number the letters by place, א = 0 … ת = 21. Row k pairs every letter x
with the letter (k − 1) − x, counted round the alphabet (mod 22).

- Row 1 pairs places that add to 0 (or 22): בת גש דר הק …
- Row 12 pairs places that add to 11: אל בכ גי דט הח וז מת נש סר עק פצ.
- את"בש is the row of the sum 21.

**Why it is a circle.** Set the 22 letters round a circle. Adding to a fixed sum is a reflection of
the circle in one axis, and each row joins the letters that face each other across that axis.

- **An odd sum** puts the axis between letters, and all 22 letters pair off: 11 pairs.
- **An even sum** puts the axis through two letters, which have no partner. In row 1 these are א
  (place 0) and ל (place 11). The book joins those two to each other to fill the row: אל in row 1,
  and in the other even rows במ גנ דס הע ופ זצ חק טר יש כת.

**Every pair once.** The 22 axes divide all 231 pairs between them: a pair x, y belongs to the one
axis with the sum x + y.

- The 11 odd axes carry 11 pairs each: 121.
- The 11 even axes carry 10 each: 110.
- Together, 231.
- The book's added pairs (אל, במ …) join two letters that already face each other in another row,
  so ten of them stand twice in its table. ופ's own row is את"בש, printed apart.

**Ordered, they are 462** (2.36). "אב אג אד … את בג בד … בת בא …": each letter with every letter after
it round the circle, 22 × 21 = 462. "וכל אחת מאלו שרת טעם היא" (2.37).

**The alphabet turned** (2.22-2.27). The alphabet is also written turned one letter further in each
row, ת א ב …, ש ת א …, until it returns: "וזהו סוד חוזר הגלגל פנים ואחור" (2.25, 2.27). These are the 22
rotations of the circle. The rows of the 231 are its 22 reflections. Together, rotations and
reflections are all the ways of turning the circle onto itself.

## The figure

![The 231 gates: each row a reflection of the circle of 22](../figures/gates22.svg)

## The program

```python
from namelib import LETTERS            # א … ת, places 0 … 21

def row(k):
    """Row k of the 231 gates (2.3-2.4): letters whose places add to k − 1, mod 22."""
    s = (k - 1) % 22
    pairs = [LETTERS[x] + LETTERS[(s - x) % 22] for x in range(22) if x < (s - x) % 22]
    fixed = [LETTERS[x] for x in range(22) if (2 * x) % 22 == s]   # on the axis
    if fixed:                                                      # the book joins them
        pairs.append(fixed[0] + fixed[1])
    return pairs

row(1)   # בת גש דר הק וצ זפ חע טס ינ כמ אל  (the book sets אל first)
row(22)  # את בש גר דק הצ ופ זע חס טנ ימ כל  (את"בש, 2.5)
```

`method-checks.py` ("the 231 gates in rows") reads the book's 21 rows and את"בש and confirms each
statement above.

## Practice

1. In which row does the gate גש stand? Write the whole row by hand.
2. Which two letters stand on the axis of row 7, and how does the book fill that row?
3. Without the table: does row 5 have an axis through letters? Which ones?
4. Draw the circle of 22 by hand and fold it on the axis of את"בש. Write the 11 pairs.
5. Write the 21 ordered gates that begin with ש, in the book's order (2.36).
6. How many gates does an alphabet of 27 letters have, with the five finals?
7. Program: write `which_row(pair)`, returning the row of a gate. Check it on all 231.

## Beyond the book

- **Graphs.** The 231 gates are the edges of the complete graph on 22 points. A row is a matching.
  Dividing all the edges into matchings is the problem of the round-robin tournament: 22 teams, each
  playing each once.
- **Groups.** Rotations and reflections of the 22-gon form the dihedral group of order 44. The book
  writes out both halves: the 22 turnings (2.25) and the 22 foldings (the rows with את"בש).
- **Counting.** 231 = C(22, 2) and 462 = P(22, 2) are the first instances of the two counts every
  later chapter uses: unordered choices and ordered arrangements.

## Checked and open

- **Checked** (`method-checks.py` "the 231 gates in rows"): 21 rows of 11 pairs, each a matching; the
  rule of the sums; the even rows' joined pairs; את"בש completing the 231; the 462 ordered pairs of
  2.36; the 21 turnings of 2.25.
- **Open:** why the book prints את"בש apart and not as a row. The text gives only its sign, "וזהו רמז
  אלף עם כולן וכולן עם א'".

## Answers

1. גש: places 2 + 20 = 22, sum 0, so row 1: בת גש דר הק וצ זפ חע טס ינ כמ, with אל joined.
2. Row 7 is the sum 6: on the axis stand ד (3) and ס (14, since 14 + 14 = 28, which is 6 round the circle of 22). The book joins דס.
3. Row 5 is the sum 4, even, so yes. The letters on the axis are those with 2x = 4 or 2x = 26 (the sum taken round 22): x = 2 or
   x = 13, ג and נ. The book joins גנ.
4. The 11 pairs: את בש גר דק הצ ופ זע חס טנ ימ כל.
5. In the book's order: שת שא שב שג שד שה שו שז שח שט שי שכ של שמ שנ שס שע שפ שצ שק שר.
6. 27 × 26 / 2 = 351.
7. `which_row = lambda p: (LETTERS.index(p[0]) + LETTERS.index(p[1])) % 22 + 1`.
