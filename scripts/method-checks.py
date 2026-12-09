#!/usr/bin/env python3
"""Check the ways of the letters against the tables the sources print (discourse 009).

Ronnie, 2026-12-07: "you need to understand it (all) and explain it to me. But you need to
check yourself that you really understand it." Each check here reads a table or a reckoning
from a work in sources/ by its address, computes the same thing with scripts/namelib.py,
and reports where they agree and where they do not. A difference is a finding: an error of
the print, an error of the decoding (to be read against the page image and corrected in the
work's corrections file), or a rule not yet understood. Nothing is smoothed over.

    python scripts/method-checks.py              # every check, a summary line each
    python scripts/method-checks.py -v           # with every difference
    python scripts/method-checks.py --write      # also knowledge/methods/CHECKS.md
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sourcelib as S  # noqa: E402
from namelib import (FINALS, distinct_permutations, interleave_thirds, letter_grid, name_grid, name_houses, unweave, verse_rule, weave, FINAL_VALUE, LETTERS, VALUE, ayak, base, gematria, groups, house_count,  # noqa: E402
                     houses, distinct_houses, multiset_count, numeral, partitions, plain,
                     thousands_to_units, values_of, letters_of)

ROOT = Path(__file__).resolve().parents[1]
CHECKS = []


def check(fn):
    CHECKS.append(fn)
    return fn


def para(work: str, addr: str) -> str:
    return S.paragraphs(work)[addr]


def quoted(work: str, addr: str, words: str) -> bool:
    """The words are in the paragraph (letters only, points and marks ignored)."""
    return plain(words) in plain(S.clean(para(work, addr)))


class Result:
    def __init__(self, name: str, where: str):
        self.name, self.where = name, where
        self.agree: list[str] = []
        self.differ: list[str] = []
        self.open: list[str] = []      # what the text says and the computing has not yet found

    def todo(self, msg: str):
        self.open.append(msg)

    def ok(self, msg: str):
        self.agree.append(msg)

    def bad(self, msg: str):
        self.differ.append(msg)

    def need(self, cond: bool, good: str, badmsg: str):
        (self.ok if cond else self.bad)(good if cond else badmsg)


def figure(fid: str) -> dict:
    """An entry of sources/figures.yaml, the registry of the sources' own tables and figures."""
    return yaml.safe_load((ROOT / "sources" / "figures.yaml").read_text(encoding="utf-8"))["figures"][fid]


def known_slips(fid: str) -> dict[tuple, str]:
    """The cells of a figure where the print departs from the rule and that were seen so on
    the page: {(row, side, cell): printed}. Only the slips marked seen on a date count."""
    out = {}
    for e in figure(fid).get("print_errors") or []:
        m = re.match(r"row (\d+), (upright|inverted) (\d+)$", str(e.get("cell", "")))
        if m and re.match(r"\d{4}-\d\d-\d\d", str(e.get("seen", ""))):
            out[(int(m[1]), m[2], int(m[3]))] = base(e["printed"])
    return out


def seen(e: dict) -> bool:
    return bool(re.match(r"\d{4}-\d\d-\d\d", str(e.get("seen", ""))))


def settle(r: Result, label: str, fid: str, at: str, wrong: list[str], missing: list[str]):
    """Match what a list prints against the rule (wrong: groups printed that the rule does not
    give, or give once and the list twice; missing: what the rule gives and the list does not)
    with the slips registered for the list at this address and seen on the page. What they
    account for is reported as known, with how many; anything left is a new difference."""
    errs = [e for e in figure(fid).get("print_errors") or [] if str(e.get("at")) == at and seen(e)]
    wrong, missing = [base(g) for g in wrong], [base(g) for g in missing]
    known = []
    for e in errs:
        if "printed" in e and base(e["printed"]) in wrong and base(e["rule"]) in missing:
            wrong.remove(base(e["printed"]))
            missing.remove(base(e["rule"]))
            known.append(f"{e['printed']} for {e['rule']} ({e['where']})")
    for e in errs:
        if "pattern" not in e:
            continue
        pl, rl = e["pattern"]

        def fits(pg, rg):
            d = [(x, y) for x, y in zip(pg, rg) if x != y]
            return len(pg) == len(rg) and d == [(pl, rl)]
        match: dict[int, int] = {}

        def aug(i, used):
            for j, rg in enumerate(missing):
                if j not in used and fits(wrong[i], rg):
                    used.add(j)
                    if j not in match or aug(match[j], used):
                        match[j] = i
                        return True
            return False
        for i in range(len(wrong)):
            aug(i, set())
        n = len(match)
        if n != e.get("count", n):
            r.bad(f"{label}: {n} groups with {pl} for {rl}, the registry counts {e['count']}")
        ws = {i for i in match.values()}
        known.append(f"{n} with {pl} printed for {rl} ({e['where']})")
        wrong = [g for i, g in enumerate(wrong) if i not in ws]
        missing = [g for j, g in enumerate(missing) if j not in match]
    if known:
        r.ok(f"{label}: as the page prints them, seen and registered (sources/figures.yaml "
             f"{fid}): " + "; ".join(known))
    return wrong, missing


def list_against(want: list[str], printed: list[str]) -> tuple[list[str], list[str]]:
    """What a printed list has that the rule does not (a group twice counts once as wrong), and
    what the rule has that the list does not."""
    c = Counter(printed)
    wrong = [g for g in c for _ in range(c[g] - (1 if g in want else 0))]
    return wrong, sorted(set(want) - set(printed))


# --- צירוף: the houses --------------------------------------------------------------

@check
def houses_counts():
    r = Result("The houses: n stones build n! houses", "sefer-yetzirah 4.12; shaarei-tzedek 5.1")
    for n, words in [(2, "שתי אבנים בונות שני בתים"), (3, "שלש בונות ששה בתים"),
                     (4, "ארבע בונות ארבעה ועשרים בתים"), (5, "חמש בונות מאה ועשרים בתים"),
                     (6, "שש בונות שבע מאות ועשרים בתים"), (7, "שבע בונות חמשת אלפים וארבעים בתים")]:
        r.need(quoted("sefer-yetzirah", "4.12", words) and house_count(n) == [2, 6, 24, 120, 720, 5040][n - 2],
               f"{n}: {house_count(n)} ({words})", f"{n}: the words or the count do not match")
    # שערי צדק: each count from the one before, "ערוך ג' על ב' יצא ו'"
    for k, prev, out in [("ב", "א", "ב"), ("ג", "ב", "ו"), ("ד", "ו", "כ\"ד"), ("ה", "כ\"ד", "ק\"כ"),
                         ("ו", "ק\"כ", "תש\"כ")]:
        words = f"ערוך {k}' על {prev}" + ("'" if len(plain(prev)) == 1 else "")
        n = VALUE[k]
        r.need(quoted("shaarei-tzedek", "5.1", f"ערוך {k}") and n * gematria(prev) == gematria(out),
               f"ערוך {k}' על {prev} = {out}: {n}×{gematria(prev)} = {gematria(out)}",
               f"ערוך {k}' על {prev}: expected {out}")
    return r


def compare_houses(r: Result, printed: list[str], word: str, label: str, fid: str, at: str):
    want = houses(base(word))
    have = [base(g) for g in printed if len(base(g)) == len(base(word))]
    wrong, missing = settle(r, label, fid, at, *list_against(want, have))
    r.need(not wrong and not missing and len(have) == len(want),
           f"{label}: all {len(want)} houses of {word}" + (", none twice" if len(set(have)) == len(have)
                                                          else ", but for the slips above"),
           f"{label}: {len(have)} printed for {len(want)}; not as the rule: {wrong or '-'}; "
           f"missing: {missing or '-'}")
    # the order: the head, then the second letter, then within each group
    if len(have) != len(want):
        return
    k = 2 if len(word) > 3 else 1
    size = math.factorial(len(word) - k)
    heads = [have[i][:k] for i in range(0, len(have), size)]
    whead = [want[i][:k] for i in range(0, len(want), size)]
    r.need(heads == whead,
           f"{label}: the heads{' and second letters' if k == 2 else ''} in the order of the wheel "
           "(each head, the rest read on from it)",
           f"{label}: the heads leave the wheel's order: {heads} for {whead}")
    inner = [have[i][:k] for i in range(0, len(have), size)
             if have[i:i + size] != want[i:i + size] and sorted(have[i:i + size]) == sorted(want[i:i + size])]
    slipped = [have[i][:k] for i in range(0, len(have), size) if sorted(have[i:i + size]) != sorted(want[i:i + size])]
    if slipped:
        r.ok(f"{label}: the group{'s' if len(slipped) > 1 else ''} {', '.join(slipped)} hold{'' if len(slipped) > 1 else 's'} "
             "the slip; the order there is not compared")
    if inner:
        r.ok(f"{label}: within {len(inner)} of {len(heads)} groups the last letters stand in "
             f"another order than the wheel's: {', '.join(inner)} (registered as the list's order)")
    else:
        r.ok(f"{label}: every house in the order of the wheel")


@check
def houses_shaarei_tzedek():
    r = Result("The houses of אבגד and of אלהים, written out", "shaarei-tzedek 5.5, 5.8-5.15")
    compare_houses(r, groups(para("shaarei-tzedek", "5.5")), "אבגד", "אבגד (5.5)",
                   "shaarei-tzedek-houses-abgd", "5.5")
    printed = []
    for a in ("5.8", "5.9", "5.11", "5.13", "5.15"):
        g = groups(para("shaarei-tzedek", a))
        if a in ("5.8", "5.15"):
            g = g[:24]          # 5.8 ends with the next head, ל'; after 5.15 the text goes on
        printed += g
    compare_houses(r, printed, "אלהים", "אלהים (5.8-5.15)", "shaarei-tzedek-houses-elohim", "5.8")
    return r


@check
def houses_repeated_sulam():
    """סולם העליה פרק ב': a letter doubled halves the houses, tripled leaves the third of the
    half, four times the fourth of that (n!/k!), and two letters doubled halve them twice."""
    r = Result("Houses of a word with a letter repeated: n!/k!", "sulam-haaliyah 3.3-3.27")
    fid = "sulam-houses-repeated"
    for addr_count, words, word, n in [("3.8", "אב\"ב מתגלגלת ג\"פ", "אבב", 3),
                                       ("3.10", "אבג\"ג מתגלגלת י\"ב פעמים", "אבגג", 12),
                                       ("3.13", "אבגד\"ד מתגלגלת ס' פעמים", "אבגדד", 60),
                                       ("3.15", "אבגדה\"ה מתגלגלת ש\"ס פעמים", "אבגדהה", 360),
                                       ("3.16", "תתגלגל אלא ד' פעמים שהוא שליש החצי", "אבבב", 4),
                                       ("3.18", "אבדד\"ד תתגלגל כ' פעמים ... השליש מן חצי גלגלו", "אבדדד", 20),
                                       ("3.20", "אדדד\"ד לא יעשה כי אם הרביעית מן כ' שהוא ה' פעמים", "אדדדד", 5),
                                       ("3.22", "אאב\"ב לא תתגלגל אלא ו' פעמים", "אאבב", 6),
                                       ("3.24", "אבבד\"ד ... תתגלגל כי אם ל' פעמים", "אבבדד", 30),
                                       ("3.26", "אאבבג\"ג תתגלגל צ' פעמים", "אאבבגג", 90)]:
        found = all(quoted("sulam-haaliyah", addr_count, w) for w in words.split(" ... "))
        r.need(found and multiset_count(word) == n, f"{word}: {n} ({addr_count}: {words})",
               f"{word}: the text says {n}, n!/k! = {multiset_count(word)}; words found: {found}")
    for addrs, word in [(["3.9"], "אבב"), (["3.11", "3.12"], "אבגג"), (["3.14"], "אבגדד"),
                        (["3.16"], "אבגדהה"), (["3.17"], "אבבב"), (["3.19"], "אבדדד"),
                        (["3.21"], "אדדדד"), (["3.23"], "אאבב"), (["3.25"], "אבבדד"),
                        (["3.27"], "אאבבגג")]:
        printed = [base(g) for a in addrs for g in groups(para("sulam-haaliyah", a))]
        printed = [g for g in printed if len(g) == len(word) and set(g) <= set(word) | set("בגדה")]
        want = distinct_houses(word)
        label = f"{word} ({', '.join(addrs)})"
        wrong, missing = settle(r, label, fid, addrs[0], *list_against(want, printed))
        r.need(not wrong and not missing and len(printed) == len(want),
               f"{label}: all {len(want)} written" + ("" if len(set(printed)) == len(printed)
                                                       else ", but for the slips above"),
               f"{label}: {len(printed)} printed for {len(want)}; not as the rule: {wrong or '-'}; "
               f"missing: {missing or '-'}")
    return r


# --- the gates -----------------------------------------------------------------------

def table_rows(text: str) -> list[list[list[str]]]:
    """A ⟦טבלה⟧ as rows (split on ' / '), each row's halves (split on '‖'), each half's cells."""
    body = re.sub(r"<[^>]+>", " ", text)
    body = body[body.index("⟦טבלה:") + len("⟦טבלה:"):body.rindex("⟧")]
    return [[[base(c) for c in half.split("|") if base(c)] for half in row.split("‖")]
            for row in body.split(" / ")]


@check
def gates_square_sulam():
    """סולם העליה פרק ד' sets the 462 gates in a square of 21 rows. Row r is the wheel of the 22
    letters at one step: from each letter the letter r places on, round the wheel (ספר יצירה
    ב:ד "קבועות בגלגל"). Where the step does not pass ת the gate stands in the order of the
    alphabet (ישר: the right triangle, 22-r gates); where it passes ת and comes round to א the
    gate is reversed (הפוך: the left triangle, r gates, printed upside down, read with the book
    turned). So the 231 straight and the 231 reversed are every ordered pair once ("פנים ואחור"),
    and each row, right and left together, is 22 ("שמימין מאריך מקצר השמאל")."""
    fid = "sulam-462-gates-square"
    f = figure(fid)
    r = Result("The square of the 462 gates", f"sulam-haaliyah {f['at']} (page {f['page']})")
    rows = table_rows(para("sulam-haaliyah", f["at"]))
    slips = known_slips(fid)
    r.need(len(rows) == 21 and all(len(row) == 2 for row in rows),
           "21 rows, each a right (upright) and a left (upside-down) part",
           f"{len(rows)} rows; parts per row: {[len(row) for row in rows]}")
    seen_slips, gates_read = set(), []
    for n, (up, inv) in enumerate(rows, start=1):
        want_up = [LETTERS[i] + LETTERS[i + n] for i in range(22 - n)]
        # the reversed gates, as the turned page shows them (the smaller letter first): from
        # LETTERS[j + 22 - n] the step n comes round to LETTERS[j]
        want_inv = [LETTERS[j] + LETTERS[j + 22 - n] for j in range(n)]
        for side, have, want in (("upright", up, want_up), ("inverted", inv, want_inv)):
            if len(have) != len(want):
                r.bad(f"row {n} {side}: {len(have)} cells, the rule gives {len(want)}")
                continue
            for c, (h, w) in enumerate(zip(have, want), start=1):
                if h == w:
                    continue
                if slips.get((n, side, c)) == h:
                    seen_slips.add((n, side, c))
                else:
                    r.bad(f"row {n}, {side} {c}: printed {h}, the rule gives {w}")
        gates_read += want_up + [w[::-1] for w in want_inv]
    r.need(len(gates_read) == 462 and len(set(gates_read)) == 462
           and set(gates_read) == {a + b for a in LETTERS for b in LETTERS if a != b},
           "the rule's 231 straight and 231 reversed are the 462 ordered pairs, each once",
           "the rule's gates are not the 462 ordered pairs")
    r.need(all(len(up) + len(inv) == 22 for up, inv in rows),
           "every row 22 together: as the right lengthens the left shortens (5.7)",
           "a row is not 22 together")
    r.need(len(rows[0][0]) == 21 and len(rows[-1][1]) == 21,
           "the top row long on the right (21), the bottom row long on the left (21) (5.7)",
           "the long rows are not where 5.7 puts them")
    starts = all(up[0][0] == "א" and up[-1][-1] == "ת" for up, _ in rows)
    backs = all(inv[-1][-1] == "ת" and inv[0][0] == "א" for _, inv in rows)
    r.need(starts and backs and quoted("sulam-haaliyah", "5.10", "יוצאים ובנויים על אות האל\"ף"),
           "every row opens with א and ends with ת on the right; on the left, read back from the "
           "left, it opens with ת and ends with א (5.10)",
           "a row does not open and close as 5.10 says")
    for key in sorted(set(slips) - seen_slips):
        r.bad(f"row {key[0]}, {key[1]} {key[2]}: registered as a slip of the print, not found")
    if seen_slips:
        r.ok(f"{len(seen_slips)} cells as the page prints them against the rule, each seen on the "
             f"page and registered (sources/figures.yaml {fid}): " +
             "; ".join(f"row {n} {side} {c}" for n, side, c in sorted(seen_slips)))
    return r


