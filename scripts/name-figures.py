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
from namelib import base, distinct_permutations, gematria, letter_grid, name_grid, unweave  # noqa: E402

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
    b = [text(W / 2, 24, "שם ע\"ב: שמונה שמות בשורה, תשע שורות, שלש מערכות (1.108)", 15, weight="bold")]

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
    b.append(text(W / 2, H - 22, "מסגרת עבה: בית של ט' אותיות (1.96). אפור: ארבע הפינות שמהן מדתו, מהוה, בכמו; "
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
    b = [ARROW, text(W / 2, 26, "שלשה פסוקים לשם אחד (1.34-1.35): ראשי השמות ישר, האמצעים הפוך, הסופים ישר", 15, weight="bold")]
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
    b = [text(W / 2, 24, "ד' זוויותיו (1.35): כל אות מרי\"ו פעם אחת; שלש המלים הראשונות מארבע הפינות", 15, weight="bold")]
    marks = {0: MARK, 1: PALE, 2: "#d8d8d8"}
    for r, row in enumerate(G):
        for j, ch_ in enumerate(row):
            x, y = side + (23 - j) * cw, top + r * ch
            k = j if j < 3 else (23 - j if j > 20 else None)
            fill = marks[k] if (k is not None and r in (0, 8)) else "none"
            b.append(rect(x, y, cw, ch, fill=fill, stroke=MARK if j % 3 else MID, sw=0.4))
            b.append(text(x + cw / 2, y + ch / 2 + 5, ch_, 14))
    words = [("מדתו", "j = 0, 23"), ("מהוה", "j = 1, 22"), ("בכמו", "j = 2, 21")]
    for i, (w, where) in enumerate(words):
        x = W / 2 + (1 - i) * 150
        b.append(rect(x - 60, H - 52, 120, 30, fill=marks[i], stroke=INK, sw=0.8))
        b.append(text(x, H - 31, w, 17, weight="bold"))
        b.append(text(x, H - 8, where, 10.5, fill=MID, rtl=False))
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
    for i, w in enumerate(order):
        a = -math.pi / 2 - 2 * math.pi * i / 12          # clockwise from the top, right to left
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="27" fill="{PALE if w.endswith("ה") else "white"}" '
                 f'stroke="{INK}" stroke-width="0.8"/>')
        b.append(text(x, y + 6, w, 16, weight="bold"))
    b.append(text(cx, cy - 10, f"12 × {gematria('יהוה')} = {12 * gematria('יהוה')} = חדש", 15, weight="bold"))
    b.append(text(cx, cy + 14, "48 אותיות = כוכב = יובל = חיל", 13))
    b.append(text(cx, cy + 34, "(1.210, 1.213)", 11, fill=MID, rtl=False))
    b.append(text(W / 2, H - 8, "בסדר הלוח בגרוס, עמודה אחר עמודה; אפור: ששת החותמות עם ה' (1.198-1.209)", 11, fill=MID))
    return svg(W, H, b)


FIGURES = {"grid72": grid72, "weave": weave_fig, "corners54": corners54, "seals": seals, "twelve": twelve}


def main(argv: list[str]) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for name in argv or FIGURES:
        (OUT / f"{name}.svg").write_text(FIGURES[name](), encoding="utf-8")
        print(f"→ {(OUT / f'{name}.svg').relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
