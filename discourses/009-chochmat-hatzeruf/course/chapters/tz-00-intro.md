# ספר הצירוף: how to study this part

## What the book is

- **The edition.** ספר הצירוף, in Amnon Gross's edition (Jerusalem 2003), read from the PDF's own type
  (library work `sefer-hatzeruf-pdf`). The library holds it as anonymous, of Abulafia's school; Gross
  prints it with his works.
- **Its plan** (1.47-1.80). Gate 1 teaches three ways:
  - combination (דרך הצירוף), "ויש לו ה' חלקים" (1.49);
  - reckoning (דרך החשבון), "ונחלק לי"א חלקים" (1.50);
  - exchange (דרך התמורה), "ונחלק לד' חלקים" (1.51).
- **What survives.** The manuscript breaks off in the tenth part of the reckoning: "עד כאן מכתב היד
  וחבל על דאבדין" (16.3). The eleventh part and the whole way of exchange are lost.

## The five chapters

| Chapter | Sections | What it teaches | The computing analogue |
|---|---|---|---|
| 1. The 231 gates | 2 | every letter with every letter | the complete graph on 22 points, its reflections |
| 2. The building of words | 3 | the orders of a word, n!, the order of the wheel | generating permutations |
| 3. A part, two words joined, a word weighed | 4-6 | the word cut, two words joined, a word exchanged for one of its number | substrings, merging, hashing |
| 4. The round reckoning | 7 | the alphabet as a circle of numbers | arithmetic modulo 999 |
| 5. The reckonings of a word | 8-16 | one word, many numbers | hash functions and their collisions |

## How each chapter works

1. **The text.** The book's own words, at their address (`python scripts/source-lookup.py
   sefer-hatzeruf-pdf 2.3`).
2. **What it says.** The explanation, from the text only. Where the explanation is a reading of mine
   and not the book's words, it says so.
3. **The program.** The method as a few lines of Python on `scripts/namelib.py`. Every table the book
   prints is recomputed by `python scripts/method-checks.py -v`; where the print differs, the page was
   read and the slip registered in `sources/figures.yaml`.
4. **The figure**, drawn by code (`python scripts/name-figures.py`).
5. **Practice.** Exercises, from easy to hard, with the answers at the end of the chapter, every
   answer computed.
6. **Beyond the book.** Where the same structure stands in mathematics and computing.
7. **Checked and open.** What the checks confirmed, and what is not yet understood.

## The order of study

The book itself says how to study it.

- **From the easy to the hard, never the other way:** "כל הקדמה והקדמה ראשון ראשון כפי הראוי הקלה
  בראשית והכבדה ממנה אחריה" (4.4).
- **By the wheel:** "שחכמה זו אי אפשר ללמדה זולתי בסיבוב הגלגל" (4.4).
- **The keys are given; the opening is yours:** "אין יכולת לאדם למסור לו זולתי המפתחות ואם לא ידע דרך
  פתיחתם היאך יפתחם" (2.29).
- **Do it with your own hands:** "ולצרף מעצמך צירופים הרבה כי זהו יסוד השכל וזהו מבין דבר מתוך דבר"
  (4.16). So do every exercise by hand first, then check it with the program.