# --- חילוק ופירוד -------------------------------------------------------------------

# The sections of שערי צדק's דרך החילוק: which paragraphs, what the parts are, and how a
# letter counts there. In the tens a final ך is כ written at the end of a group (עך = 70+20,
# 7.18); among the hundreds the finals count 500-900 (ךק = 600, 7.32), and the head א' after
# them is the thousand (ץק = 1000, 7.41).
DIVISION_SECTIONS = [
    ("units", [f"6.{i}" for i in range(2, 22)], range(1, 10), False),
    ("tens", [f"7.{i}" for i in range(3, 22)], range(10, 100, 10), False),
    ("hundreds", [f"7.{i}" for i in range(22, 28)], range(100, 500, 100), True),
    ("finals", [f"7.{i}" for i in range(29, 40)], range(100, 900, 100), True),
    ("the thousand", [f"7.{i}" for i in range(40, 43)], range(100, 1000, 100), True),
]


def division_lists(work: str, addrs: list[str], part_values: set[int], great: bool,
                   thousand: bool = False) -> dict[tuple[str, int], tuple[str, list[str]]]:
    """The divisions as printed: a head (one letter and ') followed by its groups, possibly over
    several paragraphs (a head may end the paragraph before its list). A group is a word made
    only of letters whose value is one of the parts; the text's own words between are passed.
    Each head comes with the address where its groups begin."""
    def val(ch: str) -> int:
        if great and ch in FINAL_VALUE:
            return FINAL_VALUE[ch]
        return VALUE[FINALS.get(ch, ch)]
    out: dict[tuple[str, int], tuple[str, list[str]]] = {}
    head = None
    for a in addrs:
        for tok in S.clean(para(work, a)).replace("⟧", " ").split():
            t = tok.strip(".,:;")
            g = plain(t)
            if t.endswith("'") and len(g) == 1:
                n = 1000 if thousand and g == "א" else val(g)
                head = (g, n)
                out.setdefault(head, ("", []))
            elif head and len(g) >= 2 and all(val(ch) in part_values for ch in g):
                at, gs = out[head]
                out[head] = (at or a, gs + [g])
    return out


@check
def divisions_shaarei_tzedek():
    """Each letter divided into letters of its own rank whose number adds up to it, every way
    but one: no division in which one letter stands four times or more."""
    r = Result("A letter divided into letters of equal number (units, tens, hundreds)",
               "shaarei-tzedek 6.1-7.42")
    work = "shaarei-tzedek"
    left_out = 0
    for name, addrs, parts, great in DIVISION_SECTIONS:
        lists = division_lists(work, addrs, set(parts), great, thousand=(name == "the thousand"))
        for (head, n), (at, printed) in lists.items():
            if not printed:
                continue
            def vals(g):
                return tuple(sorted(((FINAL_VALUE[ch] if great and ch in FINAL_VALUE
                                      else VALUE[FINALS.get(ch, ch)]) for ch in g), reverse=True))
            have = [vals(g) for g in printed]
            every = {q for q in partitions(n, parts) if q != (n,)}
            rule = {q for q in every if max(Counter(q).values()) < 4}
            left_out += len(every - rule)
            wrong_sum = [g for g, q in zip(printed, have) if sum(q) != n]
            beyond = sorted({q for q in have if q in every and q not in rule})
            c = Counter(have)
            twice = [letters_of(q) for q in c for _ in range(c[q] - 1)]
            missing = [letters_of(q) for q in sorted(rule - set(have), key=lambda q: (len(q), q))]
            label = f"{head}' ({n}, {name})"
            twice, missing = settle(r, label, "shaarei-tzedek-divisions", at, twice, missing)
            r.need(not wrong_sum and not twice and not missing and not beyond,
                   f"{label}: all {len(rule)} divisions",
                   f"{label}: printed {len(printed)} for {len(rule)}; not adding up to {n}: "
                   f"{wrong_sum or '-'}; twice: {twice or '-'}; missing: {missing or '-'}; "
                   f"with a letter four times: {[letters_of(q) for q in beyond] or '-'}")
    r.ok(f"left out in every rank: the divisions with one letter four times or more "
         f"({left_out} in all), none of them printed")
    return r


# --- חיבור, the reckonings -------------------------------------------------------------

@check
def composition_shaarei_tzedek():
    r = Result("Composition: the sums of the alphabet and what they equal", "shaarei-tzedek 8.1")
    w = "shaarei-tzedek"
    s1 = sum(range(1, 11))
    r.need(quoted(w, "8.1", "חבר מא' ועד יו\"ד יעלה נ\"ה") and s1 == gematria("נה"),
           f"א to י: {s1} = נ\"ה", f"א to י: {s1}")
    s2 = sum(VALUE[ch] for ch in LETTERS[LETTERS.index("כ"):])
    r.need(quoted(w, "8.1", "מכ\"ף עד תי\"ו יעלה אלף וארבע מאות וארבעים") and s2 == 1440,
           f"כ to ת: {s2}", f"כ to ת: {s2}, not 1440")
    r.need(thousands_to_units(s2) == gematria("אמת"),
           f"1440 with the thousand returned to units: {thousands_to_units(s2)} = אמ\"ת",
           f"1440 -> {thousands_to_units(s2)}, not אמת ({gematria('אמת')})")
    total = s1 + s2 + 500 + 600 + 700 + 800 + 900
    t = thousands_to_units(total)
    r.need(quoted(w, "8.1", "יהיה הכל טצ\"ץ") and t == 999,
           f"with מנצפ\"ך at 500-900: {total}, the thousands returned: {t} = טצ\"ץ (9+90+900)",
           f"with the finals: {total} -> {t}")
    for phrase, words in [("מטטרו\"ן ש\"ר הפנ\"ים", ["מטטרון", "שר", "הפנים"]),
                          ("שכב\"ת עז\"ר", ["שכבת", "עזר"])]:
        v = [gematria(x) for x in words]
        r.need(quoted(w, "8.1", phrase) and sum(v) == 999,
               f"{phrase}: {' + '.join(map(str, v))} = {sum(v)}",
               f"{phrase}: {' + '.join(map(str, v))} = {sum(v)}, not 999")
    return r


# --- חילוף ותמורה -----------------------------------------------------------------------

@check
def substitution_ayak():
    r = Result("אי\"ק: units into tens, tens into hundreds", "shaarei-tzedek 9.1")
    w = "shaarei-tzedek"
    r.need(quoted(w, "9.1", "האחדים מתחלפים בעשרות והעשרות במאות"), "the rule is in the text",
           "the rule's words were not found")
    for src, printed in [("יהוה", "קנסנ"), ("אלהינו", "ישנקךס")]:
        r.need(quoted(w, "9.1", printed[:3]) and ayak(src) == printed,
               f"{src} -> {ayak(src)}", f"{src} -> {ayak(src)}, printed {printed}")
    return r


# --- the Names of חיי העולם הבא (course/notes/chayei-haolam-haba-names.md) --------------------

CHB, GROSS, MAF = "chayei-haolam-haba", "chayei-haolam-haba-gross", "mafteach-hashemot-pdf"


def the72() -> list[str]:
    """The 72 as מפתח השמות prints them, read from the page cell by cell (figure mafteach-hashemot-72)."""
    return [base(x) for x in S.clean(para("mafteach-hashemot", "L39298")).split()]


def maf_table(addr: str) -> list[str]:
    body = re.search(r"⟦טבלה: (.*?)⟧", S.clean(para(MAF, addr)), re.S).group(1)
    return [base(c) for row in body.split(" / ") for c in row.split("|")]


def gross_text(first: str, last: str) -> str:
    ks = list(S.paragraphs(GROSS))
    return " ".join(S.clean(para(GROSS, k)) for k in ks[ks.index(first):ks.index(last) + 1])


@check
def name72_letters():
    r = Result("The 72-letter Name: three verses, 216 letters, 21 kinds", "chayei-haolam-haba 1.34-1.35, 1.101-1.102, 1.164")
    N = the72()
    r.need(quoted(CHB, "1.34", "יוצא מן הפסוק ויסע ישר ומן פסוק ויבא הפוך ומן פסוק ויט ישר"),
           "1.34: from ויסע straight, ויבא reversed, ויט straight", "1.34's words not found")
    a, b, c = unweave(N)
    r.need(len(N) == 72 and len(a) == len(b) == len(c) == 72 and weave(a, b, c) == N,
           "the 72 names unwoven give three verses of 72 letters each, and woven back give the 72 "
           "(1.164 'ג' פסוקים שווים במספר אותיותיהם שהם ע\"ב ע\"ב ע\"ב')",
           "the names do not unweave into three verses of 72")
    r.ok(f"the first verse read from the heads of the names: {a[:24]}…")
    cnt = Counter("".join(N))
    r.need(len(cnt) == 21 and "ג" not in cnt and quoted(CHB, "1.164", "אין בכל אותיותיו אות ג' אבל יש בו כ\"א אותיות"),
           "21 kinds of letter, no ג (1.164 'אין בכל אותיותיו אות ג' אבל יש בו כ\"א אותיות')",
           f"{len(cnt)} kinds, ג {'in' if 'ג' in cnt else 'not in'} the Name")
    once = sorted(k for k, v in cnt.items() if v == 1)
    r.need(once == ["ט", "צ"] and quoted(CHB, "1.164", "ב' האותיות לבד לא נכפלו והם צ\"ט"),
           "only ט and צ stand once (1.164 'ב' האותיות לבד לא נכפלו והם צ\"ט'); every other letter repeats",
           f"letters standing once: {once}")
    n = sum(cnt.values())
    r.need(n == 216 == gematria("ירו"), "216 letters = ירו (1.101 'עולים כולם יחד רי\"ו אותיות')", f"{n} letters")
    r.need(5 * n == 1000 + gematria("נכי") and quoted(CHB, "1.101", "ה' פעמים"),
           "five times 216 = 1080 = אנכי with א as a thousand (1.101 'עולה הכל אנכי פי' אלף נכ\"י')",
           f"5 × {n} = {5 * n}")
    r.need(thousands_to_units(10 * n) == gematria("בצלם") and quoted(CHB, "1.102", "יוד פעמים רי\"ו סודם בצלם"),
           "ten times 216 = 2160, its thousands counted as units 2+160 = 162 = בצלם (1.102 'יוד פעמים רי\"ו סודם בצלם')",
           f"10 × 216 = {10 * n}, as units {thousands_to_units(10 * n)}, בצלם = {gematria('בצלם')}")
    return r


@check
def name72_breaths():
    r = Result("Saying the 72: six names in eighteen breaths, twelve sets", "chayei-haolam-haba 1.169-1.176")
    N = the72()
    first6 = "והו ילי סיט עלמ מהש ללה"
    r.need(quoted(CHB, "1.169", first6) and quoted(CHB, "1.169", "ששה ששה שמות משמות הקדושים בשמונה-עשר נשימות")
           and [base(x) for x in first6.split()] == N[:6] and 6 * 3 == 18,
           "1.169: the first six names, said 'ששה ששה ... בשמונה-עשר נשימות': six names of three letters, "
           "a breath to each letter", "1.169's words or the first six names differ")
    second = "נת\"ה הא\"א יר\"ת שא\"ה רי\"י או\"מ לכ\"ב וש\"ר"
    r.need(quoted(CHB, "1.170", second) and [base(x) for x in second.split()] == N[24:32],
           "1.170: 'מפסוק שני' begins נתה … ושר, the 25th to the 32nd names: the 'verse' here is a third of the "
           "72, the second band of three rows (1.108)", "1.170's list is not names 25-32")
    r.need(len(N) // 6 == 12 and quoted(CHB, "1.172", "סוד י\"ב נשימות הוא ע\"ב שמות"),
           "the 72 said six at a time are twelve sets: 'סוד י\"ב נשימות הוא ע\"ב שמות' (1.172)", "not twelve sets")
    r.need(12 + 6 == 18 and quoted(CHB, "1.176", "ויהיה אז ח\"י נשימות"),
           "twelve breaths and a house of six more make ח\"י, eighteen (1.176)", "1.176's words not found")
    third = "והו דני החש עממ ננא נית"
    r.need(quoted(CHB, "1.181", third) and [base(x) for x in third.split()] == N[48:54],
           "1.181: 'מן הפסוק השלישי ... וזהו התחלתו והו דני החש עממ ננא נית', names 49-54: the practice goes "
           "through the three bands in order", "1.181's list is not names 49-54")
    r.need(quoted(CHB, "1.170", "שתנשום בכל אות ואות, נשימה נמשכת אחר הניקוד אשר בה")
           and quoted(CHB, "1.171", "בין כל אות ואות יש לך רשות להמתין, לתקן עצמך ולנשום כשיעור שלש נשימות"),
           "a breath is one letter, drawn out on its vowel (1.170); between letters, rest up to three breaths "
           "(1.171): so six names are eighteen breaths (1.169)", "1.170-1.171's words not found")
    r.need(quoted(CHB, "1.176", "ושני בתים יש (ל)י\"ב נשימות וסודם ו\"ו, כלומר ששה ששה"),
           "1.176 counts breaths in houses of six (ו = 6): two houses are the twelve breaths, a third makes ח\"י, "
           "the eighteen of six names", "1.176's words not found")
    return r


@check
def name72_vowels():
    r = Result("The five vowels of the 72's letters", "chayei-haolam-haba 1.170")
    classes = [("ראשון", "י' ק'"), ("שני", "א ד ו ז כ ל ס ע צ ת"), ("שלישי", "ב ה ח ט מ פ ר"),
               ("רביעי", "והוא ש"), ("חמישי", "והיא נ")]
    found = [quoted(CHB, "1.170", w) for _, w in classes]
    r.need(all(found), "the five classes are in the text as listed", f"not found: {[c for c, f in zip(classes, found) if not f]}")
    sets = [set(base(w).replace("וה", "") if w.startswith("וה") else base(w)) for _, w in classes]
    sets[3], sets[4] = {"ש"}, {"נ"}
    allc = set().union(*sets)
    r.need(sum(map(len, sets)) == 21 and allc == set("".join(the72())),
           "2 + 10 + 7 + 1 + 1 = 21: the five classes divide the 21 letters of the Name, each letter in one",
           f"the classes cover {sorted(allc)}")
    r.need(quoted(CHB, "1.170", "והיא אות ג' וניקודה ג' כניקוד שין"),
           "ג, absent from the Name, takes the fourth vowel with ש (1.170)", "ג's vowel not found")
    fig = figure("chayei-haolam-haba-vowels")["rows"]
    r.ok("the points as Gross's page prints them (figure chayei-haolam-haba-vowels, read 2026-12-08; the typed "
         "copy lost them): order " + ", ".join(fig["order"]) + "; " +
         "; ".join(f"{k}: {v}" for k, v in fig["classes"].items()))
    r.ok("the sign 'פִּתּוּחֵי חֹתָם' holds each of the five vowels once: פִּ hirik, תּוּ shuruk, חֵי tzere, חֹ holam, "
         "תָם kamatz (the 'נוטריקון' of 1.170)")
    moves = [("1.171", "ואח\"כ כאשר תמשיך תנועות האות בהזכרה, תניע ראשך לצד מעלה", "holam: the head rises"),
             ("1.178", "והנע ראשך מהשמאל אל הימין", "kamatz: from left to right"),
             ("1.178", "ונענע ראשך מהימין אל השמאל, היפך מן הקמץ", "tzere: from right to left"),
             ("1.179", "ונענע לראשך למטה כצורת המשתחווה", "hirik: down, bowing"),
             ("1.179", "ואל תעלה ראשך ואל תורידהו, כי אם הכל בדרך ישרה", "shuruk: straight ahead"),
             ("1.180", "המלכת את השם בשש קצוות העולם", "the five make the six ends of the world")]
    found = [quoted(CHB, a, w) for a, w, _ in moves]
    r.need(all(found), "the head moves with the vowel: " + "; ".join(f"{m} ({a})" for a, _, m in moves),
           f"not found: {[m for (a, w, m), f in zip(moves, found) if not f]}")
    r.ok("a reading the page bears out: each letter takes the vowel of its own name (יוֹד קוֹף; אָלֶף דָּלֶת ...; "
         "בֵּית הֵא ...; שִׁין and גִּימֶל; נוּן): the classes fit it for all 22 letters, ג included")
    return r


