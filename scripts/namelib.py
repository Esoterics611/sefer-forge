#!/usr/bin/env python3
"""The ways of the letters and the Name as code (discourse 009, docs/name-course.md).

Each function is one operation the sources teach, written so that its output can be set
beside the table a source prints (scripts/method-checks.py does that). Nothing here is
taken from memory without a source: the docstring of each says where the operation is
taught, by address in sources/ (python scripts/source-lookup.py <work> <address>).

    from namelib import *
    gematria("יהוה")                      # 26
    houses("אבגד")                        # the 24 houses in the order שערי צדק builds them
    partitions(6, parts=range(1, 10))     # 6 divided into units, every way
    ayak("יהוה")                          # קנסנ: units into tens, tens into hundreds
"""
from __future__ import annotations

import itertools
import math
import re
from collections import Counter
from typing import Iterable, Iterator

# --- the letters ---------------------------------------------------------------
# ספר יצירה א:ב, ב:א: "עשרים ושתים אותיות יסוד: שלש אמות ושבע כפולות ושתים עשרה פשוטות"
# (sefer-yetzirah 2.1; the groups by name in 3.1, 4.1, 5.1).

LETTERS = "אבגדהוזחטיכלמנסעפצקרשת"
FINALS = {"ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ"}
FINAL_OF = {v: k for k, v in FINALS.items()}
MOTHERS = "אמש"                 # שלש אמות אמ"ש
DOUBLES = "בגדכפרת"             # שבע כפולות בג"ד כפר"ת
SIMPLES = "הוזחטילנסעצק"         # שתים עשרה פשוטות ה"ו ז"ח ט"י ל"נ ס"ע צ"ק

POINTS = re.compile(r"[֑-ׇ]")   # niqqud and cantillation


def plain(s: str) -> str:
    """The letters alone: no points, quote marks, spaces or punctuation; finals kept."""
    return "".join(ch for ch in POINTS.sub("", s) if ch in LETTERS or ch in FINALS)


def base(s: str) -> str:
    """The letters with the final forms written as the plain ones (Gross prints them so)."""
    return "".join(FINALS.get(ch, ch) for ch in plain(s))


# --- number ---------------------------------------------------------------------
# the value of each letter: units א-ט, tens י-צ, hundreds ק-ת.

VALUE = {ch: v for ch, v in zip(LETTERS, [1, 2, 3, 4, 5, 6, 7, 8, 9,
                                          10, 20, 30, 40, 50, 60, 70, 80, 90,
                                          100, 200, 300, 400])}
# מנצפ"ך as 500-900 ("ימנו מנצפ"ך בחשבון הגדול שהן ך' ה' מאות ... ט' מאות", sefer-hatzeruf-pdf;
# shaarei-tzedek 8.1 counts them so: "ואם תחבר עוד עמהם מנצפ"ך ... יהיה הכל טצ"ץ").
FINAL_VALUE = {"ך": 500, "ם": 600, "ן": 700, "ף": 800, "ץ": 900}


def gematria(word: str, finals_great: bool = False) -> int:
    """The number of a word (משקל / גימטריא): each letter's value added. With finals_great,
    ך ם ן ף ץ count 500-900; otherwise as their plain forms."""
    total = 0
    for ch in plain(word):
        if ch in FINALS:
            total += FINAL_VALUE[ch] if finals_great else VALUE[FINALS[ch]]
        else:
            total += VALUE[ch]
    return total


def ordinal(word: str) -> int:
    """The number by place in the alphabet (א=1 ... ת=22), finals as their plain forms."""
    return sum(LETTERS.index(ch) + 1 for ch in base(word))


def thousands_to_units(n: int) -> int:
    """The thousands turned back into units and added ("וכן האלפי"ם ישובו אל אחדים",
    shaarei-tzedek 8.1): 1440 -> 441 (אמ"ת), 4995 -> 999 (טצ"ץ)."""
    while n >= 1000:
        n = n // 1000 + n % 1000
    return n


