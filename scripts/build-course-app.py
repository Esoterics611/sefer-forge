#!/usr/bin/env python3
"""The data of the web app of חיי העולם הבא (discourse 009, the course), exported from the checks.

Every table the app draws comes from here, and here from the same functions that check it against
the sources (scripts/method-checks.py, scripts/namelib.py, sources/figures.yaml): the 72 and its
three verses, the 54 with the cell each letter is taken from, the ten names of Gross pp. מב-נא, the
vowels and the head, the seals, the twelve circles, the nine points of the body, and the book's
reckonings. Each is asserted before it is written; every quotation is found in its paragraph, and a
reckoning's paragraph is found by its own words. So the app cannot show a rule the checks have not
reproduced (plan-tools.md §3).

    python scripts/build-course-app.py          → discourses/009-chochmat-hatzeruf/app/data.js
    python scripts/build-course-app.py --check  → assert only
    python scripts/build-course-app.py --site   → and copy the app to site/he/tzeruf/ (then deploy-site.sh)
"""
from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from collections import Counter
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
_spec = importlib.util.spec_from_file_location("mc", ROOT / "scripts" / "method-checks.py")
mc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mc)
from namelib import (VALUE, FINAL_VALUE, base, plain, gematria, thousands_to_units,  # noqa: E402
                     unweave, weave, distinct_permutations, letter_grid)

OUT = ROOT / "discourses" / "009-chochmat-hatzeruf" / "app" / "data.js"
SITE = ROOT / "site" / "he" / "tzeruf"
APP_FILES = ["index.html", "app.css", "app.js", "hazkara.html", "hazkara.css", "hazkara.js", "data.js"]
CHB = "chayei-haolam-haba"
PARAS = {k: plain(mc.S.clean(v)) for k, v in mc.S.paragraphs(CHB).items() if k.startswith("1.")}


def q(addr: str, words: str, work: str = CHB) -> dict:
    """A quotation, found in its paragraph."""
    assert mc.quoted(work, addr, words), f"not in {work} {addr}: {words}"
    return {"a": addr, "t": words, "w": work}


def where(anchor: str) -> str:
    """The one paragraph of 1.1-1.268 holding these words."""
    hits = [k for k, v in PARAS.items() if plain(anchor) in v]
    assert len(hits) == 1, f"{anchor}: {hits}"
    return hits[0]


# --- the three verses, as words (their letters asserted to be the 72 unwoven) ----------------------
VERSES = [
    ("ויסע", "ויסע מלאך האלהים ההלך לפני מחנה ישראל וילך מאחריהם ויסע עמוד הענן מפניהם ויעמד מאחריהם"),
    ("ויבא", "ויבא בין מחנה מצרים ובין מחנה ישראל ויהי הענן והחשך ויאר את הלילה ולא קרב זה אל זה כל הלילה"),
    ("ויט", "ויט משה את ידו על הים ויולך יהוה את הים ברוח קדים עזה כל הלילה וישם את הים לחרבה ויבקעו המים"),
]