def fifty_four_entries(text: str) -> list[tuple[str, list[tuple[str, str]]]]:
    """'<word> יוצא <letter> של <name> ×4' → (word, [(letter, name)])."""
    out = []
    for word, rest in re.findall(r"(\S+) יוצא ((?:\S+ של \S+\s*){4})", text):
        parts = re.findall(r"(\S+) של (\S+)", rest)
        out.append((base(word), [(base(l)[:1], base(n)) for l, n in parts]))
    return out


def fifty_four_data() -> dict:
    """The 54 of 1.35-1.90 as the check settles them (the typed copy, its slips read right in Gross,
    the registered slips set right), and the cell of the 216 each letter is taken from."""
    N = the72()
    grid = letter_grid(N)
    typed = fifty_four_entries(" ".join(S.clean(para(CHB, f"1.{i}")) for i in range(37, 91)))
    gross = fifty_four_entries(gross_text("L15042", "L15096"))
    names_at = {}
    for row, names in enumerate(name_grid(N)):
        for col, n in enumerate(names):
            names_at.setdefault(n, []).append((row, col))

    def fits(word, parts):
        return (len(word) == 4 and "".join(l for l, _ in parts) == word
                and all(n in names_at and l in n for l, n in parts))
    alias = {base(e["printed"]): base(e["rule"]) for e in figure("chayei-haolam-haba-54").get("print_errors") or []
             if seen(e)}
    used_alias = set()

    def fixed(parts):
        out = []
        for l, n in parts:
            if n not in names_at and n in alias:
                used_alias.add(n)
                n = alias[n]
            out.append((l, n))
        return out

    def gross_like(parts):
        """Gross's entry with at least three of the same four names (its heading word may be damaged
        by the OCR, so the word is taken from the letters it lists)."""
        want, letters = Counter(n for _, n in parts), Counter(l for l, _ in parts)
        best = max(gross, key=lambda e: (sum((Counter(n for _, n in e[1]) & want).values()),
                                         sum((Counter(l for l, _ in e[1]) & letters).values())))
        if sum((Counter(n for _, n in best[1]) & want).values()) >= 3:
            return "".join(l for l, _ in best[1]), best[1]
        return None
    final, slips, bad = [], [], []
    for w, parts in typed:
        parts = fixed(parts)
        if fits(w, parts):
            final.append((w, parts))
            continue
        g = gross_like(parts)
        if g and fits(g[0], fixed(g[1])):
            slips.append(f"{w} ← {' '.join(n for _, n in parts)} (typed); Gross: {g[0]} ← {' '.join(n for _, n in g[1])}")
            final.append((g[0], fixed(g[1])))
        else:
            bad.append(f"{w}: {parts} fits the rule in neither copy")
            final.append((w, parts))
    # every letter of the 216 used once: match each letter to a cell of its source name
    slots = []
    for w, parts in final:
        for l, n in parts:
            slots.append([(row, 3 * col + k) for row, col in names_at.get(n, []) for k in range(3)
                          if grid[row][3 * col + k] == l])
    match: dict[tuple, int] = {}

    def aug(i, seen_):
        for cell in slots[i]:
            if cell not in seen_:
                seen_.add(cell)
                if cell not in match or aug(match[cell], seen_):
                    match[cell] = i
                    return True
        return False
    got = sum(aug(i, set()) for i in range(len(slots)))
    cells = {i: cell for cell, i in match.items()}
    return dict(N=N, grid=grid, typed=typed, gross=gross, names_at=names_at, final=final, slips=slips,
                bad=bad, used_alias=used_alias, slots=slots, match=match, got=got,
                cells=[cells.get(i) for i in range(len(slots))])


@check
def fifty_four():
    r = Result("The 54 names from the four corners of the 72", "chayei-haolam-haba 1.35, 1.37-1.90; Gross pp. יב-טז")
    r.need(quoted(CHB, "1.35", "וממנו יוצא בד' זוויותיו שם המתחיל מדתו ואחריו מהוה ואחריו המין"),
           "1.35: from the 72 'בד' זוויותיו', beginning מדתו, מהוה, המין", "1.35's words not found")
    d = fifty_four_data()
    N, grid, typed, gross, names_at = d["N"], d["grid"], d["typed"], d["gross"], d["names_at"]
    final, slips, used_alias, slots, got = d["final"], d["slips"], d["used_alias"], d["slots"], d["got"]
    r.need(len(typed) == len(gross) == 54, "54 names in each copy", f"typed {len(typed)}, Gross {len(gross)}")
    for b in d["bad"]:
        r.bad(b)
    r.ok(f"{len(final) - len(slips)} of 54 as the typed copy gives them: each word's four letters are "
         "the letters it names, each in the name of the 72 it names")
    if slips:
        r.ok(f"{len(slips)} slips of the typed copy, read right in Gross and fitting the rule: " + "; ".join(slips))
    for e in figure("chayei-haolam-haba-54").get("print_errors") or []:
        if base(e["printed"]) in used_alias:
            r.ok(f"known, seen on the page {e['seen']} (sources/figures.yaml chayei-haolam-haba-54): {e['where']} "
                 f"name {e['printed']} where the 72 has {e['rule']}")
    r.need(got == 216 == len(slots),
           "every one of the 216 letters of the 72 is taken once and once only: 54 × 4 = 216 = 72 × 3",
           f"{got} of {len(slots)} letters placed on distinct cells")
    # the shape: the four names of the 72 each word draws on
    kinds = Counter()
    other = []
    for w, parts in final:
        opts = [names_at[n] for _, n in parts]
        shape = None
        for choice in __import__("itertools").product(*opts):
            q = set(choice)
            rw, cl = min(q)
            if len(q) == 4 and q == {(rw, cl), (rw, 7 - cl), (8 - rw, cl), (8 - rw, 7 - cl)}:
                shape = "corners"
                break
            if len(q) == 4 and all(x[0] == 4 for x in q) and {c for _, c in q} == {cl, 7 - cl, *(7 - c for _, c in q)}:
                shape = "middle row"
        kinds[shape or "other"] += 1
        if not shape:
            other.append(w + " " + "/".join(f"{n}{names_at[n][0]}" for _, n in parts))
    orbit = 0                      # the same at the level of letters: the grid's two mirrors
    for w, parts in final:
        opts = [[(rw, 3 * cl + k) for rw, cl in names_at[n] for k in range(3) if grid[rw][3 * cl + k] == l]
                for l, n in parts]
        for choice in __import__("itertools").product(*opts):
            q = set(choice)
            rw, j = min(q)
            if len(q) == 4 and (q == {(rw, j), (rw, 23 - j), (8 - rw, j), (8 - rw, 23 - j)} or
                                (all(x[0] == 4 for x in q) and {23 - x[1] for x in q} == {x[1] for x in q})):
                orbit += 1
                break
    r.ok(f"{orbit} of the 54 take exactly an orbit of the grid's two mirrors at the level of letters (rows r "
         "and 8−r, letter-columns j and 23−j; in the middle row two such pairs). The mirrors give 192 / 4 = 48 "
         "orbits off the middle row and 12 pairs in it, which make 6 words: 48 + 6 = 54")
    r.ok(f"{kinds['corners']} of the 54 draw on four names standing at the corners of one rectangle about "
         "the centre of the 9 × 8 grid of 1.108 (rows r and 8−r, columns c and 7−c), the first, מדתו, on the "
         f"grid's own four corners; {kinds['middle row']} on four names of the middle row, two and two "
         "about its centre")
    mirror = kinds["corners"]
    if other:
        r.todo(f"{len(other)} draw on names in another figure (row, column from 0): " + "; ".join(other))
    r.todo("the order of the four letters within each word, and the order of the 54, are not yet found")
    return r


@check
def twelve_word_name():
    r = Result("The name of twelve words: the orders of יהוה", "chayei-haolam-haba 1.32-1.33, 1.210; Gross p. יא")
    rows = figure("chayei-haolam-haba-12")["rows"]
    words = [base(w) for row in rows for w in row]
    r.need(quoted(CHB, "1.32", "שם בן י\"ב אותיות זה רצה לומר י\"ב תיבות"),
           "1.32: the twelve are words ('רצה לומר י\"ב תיבות')", "1.32's words not found")
    r.need(sorted(words) == distinct_permutations("יהוה"),
           "the figure's twelve words are every order of יהוה, each once (4!/2! = 12): 'אלו השמות התחייבו "
           "לפי צירופם מן השם המיוחד' (1.33)", f"the figure's words are not the twelve orders: {words}")
    r.need(sum(map(gematria, words)) == 312 == gematria("שיב") and sum(map(len, words)) == 48
           and quoted(CHB, "1.210", "צירופם י\"ב ומספרים שי\"ב ואותיותיהם מ\"ח"),
           "twelve combinations, their number 12 × 26 = 312, their letters 48 (1.210 'צירופם י\"ב ומספרים "
           "שי\"ב ואותיותיהם מ\"ח')", "1.210's reckoning does not hold")
    return r


@check
def forty_two_name():
    r = Result("The name of 42 letters: Genesis 1:1-2 from its ב to the ב of ובהו", "chayei-haolam-haba 1.33; pardes-rimonim 21.12.3-6; Gross p. יא")
    r.need(quoted(CHB, "1.33", "מן ב' של בראשית עד ב' של בוהו"), "1.33: 'מן ב' של בראשית עד ב' של בוהו'",
           "1.33's words not found")
    w = "pardes-rimonim"
    verse = "בראשית ברא אלה ימאת הש מימואת הארצוה ארצהית התהווב"
    names = "אבגיתץ קרע שטן נגדיכש בטרצתג חקבטנע יגלפזק שקוצית"
    r.need(quoted(w, "21.12.3", verse) and quoted(w, "21.12.3", names),
           "פרדס רמונים 21.12.3 quotes the verse regrouped and the name, from the תיקונים", "the quotation was not found")
    v = base(verse)
    r.need(len(v) == 42 and v[0] == "ב" and v[-1] == "ב",
           "from the ב of בראשית to the ב of ובהו is 42 letters exactly", f"{len(v)} letters")
    heads = [base(x)[0] for row in figure("chayei-haolam-haba-42")["rows"] for x in row]
    r.need("".join(heads) == base(names),
           "Gross's figure is the 42 as seven rows of six, each letter the head of a word (אנא בכח גדלת ימינך "
           "תתיר צרורה …), its heads the letters פרדס רמונים gives", f"heads {''.join(heads)}")
    r.need(quoted(w, "21.12.5", "ויש בזה קצת בלבול") and quoted(w, "21.12.5", "ג' ידות"),
           "פרדס רמונים gives no rule from the verse's letters to the name's: 'הנה בפירוש שמוצא השם הזה הוא מפסוק "
           "בראשית עד ב' של ובה\"ו, ויש בזה קצת בלבול' (21.12.5); Abulafia: 'והוא נודע מצירופו ויוצא מן פסוק ראשון "
           "שבתורה' (1.33)", "21.12.5's words not found")
    hands = ["בראשיתבראאלהימ", "אתהשמימואתהארצ", "והארצהיתהתהווב"]
    r.need("".join(hands) == v and all(len(h) == 14 == gematria("יד") for h in hands),
           "what it gives instead is the verse in 'ג' ידות', three hands of 14 = יד: 'בראשית ברא אלה ימ' (יד הגדולה), "
           "'אתהש מימואתהא רצ' (יד רמה), 'והארצה יתהתהו וב' (יד החזקה), 21.12.5", "the hands are not 3 × 14")
    end = base("ולכל היד החזקה ולכל המורא הגדול אשר עשה משה לעיני כל")
    r.need(len(end) == 42 and quoted(w, "21.12.6", "ולכל היד החזקה"),
           "and the same 42 at the Torah's end, 'ולכל היד החזקה … לעיני כל' (Deut. 34:12 to before ישראל), again "
           "three hands of 14 (21.12.6): the Torah opens and closes with 42 letters", f"{len(end)} letters")
    A = "אבגדהוזחטיכלמנסעפצקרשת"
    N = base(names)
    shift = {(A.index(n) - A.index(c)) % 22 for c, n in zip(v, N)}
    atb = sum(A[21 - A.index(c)] == n for c, n in zip(v, N))
    alb = sum(A[(A.index(c) + 11) % 22] == n for c, n in zip(v, N))
    sums = [(gematria(v[6 * i:6 * i + 6]), gematria(N[6 * i:6 * i + 6])) for i in range(7)]
    r.ok(f"tested here, letter against letter: no single shift (the shifts are {len(shift)} different), את\"בש fits "
         f"{atb} of 42, אל\"בם {alb}, and no word of six has the number of its six letters of the verse "
         f"({sum(a == b for a, b in sums)} of 7); ten of the name's letters (ג ד ז ח ט כ נ ע פ ק) are not in the verse at all")
    r.todo("a letter-by-letter derivation, if any source gives one: none in the library does; the sources give the "
           "place (the verse), the count (42 = 3 hands of 14) and the name, and say no more")
    return r


@check
def seals_yhv():
    r = Result("The six seals of יה\"ו, straight and inverted", "chayei-haolam-haba 1.198-1.209; Gross pp. פז-פח; sefer-yetzirah 1.13")
    f = figure("chayei-haolam-haba-seals")["rows"]
    st, inv, sy, full = f["straight"], f["inverted"], f["sefer-yetzirah"], f["full"]
    axes = [("up", "down"), ("front", "back"), ("right", "left")]
    r.need(sorted(st.values()) == distinct_permutations("יהו"), "the six seals are the six orders of יהו, each once",
           f"seals {sorted(st.values())}")
    r.need(all(st[x][0] == st[y][0] and st[x][1:] == st[y][:0:-1] for x, y in axes),
           "the two ends of each axis begin with the same letter and swap the other two: up/down י, "
           "front/back ה, right/left ו", "the axes do not pair so")
    r.need(all(inv[x] == st[y] and inv[y] == st[x] for x, y in axes),
           "the inverted form ('צורת ההפך') puts each seal at the other end of its axis", "the inverted form is not the swap")
    r.need(st == sy, "the straight form is ספר יצירה as Abulafia quotes it (Gross p. פז)", "straight ≠ his ספר יצירה")
    gra = {"up": "יהו", "down": "יוה", "front": "היו", "back": "הוי", "right": "ויה", "left": "והי"}
    r.need(all(quoted("sefer-yetzirah", "1.13", w) for w in ["למעלה וחתמו ביה\"ו", "לפניו וחתמו בהי\"ו",
                                                             "לאחריו וחתמו בהו\"י"]),
           "ספר יצירה 1.13 in the library (the Gra's text): east היו, west הוי", "1.13's words not found")
    diff = [k for k in gra if gra[k] != sy[k]]
    r.need(diff == ["front", "back"],
           "Abulafia's ספר יצירה agrees with the Gra's text in four directions; front and back are exchanged "
           "(his מזרח הו\"י, מערב הי\"ו): a difference of the recensions, not a slip", f"differ in {diff}")
    r.need(sum(map(gematria, st.values())) == gematria("עבדים") == 126 and gematria("רבים") == 252,
           "the six seals sum 6 × 21 = 126 = עבדים, both forms 252 = רבים (Gross p. פח 'וסימן מספר אלה "
           "עבדי\"ם ואלה עבדי\"ם ושניהם רבי\"ם')", "the reckoning does not hold")
    r.need(all(full[k] == st[k] + "ה" for k in st) and set(full.values()) <= set(distinct_permutations("יהוה")),
           "with ה added to each ('צייר עתה ו' פעמים ה' לפני השמות הששה להשלים שם המיוחד'), the six seals are "
           "six of the twelve orders of יהוה, those ending in ה", "the full seals are not so")
    typed = {k: base(S.clean(para(CHB, a)).split()[i]) for k, a, i in
             [("up", "1.199", 2), ("down", "1.199", 6), ("front", "1.200", 2), ("back", "1.200", 6),
              ("right", "1.201", 2), ("left", "1.201", 6)]}
    dirs = {"מעלה": "up", "מטה": "down", "פנים": "front", "אחור": "back", "ימין": "right", "שמאל": "left"}
    tinv = {dirs[d]: base(x) for a in range(204, 210) for d, x in re.findall(r"חותם (\S+) (\S+)", S.clean(para(CHB, f"1.{a}")))}
    r.need(tinv == inv, "the typed copy's inverted form (1.204-1.209) is Gross's", f"the typed copy's inverted form: {tinv}")
    if typed != st:
        r.ok("the typed copy's straight form (1.199-1.201) has the six seals in other places "
             f"({', '.join(f'{k} {v}' for k, v in typed.items())}): a slip of that copy; Gross's page gives the "
             "form above")
    r.todo("why each seal goes with its direction, beyond ספר יצירה's assignment; 1.202-1.203's reckonings "
           "(נכה\"ל, עלה) not yet worked")
    return r