def numeral(n: int, finals: bool = False) -> str:
    """A number in letters, largest first: 720 = תשכ, 1440 -> (thousands apart) ... ;
    15 and 16 as טו, טז. With finals, 500-900 are written ך ם ן ף ץ (טצ"ץ = 999)."""
    if n <= 0:
        return ""
    out = ""
    if finals and n >= 500:
        h = (n // 100) * 100
        if h >= 500:
            out += {500: "ך", 600: "ם", 700: "ן", 800: "ף", 900: "ץ"}[min(h, 900)]
            n -= min(h, 900)
    while n >= 400:
        out, n = out + "ת", n - 400
    for v, ch in ((300, "ש"), (200, "ר"), (100, "ק")):
        if n >= v:
            out, n = out + ch, n - v
    if n in (15, 16):
        return out + ("טו" if n == 15 else "טז")
    if n >= 10:
        out, n = out + "יכלמנסעפצ"[n // 10 - 1], n % 10
    return out + ("אבגדהוזחט"[n - 1] if n else "")


# --- צירוף: the houses ----------------------------------------------------------
# ספר יצירה ד:יב "שתי אבנים בונות שני בתים ... שבע בונות חמשת אלפים וארבעים בתים"
# (sefer-yetzirah 4.12); the count from the count before: "ערוך ג' על ב' יצא ו'"
# (shaarei-tzedek 5.1); the houses written out in 5.4-5.15.

def house_count(n: int) -> int:
    """How many houses n stones build: n! ("ערוך ה' על כ"ד יצא ק"כ")."""
    return math.factorial(n)


def houses(word: str) -> list[str]:
    """Every order of the word's letters, in the order שערי צדק writes them: each letter in
    turn heads, and the letters left follow in the order they stand after it, round the
    wheel (the word read on from the letter after the head, back to its beginning). For
    אבגד: אבגד אבדג אגדב אגבד אדבג אדגב בגדא ... (shaarei-tzedek 5.5)."""
    if len(word) <= 1:
        return [word]
    out = []
    for i, ch in enumerate(word):
        rest = word[i + 1:] + word[:i]
        out += [ch + h for h in houses(rest)]
    return out


def distinct_houses(word: str) -> list[str]:
    """The houses of a word with a letter repeated, each once (סולם העליה פרק ב': "מלת אב"ב
    מתגלגלת ג"פ ... אבג"ג י"ב פעמים ... אבגד"ד ס' ... אבגדה"ה ש"ס")."""
    seen, out = set(), []
    for h in houses(word):
        if h not in seen:
            seen.add(h)
            out.append(h)
    return out


def multiset_count(word: str) -> int:
    """n! divided by k! for every letter repeated k times."""
    c = Counter(word)
    n = math.factorial(len(word))
    for k in c.values():
        n //= math.factorial(k)
    return n


# --- the gates -------------------------------------------------------------------
# ספר יצירה ב:ד-ה "קבועות בגלגל ברל"א שערים וחוזר הגלגל פנים ואחור ... אל"ף עם כלם וכלם עם
# אל"ף" (sefer-yetzirah 2.4-2.5); סולם העליה פרק ד': "צירוף הא"ב המתחלקת לתס"ב שערים".

def gates(letters: str = LETTERS) -> list[str]:
    """The 231 gates: every pair of letters once (22·21/2), א with each after it, then ב ..."""
    return [a + b for a, b in itertools.combinations(letters, 2)]


def gates_both_ways(letters: str = LETTERS) -> list[str]:
    """The 462: each gate forward and back ("פנים ואחור")."""
    return [a + b for a, b in itertools.permutations(letters, 2)]


# --- חילוק ופירוד: a letter into many of equal number ---------------------------
# שערי צדק, דרך החילוק והפירוד (shaarei-tzedek 6.1-7.42); סולם העליה פרק ה'.

def partitions(n: int, parts: Iterable[int], most: int | None = None) -> Iterator[tuple[int, ...]]:
    """Every way to write n as a sum of the given parts, largest first, each way once."""
    parts = sorted(set(p for p in parts if p > 0), reverse=True)

    def go(left: int, top: int, acc: tuple[int, ...]):
        if left == 0:
            yield acc
            return
        if most is not None and len(acc) >= most:
            return
        for p in parts:
            if p <= top and p <= left:
                yield from go(left - p, p, acc + (p,))
    yield from go(n, n, ())


def letters_of(values: Iterable[int]) -> str:
    """The letters for a sequence of letter-values (5,1 -> הא)."""
    inv = {v: ch for ch, v in VALUE.items()}
    inv.update({v: ch for ch, v in FINAL_VALUE.items()})
    return "".join(inv[v] for v in values)


def values_of(word: str) -> tuple[int, ...]:
    """The letter-values of a group (finals at 500-900, as the divisions of the hundreds
    write them: ך' = תק ...)."""
    return tuple(FINAL_VALUE[ch] if ch in FINAL_VALUE else VALUE[ch] for ch in plain(word))


# --- חילוף ותמורה: המירן -------------------------------------------------------------
# "וזהו ענין המירן כלומר החליפן אות באות" (shaarei-tzedek 9.1; sulam-haaliyah 7.2).

def substitute(word: str, table: dict[str, str]) -> str:
    return "".join(table.get(ch, ch) for ch in base(word))


def atbash_table() -> dict[str, str]:
    """את"ב ש: the first with the last, the second with the one before last."""
    return {a: b for a, b in zip(LETTERS, reversed(LETTERS))}


def albam_table() -> dict[str, str]:
    """אל"ב ם: the alphabet's two halves set against each other (א-כ against ל-ת)."""
    first, second = LETTERS[:11], LETTERS[11:]
    t = {a: b for a, b in zip(first, second)}
    t.update({b: a for a, b in zip(first, second)})
    return t


def ayak_table(step: int = 1) -> dict[str, str]:
    """אי"ק בכ"ר: a letter for the letter of the same digit one rank up (units into tens, tens
    into hundreds; step=-1 down). The hundreds beyond ת are the finals at 500-900 ("וכן
    התמורה המשתנה מתחלפת ומתגלגלת על אותיות אי"ק, כלומר האחדים מתחלפים בעשרות והעשרות
    במאות", shaarei-tzedek 9.1)."""
    units, tens, hundreds = "אבגדהוזחט", "יכלמנסעפצ", "קרשתךםןףץ"
    up = {}
    for u, t, h in zip(units, tens, hundreds):
        up[u], up[t] = t, h
    if step == 1:
        return up
    return {v: k for k, v in up.items()}


def ayak(word: str, step: int = 1) -> str:
    return "".join(ayak_table(step).get(ch, ch) for ch in base(word))


# --- reading a printed table -----------------------------------------------------

def groups(text: str) -> list[str]:
    """The letter groups of a printed table or list, in reading order: the ⟦טבלה⟧/⟦שורות⟧
    marks, cells, quote marks and page marks taken away; final forms kept."""
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"⟦(טבלה|שורות|ציור|עמ')[^:⟧]*:?", " ", text).replace("⟧", " ")
    out = []
    for tok in re.split(r"[\s|/]+", text):
        g = plain(tok)
        if g:
            out.append(g)
    return out