def side(spec: str) -> dict:
    """One side of a reckoning: 'w:words' (each word's letters), 'a1000:word' (א a thousand),
    'sum:w1|w2' (words added), 'sq:word' (each letter times itself), 'tri:word' (the word written as a
    triangle, י יה יהו יהוה), 'big:word' (final letters 500-900), 'n:label=expr' (a number)."""
    kind, _, body = spec.partition(":")
    if kind == "n":
        label, _, expr = body.rpartition("=")
        return {"l": label, "v": eval(expr, {"__builtins__": {}}), "how": "n"}
    if kind == "sum":
        ws = body.split("|")
        parts = [[[ch, VALUE.get(base(ch), 0)] for ch in w if base(ch) in VALUE] for w in ws]
        return {"l": " + ".join(ws), "v": sum(map(gematria, ws)), "how": "sum", "parts": parts,
                "sub": [gematria(w) for w in ws]}
    w = body
    letters = [ch for ch in w if base(ch) in VALUE]
    if kind == "w":
        vals = [VALUE[base(ch)] for ch in letters]
    elif kind == "big":
        vals = [FINAL_VALUE.get(ch, VALUE[base(ch)]) for ch in letters]
    elif kind == "a1000":
        vals = [1000 if (i == 0 and base(ch) == "א") else VALUE[base(ch)] for i, ch in enumerate(letters)]
    elif kind == "sq":
        vals = [VALUE[base(ch)] ** 2 for ch in letters]
    elif kind == "tri":
        vals = [sum(VALUE[base(c)] for c in letters[:i + 1]) for i in range(len(letters))]
        return {"l": w, "v": sum(vals), "how": "tri",
                "parts": [["".join(letters[:i + 1]), v] for i, v in enumerate(vals)]}
    else:
        raise ValueError(spec)
    return {"l": w, "v": sum(vals), "how": kind, "parts": [[ch, v] for ch, v in zip(letters, vals)]}


# (anchor in the text, [sides], note). Every side must come to one number.
RECKON = [
    ("סוד מספר אותיות ירו של ים", ["w:ירו", "n:3 × 72=3*72"], "שלשה פסוקים של ע\"ב אותיות"),
    ("וסודו כח דן העולם", ["w:עץ החיים", "w:כח דן העולם"], ""),
    ("מאשר בגימ' המצות", ["w:מאשר", "w:ישראל", "w:שכל הפועל", "w:רואה ואינו נראה", "w:המצות"], ""),
    ("וסוד קדם ב' פעמים ע\"ב", ["w:קדם", "n:2 × 72=2*72"], ""),
    ("מספר שלשה שמות השם עולה קע\"ז וסודם ג\"ן עד\"ן", ["sum:אלהים|יהוה|אדני", "w:גן עדן"], ""),
    ("ב' שמות כ\"ו ס\"ה סודם מלא\"ך", ["sum:יהוה|אדני", "w:מלאך", "w:כסהו"], "ויעקב הוא פעמיים 91"),
    ("ואמנם הוא אשר שמו שד\"י", ["w:שדי", "w:מטטרון"], ""),
    ("וגימ' אליהו הוא ב\"ן", ["w:אליהו", "w:בן"], ""),
    ("עולה הכל אנכי", ["n:5 × 216=5*216", "a1000:אנכי"], "חמש פעמים רי\"ו, והא' אלף"),
    ("יוד פעמים רי\"ו סודם בצלם", ["n:10 × 216 = 2160, באחדות 2 + 160=2+160", "w:בצלם"],
     "האלפים נחשבים כאחדים"),
    ("בחשבון המרובע יוצא מן יהו\"ה", ["sq:יהוה", "w:מקום"], "כל אות כפולה בעצמה"),
    ("ונקרא זמן הוא אמון", ["w:זמן", "w:אמון"], ""),
    ("וסוד זמ\"ן זי\"ן מ\"ם נו\"ן", ["w:זין מם נון", "w:נברא", "w:מבריא"], "אותיות זמן במילואן"),
    ("חבר מספר זמן נברא ותמצא כולל שמי", ["sum:זמן|נברא", "w:שמי"], ""),
    ("והם שמות הערפל", ["w:ערפל", "w:רקיע"], ""),
    ("ושניהם בת זכר ורוח הקודש שווה להם", ["w:בת זכר", "w:רוח הקודש"], ""),
    ("וכל פ\"ה מיל\"ה", ["w:פה", "w:מילה"], ""),
    ("והם צ\"ט", ["w:צט", "w:סגול"], "ג\"ל ג\"ל ג\"ל"),
    ("והראשון לב והשני דין והשלישי דמיון", ["sum:לב|דין|דמיון", "sum:כו|פנים"], "שלשת הזמנים, כל אחד במשולש"),
    ("כ\"ד שמות שסימנם דודי", ["w:דודי", "n:24=24"], "תיבות בפסוק"),
    ("ואם אתה רואה דמות נער או דמות שך", ["w:שך", "w:נער"], ""),
    ("חבר חנוך עם דרכו ותמצא סודו", ["sum:חנוך|דרכו", "w:מטטרון", "w:שדי"], ""),
    ("כי מראה שסוד פסוק הוא גבריאל", ["w:פסוק", "w:מראה", "w:גבריאל"], ""),
    ("וסוד קמץ כדור", ["w:קמץ", "w:כדור", "w:מקיף", "w:מפיק"], ""),
    ("כי מספר י\"ב שמות עולים חדש", ["n:12 × 26=12*26", "w:חדש"], ""),
    ("וסימן מספר אלה עבדים ואלה עבדים ושניהם רבים", ["n:6 × 21=6*21", "w:עבדים"], "ששה חותמות של יה\"ו"),
    ("וסימן מספר אלה עבדים ואלה עבדים ושניהם רבים", ["n:2 × 126=2*126", "w:רבים"], "שתי הצורות"),
    ("מ\"ח וסודו כוכ\"ב והוא יוב\"ל ושמו חי\"ל", ["n:12 × 4=12*4", "w:כוכב", "w:יובל", "w:חיל"],
     "אותיות עיגול אחד"),
    ("ותמצאם מוחלי\"ן לוחמי\"ן", ["n:12 × 12=12*12", "w:מוחלין", "w:לוחמין"], "תיבות כל העיגולים"),
    ("כולם עולים ארי\"ם ותמי\"ם", ["w:ברכת כהנים", "w:ארים ותמים"], ""),
    ("וגימ' כ\"ל מעשי\"ו הי\"ו", ["w:מלאכתו", "w:כל מעשיו היו"], ""),
    ("בשם ויסע שסודו חכמה ובינה", ["w:ויסע", "w:חכמה ובינה", "w:מלאך האדמה"], "ויסע, הפסוק הראשון של ע\"ב"),
    ("ואמנם חתימת כי טוב סודה כ\"ח י\"ט", ["w:כי טוב", "w:כח יט", "w:כי טח"], ""),
]