@check
def twelve_circles():
    r = Result("The twelve circles of the Name of the essence", "chayei-haolam-haba 1.213-1.216")
    words = distinct_permutations("יהוה")
    r.need(quoted(CHB, "1.213", "י\"ב עיגולים של שם עליון הכולל י\"ב שמות בכל עיגול"),
           "1.213: twelve circles, twelve names in each", "1.213's words not found")
    per = sum(map(len, words))
    r.need(per == 48 == gematria("כוכב") == gematria("יובל") == gematria("חיל")
           and quoted(CHB, "1.213", "מספר כל עיגול מצירוף שלם לפי אותיותיו מ\"ח וסודו כוכ\"ב והוא יוב\"ל ושמו חי\"ל"),
           "a circle of the twelve orders of יהוה has 48 letters = כוכב = יובל = חיל (1.213)", f"{per} letters")
    r.need(sum(map(gematria, words)) == gematria("חדש") and all(gematria(w) == 26 for w in words),
           "each word is 26 ('ותיבותיהם מיוחדת הן כ\"ו') and a circle 312 = חדש ('כל אחד סודו י\"ב חודש')",
           "the circle's number is not חדש")
    r.need(12 * per == gematria("תקעו") and quoted(GROSS, "L18923", "ומספר כל האותיות הם תקע\"ו"),
           "twelve circles × 48 = 576 letters = תקע\"ו (Gross; the typed copy breaks off before it)", "576 does not hold")
    r.need(len(distinct_permutations("אהיה")) == 12 and quoted(CHB, "1.216", "שני שמות הקדושים האלה הם לבדם שמות העצם השלמים"),
           "the second twelve circles are of אהיה, which also has twelve orders (1.216: יהוה and אהיה alone are "
           "'שמות העצם השלמים')", "אהיה's orders are not twelve")
    fig = figure("chayei-haolam-haba-12-circles")["rows"]
    C = [base(w) for row in figure("chayei-haolam-haba-12")["rows"] for w in row]     # the name, row by row
    r.need(sorted(fig["yhvh"].values()) == list(range(12)) and all(fig["yhvh"][k] == i for i, k in enumerate(
        ["א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט", "י", "יא", "יב"])),
           "the twelve circles of יהוה (Gross pp. צ-צא) are the twelve-word name of p. יא read row by row, "
           "turned one word further in each circle: circle א begins יהוה, ב יההו, … יב ההוי. Every word stands "
           "once in every circle and once in every place: a 12 × 12 cyclic square", "the circles are not the turnings")
    D = [base(w) for w in fig["ehyeh_first"]]
    mp = str.maketrans("יו", "אי")
    r.need(D == [w.translate(mp) for w in C],
           "the first circle of אהיה is the same order with its letters for יהוה's (י→א, ו→י, ה stays): both "
           "names are X ה Y ה, and the twelve orders of each follow one pattern", "אהיה's first circle is not the pattern")
    sh = fig["ehyeh"]
    r.need(sorted(sh.values()) == list(range(12)),
           "the twelve circles of אהיה (Gross pp. צד-צה) are again all twelve turnings, each once", "turnings missing")
    out = [k for i, k in enumerate(["א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט", "י", "יא", "יב"]) if sh[k] != i]
    if out:
        r.todo("in אהיה's circles as printed, " + ", ".join(f"{k} holds turning {sh[k] + 1}" for k in out) +
               ": an order of the page or of the figure (to compare with another copy)")
    r.need(12 * 12 == gematria("מוחלין") == gematria("לוחמין") and quoted(CHB, "1.213", "ותמצאם מוחלי\"ן לוחמי\"ן"),
           "the words of the twelve circles, 12 × 12 = 144 = מוחלין = לוחמין ('חבר כל מנין ותיבות התיקון יחד "
           "ותמצאם מוחלי\"ן לוחמי\"ן', 1.213)", "144 does not hold")
    r.need(12 * per == gematria("מלקות") and quoted(GROSS, "L18923", "תקע\"ו סודו מלקו\"ת"),
           "their letters, 576 = תקע\"ו = מלקות (Gross)", "576 ≠ מלקות")
    r.ok(f"'ומספרים ברכת כהנים' and 'עולים ארי\"ם ותמי\"ם' are one number: ברכת כהנים = {gematria('ברכתכהנים')}, "
         f"ארים ותמים = {gematria('ארימותמימ')}")
    r.todo("what 747 counts in the circles, and the other signs of 1.213 (חדש for all the circles, 'וכולם שבע')")
    return r


def ten_names() -> dict[int, list[str]]:
    """The ten names of 72 as Gross prints them in חיי העולם הבא (pp. מב-נא), with the slips
    registered and seen on the page set right (figure chayei-haolam-haba-ten-names)."""
    fig = figure("chayei-haolam-haba-ten-names")
    out = {int(k): [base(w) for w in v] for k, v in fig["rows"].items()}
    for e in fig.get("print_errors") or []:
        m = re.search(r"word (\d+)", e["where"])
        if seen(e) and m and out[int(e["at"])][int(m[1]) - 1] == base(e["printed"]):
            out[int(e["at"])][int(m[1]) - 1] = base(e["rule"])
    return out


def odd_houses(names: list[str]) -> list[list[str]]:
    """The houses of a name printed row by row: the three names one under another in each
    column of a band (1.107: 'הראשון והו והתשיעי הזי ובשבעה עשר שהוא לאו')."""
    return [[names[b * 24 + r * 8 + c] for r in range(3)] for b in range(3) for c in range(8)]


def letters(ws) -> str:
    return "".join(sorted("".join(ws)))


@check
def ten_names_check():
    r = Result("The ten names of 72: five understood, five drawn from them", "chayei-haolam-haba 1.100, 1.105-1.111; Gross pp. מב-נא")
    T = ten_names()
    N = the72()
    r.need(quoted(CHB, "1.106", "מן ויסע יוצא והו ומן והו יוצא האל ומן האל יוצא היו ומן היו יוצא הוד ומן הוד יוצא הול ומן הול יוצא סלה ומן סלה יוצא סמא ומן סמא יוצא סמר")
           and [T[k][0] for k in range(1, 9)] == ["והו", "האל", "היו", "הוד", "הול", "סלה", "סמא", "סמר"],
           "the chain of 1.106, 'מן ויסע יוצא והו ומן והו יוצא האל … ומן סמא יוצא סמר', is the first word of "
           "Gross's pages מב-מט; the ninth opens ווו and the tenth מהמ (pp. נ-נא)", "the openings differ")
    r.need(T[1] == N, "the first is the 72 itself, word for word as מפתח השמות prints it (p. מב)",
           "the first is not the 72")
    r.need(quoted(CHB, "1.107", "ודע כי שם השני הוא יוצא מתוך שלשה שמות מצורפים והם הראשון והו והתשיעי הזי ובשבעה עשר שהוא לאו"),
           "1.107: the second comes from three names together, 'הראשון והו והתשיעי הזי ובשבעה עשר שהוא לאו': "
           "a house, the three names one under another in a column of a band (1.108)", "1.107's words not found")
    for k in (2, 4, 6, 8):
        H = odd_houses(T[k - 1])
        same = [h + 1 for h in range(24) if letters(H[h]) == letters(T[k][3 * h:3 * h + 3])]
        r.need(len(same) == 24,
               f"name {k} ({' '.join(T[k][:3])} …): each of its 24 groups of three is one house of name {k - 1} "
               f"({' '.join(H[0])} …), its nine letters made into three words", f"name {k}: {24 - len(same)} houses differ")
    r.ok("and the words are meant to be read: the second, house by house, runs 'האלוה זיוו כללי לי אדי וטלו לי "
         "אסו מעלה …' (Gross reads it so in his introduction, p. קסט, leaf n2698): these are the five 'מובנים' of 1.100, 'ואמנם הדרכים "
         "החמשה יוצאים מן החמשה וחמשה מהם מובנים'. No one order of the nine letters makes them: the order is chosen "
         "for the words")
    r.need(quoted(CHB, "1.109", "ותחלקהו ג\"כ לשלשה חלקים וכתבהו בשורה הראשונה בתחילתה האל"),
           "1.109: the understood name is divided again into three parts and written in rows as the first was "
           "('ותחלקהו ג\"כ לשלשה חלקים וכתבהו בשורה הראשונה בתחילתה האל … ואחריו יבא שם וטל ואחריו יבא מעל')",
           "1.109's words not found")
    for k in (3, 5, 7):
        L = "".join(T[k - 1])
        w = weave(L[:72], L[72:144], L[144:])
        d = [i + 1 for i in range(72) if w[i] != T[k][i]]
        r.need(not d, f"name {k} is name {k - 1}'s three bands read as three verses and woven as the 72 is woven "
               f"(first letters straight, middles reversed, lasts straight): all 72 in place", f"name {k} differs at {d}")
    fig = figure("chayei-haolam-haba-ten-names")
    for e in fig.get("print_errors") or []:
        r.ok(f"known slip of the print, seen {e['seen']}: name {e['at']}, {e['where']}, prints {e['printed']} for "
             f"{e['rule']} (the next two names were made from {e['rule']})")
    a, b, c = unweave(N)
    r.need(T[9] == [x + y + z for x, y, z in zip(a, b, c)],
           "the ninth is the three verses all straight, not woven: ווו ייי סבט … (Gross, introduction p. קעא: "
           "'השם התשיעי הולך כולו בסדר ישר מן שלשת פסוקי התורה')", "the ninth is not the verses straight")
    rows = lambda ns, k: letters(ns[8 * k:8 * k + 8])
    r.need(all(rows(T[10], k) == rows(T[9], 8 - k) for k in range(3)),
           "the tenth takes the ninth from the end ('סוף תוך וראש', 'ונרשם מהסוף'): its first band is the ninth's "
           "last, row by row from the bottom (rows 9, 8, 7 become 1, 2, 3), each row's letters made into words: "
           "'מהמילה ומהירח לילה עקב כה אדם …'", "the tenth's first band is not the ninth's last")
    r.need(all(letters(T[10][48 + 3 * j:51 + 3 * j]) == letters(T[9][21 - 3 * j:24 - 3 * j]) for j in range(8)),
           "its last band is the ninth's first, three names at a time from the end (names 1-3 become 70-72, "
           "4-6 become 67-69 …)", "the tenth's last band is not the ninth's first")
    r.need(letters(T[10][24:48]) == letters(T[9][24:48]),
           "and its middle band has the middle band's letters", "the middle bands differ in letters")
    r.todo("the tenth's middle band: which blocks of the ninth's middle band its words are made from (four groups "
           "of three stand in place, 9, 10, 13 and 16; the rest cross); Gross: 'והמעיין ינסה לסדרו לפי בינתו'")
    opens = ["הא\"ל וה\"ז יו\"ו", "הו\"ד מה\"ל לי\"ו", "סל\"ה וו\"ז כה\"ו", "סמרא\"ל יהו\"ה", "מה\"מ יל\"ה ומ\"ה יר\"ח"]
    r.need(all(quoted(CHB, "1.183", o) for o in opens)
           and all("".join(T[k]).startswith(base(o)) for k, o in zip((2, 4, 6, 8, 10), opens)),
           "the five circle-names of 1.183 are the openings of the five understood names, 2, 4, 6, 8 and 10: "
           "הא\"ל וה\"ז יו\"ו, הו\"ד מה\"ל לי\"ו, סל\"ה וו\"ז כה\"ו, סמרא\"ל יהו\"ה (סמר אלי הוה, 'שסודו מסר לנו "
           "יהו\"ה', 1.105), מה\"מ יל\"ה ומ\"ה יר\"ח", "1.183's openings are not the understood names'")
    return r


@check
def five_circles():
    r = Result("The circles of מפתח השמות: the ten names laid in circles", "mafteach-hashemot-pdf 4.20-4.23; chayei-haolam-haba 1.100, 1.183")
    N, T = the72(), ten_names()
    t20, t21, t22 = maf_table("4.20"), maf_table("4.21"), maf_table("4.22")
    first, houses_, second, third, fourth, fifth = t20[:72], t20[72:], t21[:72], t21[72:], t22[:72], t22[72:]
    fig = figure("mafteach-hashemot-circles")
    slips = {(e["at"], int(re.search(r"place (\d+)", e["where"])[1])): (base(e["printed"]), base(e["rule"]))
             for e in fig.get("print_errors") or [] if seen(e)}
    def compare(label, printed, rule, at):
        d = [(i + 1, a, b) for i, (a, b) in enumerate(zip(printed, rule)) if a != b]
        known = [x for x in d if slips.get((at, x[0])) == (x[1], x[2])]
        for i, a, b in known:
            r.ok(f"{label}: place {i} prints {a} for {b}, a slip of this print seen on the page (Gross's חיי העולם הבא has {b})")
        return [x for x in d if x not in known]
    halves = [x for i in range(36) for x in (N[36 + i], N[i])]
    d = compare("the first table", first, halves, "4.20 first")
    r.need(quoted(MAF, "4.23", "בשתוף ראש התחתונים שהוא אנ\"י עם ראש העליונים שהוא וה\"ו") and not d,
           "the first table: the 72 with its lower half's names each beside the upper half's, אני with והו … מומ "
           "with מנד (4.23)", f"the first table differs at {d}")
    r.need([x for h in name_houses(N) for x in h] == houses_,
           "the second table: the 72 by houses, three names one under another in each column of a band (1.108)",
           "the houses differ")
    r.need(second == T[2], "the third table is the second of the ten names (האל והז יוו …), word for word",
           "the third table is not the second name")
    d = compare("the fourth table", third, T[10], "4.21 second")
    var = [(i, a, b) for i, a, b in d if letters([a]) == letters([b])]
    d = [x for x in d if letters([x[1]]) != letters([x[2]])]
    r.need(not d, "the fourth table is the tenth name (מהמ ילה ומה ירח …)" +
           (f"; {len(var)} word with its letters in another order than in Gross's חיי ({', '.join(f'place {i}: {a}, there {b}' for i, a, b in var)})" if var else ""),
           f"the fourth table differs from the tenth at {d}")
    T9 = T[9]
    m4 = [T9[b * 24 + i] for i in range(24) for b in range(3)]
    d4 = [k + 1 for k in range(72) if m4[k] != fourth[k]]
    r.need(Counter(m4) == Counter(fourth) and quoted(MAF, "4.23", "והרביעי ישר יורד עד טור ו' ומשם יפרד להעלים הבנתו"),
           f"the fifth table is the ninth name taken a word from each band in turn (1, 25, 49, 2, 26, 50, …): "
           f"{72 - len(d4)} in place, the same words all; {len(d4)} moved among places {d4[0]}-{d4[-1]} "
           "('והרביעי ישר יורד עד טור ו' ומשם יפרד להעלים הבנתו', 4.23)", "the fifth table is not the ninth")
    d5 = [k + 1 for k in range(72) if T[3][k] != fifth[k]]
    r.need(Counter(T[3]) == Counter(fifth) and quoted(MAF, "4.23", "והחמישי הוא בעצמו השני"),
           f"the sixth table is the third name (היו אומ לינ …): {72 - len(d5)} in place, the same words all; "
           f"{len(d5)} moved among places {d5[0]}-{d5[-1]} ('וסדרו נשתנה במקומו להעלימו', 4.23), where Gross's "
           "חיי העולם הבא prints them in the order of the weave", "the sixth table is not the third name")
    r.todo("where the moved words of the fifth and sixth tables go: the text says only that they are moved to hide it")
    body = re.search(r"⟦טבלה: (.*?)⟧", S.clean(para(MAF, "4.26")), re.S).group(1)
    cells = [base(w) for row in body.split(" / ") for c in row.split("|") for w in c.split()]
    A = "אבגדהוזחטיכלמנסעפצקרשת"
    atb = lambda w: "".join(A[21 - A.index(ch)] for ch in w)
    plain, turned = cells[0:4] + cells[8:12], cells[4:8] + cells[12:16]
    r.need("".join(plain) == base("בראשית ברא אלהים את השמים ואת הארץ") and [atb(w) for w in plain] == turned
           and quoted(MAF, "4.26", "וזו היא דרך צירוף השם במאמרו"),
           "4.26, 'דרך צירוף השם במאמרו': the first verse of the Torah regrouped, ברא שית ברא אלה ימאת השמי מואת "
           "הארץ, and beside it each group by את\"בש: שגת במא שגת תכצ מיתא צבימ יפתא צתגה (all 8 groups)",
           f"4.26 does not turn by את\"בש: {cells}")
    r.todo("4.24-4.25, 'היוצר מארבע ארבעה שמות על דמות מלת ברא שית': the 72 set in groups of up to four; "
           "how the groups are formed (to read on the page, PDF pp. 250-251)")
    r.todo("4.23 counts the circles its own way ('והחמישי הוא בעצמו השני', 'והשלישי הנולד מן השני'); to set its "
           "count beside the tables: which of them it calls first to fifth")
    return r


