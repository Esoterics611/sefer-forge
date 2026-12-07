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
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sourcelib as S  # noqa: E402
from namelib import (FINALS, FINAL_VALUE, LETTERS, VALUE, ayak, base, gematria, groups, house_count,  # noqa: E402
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
             if have[i:i + size] != want[i:i + size]]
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


# --- report -------------------------------------------------------------------------------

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
        mark = "agrees" if not r.differ else f"{len(r.differ)} difference(s)"
        print(f"{'✓' if not r.differ else '✗'} {r.name} [{r.where}]: {mark}")
        if a.v:
            for m in r.agree:
                print("    ✓", m)
            for m in r.differ:
                print("    ✗", m)
        lines += [f"## {r.name}", "", f"Source: `{r.where}`. {mark}.", ""]
        lines += [f"- ✓ {m}" for m in r.agree] + [f"- ✗ {m}" for m in r.differ] + [""]
    if a.write:
        out = ROOT / "knowledge" / "methods" / "CHECKS.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(lines), encoding="utf-8")
        print(f"→ {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