# (anchor, [the same letters in other orders], note)
ANAGRAM = [
    ("והסוד גן עדן, עד נגן", ["גן עדן", "עד נגן"], "הגן הגוף, עדן הנפש, והנגינה הנבואה"),
    ("ונוטריקון אצ\"ן מצורף צאן", ["אצן", "צאן"], "אותיות, צירופים, נקודות"),
    ("זן ממקום", ["זמן מקום", "זן ממקום"], ""),
    ("מצורפים שם האלוהי", ["משה אליהו", "שם האלוהי"], ""),
    ("סמר אלי הוה שסודו מסר לנו", ["סמר אלי הוה", "מסר אליהו ה"], "השם השמיני"),
    ("כמו שהיו האבות דבקי השם", ["בקם שדי", "דבקי שם"], ""),
    ("הו\"א רי\"י והי\"א רי\"ו", ["יהי אור", "הוא ריי"], ""),
    ("אות מלך", ["מלאכתו", "אות מלך", "תו מלאך"], ""),
    ("כי יעיד הסכל", ["כי יד על כס יה", "כי יעיד הסכל", "כי ידע הכסיל"], ""),
    ("וסוד צר\"י יצר", ["צרי", "יצר"], ""),
    ("והנה י\"ה מיבש ים", ["ים יבשה", "יה מיבש"], ""),
    ("ויה יערב", ["ויהי ערב", "ויה יערב"], ""),
]

FIN = dict(zip("כמנפצ", "ךםןףץ"))


def fin(w: str) -> str:
    return w[:-1] + FIN.get(w[-1], w[-1]) if w else w