# --- ספר הצירוף (course/notes/sefer-hatzeruf.md) -----------------------------------------------

TZ = "sefer-hatzeruf-pdf"


def tz_blocks(addr: str) -> list[list[list[str]]]:
    """The tables of a paragraph of ספר הצירוף: each ⟦…⟧ as rows of cells."""
    out = []
    for b in re.findall(r"⟦(?:שורות|טבלה): (.*?)⟧", S.clean(para(TZ, addr)), re.S):
        out.append([[c.strip() for c in row.split("|")] for row in b.split(" / ")])
    return out


@check
def tz_231():
    r = Result("ספר הצירוף: the 231 gates in rows, every letter with every letter", "sefer-hatzeruf-pdf 1.57-1.68, 2.1-2.6, 2.36")
    A = LETTERS
    r.need(quoted(TZ, "1.49", "הדרך הראשון הוא דרך הצירוף ויש לו ה' חלקים") and quoted(TZ, "1.50", "הדרך השני הוא דרך החשבון ונחלק לי\"א חלקים")
           and quoted(TZ, "1.51", "הדרך השלישי הוא דרך התמורה ונחלק לד' חלקים"),
           "the book's plan (1.47-1.80): gate 1 in three ways, combination in 5 parts, reckoning in 11, exchange in 4 "
           "(lost); gate 2 the names of persons and the names of God", "the plan's words not found")
    rows = [[base(c) for c in row] for addr in ("2.3", "2.4") for b in tz_blocks(addr) for row in b]
    pairs = [frozenset(c) for row in rows for c in row]
    sums = [sorted({(A.index(c[0]) + A.index(c[1])) % 22 for c in row}) for row in rows]
    main = [min(x, key=lambda v: -sum((A.index(c[0]) + A.index(c[1])) % 22 == v for c in row)) for x, row in zip(sums, rows)]
    r.need(quoted(TZ, "2.2", "והוא סוד רל\"א שערים") and len(rows) == 21 and all(len(x) == 11 for x in rows)
           and all(sorted("".join(x)) == sorted(A) for x in rows),
           "2.3-2.4, 'סוד רל\"א שערים … וזו צורתן': 21 rows of 11 pairs, each row every letter once (a perfect "
           "matching of the 22)", "the rows are not 21 matchings of 11")
    r.need(main == list(range(21)),
           "the rule of the rows: row k pairs the letters whose places add to k − 1 (mod 22), x with (k − 1) − x, "
           "as את\"בש pairs those that add to 21: row 1 אל בת גש …, row 2 אב גת דש …, row 12 אל בכ גי …",
           f"the rows' sums are {main}")
    fixed = [c for row, m in zip(rows, main) for c in row if (A.index(c[0]) + A.index(c[1])) % 22 != m]
    r.need(all(m % 2 == 0 for m, x in zip(main, sums) if len(x) == 2) and len(fixed) == 11 and len(set(pairs)) == 221,
           f"an even sum leaves two letters paired with themselves (half the sum, and the letter opposite it); the "
           f"book pairs those two together to fill the row: {' '.join(fixed)}. Ten of these eleven stand twice in "
           "the table, once there and once in their own row (ופ's own row is את\"בש, below), so the 21 rows hold "
           "221 different pairs",
           "the even rows are filled otherwise")
    atb = [base(w) for b in tz_blocks("2.5") for row in b for c in row for w in c.split()]
    allp = set(pairs) | {frozenset(c) for c in atb}
    r.need(sorted(atb) == sorted(A[i] + A[21 - i] for i in range(11)) and len(allp) == 231
           and allp == {frozenset(c) for c in combinations(A, 2)},
           "the 22nd sum, 21, is את\"בש, printed apart beside the rows (2.5: 'את בש גר דק הצ ופ | זע חס טנ ימ כל', "
           "'וזהו רמז אלף עם כולן וכולן עם א'') : with it every pair of the 22 letters stands, 231 = 22 × 21 / 2",
           f"with 2.5 the pairs are {len(allp)}")
    r.ok("as a figure: the 22 letters on a circle, each row a reflection of the circle (the letters joined across "
         "one axis); 22 axes, 11 through two letters (the even sums) and 11 between letters (the odd)")
    ordered = S.clean(para(TZ, "2.36")).replace("⟦טבלה:", " ").replace("⟧", " ").replace("|", " ").split()
    two = [base(w) for w in ordered if len(base(w)) == 2]
    distinct = [w for w in two if w[0] != w[1]]
    r.need(len(distinct) == 462 and len(set(distinct)) == 462 and all(w[0] + w[0] in two for w in A),
           "2.36: each letter with every letter after it round the circle (אב אג … את, בג … בת בא, …): 22 × 21 = 462 "
           "ordered pairs, every one once, then the 22 doubled (אא בב …)", f"2.36 has {len(distinct)} pairs")
    rot = [[c for c in "".join(row).replace(" ", "")] for b in tz_blocks("2.25") for row in b]
    r.need(len(rot) == 21 and all("".join(x) == A[21 - k:] + A[:21 - k] for k, x in enumerate(rot)),
           "2.25, the alphabet 'הולכת ומתגברת': 21 rows, the alphabet turned one letter further back in each "
           "(ת א ב …, ש ת א …, down to ב … ת א): with the alphabet itself, its 22 turnings; "
           "'וזהו סוד חוזר הגלגל פנים ואחור'", "2.25's rows are not the turnings")
    r.need(gematria("איק") == gematria("אלף") == 111 and gematria("טצץ", finals_great=True) == 999
           and gematria("טצץ", finals_great=True) + 1 == gematria("תתר") == 1000
           and quoted(TZ, "2.47", "חשבון הראש שהוא איק הוא אלף"),
           "2.47, the 27 letters in nines (איק בכר גלש דמת הנך וסם זען חפף טצץ): the head איק is 111 = אלף, the last "
           "טצץ is 999 (תתקצ\"ט, with the finals 500-900, 2.17), and with א it is 1000 = תת\"ר = אלף: 'שהם אלף כשם האלף'",
           "2.47's numbers do not hold")
    r.need(gematria("גימל") == gematria("סודאחד") == 83 and gematria("אבגדה") == gematria("יה") == 15
           and gematria("אבגד") == 10 and gematria("יוד") == 20 and gematria("יוד") + 1 == gematria("אך") == gematria("אהיה") == 21,
           "2.47-2.54: גימל = 83 = סוד אחד; אבגד = 10 = י, spelled יוד = 20 = כ, and with the א 21 = אך = אהיה; "
           "אבגדה = 15 = יה ('כי ביה יי' צור עולמים')", "the small reckonings do not hold")
    return r


@check
def tz_building():
    r = Result("ספר הצירוף: the building of words, 2 to 7 letters, every order written out",
               "sefer-hatzeruf-pdf 3.3-3.24")
    fid = "sefer-hatzeruf-orders"
    say = {2: "בניינו ב'", 3: "בניינו ו'", 4: "בניינו כ\"ד מלות", 5: "ובניינו ק\"כ", 6: "בניינו תש\"כ מלות",
           7: "ובניינו ה' אלפים מ'"}
    r.need(all(quoted(TZ, "3.3", w) for w in say.values()) and [house_count(n) for n in say] == [2, 6, 24, 120, 720, 5040],
           "3.3: a word of 2 letters builds 2 words, of 3 6, of 4 24, of 5 120, of 6 720 (תש\"כ), of 7 5040 "
           "(ה' אלפים מ'), 'ובזה הדרך הולכים ומתגברים עד סוף האלפא ביתא'", "the counts of 3.3 are not n!")
    r.need(quoted(TZ, "3.3", "ד' פעמים ו' הם כ\"ד") and quoted(TZ, "3.4", "ו' פעמים ק\"כ עולה תש\"כ")
           and quoted(TZ, "3.3", "כך תסבול כל אות ואות ממלת ד' אותיות")
           and all(house_count(n) == n * house_count(n - 1) for n in range(3, 23)),
           "the rule of 3.3-3.4: 'תראה מה שבנתה הקודמת לה': the count for n letters is n times the count for n − 1, "
           "because each of the n letters heads as many words as the word without it builds ('כל חשבון שתסבול מלת בת "
           "ג' אותיות … כך תסבול כל אות ואות ממלת ד' אותיות'): n! = n × (n − 1)!", "the rule does not hold")
    r.need(quoted(TZ, "3.3", "ובחזרת חלילה צרוף בן ז' אותיות בניינו מה") and thousands_to_units(5040) == 45 == gematria("מה"),
           "3.3, 'ובחזרת חלילה צרוף בן ז' אותיות בניינו מה' (and 3.24, 'או אמור מ\"ה בחזרת חלילה'): the thousands "
           "turned back into units (ה' אלפים = ה), 5040 is 5 + 40 = 45 = מ\"ה", "5040 does not return to מה")
    r.need(quoted(TZ, "3.4", "יגרע ממנו") and multiset_count("יהוה") == 12
           and quoted(TZ, "3.8", "היה היה והוה והוה יהיה יהיה"),
           "3.4: a letter twice in the word lessens the count ('לא יעלה צירופן לזה החשבון ויגרע ממנו'): יהוה's 24 "
           "orders are 12 words, each twice (3.8, 'היה היה והוה והוה יהיה יהיה')", "יהוה does not give 12")
    six = [base(w) for b in tz_blocks("3.6") for row in b for c in row for w in c.split()]
    r.need(six == houses("אבג"), "3.6: the six orders of אבג in the order of the wheel: אבג אגב בגא באג גאב גבא",
           f"3.6 prints {six}")
    rows = ["".join(base(c) for c in row) for b in tz_blocks("3.9") for row in b]
    drow = base(S.clean(para(TZ, "3.10")).split("ולעולם")[0]).replace(" ", "")
    abgd = [rows[1], rows[3], rows[5], drow]
    yhvh = [rows[0], rows[2], rows[4], rows[6]]
    words = [x[i:i + 4] for x in abgd for i in range(0, 24, 4)]
    image = [x.translate(str.maketrans("אבגד", "יהוה")) for x in abgd]
    r.need(words == houses("אבגד"), "3.9-3.10: the 24 orders of אבגד, a row of six for each head, in the order of the "
           "wheel (the row of ד runs over into 3.10)", f"3.9's words are {words}")
    r.need(image[:3] == yhvh[:3] and image[3] == yhvh[3],
           "3.9: above each row of אבגד stands the same row with יהוה's letters (א=י, ב=ה, ג=ו, ד=ה): "
           "'שמו מעיד על ייחודו' (3.8): each of יהוה's 12 orders is printed twice in its row's place",
           f"the rows of יהוה are not the image of אבגד's: {yhvh} for {image}")
    five = [c for b in tz_blocks("3.11") for row in b for c in row]
    compare_houses(r, five, "אבגדה", "אבגדה (3.11)", fid, "3.11")
    seven = re.findall(r"[א-ת]{6}", S.clean(para(TZ, "3.13")).split("הנה לך")[0])
    compare_houses(r, seven, "אבגדהו", "אבגדהו (3.13)", fid, "3.13")
    r.need(all(houses(w)[-1] == w[::-1] for w in ("אבג", "אבגד", "אבגדה", "אבגדהו")) and seven[-1] == "והדגבא"
           and quoted(TZ, "3.14", "אבגדהו זכר והדגבא נקבה") and quoted(TZ, "3.12", "שכמו ש-גדה בתחילת הגלגל ו- הדג בסופו"),
           "the wheel's last word is its first turned back: אבגדה … הדגבא, אבגדהו … והדגבא (3.13's last). 3.12: "
           "'ש-גדה בתחילת הגלגל ו-הדג בסופו' (the first ends in גדה, the last begins with הדג); 3.14-3.15: 'אבגדהו "
           "זכר והדגבא נקבה … אבגדהו פשוט … והדגבא מורכב מהופך'", "the last is not the first reversed")
    r.need(gematria("אבג") == 6 and gematria("אבגדהו") == 21 == gematria("אהיה") == gematria("יהו")
           and quoted(TZ, "3.24", "ומספרם כ\"א כמניין אהיה") and quoted(TZ, "3.24", "מספרו עולה יהו"),
           "3.7, 'חשבון אבג עולה ו''; 3.24, אבגדהו 'ומספרם כ\"א כמניין אהיה' and 'מספרו עולה יהו' (10 + 5 + 6): "
           "1 + 2 + … + 6 = 21", "the numbers of 3.7 and 3.24 do not hold")
    r.need(quoted(TZ, "3.24", "חשבון הא' סובלת תש\"כ") and house_count(7) == 7 * house_count(6),
           "3.24: in a word of 7 letters 'חשבון הא' סובלת תש\"כ', and so every letter: 7 × 720 = 5040",
           "3.24's reckoning does not hold")
    return r


def tz_row_slips(at: str) -> list[tuple[str, str]]:
    """The registered slips of ספר הצירוף's partial figures at an address: (rule, printed)."""
    return [(e["rule"], e["printed"]) for e in figure("sefer-hatzeruf-partial").get("print_errors") or []
            if str(e.get("at")) == at and seen(e)]


