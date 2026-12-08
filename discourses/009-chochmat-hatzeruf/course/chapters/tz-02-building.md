# 2. The building of words: every order, in the order of the wheel

## The text

- **One letter builds nothing; two build a word.** "והנה תדע כי הא' הוא יסוד ולא יעשה ממנה בניין לבדה
  אך כשתצרפנה באחרת יבא מהם מלה והוא בניין אב" (3.2). "דע כי אב יסוד ובניין א' יסוד וב' בניין ומבניין
  זה ולא יבנה ממנו רק שני בתים אב בא" (3.3).
- **How many houses** (3.3): "דע כי יש צרוף בן ב' אותיות ובניינו ב' ויש צרוף בן ג' אותיות ובניינו ו'.
  ויש צרוף בן ד' אותיות בניינו כ"ד מלות. ויש צרוף בן ה' ובניינו ק"כ. ויש צרוף בן ו' אותיות בניינו
  תש"כ מלות. ויש צרוף בן ז' אותיות ובניינו ה' אלפים מ'."
- **How to find the next count** (3.3): "כשתרצה לצרף בת ג' תראה מה שבנתה הקודמת לה … תאמר עתה ג' פעמים
  ב' הם ו'". And why: "וכל חשבון שתסבול מלת בת ג' אותיות בצירוף כך תסבול כל אות ואות ממלת ד' אותיות".
- **A letter twice** (3.4): "אמנם היות במלת שתים או שלשה או ארבע אותיות משם אחד … לא יעלה צירופן לזה
  החשבון ויגרע ממנו לפי רובן ולפי מעוטן."
- **The tables** (3.6, 3.9-3.13): the 6 orders of אבג, the 24 of אבגד (with יהוה's above each row),
  the 120 of אבגדה, the 720 of אבגדהו, all written out.
- **First and last** (3.14-3.15): "והעד המעיד אבגדהו זכר והדגבא נקבה, אבגדהו למעלה והדגבא למטה …
  אבגדהו פשוט כלומר בסדור בלי שום היפוך עוגה בלי הפוכה, והדגבא מורכב מהופך כלומר עוגה הפוכה."

## What it says

**A house is one order of a word's letters.** n different letters build n! houses: 2, 6, 24, 120,
720, 5040. The book teaches the count as a step from the count before. Each of the n letters heads in
turn, and after it come all the houses of the other n − 1, so n × (n − 1)!. This is the count of ספר יצירה (sefer-yetzirah 4.12), with its
reason: "שתי אבנים בונות שני בתים … שבע בונות חמשת אלפים וארבעים בתים".

**A letter repeated lessens the count.** יהוה's 24 orders give only 12 words, each twice: the two ה
change places and nothing changes. The book shows it in 3.9, where each row of אבגד stands under the
same row in יהוה's letters (א as י, ב as ה, ג as ו, ד as ה), and in 3.8: "היה היה והוה והוה יהיה יהיה". The full
rule is taught step by step in סולם העליה's second chapter (sulam-haaliyah 3.3-3.4, part 3 of the
course): a letter twice halves the count, "שאם תמצא אות אחת כפולה אז יגרע החצי מכל א' מהחשבונות", and
three alike leave a third of that half, "ואם ג' אותיות שוות אז ישאר השליש מהחצי הנשאר מהכפל הראשון".
That is n! divided by k! for a letter k times.

**The order of the wheel.** Every list in the book runs in one order:

1. Each letter heads in turn, in the word's own order: first the houses headed by א, then by ב, and
   so on.
2. After the letter just set, the letters left follow in the order they stand round the word's
   circle, starting from the one after it.
3. The same again at every place.

For אבגד: after א come ב ג ד, so the first houses are אבגד, אבדג. After אג the letters left are ב
and ד, and round the circle after ג comes ד, then ב, so אגדב comes before אגבד. The whole list, in
four rows: אבגד אבדג אגדב אגבד אדבג אדגב / בגדא בגאד בדאג בדגא באגד באדג / … / דאבג דאגב דבגא דבאג
דגאב דגבא.

**Two properties follow.**

- The row heads are the turnings of the circle: אבגד בגדא גדאב דאבג.
- The last house is the first reversed: אבגד … דגבא, אבגדה … הדגבא, אבגדהו … והדגבא.