def build() -> dict:
    N = mc.the72()
    A, B, C = unweave(N)
    verses = []
    for (name, text), letters in zip(VERSES, (A, B, C)):
        assert base(text.replace(" ", "")) == letters, f"the verse {name} is not the 72 unwoven"
        verses.append({"n": name, "words": text.split()})
    assert weave(A, B, C) == N

    T = mc.ten_names()
    assert T[1] == N
    for k in (3, 5, 7):
        L = "".join(T[k - 1])
        assert weave(L[:72], L[72:144], L[144:]) == T[k]
    for k in (2, 4, 6, 8):
        H = mc.odd_houses(T[k - 1])
        assert all(mc.letters(H[h]) == mc.letters(T[k][3 * h:3 * h + 3]) for h in range(24))
    assert T[9] == [a + b + c for a, b, c in zip(A, B, C)]
    for k in T:
        assert Counter("".join(T[k])) == Counter("".join(N)), f"name {k} has other letters"

    d = mc.fifty_four_data()
    assert d["got"] == 216 and not d["bad"]
    typed_in = [len(mc.fifty_four_entries(mc.S.clean(mc.para(CHB, f"1.{p}")))) for p in range(37, 91)]
    assert typed_in == [1] * 54, "a paragraph of 1.37-1.90 is not one entry"
    grid = letter_grid(N)
    names_at = d["names_at"]

    def options(parts):
        return [[(r, 3 * c + k) for r, c in names_at[n] for k in range(3) if grid[r][3 * c + k] == l]
                for l, n in parts]

    def orbit(qs):
        r, j = min(qs)
        return len(qs) == 4 and (qs == {(r, j), (r, 23 - j), (8 - r, j), (8 - r, 23 - j)} or
                                 (all(x[0] == 4 for x in qs) and {23 - x[1] for x in qs} == {x[1] for x in qs}))
    # first the words that take a mirror orbit of the grid (the check counts 44), on those cells;
    # then the rest by matching, as the check proves every letter is taken once
    chosen, used = {}, set()
    for i, (w, parts) in enumerate(d["final"]):
        for choice in product(*options(parts)):
            qs = set(choice)
            if orbit(qs) and qs.isdisjoint(used):
                chosen[i] = list(choice)
                used |= qs
                break
    rest = [(i, k) for i in range(len(d["final"])) if i not in chosen for k in range(4)]
    slot_opts = {(i, k): [c for c in options(d["final"][i][1])[k] if c not in used] for i, k in rest}
    match: dict = {}

    def aug(s_, seen_):
        for c in slot_opts[s_]:
            if c not in seen_:
                seen_.add(c)
                if c not in match or aug(match[c], seen_):
                    match[c] = s_
                    return True
        return False
    assert all(aug(s_, set()) for s_ in rest)
    at = {s_: c for c, s_ in match.items()}
    f54 = []
    for i, (w, parts) in enumerate(d["final"]):
        cells = chosen.get(i) or [at[(i, k)] for k in range(4)]
        assert all(grid[r][j] == l for (r, j), (l, _) in zip(cells, parts))
        f54.append({"w": w, "p": f"1.{37 + i}", "parts": [[l, n] for l, n in parts],
                    "cells": [list(c) for c in cells], "orbit": i in chosen})
    assert len({tuple(c) for e in f54 for c in e["cells"]}) == 216
    assert sum(e["orbit"] for e in f54) == 44, sum(e["orbit"] for e in f54)

    fig = mc.figure("chayei-haolam-haba-12-circles")["rows"]
    twelve = [base(w) for row in mc.figure("chayei-haolam-haba-12")["rows"] for w in row]
    assert sorted(twelve) == distinct_permutations("יהוה")
    ehyeh = [base(w) for w in fig["ehyeh_first"]]
    assert ehyeh == [w.translate(str.maketrans("יו", "אי")) for w in twelve]
    keys = ["א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט", "י", "יא", "יב"]

    seals = mc.figure("chayei-haolam-haba-seals")["rows"]
    gra = {"up": "יהו", "down": "יוה", "front": "היו", "back": "הוי", "right": "ויה", "left": "והי"}
    typed = {}
    for k, a, i in [("up", "1.199", 2), ("down", "1.199", 6), ("front", "1.200", 2), ("back", "1.200", 6),
                    ("right", "1.201", 2), ("left", "1.201", 6)]:
        typed[k] = base(mc.S.clean(mc.para(CHB, a)).split()[i])

    vfig = mc.figure("chayei-haolam-haba-vowels")["rows"]["classes"]
    point = {"חולם": "ֹ", "קמץ": "ָ", "צירי": "ֵ", "חיריק": "ִ", "קבוץ": "ֻ"}
    vowel_of = {}
    for v, s in vfig.items():
        for ch in s.split():
            b = base(ch)
            if len(b) == 1 and b in VALUE:
                vowel_of[b] = v
    vowel_of["ג"] = "חיריק"
    assert set(vowel_of) >= set("".join(N))
    head = [
        ("חולם", "up", q("1.171", "ואח\"כ כאשר תמשיך תנועות האות בהזכרה, תניע ראשך לצד מעלה")),
        ("קמץ", "ltr", q("1.178", "והנע ראשך מהשמאל אל הימין")),
        ("צירי", "rtl", q("1.178", "ונענע ראשך מהימין אל השמאל, היפך מן הקמץ")),
        ("חיריק", "down", q("1.179", "ונענע לראשך למטה כצורת המשתחווה")),
        ("קבוץ", "fwd", q("1.179", "ואל תעלה ראשך ואל תורידהו, כי אם הכל בדרך ישרה")),
    ]

    said = [((0, 1), "ה", "1.187"), ((2, 1), "א", "1.188"), ((2, 0), "ל", "1.188"), ((2, 2), "ו", "1.189"),
            ((1, 0), "ה", "1.190"), ((1, 1), "ז", "1.192"), ((1, 2), "י", "1.195"), ((0, 0), "ו", "1.195"),
            ((0, 2), "ו", "1.195")]
    assert "".join(ch for _, ch, _ in said) == "".join(T[2][:3])

    # the whole recitation (1.167-1.195): the first way, the 72 by its three verses, six names in
    # eighteen breaths, each letter on its vowel with the head; then the last way, the five circles of
    # the understood names, 24 houses each, every letter on its point of the body, the parts named in
    # the way's own form (Gross p. פה, the figure of 1.194)
    pos3 = ["ראש", "תוך", "סוף"]
    fw = mc.figure("chayei-haolam-haba-five-ways")["rows"]
    assert all(w[0] == "ה" and base(w[1:]) == base(p) for w, p in zip(fw[0], pos3))   # "בשם הראשון הם קדמו לאברים"
    for row in fw[1:4]:                                                              # "האברים קדמו לאותיות"
        assert len({w[-1] for w in row}) == 1 and all(base(w[:-1]) == base(p) for w, p in zip(row, pos3))
    assert sorted(row[0][-1] for row in fw[1:4]) == sorted("יהו")   # "בשלשה ... נחתם אחריהם שם הקודש יה"ו"
    assert all(w[-1] == "א" for w in fw[4])                           # "והראשון בחותם ה' והאחרון בחותם א'"
    for (r, c), _l, a in said:                 # the nine points as 1.187-1.195 name them in the first way
        name = f"{pos3[c]} {fw[0][r]}"
        if name == "ראש הסוף":                 # the copy "ראש תוך הסוף"; Gross p. פא "ראש הסוף ל"
            q("1.188", "ראש תוך הסוף")
            q("L18279", "ושוב עוד להזכיר ראש הסוף", "chayei-haolam-haba-gross")
        else:
            q(a, name)
    opening = {2: 'הא"ל וה"ז יו"ו', 4: 'הו"ד מה"ל לי"ו', 6: 'סל"ה וו"ז כה"ו', 8: 'סמרא"ל יהו"ה',
               10: 'מה"מ יל"ה ומ"ה יר"ח'}
    rings = []
    for k, op in opening.items():
        q("1.183", op)
        lets = base(op.replace('"', "").replace(" ", ""))
        assert base("".join(T[k])).startswith(lets), k
        assert len(T[k]) == 72 and all(len(w) == 3 for w in T[k])
        assert Counter(base("".join(T[k]))) == Counter(base("".join(N))), k
        rings.append({"k": k, "houses": [T[k][3 * h:3 * h + 3] for h in range(24)], "forms": fw[len(rings)]})
    assert sum(len("".join(w)) for r_ in rings for w in r_["houses"]) == 5 * 216   # "רי"ו פעמים" each
    assert " ".join(N[:6]) == "והו ילי סיט עלמ מהש ללה" and N[71] == "מומ"
    assert [base(w.replace('"', "")) for w in 'נת"ה הא"א יר"ת שא"ה רי"י או"מ לכ"ב וש"ר'.split()] == N[24:32]
    assert " ".join(N[48:54]) == "והו דני החש עממ ננא נית"
    hz = {
        "rings": rings, "pos": pos3, "order": [[r, c] for (r, c), _l, _a in said],
        "banners": mc.figure("chayei-haolam-haba-banners")["rows"],
        "q": {
            "place": q("1.167", "ובחר לך מקום מיוחד שלא ישמע קולך לשום אדם"),
            "start": q("1.169", "והחל להזכיר בכוונה שלימה בניגון ישר ונחמד ונעים"),
            "east": q("1.178", "כי פניך אתה צריך שיהיו לצד מזרח"),
            "six": q("1.169", "ששה ששה שמות משמות הקדושים בשמונה-עשר נשימות"),
            "open1": q("1.169", "והו ילי סיט עלמ מהש ללה"),
            "v1": q("1.169", 'אחר שהזכיר כ"ד שמות שסימנם "דודי צח ואדום"'),
            "v2": q("1.170", "ואם חס ושלום לא קבלת דבור מפסוק ראשון שהזכרת כראוי, שוב עוד מפסוק שני"),
            "open2": q("1.170", 'נת"ה הא"א יר"ת שא"ה רי"י או"מ לכ"ב וש"ר'),
            "v3": q("1.181", "עוד והחל מן הפסוק השלישי. ועשה בו כאשר עשית לראשונים"),
            "open3": q("1.181", "והו דני החש עממ ננא נית"),
            "breath": q("1.170", "שתנשום בכל אות ואות, נשימה נמשכת אחר הניקוד אשר בה"),
            "nod": q("1.170", "ונענע ראשך בציור הנקודה אשר באות שאתה מזכירה"),
            "level": q("1.171", "אל תטה ראשך לא לימין ולא לשמאל ולא למעלה ולא למטה כלל, אבל ישר את ראשך "
                                "בשווה כאילו הוא בכף מאזניים"),
            "up": q("1.171", "תניע ראשך לצד מעלה כנגד השמים, וסגור עיניך ופתח פיך"),
            "hold": q("1.171", "אל תוריד ראשך עד שתשלים הכל"),
            "rest": q("1.171", "בין כל אות ואות יש לך רשות להמתין, לתקן עצמך ולנשום כשיעור שלש נשימות "
                               "מנשימת ההזכרה"),
            "ltr": q("1.178", "והנע ראשך מהשמאל אל הימין באורך כצורת קו ישר"),
            "back": q("1.178", "ואחר כך שוב והשב ראשך אל פני המזרח אשר לפניך"),
            "bow": q("1.178", "והשתחווה למטה מעט והשלם הכל כאחד"),
            "rtl": q("1.178", "ונענע ראשך מהימין אל השמאל, היפך מן הקמץ"),
            "down": q("1.179", "ונענע לראשך למטה כצורת המשתחווה לפני השם"),
            "fwd": q("1.179", "ואל תעלה ראשך ואל תורידהו, כי אם הכל בדרך ישרה"),
            "end72": q("1.169", "אל סופם שהוא שם מום"),
            "done72": q("1.181", "ותקבל ממנו מה שיחפוץ השם לתת לך, הודה השם"),
            "last": q("1.183", "עוד דרך ההזכרה האחרונה"),
            "banners": q("1.183", "והכוונה הראשונה היא שיצייר שיש ארבע מחנות שכינה או משכן סביביו וד' דגלי "
                                  "חמדה בצורות עגולות סובבים המחנה החמישית"),
            "houses": q("1.183", 'וכל אחד כולל כ"ד בתי"ם'),
            "limbs": q("1.183", 'ומשם מניע תנועת אבריו בכ"ד בתים ומזכיר אות ורואה בספר ונושם ועוד חוזר '
                                "מהספר וסותם עיניו ומכוון דעתו"),
            "see": q("1.187", "וצייר תוך ראשך כאלו אתה מעיין ורואה אמצע מוחך ונקודתו האמצעית במחשבותיך "
                              "ואתה רואה עליה אות ה' חקוק"),
            "nine": q("1.187", "ותנשום אם תרצה ג' נשימות שהם נשימה אחת יוצאת מ-ג' מקומות בכל פעם והכל ט' "
                               "נשימות"),
            "ask": q("1.188", "הזכירם כמי ששואל בנחת לאחד מה אות שומר נקודה פלוני"),
            "one": q("1.188", "ואל תנשום בין הזכרת מקום אבריך ובין הזכרת האות ההיא המושלת על האבר ההוא"),
            "listen": q("1.188", 'ואעפ"י שתעמוד מעט בינתיים להאזין יהיה הכל בנשימה אחת'),
            "ways": q("1.193", "בשם הראשון הם קדמו לאברים ואולם בארבעה שמות אחרים האברים קדמו לאותיות"),
            "aram": q("1.195", "והבן למה נזכרו האחרונים בלשון ארמית"),
            "all": q("1.195", "וכזה תעשה לכל הבתים"),
            "n216": q("1.195", 'ועולים בכל שם רי"ו פעמים נזכרים'),
        },
    }

    reck = []
    for anchor, sides, note in RECKON:
        ss = [side(s) for s in sides]
        assert len({s["v"] for s in ss}) == 1, f"{anchor}: {[(s['l'], s['v']) for s in ss]}"
        reck.append({"a": where(anchor), "t": anchor, "s": ss, "note": note})
    ana = []
    for anchor, forms, note in ANAGRAM:
        assert len({"".join(sorted(base(f.replace(" ", "")))) for f in forms}) == 1, forms
        ana.append({"a": where(anchor), "t": anchor, "f": forms, "note": note})

    order = lambda e: int(e["a"].split(".")[1])
    reck.sort(key=order)
    ana.sort(key=order)
    quotes = {
        "twelve": [q("1.32", "וממנו נגזר ג\"כ שם בן י\"ב אותיות זה רצה לומר י\"ב תיבות"),
                   q("1.210", "צירופם י\"ב ומספרים שי\"ב ואותיותיהם מ\"ח")],
        "weave": [q("1.34", "יוצא מן הפסוק ויסע ישר ומן פסוק ויבא הפוך ומן פסוק ויט ישר"),
                  q("1.107", "קח ו' של ויסע ה' של הלילה שהוא סוף פסוק של ויבא וו' של וי\"ט ותעשה משלשתן שם והו")],
        "grid": [q("1.108", "שמונה שמות בשורה אחת"),
                 q("1.108", "ואח\"כ עוד יבדיל בין השלש שורות הראשונות לשלש שורות השניות"),
                 q("1.96", "מכל בית ובית מט' אותיות הבית")],
        "f54": [q("1.35", "וממנו יוצא בד' זוויותיו שם המתחיל מדתו ואחריו מהוה ואחריו המין ומגלגוליו יוצאים מפלאות"),
                q("1.92", "מה שבראש עם הסוף והסוף עם הראש")],
        "ten": [q("1.100", "בעשרה צירופים חמש כנגד חמש וכל דרך ודרך מורה על שם המפורש כולו שלם ואמנם הדרכים "
                           "החמשה יוצאים מן החמשה וחמשה מהם מובנים"),
                q("1.107", "שם השני הוא יוצא מתוך שלשה שמות מצורפים והם הראשון והו והתשיעי הזי ובשבעה עשר שהוא לאו"),
                q("1.109", "ותחלקהו ג\"כ לשלשה חלקים")],
        "say": [q("1.169", "ששה ששה שמות משמות הקדושים בשמונה-עשר נשימות"),
                q("1.170", "שתנשום בכל אות ואות, נשימה נמשכת אחר הניקוד אשר בה"),
                q("1.172", "סוד י\"ב נשימות הוא ע\"ב שמות"),
                q("1.92", "ויתחיל בנחת וימהר עוד")],
        "seals": [q("1.197", "אלה הם דרכי שתי הצורות הישרה וההפוכה אשר בם כל גוף העולם נחתם"),
                  q("1.197", "צייר עתה ו' פעמים ה\"' לפני השמות הששה"),
                  q("1.13", "חמש חתם רום ופנה למעלה וחתמו ביה\"ו", "sefer-yetzirah")],
        "circles": [q("1.213", "אלה הם י\"ב עיגולים של שם עליון הכולל י\"ב שמות בכל עיגול ועיגול"),
                    q("1.213", "מספר כל עיגול מצירוף שלם לפי אותיותיו מ\"ח")],
        "body": [q("1.190", "פנים שהוא ראש הראש ואמצע שהוא תוך הראש ואחור שהוא סוף הראש"),
                 q("1.195", "ויושלמו לך בהם תשעה מלכי מדע שימצא משם האלו\"ה זיו\"ו"),
                 q("1.183", "וכל אחד כולל כ\"ד בתי\"ם")],
    }
    return {
        "verses": verses, "n72": N, "ten": {k: T[k] for k in T},
        "tenKind": {1: "שם ע\"ב", 2: "מובן", 3: "נמשך", 4: "מובן", 5: "נמשך", 6: "מובן", 7: "נמשך",
                    8: "מובן", 9: "נמשך", 10: "מובן"},
        "tenPage": dict(zip(range(1, 11), "מב מג מד מה מו מז מח מט נ נא".split())),
        "f54": f54, "twelve": twelve, "ehyeh": ehyeh,
        "circles": {"yhvh": [fig["yhvh"][k] for k in keys], "ehyeh": [fig["ehyeh"][k] for k in keys]},
        "seals": {"straight": seals["straight"], "inverted": seals["inverted"], "full": seals["full"],
                  "gra": gra, "typed": typed},
        "vowelOf": vowel_of, "points": point, "head": [{"v": v, "m": m, "q": qq} for v, m, qq in head],
        "body": [{"r": r, "c": c, "l": l, "a": a} for (r, c), l, a in said],
        "reck": reck, "ana": ana, "quotes": quotes, "hz": hz,
        "value": VALUE, "bigValue": FINAL_VALUE,
    }


def main(argv: list[str]) -> int:
    data = build()
    if "--check" in argv:
        print(f"ok: {len(data['f54'])} of the 54, {len(data['ten'])} names, {len(data['reck'])} reckonings, "
              f"{len(data['ana'])} combinations, {sum(map(len, data['quotes'].values()))} quotations; "
              f"the recitation: 216 letters on the vowels, {5 * 216} on the points in {len(data['hz']['rings'])} "
              f"circles, {len(data['hz']['q'])} quotations")
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("// generated by scripts/build-course-app.py from the checks; do not edit\n"
                   "window.CH = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n",
                   encoding="utf-8")
    print(f"→ {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)")
    if "--site" in argv:     # the app on the site, as it is here (scripts/deploy-site.sh publishes site/)
        SITE.mkdir(parents=True, exist_ok=True)
        for name in APP_FILES:
            shutil.copyfile(OUT.parent / name, SITE / name)
        print(f"→ {SITE.relative_to(ROOT)}/ ({len(APP_FILES)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