@check
def tz_partial():
    r = Result("ספר הצירוף: the partial, the joined and the reckoned combination",
               "sefer-hatzeruf-pdf 4.7-4.12, 5.4-5.5, 6.2-6.3")
    w = "אבגדהו"
    turn = [w[i:] + w[:i] for i in range(6)]
    r.need(quoted(TZ, "4.7", "ויוסיף ו' בראש כל צרוף וצרוף") and quoted(TZ, "4.7", "כגון אבג דהו"),
           "4.7, צירוף החלקי: when the whole word is too heavy, combine part of it: the 120 orders of אבגדה with ו set "
           "at the head of each ('ויוסיף ו' בראש כל צרוף וצרוף'), or אבגד with the two letters left set at one side, or "
           "the word cut in two (אבג דהו) and one or both combined", "the words of 4.7 not found")
    ex = [base(x) for x in "ואבגדה ובגדאה וגדהאב ודהאבג והאבגד".split()]
    five = [x[1:] for x in ex]
    r.need(quoted(TZ, "4.7", "ואבגדה ובגדאה וגדהאב ודהאבג והאבגד") and all(x in houses("אבגדה") for x in five)
           and [x == y for x, y in zip(five, [ "אבגדה"[i:] + "אבגדה"[:i] for i in range(5)])] == [True, False, True, True, True],
           "4.7's examples, 'ואבגדה ובגדאה וגדהאב ודהאבג והאבגד' (seen on page צג): four are the turnings of אבגדה; "
           "the second, בגדאה, is an order of it but not the turning בגדהא (the text does not say the examples are "
           "the turnings: noted, not registered)", "4.7's examples are not orders of אבגדה")
    r.need([base(x) for x in S.clean(para(TZ, "4.8")).split()] == turn,
           "4.8, 'ואלה הם ראשי זה הדרך': the six turnings of the circle, אבגדהו בגדהוא גדהואב דהואבג הואבגד ואבגדה",
           "4.8 is not the six turnings")
    down = [w[i:] for i in range(6)]
    r.need(quoted(TZ, "4.9", "אבגדהו בגדהו גדהו דהו הו ו") and quoted(TZ, "4.9", "ותשאר הו' שאין לה בניין")
           and [house_count(len(x)) for x in down[:5]] == [720, 120, 24, 6, 2]
           and quoted(TZ, "4.9", "א אב אבג אבגד אבגדה אבגדהו"),
           "4.9: going down, אבגדהו בגדהו גדהו דהו הו ו, each part combined as it bears: 720, 120, 24, 6, 2, 'ותשאר "
           "הו' שאין לה בניין'; going up, א אב אבג אבגד אבגדה אבגדהו", "4.9's chains not found")

    def stretches(n):
        return [(w + w)[(6 - n + j) % 6:(6 - n + j) % 6 + n] for j in range(6)]

    for at, lengths, name in (("4.10", [6, 5, 4, 3, 2], "going down"), ("4.12", [2, 3, 4, 5, 6], "going up")):
        rows = ["".join(base(c) for c in row) for b in tz_blocks(at) for row in b]
        want = [" ".join(stretches(n)) for n in lengths]
        slips = tz_row_slips(at)
        expect = []
        for x in want:
            for rule, printed in slips:
                if rule in x:
                    x = x.replace(rule, printed)
            expect.append(x.replace(" ", ""))
        r.need(rows == expect,
               f"{at}, the figure {name}: each row the six stretches of its length on the circle אבגדהו, the first "
               "beginning so that each column is one turning cut down from its head (בגדהו גדהוא דהואב …)"
               + (f"; as the page prints it, seen and registered: " + "; ".join(f"{p} for {q}" for q, p in slips) if slips else ", every row whole"),
               f"{at}: {rows} for {expect}")
    r.need(quoted(TZ, "5.2", "שתעתיק אות ממלה זו ותשימנה במילה אחרת") and quoted(TZ, "5.4", "יבוא הכל אהוי"),
           "5.2-5.4, צירוף השתופי: a letter carried from one word into another, or two words joined into one (אבג דהו → "
           "אבגדהו); so יהו and אחד: 'שאם תשתף א' של אחד עם אותיות יהו יבוא הכל אהוי'", "the words of 5.2-5.4 not found")
    t = [c for b in tz_blocks("5.5") for row in b for c in row]
    yh, yv = t[:24], t[24:]
    all6 = houses("יהואחד")
    r.need(len(t) == 48 and len(set(t)) == 48 and yh == all6[:24] and sorted(yv) == sorted(all6[24:48])
           and quoted(TZ, "5.5", "יעלה תש\"כ"),
           "5.5, יהו and אחד joined, יהואחד, 'יעלה תש\"כ' as every word of six letters: the table prints the first 48, those "
           "headed יה (all 24, in the order of the wheel) and יו (all 24)", f"5.5 holds {len(t)} orders")
    rows_v = [x[2] for x in yv[::6]]
    r.ok(f"5.5: the rows of יו stand in the order {' '.join(rows_v)} (the wheel's would be א ח ד ה); within each row "
         "the wheel's order")
    part = [base(x) for x in "יהוא יהאו יואה יוהא יאהו יאוה".split()]
    r.need(quoted(TZ, "5.5", "יהוא יהאו יואה יוהא יאהו יאוה") and part == houses("יהוא")[:6],
           "5.5, 'בצרוף קצת האותיות': יהוא's orders headed by י, in the order of the wheel: יהוא יהאו יואה יוהא יאהו יאוה",
           "5.5's part is not יהוא's orders")
    nf = str.maketrans("ךםןףץ", "כמנפצ")
    alef = [base(x).translate(nf) for x in "אל\"ף אפ\"ל לפ\"א לא\"ף פא\"ל פל\"א".split()]
    r.need(gematria("איק") == gematria("אלף") == 111 and alef == houses("אלפ") and quoted(TZ, "6.2", "תצרף אל\"ף אפ\"ל לפ\"א"),
           "6.2, צירוף המחשבי, 'הנעשה בלב': weigh איק in the mind against a word of its number, אלף (111), set איק aside, "
           "and combine אלף: אלף אפל לפא לאף פאל פלא (the wheel's order)", "6.2's אלף does not hold")
    r.need(gematria("צרוף") == gematria("שלום") == gematria("שעו") == 376
           and gematria("חשמל") == gematria("בצרוף") == gematria("בשלום") == 378
           and gematria("אבגדהו") == gematria("יהו") == 21 and quoted(TZ, "6.3", "ומילת חשמ\"ל שסודה בצרו\"ף או בשלו\"ם"),
           "6.2-6.3: צרוף = 376 (שע\"ו) = שלום ('עושה שלו\"ם במרומיו … ע\"י צרוף האותיות'); 'חשמ\"ל שסודה בצרו\"ף או "
           "בשלו\"ם': 378, the ב added; and אבגדהו (21) carried to יהו, the many letters to the few",
           "6.2-6.3's numbers do not hold")
    return r


def tz_words(*addrs: str) -> list[str]:
    """The words of ספר הצירוף's tables and rows at the addresses, cell by cell, a cell of several
    words split (the decoded tables sometimes join two cells)."""
    out = []
    for a in addrs:
        for b in tz_blocks(a):
            for row in b:
                for c in row:
                    out += [base(w) for w in c.split() if base(w)]
    return out


def positional(r: Result, label: str, fid: str, at: str, printed: list[str], rule: list[str]) -> list[tuple[str, str]]:
    """Compare a printed list with the rule's, place by place: the differences that are slips
    registered for the address and seen on the page are reported as known; the rest are returned."""
    slips = {(base(e["printed"]), base(e["rule"])): e["where"] for e in figure(fid).get("print_errors") or []
             if str(e.get("at")) == at and seen(e)}
    diff = [(p, q) for p, q in zip(printed, rule) if p != q]
    known = [f"{p} for {q} ({slips[(p, q)]})" for p, q in diff if (p, q) in slips]
    if known:
        r.ok(f"{label}: as the page prints it, seen and registered (sources/figures.yaml {fid}): " + "; ".join(known))
    return [(p, q) for p, q in diff if (p, q) not in slips] + ([("length", f"{len(printed)} for {len(rule)}")]
                                                                if len(printed) != len(rule) else [])


@check
def tz_round():
    r = Result("ספר הצירוף: the round reckoning (חשבון העגול), the alphabet as a circle of numbers",
               "sefer-hatzeruf-pdf 7.2-7.76")
    fid = "sefer-hatzeruf-round"
    g = lambda w: gematria(w, finals_great=True)
    # 7.3-7.4: 1 … 10, then the tens of each hundred to 1000, the thousand written א
    cells = tz_words("7.3", "7.4")
    tail = S.clean(para(TZ, "7.4")).split("⟧")[-1].split("דע אחי")[0].split()
    cells += [base(w) for w in tail]
    want = [str(n) for n in list(range(1, 11)) + list(range(10, 1001, 10))]

    def name(n):
        """The book's way of writing n: the hundreds from ק to ת and on (תק … תתק), the round hundreds
        500-900 by the finals, 1000 as א; under 1000 the tens and units as usual."""
        if n == 1000:
            return "א"
        h, rest = divmod(n, 100)
        if rest == 0 and h >= 5:
            return "ךםןףץ"[h - 5]
        hund = ["", "ק", "ר", "ש", "ת", "תק", "תר", "תש", "תת", "תתק"][h]
        return hund + (numeral(rest) if rest else "")
    rule = [base(name(int(x))) for x in want]
    left = positional(r, "7.3-7.4", fid, "7.3", cells, rule)
    r.need(not left and quoted(TZ, "7.2", "ואבליע האחדים בעשיריות והעשיריות במאות")
           and quoted(TZ, "7.2", "ולפיכך אנו משימים לעולם אלף א' בחזרת חלילה"),
           "7.3-7.4: 1 to 10, then 'ואבליע האחדים בעשיריות והעשיריות במאות': the tens of every hundred, 10 … 100, "
           "110 … 200, … 910 … 1000, the hundreds 500-900 by the finals (ך ם ן ף ץ), and the thousand written א: "
           "'אנו משימים לעולם אלף א' בחזרת חלילה'", f"7.3-7.4 differ: {left}")
    # 7.6-7.7: א"ט ב"ח, each row the five pairs to 10 filled to a round number
    rows = [[base(w) for c in row for w in c.split()] for a in ("7.6", "7.7") for b in tz_blocks(a) for row in b]
    targets = list(range(10, 101, 10)) + list(range(200, 1001, 100))
    fills = [""] + [w for w in (name(t - 10) for t in targets[1:10])] + [x + "צ" for x in ("ק", "ר", "ש", "ת", "תק", "תר", "תש", "תת", "תתק")]
    rule = [LETTERS[x] + f + LETTERS[8 - x] if x < 4 else "ה" + f + "ה" for f in fills for x in range(5)]
    printed = [w for row in rows for w in row]
    left = positional(r, "7.6-7.7", fid, "7.7", printed, rule)
    r.need(not left and [sum(g(w) for w in row) / 5 for row in rows] == targets,
           "7.6-7.7, סוד א\"ט ב\"ח: the pairs that make 10 (אט בח גז דו הה), then filled in the middle to 20, 30 … 100 "
           "(איט ביח …, אכט בכח …, … אצט), then to 200 … 1000 (אקצט …, … אתתקצט): 'לעולם תכלית זה החשבון חוזר לאלף "
           "שהוא א'' (7.8)", f"7.6-7.7 differ: {left}")
    # 7.11-7.13: every way of writing 10 as a letter and the two letters after it (and the pair)
    ways = []
    for x in range(1, 10):
        ys = range(1, 10 - x) if x == 1 else range(9 - x, 0, -1)
        ways += [LETTERS[x - 1] + LETTERS[9 - x]] + [LETTERS[x - 1] + LETTERS[y - 1] + LETTERS[9 - x - y] for y in ys]
    printed = tz_words("7.11", "7.12") + [base(S.clean(para(TZ, "7.13")).split()[0])]
    left = positional(r, "7.11-7.13", fid, "7.12", printed, ways)
    r.need(not left and len(ways) == 45 and all(g(w) == 10 for w in ways) and quoted(TZ, "7.13", "טא ונשאר י'"),
           "7.11-7.13, 'סימן א\"ט ב\"ח': every way of writing 10 as a head letter and one or two letters after it, head "
           "by head (אט אאח אבז … אחא, בח בזא … באז, … חב חאא, טא): 45 ways, 'ונשאר י'' (the ten itself); the "
           "second letter runs up in the row of א and down in the others", f"7.11-7.13 differ: {left}")
    nine = ["ט"] + [LETTERS[y - 1] + LETTERS[8 - y] for y in range(1, 9)]
    mids = ["י", "כ", "ל", "מ", "נ", "ס", "ע", "פ", "צ", "ק", "ר", "ש", "ת", "תק", "תר", "תש", "תת", "תתק"]
    printed = tz_words("7.14", "7.15") + [base(w) for w in S.clean(para(TZ, "7.15")).split("⟧")[-1].split("אלה הם")[0].split()]
    rule = ["א" + m + t for m in mids for t in nine]
    r.need(printed == rule,
           "7.14-7.15, 'מ-אק\"ט ולמטה': א, a ten or hundred, then the nine ways of 9 (ט אח בז גו דה הד וג זב חא): "
           "איט איאח … איחא, אכט …, … אתתקט … אתתקחא; each row one number, 10 more than its middle letter",
           f"7.14-7.15: {len(printed)} words; first differences {[(a, b) for a, b in zip(printed, rule) if a != b][:4]}")
    printed = tz_words("7.16", "7.17")
    rule = ["א" + h + t + "ט" for h in "קרשת" for t in "יכלמנסעפצ"]
    r.need(printed == rule and quoted(TZ, "7.17", "אקי\"ט ושורתו אקיא\"ח ושורתו"),
           "7.16-7.17, the heads below אק\"ט: א, a hundred, a ten, ט (אקיט … אקצט, … אתיט … אתצט), each the head of its "
           "own row as in 7.14 ('אקי\"ט ושורתו אקיא\"ח ושורתו …')", "7.16-7.17 differ")
    # 7.18-7.20: two and three letters in a row: the number, the orders, the number of the orders
    t = " / ".join(S.clean(para(TZ, a)) for a in ("7.18", "7.19", "7.20"))
    t = re.sub(r"(חשבונו|וצירופו|וחשבון צרופו)", r" \1 ", t.replace("⟦טבלה:", "").replace("⟧", "").replace("|", " ")
               .replace("/", " / "))
    t = re.sub(r"\s+", " ", t)

    def num(s):
        m = re.match(r"(?:(\S+?)'? )?(אלפים|אלף)\s*(.*)", s.strip())
        n = 0
        if m:
            n, s = (gematria(base(m[1])) if m[1] else 1) * 1000, m[3]
        return n + (gematria(base(s)) if base(s) else 0)
    ents = [re.match(r"(\S+) חשבונו (.+?) וצירופו (.+?) וחשבון צרופו (.+)$", e.strip()) for e in t.split(" / ")]
    words = [base(m[1]) for m in ents if m]
    want = [x for i in range(21) for x in (LETTERS[i:i + 2], (LETTERS + "א")[i:i + 3])]
    bad, orders_printed, orders_rule = [], [], []
    for m in ents:
        w = base(m[1])
        o = [base(x) for x in m[3].split()]
        orders_printed += o
        orders_rule += [x if x in o else "?" for x in o]
        if num(m[2]) != gematria(w) or num(m[4]) != gematria(w) * house_count(len(w)):
            bad.append(w)
        if sorted(o) != sorted(houses(w)):
            miss = sorted(set(houses(w)) - set(o))
            orders_rule[-len(o):] = [x if x in houses(w) else miss.pop(0) for x in o]
    left = positional(r, "7.18-7.20", fid, "7.18", orders_printed, orders_rule)
    r.need(words == want and not bad and not left,
           "7.18-7.20: every two letters in a row and every three (אב, אבג, בג, בגד, … שת, שתא, the circle closing on "
           "א): 'חשבונו' its number, 'וצירופו' its 2 or 6 orders, 'וחשבון צרופו' the number times the orders: אב 3 → "
           "6, אבג 6 → ל\"ו, … למנ 120 → תש\"ך, נסע 180 → תתר\"ף (1080), פצק 270 → 'אלף תר\"ך', רשת 900 → 'ה' אלפים "
           "ת'', שתא 701 → 'ד' אלפים ר\"ו'", f"7.18-7.20: words {words == want}, numbers wrong at {bad}, orders {left}")
    r.need(want[-1] == "שתא" and quoted(TZ, "7.21", "ועיין תכלית כל הצרוף והחשבון ותמצא ת\"א")
           and quoted(TZ, "7.21", "לא תוכל לצרפה זולתי בחזרת חלילה לא\"ב"),
           "7.21: the last three, שתא, carry ת on to א: 'ועיין תכלית כל הצרוף והחשבון ותמצא ת\"א', 'שאם תרצה לצרף חשבון "
           "הת' לא תוכל לצרפה זולתי בחזרת חלילה לא\"ב … תא\"ב': the end of the alphabet joined to its beginning",
           "7.21 not found")
    # 7.21-7.73: the three chariots, each four pairs round its mover
    ch = []
    for unit, mover in ((1, 5), (10, 50), (100, 500)):
        pairs = [(k * unit, 10 * unit - k * unit) for k in range(1, 5)]
        ch.append((pairs, mover, sum(a + b for a, b in pairs) + mover))
    r.need([c[2] for c in ch] == [45, 450, 4500] and all(a + b == 10 * u for (p, m, _), u in zip(ch, (1, 10, 100)) for a, b in p)
           and [m for _, m, _ in ch] == [5, 50, 500] and gematria("הנך", finals_great=True) == 555
           and quoted(TZ, "7.72", "ה' חצי י' נ' חצי ק' ך' חצי אלף"),
           "7.21-7.72, the three chariots: the units set round a circle, א\"ט ב\"ח ג\"ז ד\"ו facing one another, ה in the "
           "middle, 'עין העגול … שהה' מניעה את כולם'; the tens י\"צ כ\"פ ל\"ע מ\"ס round נ; the hundreds ק\"ץ ר\"ף ש\"ן "
           "ת\"ם round ך (the finals 500-900). Each pair is 10, 100, 1000; the movers הנ\"ך 'ה' חצי י' נ' חצי ק' ך' חצי "
           "אלף'; the sums 45, 450, 4500", "the chariots do not hold")
    r.need(4 * 10 + 5 == gematria("מה") and 4 * 100 + 50 == gematria("תן") and thousands_to_units(4000) == 4
           and gematria("ייהיי") == 45 and gematria("קקנקק") == 450 and gematria("נפשך") == 450 and gematria("מאד") == 45
           and quoted(TZ, "7.30", "יבוא ייהיי וכלל הכל מ\"ה") and quoted(TZ, "7.55", "קקנקק שסודה ת\"נ")
           and quoted(TZ, "7.73", "הנה כל האלפא ביתא נכללת בסוד איק מרובע"),
           "7.30-7.73: the first chariot four י and ה, 'ייהיי וכלל הכל מ\"ה' (45); the second four ק and נ, 'קקנקק שסודה "
           "ת\"נ' (450); the third four א (thousands) and ך, 'אאךאא' (4000, the thousands as units ד, and ך: כ\"ד). "
           "'איק מרובע': ד' יודין, ד' קופין, ד' אלפים, and 'ושמר נפש\"ך מא\"ד' (דברים ד:ט): נפשך 450 = ת\"ן, מאד 45 = "
           "מ\"ה, their last letters ך ד = כ\"ד", "the chariots' numbers do not hold")
    r.need(gematria("אט") == gematria("י") and quoted(TZ, "7.76", "וכשיתחבר הא' אם הט' ותבליע שמות שניהם יולד מהם י'"),
           "7.76: א with ט makes י, and ה stays in the middle: י\"ה; 'שם אהיה הא' ראשית והה' אמצעית והי' בולעת הא' והט''",
           "7.76 not found")
    return r


