#!/usr/bin/env python3
"""Draw the course's figures of the Names by code (discourse 009, docs/name-course.md).

Each figure is computed from scripts/namelib.py and the sources' own tables (the 72 as מפתח השמות
prints them, the figures registered in sources/figures.yaml), never drawn by hand, so a figure
cannot say what the computing does not. Writes SVG into
discourses/009-chochmat-hatzeruf/course/figures/.

    python scripts/name-figures.py            # every figure
    python scripts/name-figures.py grid72     # one
"""
from __future__ import annotations

import html
import math
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sourcelib as S  # noqa: E402
from namelib import (LETTERS, VALUE, base, distinct_houses, distinct_permutations, gematria, houses,  # noqa: E402
                     letter_grid, name_grid, thousands_to_units, unweave)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "discourses" / "009-chochmat-hatzeruf" / "course" / "figures"
FONT = "Frank Ruhl Libre, David Libre, serif"
INK, MID, PALE, MARK = "#111", "#666", "#e8e8e8", "#c9c9c9"     # black and white print


def the72() -> list[str]:
    return [base(x) for x in S.clean(S.paragraphs("mafteach-hashemot")["L39298"]).split()]


def svg(w: float, h: float, body: list[str]) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" '
            f'height="{h:.0f}" font-family="{FONT}">\n' + "\n".join(body) + "\n</svg>\n")


def text(x, y, s, size=14, anchor="middle", weight="normal", fill=INK, rtl=True) -> str:
    d = ' direction="rtl"' if rtl else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{fill}"{d}>{html.escape(s)}</text>')


def rect(x, y, w, h, fill="none", stroke=INK, sw=1.0, dash="") -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, sw=1.0, stroke=INK, dash="", arrow=False) -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    a = ' marker-end="url(#arr)"' if arrow else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}{a}/>'