The book reads the second property: the first is the straight order, "פשוט", male, above; the last is
the same reversed, "מורכב מהופך", female, below (3.14-3.15). And it warns that male and female go by
rank, not by the thing: "השפלה לעולם נקראת נקבה ושל מעלה הימנה זכר כנגדה" (3.15).

**Numbers read** (3.7, 3.24):

- אבג = 6 = ו, the six ends: "והוא סוד יהו שבו נחתמו שש פינות" (3.7).
- אבגדהו is 21, as אהיה and as יהו: "ומספרם כ"א כמניין אהיה … מספרו עולה יהו" (3.24).
- 5040, "בחזרת חלילה … מה" (3.3): with the thousands turned back into units, ה' אלפים מ' is 5 + 40 = 45
  = מ"ה. Chapter 4 explains the return.

## The figure

![The 24 houses of אבגד in the order of the wheel](../figures/wheel.svg)

## The program

```python
def houses(word):
    """Every order of the word, in the order of the wheel (namelib.houses)."""
    if len(word) <= 1:
        return [word]
    out = []
    for i, ch in enumerate(word):
        rest = word[i + 1:] + word[:i]          # the circle read on from the letter after ch
        out += [ch + h for h in houses(rest)]
    return out

houses("אבג")      # אבג אגב בגא באג גאב גבא  (3.6)
len(houses("אבגדהו")), houses("אבגדהו")[-1]   # 720, 'והדגבא'  (3.13, 3.14)
```

`namelib.distinct_houses(word)` keeps each house once, for a word with a letter repeated.

## Practice

1. Write the six houses of יהו in the order of the wheel, by hand.
2. Write the twelve different orders of יהוה in the order of the wheel. Which of them are words?
3. Where does דבאג stand among the 24 houses of אבגד?
4. Which is the 100th house of אבגדה?
5. Check row 5 of the 120 as page עג prints it (3.11): בגדהא בגדאה בגהאד בגהאד בגאדה בגאהד.
   What is wrong?
6. What is the last house of אבגדהוז, and how many houses has it?
7. Program: write `place(house, word)` without listing all the houses (each place decides a block of
   (n − 1)!, (n − 2)! …).

## Beyond the book

- **Generating permutations.** The wheel is a recursive generator: fix the head, then generate the
  rest. It differs from the usual lexicographic order only in where the rest begins: the wheel always
  continues round the circle from the letter just set.
- **Ranking.** A house's place in the list can be computed digit by digit in the factorial number
  system, without generating the list (exercise 7). This is how a program finds the 3000th order of a
  long name directly.
- **Multisets.** A word with repeated letters has n!/k₁!k₂!… different orders, the multinomial
  coefficient.

## Checked and open

- **Checked** (`method-checks.py` "the building of words"):
  - the counts 2 to 5040 and the rule n × (n − 1)!;
  - 5040 back to 45, and יהוה's 12;
  - the 6, the 24 (and the rows of יהוה), the 120 and the 720 all written out in the order of the
    wheel, the last the first reversed;
  - the numbers of 3.7 and 3.24.
- **Slips seen on the page:** in the 120, on page עג, the house בגהאד is printed twice and בגהדא not
  at all; registered, not corrected.
- **Open:** one group of the 120 (head בד) sets its last two houses the other way (בדגאה before
  בדגהא). Whether this is a slip or a freedom of the list is not settled.

## Answers

1. In the order of the wheel: יהו יוה הוי היו ויה והי.
2. יהוה יההו יוהה הוהי הויה ההיו ההוי היוה היהו והיה וההי ויהה. Among them, read as words: יהוה, הויה,
   היוה, והיה (the book reads "היה … הוה … יהיה" in them, 3.8).
3. 22nd: the row of ד is דאבג דאגב דבגא דבאג דגאב דגבא, and דבאג is its fourth.
4. It is האגבד: the 24 houses headed by ה are the 97th to the 120th, and the 4th of the houses of אבגד is אגבד.
5. בגהאד stands twice, and בגהדא is missing: after בגה the letters left are א and ד, and round the
   circle after ה comes א, then ד, so בגהאד, then בגהדא.
6. זוהדגבא; 7! = 5040 houses.
7. For each place, count the letters left that come before the chosen one in the wheel's order from
   the letter just set, times the factorial of the places after it; add 1.