def tz_number(s: str) -> int:
    """A number as the book writes it: letters, optionally 'N' אלפים' (or 'אלף') before them."""
    m = re.match(r"\s*(?:(\S+?)'? )?(אלפים|אלפי'|אלף)\s*(.*)", s)
    n = 0
    if m:
        n, s = (gematria(base(m[1])) if m[1] else 1) * 1000, m[3]
    return n + (gematria(base(s)) if base(s) else 0)


@check
def tz_reckonings():
    r = Result("ספר הצירוף: the ten reckonings of a word (way 2, parts 2-10)", "sefer-hatzeruf-pdf 8.1-16.3")
    fid = "sefer-hatzeruf-reckonings"
    u = thousands_to_units
    names = dict(zip(LETTERS, "אלף בית גימל דלת הא וו זין חת טת יוד כף למד מם נון סמך עין פה צדי קוף רש שין תו".split()))
    nums = "אחד שנים שלשה ארבעה חמשה ששה שבעה שמנה תשעה עשרה עשרים שלשים ארבעים חמשים ששים שבעים שמנים תשעים מאה מאתים".split()
    nums += ["שלש מאות", "ארבע מאות", "חמש מאות", "שש מאות", "שבע מאות", "שמנה מאות", "תשע מאות"]
    numname = dict(zip(LETTERS + "ךםןףץ", nums))

    def name_sum(w):
        return sum(gematria(names[c]) for c in base(w))

    def number_sum(w):
        return sum(gematria(numname[c]) for c in base(w))

    def before(w):
        return sum(sum(VALUE[x] for x in LETTERS[:LETTERS.index(c) + 1]) for c in base(w))

    def square(w):
        return sum(u(VALUE[c] ** 2) for c in base(w))
    # part 2, the necessary reckoning: the letters as they stand, the thousands back to units
    r.need(gematria("ששה") == 605 and gematria("ששת") == 1000 and u(gematria("מסתתר")) == gematria("אק") == 101
           and quoted(TZ, "8.2", "כמלת מסתתר על דרך משל שסוד חשבונה על דרך המסודר תתרק ובחזרת חלילה אלף לא' תמנה אותה אק"),
           "8.2, חשבון הכרחי, the first reckoning of every word: ששה 605 (תרה); ששת 1000, written א; מסתתר 1100, 'ובחזרת "
           "חלילה אלף לא' תמנה אותה אק'", "8.2's examples do not hold")
    r.need(quoted(TZ, "8.3", "ג' כנגד ל\"ש שלשת אלפים") and quoted(TZ, "8.5", "איק בכר גלש דמת הנך וסם זען חפף טצץ"),
           "8.2-8.5: 'יש מן המחשבים שחושבים א' במקום י' או במקום ק'': each unit stands for its ten, hundred and thousand "
           "(א כנגד י\"ק אלף, … ט כנגד צ\"ץ), the nines איק בכר … טצץ, 'כי כולם שקולים בכף היושר'", "8.3 not found")
    r.need(gematria("בראשית") == 913 == 2 + gematria("מצות") + gematria("עשה") and gematria("בהבראם") == gematria("ברמח") == 250
           and all(sorted(base(w)) == sorted("בראשית") for w in ("בראתיש", "בריתאש", "אבירשת", "באתשרי"))
           and sorted("בהבראם") == sorted("באברהם"),
           "8.6: בראשית 913 = 'במצות עשה'; בהבראם 250 = ברמח; and by combination בראשית is 'בראת יש', 'ברית אש', 'אב "
           "ירשת', 'בא' תשרי', and בהבראם is באברהם", "8.6's reckonings do not hold")
    # part 3, the combined: the sum of all the orders
    r.need(2 * gematria("בר") == gematria("דת") and u(6 * gematria("ברא")) == 219 == 2 + gematria("עבד") + gematria("נאמן")
           and u(24 * gematria("בראש")) == 84 == gematria("ידע") == gematria("עוזא") == gematria("הגלגל") + gematria("אחד")
           and u(120 * gematria("בראשי")) == 621 == sum(gematria(w) for w in "גלגל חכמה ותבונה אחד".split())
           and quoted(TZ, "9.6", "ברא באר ראב רבא אבר ארב"),
           "9.2-9.9, חשבון צירופי, the number of all a word's orders (its number times n!, the thousands back to units): "
           "בר רב 404 = ד\"ת; ברא's six, 1218 → רי\"ט 219 = 'בעב\"ד נאמ\"ן'; בראש's 24, 12072 → פ\"ד 84 = ידע = 'עוז\"א' "
           "= 'הגלג\"ל אח\"ד'; בראשי's 120, 61560 → תרכ\"א 621 = 'גלגל חכמה ותבונה אחד'. (The figures 1218, 12072 in "
           "parentheses in 9.6 and 9.9 are Gross's.)", "9's reckonings do not hold")
    have = dict(re.findall(r"(\S+) חשבון (\S+)", S.clean(para(TZ, "10.3")).split("⟧")[0].replace("|", " ").replace("/", " ")))
    wrong = [k for k, v in have.items() if tz_number(v) != gematria(k)]
    r.need(len(have) == 24 and not wrong,
           "10.3, חשבון שמיי: the names of the letters and their numbers, אלף קי\"א, בית תי\"ב, … (הא and הי, וו and ואו "
           "both given), תו ת\"ו", f"10.3: {len(have)} names; wrong {wrong}")
    r.need(u(name_sum("בראשית")) == 810 and quoted(TZ, "10.4", "ובחזרת חלילה שמונה מאות ועשר שסימנם תת\"י")
           and gematria("יודהאואוהא") == 45 and gematria("אלףחתדלת") == 953 == gematria("שמע") + gematria("ישראל") + 2
           and gematria("אלףלמדהאיודמם") == gematria("ארץ") and gematria("פו") == gematria("אלהים"),
           "10.4-10.5: בראשית by its letters' names, בית רש אלף שין יוד תו, 1809 → תת\"י; יהוה 26, by the names יוד הא "
           "ואו הא 45 = מ\"ה; the names of כ\"ו, כף וו, add פ\"ו = אלהים; אלף חת דלת 953 = שמע ישראל with its two "
           "words; אלהים by its names 291 = ארץ", "10.4-10.5 do not hold")
    have = re.findall(r"((?:\S+ )?\S+) חשבונו (\S+)", S.clean(para(TZ, "11.9")).replace(",", ""))
    wrong = [(k, v) for k, v in have if tz_number(v) != gematria(k)]
    r.need(len(have) == 27 and not wrong and [k for k, _ in have] == nums[:20] + nums[20:]
           and u(gematria("תשעמאות")) == gematria("ירח"),
           "11.9, חשבון מספרי: the names of the numbers and their numbers, אחד י\"ג, שנים ת', שלשה תרל\"ה, … תשע מאות "
           "תתתי\"ז; 'הרי יר\"ח': תשע מאות 1217 → 218 = ירח, the last of the spheres as ץ the last of the numbers",
           f"11.9: {len(have)} names; wrong {wrong}")
    r.need(gematria("יהוה") == 26 and gematria("יודהאווהי") == 53 and u(number_sum("יהוה")) == 887
           and 26 + 53 + 887 == 966 == gematria("שם") + gematria("מפורש"),
           "11.15-11.16: the Name in the three reckonings: יהוה 26; יו\"ד ה\"א ו\"ו ה\"י 53 (ג\"ן); עשרה חמשה ששה חמשה "
           "1886 → 887; together 966 = 'ש\"ם מפור\"ש'", "11.16 does not hold")
    # part 6, adding the letters and the words
    r.need(gematria("אבג") + 3 + 1 == 10 and name_sum("אבג") == 606 and u(number_sum("אבג")) == 49
           and 26 + 4 + 2 == gematria("כבוד") and gematria("אלהים") + 5 == gematria("מלאך") and gematria("אלהים") + 1 == gematria("פז")
           and gematria("אחד") + 3 + 1 == gematria("והו") and gematria("אחד") + 1 == gematria("די"),
           "12.2-12.4, חשבון מוספי: אבג 6, combined ל\"ו, by names תר\"ו (606), by number names מ\"ט (1048 → 49); with "
           "its 3 letters and 1 word, 10. יהוה 26 with 4 letters and 2 words 32 = כבוד = ל\"ב נתיבות; אלהים 86 with "
           "its 5 letters 91 = מלאך, with the word 87 = פ\"ז; אחד 13 with its letters and word 17 = וה\"ו (the first of "
           "the 72), with the word only 14 = 'אחד אמר לעולמו ד\"י'", "12's reckonings do not hold")
    r.todo("12.4, 'שמע ישראל מורה כי יש שם ער כשתוסיף המלה והאותיות': not yet computed (951 with 8 letters and 2 "
           "words is 961)")
    # part 7, the letter with all before it
    have = re.findall(r"(\S)' חשבו(?:ן|נו) ([^,.]+)", S.clean(para(TZ, "13.2")).split("וזו צורתן:")[1].split("הרי מפורש")[0])
    wrong = [(k, v) for k, v in have if tz_number(v.replace("אל\"ף", "אלף")) != before(k)]
    r.need(len(have) == 22 and not wrong and before("חיים") == gematria("ארץ") and before("ה") == gematria("יה")
           and before("אחד") == gematria("אהיה") + gematria("יהוה") == 47 and before("אהיה") == gematria("אלהים")
           and before("יהוה") == 106,
           "13.2, חשבון הקדמיי, each letter with all before it (the triangular numbers 1, 3, 6, 10, 15 …, ת' 'אל\"ף "
           "תצ\"ה' 1495): חיים 291 = ארץ; ה 15 = י\"ה; אחד 47 = אהיה + יהוה; אהיה 86 = אלהים; יהוה ק\"ו",
           f"13.2: {len(have)} letters; wrong {wrong}")
    # part 8, the square
    txt = S.clean(para(TZ, "14.2")).split("וזה צורתן.")[1].split("הנה לך")[0]
    have = re.findall(r"(\S)' פ\"?ע(?:מים|ם) \S' (?:עולה |חשבונו |עולה חשבונו )*(.+?)(?:,|\.|$| (?=\S' פ))", txt)
    slips = {plain(e["printed"]): e["rule"] for e in figure(fid).get("print_errors") or [] if seen(e)}
    known = [(k, v) for k, v in have if VALUE[k] ** 2 != tz_number(v) and plain(v) in slips
             and u(VALUE[k] ** 2) == u(tz_number(slips[plain(v)]))]
    wrong = [(k, v) for k, v in have if VALUE[k] ** 2 != tz_number(v) and (k, v) not in known]
    if known:
        r.ok("14.2: as the page prints it, seen and registered (sources/figures.yaml " + fid + "): "
             + "; ".join(f"{k}×{k} {v.strip()}" for k, v in known))
    r.need(len(have) == 22 and not wrong and square("חיים") == 865 and square("אהיה") == 151 == gematria("אדני") + gematria("אלהים")
           and square("יהוה") == 186 == gematria("מקום") and square("אחד") == 81 == gematria("כסא"),
           "14.2, חשבון מרובע, each letter times itself (the thousands back to units): חיים 64 + 100 + 100 + 1600 → 601, "
           "תתס\"ה; אהיה 151 = ס\"ה + פ\"ו, אדני and אלהים; יהוה 186 = מקו\"ם ('שהוא ית' מקום העולם'); אחד 81 = כס\"א",
           f"14.2: {len(have)} squares; wrong {wrong}")
    # part 9, the small kind; part 10, a word letter by letter
    r.need(gematria("אבגדהו") == gematria("כא") == gematria("אך") and gematria("אברהם") == gematria("רמח") == 248
           and sorted(base("רמח")) == sorted(base("רחם")) and quoted(TZ, "15.2", "רמ\"ח רח\"ם תזכור"),
           "15.2, the reckoning gathered into few letters: אבגדהו 21, כ\"א, אך; אברהם 248, רמ\"ח, and by combination "
           "'רח\"ם תזכור'; 'ומזה המין הם כ\"ו ס\"ה פ\"ו כ\"א' (the numbers of יהוה, אדני, אלהים, אהיה)", "15.2 does not hold")
    r.need(gematria("בג") == gematria("דא") == gematria("ה") and quoted(TZ, "16.2", "בגכק ואח\"כ דאכק")
           and quoted(TZ, "16.3", "עד כאן מכתב היד"),
           "16.2, חשבון פרטי: a word reckoned letter by letter, the one that bears least first: in הכק the ה, built as בג "
           "and דא with כק kept (בגכק, דאכק), then כ with ה and ק kept, then ק. 'עד כאן מכתב היד' (16.3): the eleventh "
           "part, and the third way (the exchange, four parts), are not in the manuscript", "16 not found")
    return r


OH, OHG = "or-hasechel", "or-hasechel-gross"