ARROW = ('<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
         f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>')


# --- the 72 in its grid ----------------------------------------------------------------------------

def grid72() -> str:
    """The 72 eight to a row, nine rows, three bands (1.108); a house outlined (1.96); the corners of
    the first word of the 54, מדתו, and of המין (1.35)."""
    g = name_grid(the72())
    cw, ch, gap, top, side = 64, 34, 12, 40, 30
    W = side * 2 + 8 * cw
    H = top + 9 * ch + 2 * gap + 50
    b = [text(W / 2, 24, "שם ע\"ב: שמונה שמות בשורה, תשע שורות, שלש מערכות (פסקה 108)", 15, weight="bold")]

    def xy(r, c):
        return side + (7 - c) * cw, top + r * ch + (r // 3) * gap
    for r, row in enumerate(g):
        for c, n in enumerate(row):
            x, y = xy(r, c)
            corner = (r in (0, 8) and c in (0, 7))
            fill = MARK if corner else (PALE if (r in (1, 7) and c in (0, 7)) else "none")
            b.append(rect(x + 2, y + 2, cw - 4, ch - 4, fill=fill, stroke=MID, sw=0.5))
            b.append(text(x + cw / 2, y + ch / 2 + 6, n, 17))
    for k in range(3):                                     # the house: column 0 of each band
        x, y = xy(3 * k, 0)
        b.append(rect(x, y, cw, 3 * ch, sw=2.2 if k == 0 else 0.8, dash="" if k == 0 else "4 3"))
    b.append(text(W / 2, H - 22, "מסגרת עבה: בית של ט' אותיות (פסקה 96). אפור: ארבע הפינות שמהן מדתו, מהוה, בכמו; "
                  "אפור בהיר: המין, מחזק, המים", 11.5, fill=MID))
    b.append(text(W / 2, H - 6, "בכל מערכה שלש שורות; כ\"ד בתים", 11.5, fill=MID))
    return svg(W, H, b)


# --- the three verses woven --------------------------------------------------------------------

def weave_fig() -> str:
    """1.34-1.35: the heads from ויסע straight, the middles from ויבא reversed, the ends from ויט
    straight. The first eight names, letter by letter."""
    N = the72()
    a, bverse, c = unweave(N)
    k = 8
    cw, top = 58, 70
    W, H = 160 + k * cw, 330
    b = [ARROW, text(W / 2, 26, "שלשה פסוקים לשם אחד (פסקאות 34-35): ראשי השמות ישר, האמצעים הפוך, הסופים ישר", 15, weight="bold")]
    rows = [("ויסע ישר", a[:k], "←"), ("ויבא הפוך", bverse[::-1][:k], "→"), ("ויט ישר", c[:k], "←")]
    for i, (label, letters, way) in enumerate(rows):
        y = top + i * 56
        b.append(text(W - 70, y + 6, label, 14, weight="bold"))
        for j, ch_ in enumerate(letters):
            x = W - 160 - j * cw
            b.append(rect(x - cw / 2 + 6, y - 18, cw - 12, 32, stroke=MID, sw=0.6))
            b.append(text(x, y + 6, ch_, 19))
        x_from, x_to = (W - 160 + 20, W - 160 - (k - 1) * cw - 20)
        if way == "→":
            x_from, x_to = x_to, x_from
        b.append(line(x_from, y + 24, x_to, y + 24, sw=0.8, stroke=MID, arrow=True))
    y = top + 3 * 56 + 30
    for j in range(k):
        x = W - 160 - j * cw
        b.append(line(x, top + 2 * 56 + 30, x, y - 22, sw=0.6, stroke=MID, dash="3 3"))
        b.append(rect(x - cw / 2 + 4, y - 20, cw - 8, 34, fill=PALE, stroke=INK, sw=1))
        b.append(text(x, y + 6, N[j], 19, weight="bold"))
    b.append(text(W - 70, y + 6, "השמות", 14, weight="bold"))
    b.append(text(W / 2, H - 12, "בפסוק השני הקריאה הפוכה: האות האחרונה שלו היא אמצע השם הראשון", 11.5, fill=MID))
    return svg(W, H, b)


# --- the 54 from the corners of the letter grid --------------------------------------------------

def corners54() -> str:
    """1.35-1.37: מדתו, מהוה, בכמו from the letters of the four corner names (והו, כהת, דמב, מומ):
    letter-columns j and 23−j of rows 0 and 8 of the 9 × 24 grid."""
    G = letter_grid(the72())
    cw, ch, top, side = 22, 26, 44, 20
    W, H = side * 2 + 24 * cw, top + 9 * ch + 70
    b = [text(W / 2, 24, "ד' זוויותיו (פסקה 35): כל אות מרי\"ו פעם אחת; שלש המלים הראשונות מארבע הפינות", 15, weight="bold")]
    marks = {0: MARK, 1: PALE, 2: "#d8d8d8"}
    for r, row in enumerate(G):
        for j, ch_ in enumerate(row):
            x, y = side + (23 - j) * cw, top + r * ch
            k = j if j < 3 else (23 - j if j > 20 else None)
            fill = marks[k] if (k is not None and r in (0, 8)) else "none"
            b.append(rect(x, y, cw, ch, fill=fill, stroke=MARK if j % 3 else MID, sw=0.4))
            b.append(text(x + cw / 2, y + ch / 2 + 5, ch_, 14))
    words = [("מדתו", "טור 1 וטור 24"), ("מהוה", "טור 2 וטור 23"), ("בכמו", "טור 3 וטור 22")]
    for i, (w, where) in enumerate(words):
        x = W / 2 + (1 - i) * 150
        b.append(rect(x - 60, H - 52, 120, 30, fill=marks[i], stroke=INK, sw=0.8))
        b.append(text(x, H - 31, w, 17, weight="bold"))
        b.append(text(x, H - 8, where, 10.5, fill=MID))
    return svg(W, H, b)


# --- the six seals ----------------------------------------------------------------------------

def seals() -> str:
    """The six seals of יה"ו on the six ends (Gross pp. פז-פח; sefer-yetzirah 1.13), straight and,
    in small type, inverted."""
    f = yaml.safe_load((ROOT / "sources" / "figures.yaml").read_text(encoding="utf-8"))["figures"]
    rows = f["chayei-haolam-haba-seals"]["rows"]
    st, inv = rows["straight"], rows["inverted"]
    W, H, cx, cy, L = 560, 470, 280, 225, 150
    he = {"up": "מעלה", "down": "מטה", "front": "פנים", "back": "אחור", "right": "ימין", "left": "שמאל"}
    ends = {"up": (0, -1), "down": (0, 1), "right": (-1, 0), "left": (1, 0),
            "front": (-0.55, 0.45), "back": (0.55, -0.45)}       # facing the reader: his right is our left
    b = [ARROW, text(W / 2, 24, "ששה חותמות יה\"ו לששה קצוות", 15, weight="bold")]
    for k, (dx, dy) in ends.items():
        out = 1.35 if k in ("front", "back") else 1.0
        x, y = cx + dx * L * out, cy + dy * L * out + (14 if k == "down" else 0)
        b.append(line(cx, cy, cx + dx * (L - 28), cy + dy * (L - 28), sw=1.1, arrow=True))
        b.append(text(x, y + 2, st[k], 22, weight="bold"))
        b.append(text(x, y + 20, f"{he[k]} · ההפך {inv[k]}", 11, fill=MID))
    b.append(text(W / 2, H - 26, "כל ציר נקרא באות הראשונה: י מעלה ומטה, ה פנים ואחור, ו ימין ושמאל; "
                  "בקצה שכנגד מתחלפות השתים האחרות", 11.5, fill=MID))
    b.append(text(W / 2, H - 9, "6 × 21 = 126 = עבדים; שתי הצורות 252 = רבים", 11.5, fill=MID))
    return svg(W, H, b)


# --- the twelve orders of יהוה -------------------------------------------------------------------

def twelve() -> str:
    """The twelve-word name (Gross p. יא) and the circle of 1.213: every order of יהוה."""
    f = yaml.safe_load((ROOT / "sources" / "figures.yaml").read_text(encoding="utf-8"))["figures"]
    order = [w for col in range(3) for row in f["chayei-haolam-haba-12"]["rows"] for w in [row[col]]]
    assert sorted(order) == distinct_permutations("יהוה")
    W, H, cx, cy, R = 460, 460, 230, 238, 168
    b = [text(W / 2, 26, "שם בן י\"ב תיבות: כל סדרי יהו\"ה", 15, weight="bold"),
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{MARK}" stroke-width="1"/>']
    for (x, y), w in zip(ring(cx, cy, R, order), order):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="27" fill="{PALE if w.endswith("ה") else "white"}" '
                 f'stroke="{INK}" stroke-width="0.8"/>')
        b.append(text(x, y + 6, w, 16, weight="bold"))
    b.append(text(cx, cy - 10, f"12 × {gematria('יהוה')} = {12 * gematria('יהוה')} = חדש", 15, weight="bold"))
    b.append(text(cx, cy + 14, "48 אותיות = כוכב = יובל = חיל", 13))
    b.append(text(cx, cy + 34, "(פסקאות 210, 213)", 11, fill=MID))
    b.append(turning(cx, cy, R - 46, 12))
    b.append(text(W / 2, H - 8, "בסדר הלוח בגרוס, עמודה אחר עמודה; אפור: ששת החותמות עם ה' (פסקאות 198-209)", 11, fill=MID))
    return svg(W, H, b)


# --- ספר הצירוף --------------------------------------------------------------------------------------

def ring(cx, cy, R, letters, size=15, start=0.0):
    """Letters round a circle, the first at the top and the next to its left; returns their points.

    The one direction of every circle in the course (Ronnie asked why, 2026-12-08): the letters run
    from the top to the left, which on the page is counterclockwise. So the top of the circle reads
    right to left like a line of Hebrew, and so ספר הצירוף draws its own circle (Gross p. קטז, 7.22-7.27:
    א at the top, ב ג ד down the left, the pairs א"ט ב"ח ג"ז ד"ו across it). Read the other way, the
    circle gives the order backwards: the book turns it both ways, “וזהו סוד חוזר הגלגל פנים ואחור”
    (2.27). The app draws its circles the same way (app.js, hazkara.js); the opening of the Hebrew
    book says it (he/00-petach.md), and turning() marks it on a figure."""
    pts = []
    for i, _ in enumerate(letters):
        a = -math.pi / 2 - 2 * math.pi * (i + start) / len(letters)
        pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    return pts


def turning(cx, cy, r, n) -> str:
    """The direction of a circle of n places, as ring() sets them: a short curved arrow at radius r,
    from just past the first place toward the second (from the top to the left)."""
    span = 2 * math.pi / n
    a0, a1 = -math.pi / 2 - span * 0.22, -math.pi / 2 - span * 0.78
    x0, y0, x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0), cx + r * math.cos(a1), cy + r * math.sin(a1)
    return ('<defs><marker id="turn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{MID}"/></marker></defs>'
            f'<path d="M{x0:.1f},{y0:.1f} A{r:.1f},{r:.1f} 0 0 0 {x1:.1f},{y1:.1f}" fill="none" '
            f'stroke="{MID}" stroke-width="1.3" marker-end="url(#turn)"/>')


def gates22() -> str:
    """ספר הצירוף 2.3-2.5: each row of the 231 gates joins the letters across one axis of the 22-gon."""
    W, H, R = 760, 490, 150
    b = [text(W / 2, 28, "רל\"א שערים: כל שורה היא קיפול של העיגול על ציר", 17, weight="bold")]
    for k, (cx, sumv, cap) in enumerate([(570, 11, "שורה י\"ב (סכום המקומות 11): אל בכ גי דט הח וז …, 11 זוגות"),
                                         (190, 0, "שורה א' (סכום 0): בת גש דר …; א ו-ל עומדות על הציר ומחוברות")]):
        cy = 235
        pts = ring(cx, cy, R, LETTERS)
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{MARK}" stroke-width="1"/>')
        fixed = [i for i in range(22) if (2 * i) % 22 == sumv]
        for i in range(22):
            j = (sumv - i) % 22
            if i < j:
                b.append(line(*pts[i], *pts[j], sw=1.1))
        if fixed:
            i, j = fixed
            b.append(line(*pts[i], *pts[j], sw=1.4, dash="5 4"))
        # the axis
        a = -math.pi / 2 - 2 * math.pi * (sumv / 2) / 22
        b.append(line(cx + (R + 22) * math.cos(a), cy + (R + 22) * math.sin(a),
                      cx - (R + 22) * math.cos(a), cy - (R + 22) * math.sin(a), sw=0.8, stroke=MID, dash="2 3"))
        for i, (x, y) in enumerate(pts):
            ox, oy = (x - cx) / R * 18, (y - cy) / R * 18
            b.append(f'<circle cx="{x + ox:.1f}" cy="{y + oy:.1f}" r="11" fill="{PALE if i in fixed else "white"}" stroke="none"/>')
            b.append(text(x + ox, y + oy + 5, LETTERS[i], 15, weight="bold"))
        b.append(text(cx, cy + R + 46, cap, 12))
    b.append(text(W / 2, H - 12, "22 צירים: 11 בין האותיות (11 זוגות) ו-11 דרך שתי אותיות (10 זוגות + השתיים); "
                  "יחד כל 231 הזוגות, כל זוג פעם אחת", 11, fill=MID))
    return svg(W, H, b)


def chiluf() -> str:
    """סולם העליה פרק ו (sulam-haaliyah 7.1): the alphabets of exchange את"ב ש, א"ש ב"ר, א"ר ב"ק as folds
    of the circle of the 22 letters (each letter with the one across the axis; letters on the axis
    paired together)."""
    W, H, R = 960, 420, 112
    b = [text(W / 2, 28, "חילוף באלפ\"א בית\"א אחרת: כל אחת קיפול של גלגל האותיות על ציר", 17, weight="bold")]
    for cx, sumv, name, word, cap in [(800, 21, "את\"ב ש", "שגתבמא", "הציר בין א' לת'"),
                                      (480, 20, "א\"ש ב\"ר ג\"ק", "רבשאלכ", "הציר דרך כ' ות', והן זוג"),
                                      (160, 19, "א\"ר ב\"ק", "קארתכש", "הציר בין י' לכ' ובין ש' לת'")]:
        cy = 215
        pts = ring(cx, cy, R, LETTERS)
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{MARK}" stroke-width="1"/>')
        fixed = [i for i in range(22) if (2 * i) % 22 == sumv % 22]
        for i in range(22):
            j = (sumv - i) % 22
            if i < j:
                b.append(line(*pts[i], *pts[j], sw=1.0))
        if fixed:
            b.append(line(*pts[fixed[0]], *pts[fixed[1]], sw=1.4, dash="5 4"))
        a = -math.pi / 2 - 2 * math.pi * (sumv / 2) / 22
        b.append(line(cx + (R + 20) * math.cos(a), cy + (R + 20) * math.sin(a),
                      cx - (R + 20) * math.cos(a), cy - (R + 20) * math.sin(a), sw=0.8, stroke=MID, dash="2 3"))
        for i, (x, y) in enumerate(pts):
            ox, oy = (x - cx) / R * 16, (y - cy) / R * 16
            b.append(f'<circle cx="{x + ox:.1f}" cy="{y + oy:.1f}" r="10" fill="{PALE if i in fixed else "white"}" stroke="none"/>')
            b.append(text(x + ox, y + oy + 5, LETTERS[i], 14, weight="bold"))
        b.append(text(cx, cy + R + 44, name, 15, weight="bold"))
        b.append(text(cx, cy + R + 64, cap, 12, fill=MID))
        b.append(text(cx, cy + R + 86, f"בראשית ← {word}", 14))
    return svg(W, H, b)


def dilug() -> str:
    """סולם העליה פרק ח (sulam-haaliyah 9.5, 9.12-9.13): one chain of skipping and leaping, way by way."""
    rows = [
        [("קרני ראמים", ""), ("ק\"ר", "ראשי תיבות"), ("קו\"ף רי\"ש", "מילוי"), ("קשר פו · קו שרף", "צירוף")],
        [("קרני ראמים", ""), ("קרים", "ראשי וסופי תיבות"), ("ק ר ה ה מ", "חילוק: י' = ה\"ה"), ("הרקמה · המקרה", "צירוף")],
        [("המקרה", ""), ("המקרה במים עליותיו", "דילוג לפסוק"), ("הב\"ע = 77", "ראשי תיבות"), ("ע\"ז = 77", "גימטריא")],
        [("ע\"ז", ""), ("מגדל עז שם ה'", "דילוג לפסוק: מגדל = 77"), ("מעש\"י", "ראשי תיבות"), ("ישמע", "צירוף")],
    ]
    W, H = 1000, 75 + len(rows) * 105
    b = [ARROW, text(W / 2, 30, "דילוג וקפיצה: שרשרת אחת מן הסולם, דרך אחר דרך", 17, weight="bold")]
    gap = 96
    for r, row in enumerate(rows):
        y = 95 + r * 105
        widths = [max(70, 13 * len(t) + 30) for t, _ in row]
        total = sum(widths) + gap * (len(row) - 1)
        x = W - (W - total) / 2                     # right edge of the first box
        prev = None
        for (t, how), w in zip(row, widths):
            left = x - w
            first = prev is None
            b.append(rect(left, y - 20, w, 36, fill=PALE if first else "white", stroke=INK, sw=1.1))
            b.append(text(left + w / 2, y + 4, t, 15, weight="bold" if not first else "normal"))
            if prev is not None:
                b.append(line(prev - 4, y - 2, x + 4, y - 2, sw=1.1, arrow=True))
                b.append(text((prev + x) / 2, y - 30, how, 11.5, fill=MID))
            prev = left
            x = left - gap
        if r < len(rows) - 1:
            b.append(text(W - 30, y + 46, "↓", 16, fill=MID, rtl=False))
    b.append(text(W / 2, H - 14, "באפור: נקודת המוצא של כל שורה. כל חץ הוא דרך אחת מן הפרקים הקודמים, והדילוג הוא המעבר ביניהן", 12, fill=MID))
    return svg(W, H, b)


def ladder() -> str:
    """סולם העליה פרק י (sulam-haaliyah 11.4, 11.10): the ladder of the qualities and the order of training."""
    W, H = 900, 520
    b = [text(W / 2, 30, "שני סולמות מפרק ההתבודדות", 17, weight="bold")]
    ladders = [
        (660, "המעלות, זו מביאה לזו", ["תיקון הגוף: הפרישות", "טהרת הכחות: ההשתוות", "התבודדות הנשמה",
                               "רוח הקודש", "הנבואה"]),
        (230, "סדר האימון, לפני כל הזכרה", ["בקי בצירוף ובדילוג", "התבודדות בצירוף פסוק, חדש ימים",
                                   "שאלות בחלום", "שאלות בהקיץ", "שאלה אם נותנים רשות להזכיר"]),
    ]
    for cx, title, rungs in ladders:
        top, bottom, half = 80, 470, 150
        b.append(line(cx - half, bottom, cx - half, top, sw=2.2))
        b.append(line(cx + half, bottom, cx + half, top, sw=2.2))
        n = len(rungs)
        step = (bottom - top) / n
        for i, r in enumerate(rungs):
            y = bottom - (i + 0.5) * step
            b.append(rect(cx - half + 6, y - 17, 2 * half - 12, 34, fill=PALE if i == n - 1 else "white", stroke=INK, sw=1.0))
            b.append(text(cx, y + 6, r, 14, weight="bold" if i == n - 1 else "normal"))
            if i < n - 1:
                b.append(text(cx + half + 18, y - step / 2 + 6, "↑", 15, fill=MID, rtl=False))
        b.append(text(cx, bottom + 34, title, 15, weight="bold"))
    return svg(W, H, b)


def keter() -> str:
    """ספר הצירוף 1.8-1.34: the six houses of כתר in the order of the wheel, each read as a step."""
    W, H = 760, 380
    b = [text(W / 2, 28, "כתר בששת בתיו: מן הכתר אל המרכבה", 17, weight="bold")]
    rows = [("כ", [("כתר", "הראש, הימין"), ("כרת", "השמאל, הנגע")]),
            ("ת", [("תרך", "תורה ותלמד"), ("תכר", "הכרה")]),
            ("ר", [("רכת", "רכות"), ("רתך", "מרכבה")])]
    n = 0
    for r, (head, houses_) in enumerate(rows):
        y = 58 + r * 96
        b.append(text(690, y + 40, f"{head} בראש", 14, weight="bold", fill=MID))
        for c, (h_, gloss) in enumerate(houses_):
            n += 1
            x = 500 - c * 170
            b.append(rect(x, y, 140, 74, fill=PALE if h_ in ("כתר", "רתך") else "white", stroke=INK, sw=1.0))
            b.append(text(x + 70, y + 34, h_, 24, weight="bold"))
            b.append(text(x + 70, y + 60, gloss, 13, fill=MID))
            b.append(text(x + 130, y + 16, str(n), 11, fill=MID, rtl=False))
    cx, cy, R = 135, 175, 66
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{MARK}" stroke-width="1"/>')
    for (x, y), ch in zip(ring(cx, cy, R, "כתר"), "כתר"):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="white" stroke="{INK}" stroke-width="0.9"/>')
        b.append(text(x, y + 7, ch, 18, weight="bold"))
    b.append(turning(cx, cy, R - 32, 3))
    b.append(text(cx, cy + R + 42, "העיגול של התיבה", 13, weight="bold"))
    b.append(text(cx, cy + R + 60, "אחרי האות שבראש, השאר כסדר העיגול", 11, fill=MID))
    b.append(text(W / 2 + 60, H - 16, "הבית האחרון הוא הראשון הפוך: כתר ורתך; וכן כרת ותרך, תכר ורכת", 13, fill=MID))
    return svg(W, H, b)


def wheel() -> str:
    """ספר הצירוף 3.9-3.13 (and שערי צדק 5.5): the 24 houses of אבגד in the order of the wheel."""
    hs = houses("אבגד")
    W, H = 760, 330
    b = [text(W / 2, 28, "סדר הגלגל: כ\"ד בתים של אבג\"ד", 17, weight="bold")]
    cx, cy, R = 650, 170, 62
    pts = ring(cx, cy, R, "אבגד")
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="1"/>')
    for (x, y), ch in zip(pts, "אבגד"):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="white" stroke="{INK}" stroke-width="0.8"/>')
        b.append(text(x, y + 6, ch, 17, weight="bold"))
    b.append(turning(cx, cy, R - 30, 4))
    b.append(text(cx, cy + R + 40, "אחרי האות שנקבעה,", 12))
    b.append(text(cx, cy + R + 58, "הנשארות לפי סדר העיגול", 12))
    x0, y0, cw, ch_ = 520, 70, 72, 44
    for r in range(4):
        b.append(text(x0 + 40, y0 + r * ch_ + 30, f"{'אבגד'[r]}'", 13, fill=MID))
        for c in range(6):
            w = hs[r * 6 + c]
            x, y = x0 - c * cw, y0 + r * ch_
            first, last = (r, c) == (0, 0), (r, c) == (3, 5)
            fill = PALE if c == 0 else "white"
            b.append(rect(x - 30, y + 8, 60, 32, fill=fill, stroke=INK if (first or last) else MARK, sw=2 if (first or last) else 0.8))
            b.append(text(x, y + 31, w, 17, weight="bold" if (first or last) else "normal"))
    b.append(text(x0 - 2.5 * cw, y0 + 4 * ch_ + 34, "אפור: ראשי השורות, סיבובי העיגול (אבגד בגדא גדאב דאבג). "
                  "במסגרת: הראשון אבגד והאחרון דגבא, הראשון הפוך", 12))
    b.append(text(x0 - 2.5 * cw, y0 + 4 * ch_ + 54, "\"אבגדהו זכר והדגבא נקבה … אבגדהו פשוט … והדגבא מורכב מהופך\" (ספר הצירוף)", 12, fill=MID))
    return svg(W, H, b)


def circlecut() -> str:
    """ספר הצירוף 4.9-4.12: the circle אבגדהו cut down, every stretch of every length."""
    w = "אבגדהו"
    W, H = 760, 330
    b = [text(W / 2, 28, "צירוף החלקי: העיגול אבגדה\"ו נחתך מאחת לשש", 17, weight="bold")]
    cx, cy, R = 640, 175, 80
    pts = ring(cx, cy, R, w)
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{MARK}" stroke-width="1"/>')
    win = [2, 3, 4, 5]                      # גדהו
    for i in range(len(win) - 1):
        b.append(line(*pts[win[i]], *pts[win[i + 1]], sw=3, stroke=MID))
    for i, ((x, y), c) in enumerate(zip(pts, w)):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="{PALE if i in win else "white"}" stroke="{INK}" stroke-width="0.8"/>')
        b.append(text(x, y + 6, c, 17, weight="bold"))
    b.append(turning(cx, cy, R - 34, 6))
    b.append(text(cx, cy + R + 44, "גדהו: ארבע רצופות על העיגול", 12))
    rows = []
    for n in (2, 3, 4, 5, 6):
        rows.append([(w + w)[(6 - n + j) % 6:(6 - n + j) % 6 + n] for j in range(6)])
    x0, y0 = 470, 60
    for r, row in enumerate(rows):
        n = len(row[0])
        b.append(text(x0 + 46, y0 + r * 40 + 26, f"{n}", 13, fill=MID, rtl=False))
        for c, s_ in enumerate(row):
            x = x0 - c * 76
            b.append(text(x, y0 + r * 40 + 26, s_, 16, weight="bold" if s_ == "גדהו" else "normal"))
    b.append(text(x0 - 190, y0 + 5 * 40 + 30, "כל שורה: שש הרצופות באורכה; כל עמודה: סיבוב אחד שמוריד אות מראשו", 12))
    b.append(text(x0 - 190, y0 + 5 * 40 + 50, "ובכל אחת צירופה: 2, 6, 24, 120, 720; \"ותשאר הו' שאין לה בניין\"", 12, fill=MID))
    return svg(W, H, b)


def chariots() -> str:
    """ספר הצירוף 7.21-7.73: the three chariots, four pairs round a mover in the middle."""
    W, H = 780, 360
    b = [text(W / 2, 28, "שלש המרכבות: ארבעה זוגות סביב המניע", 17, weight="bold")]
    sets = [("אבגדוזחט", "ה", "ייהיי = מ\"ה (45)", "כל זוג 10 = י"),
            ("יכלמסעפצ", "נ", "קקנקק = ת\"ן (450)", "כל זוג 100 = ק"),
            ("קרשתםןףץ", "ך", "אאךאא: ד' אלפים וך' = כ\"ד", "כל זוג 1000 = א")]
    for k, (ring_letters, mover, cap1, cap2) in enumerate(sets):
        cx, cy, R = 650 - k * 255, 175, 90
        # opposite pairs: position i and i+4 sum to the round number
        # as the book draws them (7.22-7.27, Gross p. קטז, read on the page 2026-12-08): the first at the
        # top, the second to fourth down the left, the last at the bottom and the rest up the right
        order = [ring_letters[0], ring_letters[1], ring_letters[2], ring_letters[3],
                 ring_letters[7], ring_letters[6], ring_letters[5], ring_letters[4]]
        pts = ring(cx, cy, R, order)
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{MARK}" stroke-width="1"/>')
        for i in range(4):
            b.append(line(*pts[i], *pts[i + 4], sw=1.1))
        for (x, y), c in zip(pts, order):
            b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="white" stroke="{INK}" stroke-width="0.8"/>')
            b.append(text(x, y + 6, c, 17, weight="bold"))
        b.append(f'<circle cx="{cx}" cy="{cy}" r="19" fill="{PALE}" stroke="{INK}" stroke-width="1.2"/>')
        b.append(text(cx, cy + 7, mover, 19, weight="bold"))
        b.append(text(cx, cy + R + 40, cap1, 13, weight="bold"))
        b.append(text(cx, cy + R + 58, cap2, 12, fill=MID))
    b.append(text(W / 2, H - 6, "המניעים הנ\"ך: \"ה' חצי י' נ' חצי ק' ך' חצי אלף\"; \"ושמר נפש\"ך מא\"ד\": נפשך 450, מאד 45", 12, fill=MID))
    return svg(W, H, b)


NAMES = dict(zip(LETTERS, "אלף בית גימל דלת הא וו זין חת טת יוד כף למד מם נון סמך עין פה צדי קוף רש שין תו".split()))
NUMS = dict(zip(LETTERS, "אחד שנים שלשה ארבעה חמשה ששה שבעה שמנה תשעה עשרה עשרים שלשים ארבעים חמשים ששים "
                        "שבעים שמנים תשעים מאה מאתים".split() + ["שלש מאות", "ארבע מאות"]))


def reckonings(word: str) -> list[tuple[str, str, int]]:
    """The reckonings of ספר הצירוף way 2 for one word: (part, what is counted, the number), the
    thousands returned to units where the book does."""
    u, w = thousands_to_units, base(word)
    plain_ = gematria(w)
    orders = len(distinct_houses(w))
    return [
        ("הכרחי (חלק ב')", "האותיות כפשוטן", u(plain_)),
        ("צירופי (חלק ג')", f"המספר × {orders} הצירופים", u(plain_ * orders)),
        ("שמיי (חלק ד')", " ".join(NAMES[c] for c in w), u(sum(gematria(NAMES[c]) for c in w))),
        ("מספרי (חלק ה')", " ".join(NUMS[c] for c in w), u(sum(gematria(NUMS[c]) for c in w))),
        ("מוספי (חלק ו')", f"ועוד {len(w)} אותיות ומלה אחת", plain_ + len(w) + 1),
        ("הקדמיי (חלק ז')", "כל אות עם הקודמות לה", u(sum(sum(VALUE[x] for x in LETTERS[:LETTERS.index(c) + 1]) for c in w))),
        ("מרובע (חלק ח')", "כל אות כפול עצמה", u(sum(u(VALUE[c] ** 2) for c in w))),
    ]


def reckon() -> str:
    """ספר הצירוף 8-14 on one word, חיים (the book's own example in 13.2 and 14.2)."""
    rows = reckonings("חיים")
    assert rows[5][2] == 291 and rows[6][2] == 865          # the book: 13.2 ארץ, 14.2 תתס"ה
    W, H = 760, 100 + 44 * len(rows)
    b = [text(W / 2, 28, "מלה אחת, מספרים רבים: חיים בדרכי החשבון", 17, weight="bold")]
    for i, (part, how, n) in enumerate(rows):
        y = 70 + i * 44
        b.append(rect(40, y - 26, 680, 40, fill=PALE if i in (5, 6) else "white", stroke=MARK, sw=0.8))
        b.append(text(700, y, part, 14, anchor="start", weight="bold"))
        b.append(text(560, y, how, 13, anchor="start"))
        b.append(text(110, y, str(n), 16, weight="bold", rtl=False))
    b.append(text(W / 2, H - 14, "באפור: השניים שהספר עצמו מחשב לחיים: הקדמיי 291 = ארץ, המרובע 865 = תתס\"ה. "
                  "מעל אלף, האלפים חוזרים לאחדים", 11, fill=MID))
    return svg(W, H, b)


# --- the Hebrew book (scripts/build-course-he.py) ---------------------------------------------------

def square462() -> str:
    """סולם העליה פרק ד (sulam-haaliyah 5.7-5.10): the 462 gates in a square cut by its diagonal, the
    straight gates on the right, the reversed on the left; row n: 22 − n straight, n reversed."""
    cw, ch_, x0, y0 = 30, 25, 40, 70
    W, H = x0 * 2 + 22 * cw, y0 + 21 * ch_ + 80
    b = [text(W / 2, 28, "תס\"ב שערים: רל\"א ישרים מימין, רל\"א הפוכים משמאל (סולם העליה, פרק ד')", 16, weight="bold"),
         text(W / 2, 50, "בכל שורה כ\"ב שערים: כל שהימין מאריך, השמאל מקצר", 12, fill=MID)]
    for n in range(1, 22):
        up = [LETTERS[i] + LETTERS[i + n] for i in range(22 - n)]
        inv = [LETTERS[j + 22 - n] + LETTERS[j] for j in range(n)]
        y = y0 + (n - 1) * ch_
        for k, g in enumerate(up + inv):
            x = W - x0 - (k + 1) * cw                     # right to left
            grey = k >= len(up)
            b.append(rect(x, y, cw, ch_, fill=PALE if grey else "none", stroke=MARK, sw=0.6))
            b.append(text(x + cw / 2, y + ch_ / 2 + 5, g, 12.5, fill=INK))
    b.append(line(x0, y0, x0 + 21 * cw, y0 + 21 * ch_, sw=1.6))
    b.append(text(W - x0 - 4 * cw, y0 + 21 * ch_ + 30, "ימין: ישרים, “פנים”, מדת הרחמים", 13, weight="bold"))
    b.append(text(x0 + 4 * cw, y0 + 21 * ch_ + 30, "שמאל (אפור): הפוכים, “אחור”, מדת הדין", 13, weight="bold"))
    b.append(text(W / 2, y0 + 21 * ch_ + 56, "השורה העליונה: אב בג … שת, ובסופה תא; התחתונה: את, ואחריה הפוכים בא גב … תש", 11.5, fill=MID))
    return svg(W, H, b)


def head() -> str:
    """The head moves with the vowel (sulam-haaliyah 10.4-10.9; chayei-haolam-haba 1.170-1.180), seen from
    behind, as the one who says the Name sees himself, facing east."""
    W, H, cx, cy = 760, 560, 380, 250
    b = [ARROW, text(W / 2, 30, "תנועת הראש עם הנקודה: המזכיר פונה למזרח (מבט מאחוריו)", 17, weight="bold")]
    b.append(f'<circle cx="{cx}" cy="{cy}" r="62" fill="{PALE}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(f'<path d="M{cx - 58},{cy + 30} Q{cx},{cy + 110} {cx + 58},{cy + 30}" fill="none" stroke="{MID}" stroke-width="1"/>')
    b.append(text(cx, cy + 6, "ראש", 15, fill=MID))
    b.append(line(cx, cy - 72, cx, cy - 150, sw=2, arrow=True))
    b.append(text(cx, cy - 160, "חולם: למעלה, כנגד השמים", 15, weight="bold"))
    b.append(text(cx, cy - 178, "י ק", 14, fill=MID))
    b.append(line(cx, cy + 92, cx, cy + 170, sw=2, arrow=True))
    b.append(text(cx, cy + 192, "חיריק: למטה, כמשתחוה", 15, weight="bold"))
    b.append(text(cx, cy + 212, "ש (וג)", 14, fill=MID))
    b.append(line(cx - 150, cy + 34, cx + 150, cy + 34, sw=2, arrow=True))
    b.append(text(cx - 215, cy + 64, "קמץ: משמאל לימין,", 14, weight="bold"))
    b.append(text(cx - 215, cy + 82, "ואחר כך השתחויה", 14, weight="bold"))
    b.append(text(cx - 215, cy + 102, "א ד ו ז כ ל ס ע צ ת", 13, fill=MID))
    b.append(line(cx + 150, cy - 34, cx - 150, cy - 34, sw=2, arrow=True))
    b.append(text(cx + 215, cy - 60, "צירי: מימין לשמאל", 14, weight="bold"))
    b.append(text(cx + 215, cy - 42, "ב ה ח ט מ פ ר", 13, fill=MID))
    b.append(text(cx - 190, cy + 6, "שמאל", 13, fill=MID))
    b.append(text(cx + 190, cy + 6, "ימין", 13, fill=MID))
    b.append(f'<circle cx="{cx + 215}" cy="{cy - 140}" r="16" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    b.append(f'<circle cx="{cx + 215}" cy="{cy - 140}" r="3.5" fill="{INK}"/>')
    b.append(text(cx + 215, cy - 108, "שורק: קדימה, אל המזרח", 14, weight="bold"))
    b.append(text(cx + 215, cy - 90, "נ", 13, fill=MID))
    b.append(text(W / 2, H - 52, "חמש נקודות, שש קצוות: מעלה ומטה (חולם, חיריק), ימין ושמאל (קמץ, צירי), פנים ואחור (שורק)", 13))
    b.append(text(W / 2, H - 28, "כל אות בנקודת שמה: יוֹד קוֹף, אָלֶף דָּלֶת …, בֵּית הֵא …, שִׁין גִּימֶל, נוּן (סולם העליה, פרק ט'; חיי העולם הבא, פסקה 170)", 11.5, fill=MID))
    return svg(W, H, b)


def hands42() -> str:
    """The 42 letters from the ב of בראשית to the ב of ובהו in פרדס רמונים's three hands of 14 (21.12.5), and the
    name of 42 as it prints it, seven of six (21.12.3)."""
    verse = "בראשיתבראאלהימאתהשמימואתהארצוהארצהיתהתהווב"
    name = "אבגיתץ קרעשטן נגדיכש בטרצתג חקבטנע יגלפזק שקוצית".split()
    assert len(verse) == 42 and sum(map(len, name)) == 42
    W, cw, ch_ = 760, 36, 34
    b = [text(W / 2, 28, "מ\"ב אותיות: “מן ב' של בראשית עד ב' של בוהו”", 17, weight="bold")]
    hands = ["יד הגדולה", "יד רמה", "יד החזקה"]
    x_right = W - 150
    for r in range(3):
        y = 60 + r * (ch_ + 10)
        b.append(text(x_right + 70, y + ch_ / 2 + 5, hands[r], 13, weight="bold"))
        for k in range(14):
            x = x_right - (k + 1) * cw
            b.append(rect(x, y, cw, ch_, stroke=MARK, sw=0.6))
            b.append(text(x + cw / 2, y + ch_ / 2 + 7, verse[r * 14 + k], 19))
    b.append(text(W / 2, 60 + 3 * (ch_ + 10) + 18, "שלש ידות של י\"ד: 3 × 14 = 42 (פרדס רמונים שער כ\"א פרק י\"ב)", 12.5, fill=MID))
    y0 = 60 + 3 * (ch_ + 10) + 50
    b.append(text(W / 2, y0, "והשם: שבע שורות של שש", 15, weight="bold"))
    for r, w_ in enumerate(name):
        y = y0 + 18 + r * 34
        b.append(text(W / 2, y + 16, " ".join(w_), 20, weight="bold"))
    H = y0 + 18 + 7 * 34 + 40
    b.append(text(W / 2, H - 16, "אין בספרייה כלל שמוציא את השם מן הפסוק אות אחר אות; עשר מאותיותיו אינן בפסוק כלל", 12, fill=MID))
    return svg(W, H, b)


def ten72() -> str:
    """The ten names of 72 (chayei-haolam-haba 1.100-1.111; Gross pp. מב-נא): two steps alternate, the
    understood (each house made into words) and the drawn (woven as the 72 from its verses)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("mc", ROOT / "scripts" / "method-checks.py")
    mc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mc)
    T = mc.ten_names()
    W, H = 780, 640
    b = [ARROW, text(W / 2, 30, "עשרה צירופים של שם ע\"ב: “חמש כנגד חמש … וחמשה מהם מובנים” (פסקה 100)", 16, weight="bold")]
    bw, bh = 190, 62
    pos = {}
    for k in range(1, 9):
        col, row = (k - 1) % 2, (k - 1) // 2
        pos[k] = (W - 30 - bw if col == 0 else 30, 70 + row * 112)
    pos[9] = (W - 30 - bw, 70 + 4 * 112)
    pos[10] = (30, 70 + 4 * 112)
    for k, (x, y) in pos.items():
        understood = k % 2 == 0
        b.append(rect(x, y, bw, bh, fill=PALE if understood else "none", stroke=INK, sw=1.2))
        b.append(text(x + bw - 12, y + 22, f"שם {k}", 13, anchor="start", weight="bold"))
        b.append(text(x + 12, y + 22, "מובן" if understood else ("הע\"ב" if k == 1 else "נמשך"), 12, anchor="end", fill=MID))
        b.append(text(x + bw / 2, y + 48, " ".join(T[k][:3]) + " …", 17))
    for k in range(1, 8):
        (x1, y1), (x2, y2) = pos[k], pos[k + 1]
        if k % 2:      # 1→2, 3→4 …: across, the understood step
            b.append(line(x1 - 4, y1 + bh / 2, x2 + bw + 6, y2 + bh / 2, sw=1.6, arrow=True))
            b.append(text((x1 + x2 + bw) / 2, y1 + bh / 2 - 10, "כל בית: ט' אותיות", 12))
            b.append(text((x1 + x2 + bw) / 2, y1 + bh / 2 + 22, "לשלש מלים", 12))
        else:          # 2→3, 4→5 …: down and back, the drawn step
            b.append(line(x1 + bw / 2, y1 + bh + 4, x2 + bw / 2, y2 - 6, sw=1.6, arrow=True, dash="5 3"))
            b.append(text(W / 2, (y1 + bh + y2) / 2 + 12, "נארג כפסוקים, כמו הע\"ב", 12))
    b.append(text(pos[9][0] + bw / 2, pos[9][1] + bh + 22, "שלשת הפסוקים ישרים, בלי אריגה", 11.5, fill=MID))
    b.append(line(pos[9][0] - 4, pos[9][1] + bh / 2, pos[10][0] + bw + 6, pos[10][1] + bh / 2, sw=1.6, arrow=True))
    b.append(text((pos[9][0] + pos[10][0] + bw) / 2, pos[9][1] + bh / 2 - 8, "מן הסוף", 11.5))
    b.append(text(pos[10][0] + bw / 2, pos[10][1] + bh + 22, "“סוף תוך וראש … ונרשם מהסוף”", 11.5, fill=MID))
    b.append(text(W / 2, H - 14, "אפור: המובנים (2, 4, 6, 8, 10); לבן: הע\"ב והנמשכים (1, 3, 5, 7, 9)", 12, fill=MID))
    return svg(W, H, b)


def avot() -> str:
    """סולם העליה 4.3-4.20: the fathers (rotations), offspring and houses of בראשית, as a tree."""
    hs = houses("בראשית")
    assert len(hs) == 720 and hs[-1] == "בראשית"[::-1]
    W, H = 1080, 470
    b = [ARROW, text(W / 2, 26, "אבות ותולדות: העץ של בראשית", 17, weight="bold")]

    def box(x, y, w, bold=False, fill="white", size=16, bw=78):
        b.append(rect(x - bw / 2, y - 18, bw, 30, fill=fill, stroke=INK if bold else MID, sw=1.6 if bold else 0.8))
        b.append(text(x, y + 3, w, size, weight="bold" if bold else "normal"))

    rows = [  # (y, words, xs, count label)
        (60, ["בראשית"], [W / 2 + 70], "720"),
        (150, [hs[k * 120] for k in range(6)], [W - 85 - i * 150 for i in range(6)], "120"),
        (250, [hs[k * 24] for k in range(5)], [W - 95 - i * 182 for i in range(5)], "24"),
        (345, [hs[k * 6] for k in range(4)], [W - 120 - i * 226 for i in range(4)], "6"),
        (430, hs[:6], [W - 80 - i * 152 for i in range(6)], ""),
    ]
    for lvl, (y, ws, xs, n) in enumerate(rows):
        if lvl:
            py, px = rows[lvl - 1][0], rows[lvl - 1][2][0]
            for x in xs:
                b.append(line(px, py + 12, x, y - 18, sw=0.7, stroke=MID))
        for i, (w, x) in enumerate(zip(ws, xs)):
            box(x, y, w, bold=(i == 0), fill=PALE if i == 0 and lvl < 4 else "white")
    labels = ["התיבה", "6 אבות: סיבובי התיבה", "5 תולדות של האב הראשון", "4 תולדות של התולדה הראשונה",
              "6 בתים"]
    counts = ["", "כל אב בונה ק\"ך", "כל תולדה בונה כ\"ד", "כל אחת בונה ו'", ""]
    for (y, *_), lab, c in zip(rows, labels, counts):
        b.append(text(14, y - 22, lab, 12.5, anchor="end", fill=MID))
        if c:
            b.append(text(14, y - 6, c, 12, anchor="end", fill=MID))
    b.append(text(W - 14, 60, "6 × 5 × 4 × 6 = 720", 13, anchor="end", fill=MID, rtl=False))
    b.append(text(W / 2 + 70, H - 4, "האפור בכל מדרגה הוא הענף שנפתח במדרגה שתחתיו", 12, fill=MID))
    return svg(W, H, b)


FIGURES = {"grid72": grid72, "weave": weave_fig, "corners54": corners54, "seals": seals, "twelve": twelve,
           "gates22": gates22, "wheel": wheel, "circlecut": circlecut, "chariots": chariots, "reckon": reckon,
           "square462": square462, "head": head, "hands42": hands42, "ten72": ten72, "avot": avot, "chiluf": chiluf, "dilug": dilug, "ladder": ladder, "keter": keter}


def limbs() -> str:
    """The nine points of the body and the nine letters of a house (chayei-haolam-haba 1.187-1.195): head,
    trunk and belly, each front, middle and back (1.190), said in the order the text gives them, which
    is the order of the house האלוה זיוו (1.195: 'תשעה מלכי מדע שימצא משם האלו"ה זיו"ו')."""
    rows = [("ראש", "הראש"), ("גויה", "התוך"), ("בטן", "הסוף")]
    cols = [("פנים", "ראש"), ("אמצע", "תוך"), ("אחור", "סוף")]
    where = {(0, 1): "אמצע המוח", (1, 1): "אמצע הלב", (2, 0): "הטבור", (2, 1): "גלגלי המעים", (2, 2): "הכליות"}
    said = [((0, 1), "ה", "187"), ((2, 1), "א", "188"), ((2, 0), "ל", "188"), ((2, 2), "ו", "189"),
            ((1, 0), "ה", "190"), ((1, 1), "ז", "192"), ((1, 2), "י", "195"), ((0, 0), "ו", "195"),
            ((0, 2), "ו", "195")]
    assert "".join(ch for _, ch, _ in said) == "האלוהזיוו"
    W, cw, rh, x0, y0 = 760, 170, 120, 120, 92
    b = [text(W / 2, 30, "תשע הנקודות שבגוף ותשע אותיות הבית האלוה זיוו (פסקאות 187 עד 195)", 17, weight="bold")]
    for c, (cn, _) in enumerate(cols):
        x = W - x0 - (c + 0.5) * cw
        b.append(text(x, y0 - 14, cn, 14, weight="bold"))
    for r, (rn, part) in enumerate(rows):
        y = y0 + r * rh
        b.append(text(W - x0 + 52, y + rh / 2 + 6, rn, 15, weight="bold"))
        for c, (_, pos) in enumerate(cols):
            x = W - x0 - (c + 1) * cw
            b.append(rect(x + 6, y + 6, cw - 12, rh - 12, fill="none", stroke=MARK, sw=0.8))
            b.append(text(x + cw / 2, y + 26, f"{pos} {part}", 12.5, fill=MID))
            b.append(text(x + cw / 2, y + rh - 18, where.get((r, c), ""), 11.5, fill=MID))
    for k, ((r, c), ch, par) in enumerate(said, 1):
        x = W - x0 - (c + 0.5) * cw
        y = y0 + r * rh + rh / 2 + 10
        b.append(f'<circle cx="{x}" cy="{y - 9}" r="24" fill="{PALE}" stroke="{INK}" stroke-width="1.2"/>')
        b.append(text(x, y, ch, 26, weight="bold"))
        b.append(text(x + 40, y - 24, str(k), 13, weight="bold", rtl=False))
    yb = y0 + 3 * rh + 30
    b.append(text(W / 2, yb, "המספר הקטן הוא סדר ההזכרה; האותיות בסדר הזה הן הבית הראשון של השם השני: האל והז יוו", 13))
    return svg(W, yb + 16, b)


FIGURES["limbs"] = limbs


def banners() -> str:
    """The figure of 1.183, 'ואלה הם דגלי החמדה וזהו הציור', lost in the typed copy and printed by Gross
    (p. עו): four round banners of יהו"ה at the corners, joined by lines, around a box ל"ב ע"ב."""
    f = yaml.safe_load((ROOT / "sources" / "figures.yaml").read_text(encoding="utf-8"))["figures"]
    rows = f["chayei-haolam-haba-banners"]["rows"]
    assert len(rows["corners"]) == 4
    W, H, x0, x1, y0, y1, r = 520, 330, 95, 425, 98, 274, 44
    b = [text(W / 2, 26, "דגלי החמדה (פסקה 183), כפי שגרוס מדפיס אותם (עמ' עו)", 15, weight="bold")]
    b += [line(x0 + r, y0, x1 - r, y0), line(x0 + r, y1, x1 - r, y1), line(x0, y0 + r, x0, y1 - r),
          line(x1, y0 + r, x1, y1 - r)]
    for (x, y), w in zip([(x1, y0), (x0, y0), (x1, y1), (x0, y1)], rows["corners"]):
        b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="{INK}" stroke-width="1.2"/>')
        b.append(text(x, y + 8, w, 22, weight="bold"))
    b.append(rect(W / 2 - 58, (y0 + y1) / 2 - 34, 116, 68, fill=PALE, sw=1.2))
    b.append(text(W / 2, (y0 + y1) / 2 + 8, rows["center"], 22, weight="bold"))
    return svg(W, H, b)


def fiveways() -> str:
    """The figure of 1.194, 'כזה הציור', lost in the typed copy and printed by Gross (p. פה): the names of
    the three parts of the body in the five names of 1.183, one row to a name, the letter joined to the
    part set bold (1.193: in the first name before it, in the four others after it; the three in the holy
    tongue sealed with יה"ו, the first with ה and the last with א)."""
    f = yaml.safe_load((ROOT / "sources" / "figures.yaml").read_text(encoding="utf-8"))["figures"]
    rows = f["chayei-haolam-haba-five-ways"]["rows"]
    stems = [("ראש", "תוך", "סוף")] * 4 + [("קמ", "מציע", "בתר")]
    added, cut = [], []
    for k, (row, stem) in enumerate(zip(rows, stems)):
        if k == 0:
            assert all(w == "ה" + s for w, s in zip(row, stem))
            added.append("ה")
            cut.append([("ה", s) for s in stem])
        else:
            ends = {w[-1] for w in row}
            fin = str.maketrans("ךםןףץ", "כמנפצ")
            assert len(ends) == 1 and all(w[:-1].translate(fin) == s.translate(fin) for w, s in zip(row, stem))
            added.append(ends.pop())
            cut.append([(w[:-1], w[-1]) for w in row])
    assert "".join(sorted(added[1:4])) == "".join(sorted("יהו")) and added[0] == "ה" and added[4] == "א"
    names = ["הראשון", "השני", "השלישי", "הרביעי", "החמישי"]
    W, rh, y0, cw = 560, 50, 92, 118
    xs = [W - 190 - c * cw for c in range(3)]          # columns right to left: ראש, תוך, סוף
    b = [text(W / 2, 26, "שמות שלשת החלקים בחמשת השמות (פסקה 194), כפי שגרוס מדפיס אותם (עמ' פה)", 15,
              weight="bold")]
    for x, h in zip(xs, ("ראש", "תוך", "סוף")):
        b.append(text(x, y0 - 30, h, 12.5, fill=MID))
    b.append(text(W - 62, y0 - 30, "השם", 12.5, fill=MID))
    b.append(text(70, y0 - 30, "האות", 12.5, fill=MID))
    for k, (pieces, n, a) in enumerate(zip(cut, names, added)):
        y = y0 + k * rh
        if k % 2 == 0:
            b.append(rect(30, y - 30, W - 60, rh, fill="#f6f6f6", stroke="none", sw=0))
        b.append(text(W - 62, y, n, 13, fill=MID))
        for x, (p, q) in zip(xs, pieces):
            bold = 0 if k == 0 else 1
            sp = [f'<tspan font-weight="{"bold" if i == bold else "normal"}" fill="{INK if i == bold else "#555"}">'
                  f'{html.escape(s)}</tspan>' for i, s in enumerate((p, q))]
            b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="24" text-anchor="middle" fill="{INK}" '
                     f'direction="rtl">{"".join(sp)}</text>')
        b.append(text(70, y, a + ("  לפני" if k == 0 else "  אחרי"), 15, weight="bold"))
    return svg(W, y0 + 5 * rh - 14, b)


FIGURES["banners"] = banners
FIGURES["fiveways"] = fiveways


def head_or() -> str:
    """The head with the five vowels in אור השכל part ח' (or-hasechel 9.59) beside חיי העולם הבא (1.171-1.180):
    the same for חולם, חיריק and שורק, the other way round for קמץ and צירי. Seen from behind, facing east."""
    W, H = 780, 450
    b = [ARROW, text(W / 2, 30, "תנועת הראש עם הנקודה: שני הספרים זה מול זה (מבט מאחורי המזכיר, הפנים למזרח)", 16, weight="bold")]

    def panel(cx, title, src, kamatz_ltr):
        cy = 228
        out = [text(cx, 64, title, 16, weight="bold"), text(cx, 84, src, 12, fill=MID)]
        out.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="{PALE}" stroke="{INK}" stroke-width="1.3"/>')
        out.append(text(cx, cy + 5, "ראש", 13, fill=MID))
        out.append(line(cx, cy - 52, cx, cy - 98, sw=1.6, arrow=True))
        out.append(text(cx, cy - 106, "חולם: למעלה", 13.5))
        out.append(line(cx, cy + 52, cx, cy + 98, sw=1.6, arrow=True))
        out.append(text(cx, cy + 116, "חיריק: למטה", 13.5))
        out.append(f'<circle cx="{cx + 112}" cy="{cy - 66}" r="11" fill="none" stroke="{INK}" stroke-width="1.4"/>')
        out.append(f'<circle cx="{cx + 112}" cy="{cy - 66}" r="2.8" fill="{INK}"/>')
        out.append(text(cx + 112, cy - 86, "שורק: קדימה", 13.5))
        # קמץ below the head, צירי above it: the two that the books give the other way round, in bold
        k = (cx - 120, cx + 120) if kamatz_ltr else (cx + 120, cx - 120)
        z = (cx + 120, cx - 120) if kamatz_ltr else (cx - 120, cx + 120)
        out.append(line(k[0], cy + 22, k[1], cy + 22, sw=3, arrow=True))
        out.append(text(cx, cy + 152, "קמץ: " + ("משמאל לימין" if kamatz_ltr else "מימין לשמאל"), 14.5, weight="bold"))
        out.append(line(z[0], cy - 22, z[1], cy - 22, sw=3, arrow=True))
        out.append(text(cx, cy + 174, "צירי: " + ("מימין לשמאל" if kamatz_ltr else "משמאל לימין"), 14.5, weight="bold"))
        out.append(text(cx - 150, cy + 4, "שמאל", 12, fill=MID))
        out.append(text(cx + 150, cy + 4, "ימין", 12, fill=MID))
        return out
    b += panel(W * 0.74, "אור השכל, חלק ח'", "פסקה 59, בשתי ההעתקות", kamatz_ltr=False)
    b.append(line(W / 2, 60, W / 2, H - 60, sw=0.6, stroke=MID, dash="3 4"))
    b += panel(W * 0.26, "חיי העולם הבא", "פסקה 178", kamatz_ltr=True)
    b.append(text(W / 2, H - 22, "החץ העבה מעל הראש: צירי; מתחתיו: קמץ. החולם, החיריק והשורק שוים בשני הספרים", 12.5, fill=MID))
    return svg(W, H, b)


def rests() -> str:
    """The rests of אור השכל 9.59, by level: one breath within a pair, up to two between pairs, up to five after
    a row, up to 25 between the table of י and the table of ה, fewer than 25 between the others."""
    W, H = 780, 340
    b = [text(W / 2, 30, "הנשימות שבין האותיות (אור השכל, חלק ח', פסקה 59)", 16, weight="bold")]
    # one row: five straight pairs, then five reversed
    pairs = ["אי"] * 5 + ["יא"] * 5
    bw, gap, x0, y = 50, 16, W - 40, 70
    xs = []
    for i, p in enumerate(pairs):
        x = x0 - (i + 1) * bw - i * gap - (24 if i >= 5 else 0)
        xs.append(x)
        b.append(rect(x, y, bw, 40, fill=PALE if i < 5 else "#fff", stroke=INK, sw=1))
        b.append(f'<line x1="{x + bw / 2:.1f}" y1="{y + 6}" x2="{x + bw / 2:.1f}" y2="{y + 34}" stroke="{MID}" stroke-width="0.8" stroke-dasharray="2 3"/>')
        b.append(text(x + bw * 0.75, y + 27, p[0], 19))
        b.append(text(x + bw * 0.25, y + 27, p[1], 19))
    b.append(line(xs[0] + bw / 2, y + 44, xs[0] + bw / 2, y + 54, sw=0.8, stroke=MID))
    b.append(text(xs[0] + bw / 2, y + 68, "1: בתוך זוג", 12.5, weight="bold"))
    gx = (xs[1] + bw + xs[0]) / 2
    b.append(line(gx, y + 44, gx, y + 78, sw=0.8, stroke=MID))
    b.append(text(gx, y + 94, "עד 2: בין זוג לזוג", 12.5, weight="bold"))
    b.append(text(xs[9] - 30, y + 27, "עד 5", 14, weight="bold"))
    b.append(text(xs[9] - 30, y + 46, "בסוף טור", 11.5, fill=MID))
    b.append(text(xs[2] + bw / 2, y - 10, "ישרים: אי אי אי אי אי", 12.5, fill=MID))
    b.append(text(xs[7] + bw / 2, y - 10, "הפוכים: יא יא יא יא יא", 12.5, fill=MID))
    # the four tables
    y2, tw = 210, 110
    names = ["א עם י", "א עם ה", "א עם ו", "א עם ה"]
    between = ["עד 25", "פחות מ־25", "פחות מ־25"]
    xs2 = []
    for i, n in enumerate(names):
        x = W - 40 - (i + 1) * tw - i * 76
        xs2.append(x)
        b.append(rect(x, y2, tw, 56, fill=PALE, stroke=INK, sw=1.2))
        b.append(text(x + tw / 2, y2 + 24, f"לוח {['ראשון', 'שני', 'שלישי', 'רביעי'][i]}", 12, fill=MID))
        b.append(text(x + tw / 2, y2 + 45, n, 16, weight="bold"))
    for i, t in enumerate(between):
        gx = (xs2[i] + xs2[i + 1] + tw) / 2
        b.append(text(gx, y2 + 33, t, 13, weight="bold"))
    b.append(text(W / 2, y2 + 88, "כל לוח: חמשה טורים, בכל טור חמשה ישרים וחמשה הפוכים. \u202B1, 2, 5, 25\u202C: המנוחה גדלה עם היחידה", 12.5, fill=MID))
    b.append(text(W / 2, y2 + 108, "\u201Cובלבד שלא תפסיק בינתיים לא בדבור ולא במחשבה\u201D", 12.5, fill=MID))
    return svg(W, H, b)


FIGURES["head_or"] = head_or
FIGURES["rests"] = rests


def main(argv: list[str]) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for name in argv or FIGURES:
        (OUT / f"{name}.svg").write_text(FIGURES[name](), encoding="utf-8")
        print(f"→ {(OUT / f'{name}.svg').relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