@check
def or_hasechel_hazkara():
    r = Result("אור השכל: the recitation of the Name (part ח')", "or-hasechel 9.1-9.61; or-hasechel-gross L3323-L3822")
    fid = "or-hasechel-hazkara"
    # 9.2-9.3, 9.61: ten whole names, the first letter rolling through the five vowels
    r.need(math.factorial(5) == 120 and 5 * math.factorial(5) == 600
           and quoted(OH, "9.3", "ה' אותיות מתגלגלות בצירוף ק\"כ פעמים, גם ה' הנקודים משונים זה מזה עולה לחשבון ו' מאות"),
           "9.3: 'ה' אותיות מתגלגלות בצירוף ק\"כ פעמים' (5! = 120), 'גם ה' הנקודים משונים זה מזה עולה לחשבון ו' מאות' "
           "(5 × 120 = 600); 'ואם תגלגלם ה' נקודות עם ה' אותיות … יעלה לחשבון גדול מאד'", "9.3 not found")
    vowels = "חולם קמץ צירי חירק שורק".split()
    names = [(v, w) for w in ("קמץ", "סגול") for v in vowels]
    r.need(len(names) == 10 and quoted(OH, "9.2", "י' שמות שלמים נזכרים בשתי צורות, ובכולן האות הראשון עומד ומתגלגל בנקודן")
           and quoted(OH, "9.3", "חולם של ה' ראשונה אינו זז ממקומו כלל") and quoted(OH, "9.3", "ו' מנוקדת פעם אחת בקמץ ופעם אחת בסגול")
           and quoted(OH, "9.61", "י' מתגלגל בניקודים אבל הו\"ה עומדים") and quoted(OH, "9.52", "הנקוד השרשיי הוא חקצחש"),
           "9.2-9.3, 9.61: the ten whole names are the י through the five root vowels חקצח\"ש (9.52: חולם, קמץ, צירי, "
           "חירק, שורק) with הו\"ה standing, the first ה with חולם, the ו once with קמץ and once with סגול: 5 × 2 = 10, "
           "'ה' כנגד ה' זכר ונקבה'. The names as pointed are not in either copy (the typed copy has no points; Gross p. קו "
           "prints the wheel of 'השם העגול המעושר' with its cells empty, sources/figures.yaml " + fid + ")",
           "9.2-9.3, 9.61 not found")
    # 9.4-9.28: the four tables, א with each letter of the Name, face and back
    heads, shape = [], []
    for i in range(5, 29):
        t = S.clean(para(OH, f"9.{i}")).rstrip(":").strip()
        m = re.match(r"צורת הזכרת אלף עם (\S+) פנים ואחור", t)
        if m:
            heads.append(base(m[1].replace('"', "")))
            shape.append([])
        else:
            front, back = [s.split() for s in t.split(" - ")]
            shape[-1].append((front, back))
    letter = [h[0] for h in heads]
    ok = letter == list("יהוה") and all(
        len(rows) == 5 and all(f == ["א" + c] * 5 and b == [c + "א"] * 5 for f, b in rows)
        for c, rows in zip(letter, shape))
    r.need(ok and quoted(OH, "9.4", "הזכרת א', עם כל אות ואות מהשם פנים ואחור")
           and quoted(OHG, "L3430", "ותתחיל מן י\"א ותוליך י' בראש כל תיבה עד תשלום טור י\"ה"),
           "9.4-9.28: four tables, א with י, ה, ו, ה ('הזכרת א' עם כל אות ואות מהשם פנים ואחור'), each 5 rows of 5 "
           "straight pairs (אי) and 5 reversed (יא): 25 + 25 a table, 200 pairs, 400 letters; first the א at the head of "
           "every word, then 'ותתחיל מן י\"א ותוליך י' בראש כל תיבה' (Gross L3430)",
           f"9.4-9.28: the tables are not 4 × 5 × (5 + 5): {letter}, {[len(s) for s in shape]}")
    r.need(5 * 5 == 25 and quoted(OH, "9.39", "והנקוד עולה כ\"ה חשוב ה' פעמים ה'")
           and quoted(OH, "9.52", "ועלה מספרם בסודם חצי חמשים שהם כ\"ה נקודים"),
           "9.39, 9.52: 'והנקוד עולה כ\"ה, חשוב ה' פעמים ה'': the vowel of the א times the vowel of the letter, the 25 "
           "straight pairs of each table, 'חצי חמשים'", "9.39 not found")
    r.ok("9.4-9.28: the vowels of the four tables are lost here (the typed copy has the letters only, אי אי אי …; "
         "Gross leaves p. צב blank); סולם העליה, which copies this passage, prints them (10.12-10.13): checked in "
         "sulam_vowel_tables")
    # 9.52, 9.50: the dots of the five vowels
    dots = {"חולם": 1, "קמץ": 1, "צירי": 2, "חירק": 1, "שורק": 3}
    r.need(sum(dots.values()) == 8 and quoted(OH, "9.52", "והם כוללים ח' נקודים")
           and quoted(OH, "9.52", "ד' מהנקודים אין להם קו ויש לחמישי שהוא קו נקודה")
           and quoted(OH, "9.50", "צייר השורק בג' נקודות למטה"),
           "9.52: the five root vowels 'כוללים ח' נקודים': חולם 1, קמץ 1 (with its line, 'ויש לחמישי שהוא קו נקודה'), "
           "צירי 2, חירק 1, שורק 3 ('צייר השורק בג' נקודות למטה', 9.50) = 8", "9.52 not found")
    # 9.39: חלם, ש, חשמל, and the names of ח ל מ (Gross p. צו, read on the page 2026-12-09)
    g = gematria
    fill = sum(g(n[1:]) for n in ("חת", "למד", "מם"))
    r.need(g("חלם") == g("החכמה") == 78 and g("רוחאלהים") == 300 and g("חלם") + 300 == g("חשמל") == g("שעח") == 378
           and g("חמשה") + 25 == 378 and fill == g("תפד") == g("דעת") + 10 == 484
           and g("חלם") + fill == g("חתלמדמם") == g("ראשונה") == 562
           and quoted(OHG, "L3464", "חברם הרי שע\"ח והם חשמ\"ל")
           and quoted(OHG, "L3464", "ועוד ח\"ת למ\"ד מ\"ם הרי מדת\"ם חל\"ם, והנוסף תפ\"ד והכל החכמ\"ה דע\"ת י' ראשונ\"ה")
           and quoted(OH, "9.39", "והנוסף הפ\"ה חס\"ד"),
           "9.39 (Gross L3464, p. צו): חלם 78 = 'החכמ\"ה'; ש 300 = 'רו\"ח אלהי\"ם', the three mothers, 'ועמו נשלם "
           "חשמ\"ל': 300 + 78 = 378; and 'והנה חמשה והנקוד עולה כ\"ה … חברם הרי שע\"ח': חמשה 353 + 25 = 378 = חשמל. "
           "The names of ח ל מ, ח\"ת למ\"ד מ\"ם, add מדת\"ם: ת 400 + מד 44 + ם 40 = 'תפ\"ד' 484 = 'דע\"ת י'' (474 + 10), "
           "and the whole, 78 + 484 = 562 = 'ראשונ\"ה'. The typed copy's 'והנוסף הפ\"ה חס\"ד' (9.39) does not give it",
           "9.39's reckonings do not hold")
    # 9.45-9.50: the line, the square and the cube of 1 to 10
    rows = [S.clean(para(OH, f"9.{i}")).rstrip(":").split() for i in (47, 48, 49)]
    num = [[1000 if w == "אלף" else g(base(w)) for w in row] for row in rows]
    want = [[n ** k for n in range(1, 11)] for k in (1, 2, 3)]
    r.need(num == want, "9.47-9.49: the three rows, א … י; א ד ט יו כה … ק; א ח כז סד … תשכט אלף, are n, n², n³ for 1 to "
           "10 (Gross p. ק, read on the page 2026-12-09)", f"9.47-9.49 differ: {num}")
    s1, s2, s3 = (sum(x) for x in want)
    r.need(s1 == g("הכל") == 55 and s2 == g("שכינה") == 385 and s3 == 3025 == 3000 + g("כה") and g("בא") == g("ג") == 3
           and quoted(OH, "9.50", "וכלל חיבור האורך הוא הכ\"ל, וכלל חיבור הרוחב שכינ\"ה, וכלל חיבור העמק בסימן ב\"א כ\"ה שהם ג\"א וכ\"ה"),
           "9.50: the sums: the line 55 'הכ\"ל', the square 385 'שכינ\"ה', the cube 3025 'ב\"א כ\"ה שהם ג\"א וכ\"ה' (בא 3, "
           "three thousand, and 25)", "9.50's sums do not hold")
    u = thousands_to_units
    total = g("לחת")
    gross_signs = [g("לכה"), g("שלכה"), u(3000 + g("כה"))]
    typed_signs = [g("לכה"), g("שלנה"), u(3000 + g("כה"))]
    r.need(total == g("לדרדר") == g("המשיח") + g("כהן") == 438 and sum(gross_signs) == 438 and sum(typed_signs) == 468
           and u(s1 + s2 + s3) == 468
           and quoted(OHG, "L3598", "הנה סימן הראשונים לכ\"ה, והשניים שלכ\"ה, והשלישיים גכ\"ה, וסימן כלם המשי\"ח כה\"ן")
           and quoted(OH, "9.50", "והשניים שלנ\"ה"),
           "9.50: the signs, 'הראשונים לכ\"ה' 55, 'והשלישיים גכ\"ה' (3 thousand and 25 → 28); the total named three times, "
           "'לח\"ת', 'לדר דר', 'המשי\"ח כה\"ן', 438. With Gross's 'והשניים שלכ\"ה' (355, read on p. ק) the signs make 438; "
           "with the typed copy's 'שלנ\"ה' (385, the true sum, = שכינה) they make 468, which is also the three sums "
           "(3465 → 468). Each reading agrees with one part of the text: a reading difference, registered "
           "(sources/figures.yaml " + fid + ")", "9.50's signs do not hold")
    r.todo("9.50: which reading is the author's, שלכ\"ה (the total 438 holds) or שלנ\"ה (the sign equals its sum), is not "
           "settled; a manuscript would decide it")
    r.todo("9.32: 'סוד ההזכרה בכלל האותיות מספרו עולה השמות א\"ש, ולו ד' אלפין הרי רא\"ש' (Gross L3376: 'השמות אשר לו "
           "ד' אלפי\"ן הרי רא\"ש'): what is counted is not yet understood")
    # 9.59: the breaths
    rests = [("between the א and the letter joined to it", "ולא תבדיל בין נשימת הא' לנשימת האות הדבק בו כי אם נשימה אחת", 1),
             ("between one pair and the next", "יש לך יכולת להנשים ב' נשימות בלי מבטא ולא יותר", 2),
             ("at the end of every row", "ובתשלום כל טור וטור יש לך רשות להנשים ה' נשימות לבד ולא יותר", 5),
             ("between the table of י and the table of ה", "שבין דף של יו\"ד לדף של ה' תוכל להנשים כ\"ה נשימות לא יותר", 25)]
    r.need(all(quoted(OH, "9.59", q) for _, q, _ in rests) and [n for *_, n in rests] == [1, 2, 5, 25] and 5 * 5 == 25,
           "9.59, the rests between the letters, by level: " + "; ".join(f"{w}, {n}" for w, _, n in rests)
           + " (5 × 5; 'וכן בין ה\"א לו' ובין ו' לה\"א רק פחות מכ\"ה')", "9.59's rests not found")
    head = [("חולם", "למעלה"), ("חירק", "למטה"), ("שורק", "משיכה אמצעית"), ("צירי", "מהשמאל אל הימין"), ("קמץ", "מהימין אל השמאל")]
    r.need(quoted(OH, "9.59", "ובצרי תמשיך ראשך מהשמאל אל הימין, ובקמץ מהימין אל השמאל")
           and quoted(OHG, "L3750", "ובצרי תמשיך ראשך מהשמאל אל הימין, ובקמץ מהימין אל השמאל")
           and quoted("chayei-haolam-haba", "1.178", "נגן באות והנע ראשך מהשמאל אל הימין")
           and quoted("chayei-haolam-haba", "1.178", "ונענע ראשך מהימין אל השמאל, היפך מן הקמץ"),
           "9.59, the head with each vowel: " + "; ".join(f"{v} {d}" for v, d in head) + ". Both copies agree; חיי העולם "
           "הבא (1.178) gives them the other way round: קמץ 'מהשמאל אל הימין', צרי 'מהימין אל השמאל, היפך מן הקמץ'", "9.59's head movements not found")
    r.need(quoted(OHG, "L3750", "ובכולם אחר שתשלים אם תראה צורה לפניך תשתחוה מיד כנגדה")
           and not quoted(OH, "9.59", "אם תראה צורה לפניך"),
           "9.59: Gross (L3750, p. קה) has the lines the typed copy lost after the head movements: 'ובכולם אחר שתשלים אם "
           "תראה צורה לפניך תשתחוה מיד כנגדה. ואם תשמע קול … ואמור דבר אדוני כי שומע עבדך'",
           "9.59: the passage on the form and the voice is in neither or in both copies")
    return r


# --- report -------------------------------------------------------------------------------

SUL = "sulam-haaliyah"
PT = "[\u0591-\u05C7]"


def pointed_pairs(work: str, addr: str) -> list[tuple[str, str, str, str]]:
    """The pointed pairs of a ⟦טבלה⟧ or ⟦שורות⟧ in reading order: (letter, vowel, letter, vowel)."""
    t = para(work, addr)
    t = t[t.index("⟦"):t.rindex("⟧")]
    return [(a, v.replace("ֺ", "ֹ"), b, w.replace("ֺ", "ֹ"))
            for a, v, b, w in re.findall(rf"([א-ת])({PT}+)([א-ת])({PT}+)", t)]


@check
def sulam_vowel_tables():
    """סולם העליה פרק ט' prints the tables of two letters in the five vowels, face and back
    (10.11: א with ד, נ with י), and then the four of the Name: א with י, ה, ו, ה (10.12-10.13).
    The rule as the tables show it: row r is the first letter in the r-th vowel (נוטריקון order,
    holam kamatz tzere hirik kubutz); the second letter runs through the five from the same
    vowel on, around (a cyclic square); the back half puts the second letter first in the row's
    vowel and runs the first. These four are the tables אור השכל ח' 9.5-9.28 gives without points."""
    r = Result("The vowel tables, face and back; א with each letter of the Name", "sulam-haaliyah 10.11-10.13")
    fid = "sulam-vowel-tables"
    V = ["ֹ", "ָ", "ֵ", "ִ", "ֻ"]
    names = {"ֹ": "holam", "ָ": "kamatz", "ֵ": "tzere", "ִ": "hirik", "ֻ": "kubutz"}
    tables = []
    for addr in ("10.11", "10.12", "10.13"):
        prs = pointed_pairs(SUL, addr)
        r.need(len(prs) == 100, f"{addr}: two tables of 5 rows × (5 + 5) pairs", f"{addr}: {len(prs)} pairs")
        tables += [(addr, prs[i:i + 50]) for i in range(0, len(prs), 50)]
    regs = [e for e in figure(fid).get("print_errors") or []]
    pairs_seen = []
    for addr, t in tables:
        x, y = t[0][0], t[0][2]
        pairs_seen.append(x + y)
        diffs = []
        for row in range(5):
            for c in range(10):
                a, b = (x, y) if c < 5 else (y, x)
                want = (a, V[row], b, V[(row + c % 5) % 5])
                got = t[row * 10 + c]
                if got != want:
                    diffs.append(("".join(got), "".join(want), f"row {row + 1}, {'face' if c < 5 else 'back'} {c % 5 + 1}"))
        for g, w, where in diffs:
            e = next((e for e in regs if str(e.get("at")) == addr and base(e["printed"]) == base(g)
                      and e["printed"] == g and e["rule"] == w), None)
            if e and seen(e):
                r.ok(f"{addr} {x}{y}, {where}: {g} for {w}, as the page prints it (seen {e['seen']})")
            elif e:
                r.todo(f"{addr} {x}{y}, {where}: {g} for {w}, registered, to see on the page")
            else:
                r.bad(f"{addr} {x}{y}, {where}: printed {g}, the rule gives {w}")
        if not diffs:
            r.ok(f"{addr} {x} with {y}: all 50 pairs as the rule gives them")
    r.need(pairs_seen == ["אד", "ני", "אי", "אה", "או", "אה"],
           "the six tables: אד and ני (the letters of אדני), then א with י, ה, ו, ה", f"the tables: {pairs_seen}")
    r.ok("row r: the first letter in vowel r (" + ", ".join(names[v] for v in V) + "), the second from vowel r on, "
         "around: vowel (r + c) mod 5, a cyclic Latin square; each of the 25 pairs of vowels once a half")
    r.need(quoted(SUL, "10.11", "בונות ן' בתים, כ\"ה ישרים וכ\"ה הפוכים"),
           "'ן' בתים, כ\"ה ישרים וכ\"ה הפוכים' (10.11): 25 + 25 = 50 a table", "the count of 10.11 not found")
    # the same four tables in אור השכל, without points
    bare = lambda prs: ["".join((a, b)) for a, _, b, _ in prs]
    oh = []
    for n in range(5, 29):
        t = S.clean(para(OH, f"9.{n}"))
        oh += re.findall(r"\b([א-ת]{2})\b", t.split(":")[0]) if "צורת" not in t else []
    sul = sum(([t[0][0] + t[0][2]] * 5 + [t[0][2] + t[0][0]] * 5 for addr, t in tables[2:] for _ in range(5)), [])
    same = sum(a == b for a, b in zip(oh, sum((bare(t) for addr, t in tables[2:]), [])))
    r.need(oh == sul, "stripped of their points, the Sulam's four tables are letter for letter אור השכל ח' 9.5-9.28 "
           f"(200 pairs; {same} as printed, the rest the two cells above), which the typed copy gives without "
           "a point and Gross's p. צב not at all",
           f"אור השכל 9.5-9.28 has {len(oh)} pairs; their letters differ from the Sulam's tables")
    return r


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("-v", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)
    lines = ["# Checks of the methods against the sources' own tables", "",
             "Generated by `python scripts/method-checks.py --write` (do not edit). Each check "
             "reads a table or reckoning from a work by its address, computes it with "
             "`scripts/namelib.py`, and lists where they agree and where they differ. A "
             "difference is a finding to settle against the page image.", ""]
    total_bad = 0
    for fn in CHECKS:
        r = fn()
        total_bad += bool(r.differ)
        mark = ("agrees" if not r.differ else f"{len(r.differ)} difference(s)") + \
            (f", {len(r.open)} open" if r.open else "")
        print(f"{'✓' if not r.differ else '✗'} {r.name} [{r.where}]: {mark}")
        if a.v:
            for m in r.agree:
                print("    ✓", m)
            for m in r.differ:
                print("    ✗", m)
            for m in r.open:
                print("    ?", m)
        lines += [f"## {r.name}", "", f"Source: `{r.where}`. {mark}.", ""]
        lines += ([f"- ✓ {m}" for m in r.agree] + [f"- ✗ {m}" for m in r.differ]
                  + [f"- ? open: {m}" for m in r.open] + [""])
    if a.write:
        out = ROOT / "knowledge" / "methods" / "CHECKS.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(lines), encoding="utf-8")
        print(f"→ {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
