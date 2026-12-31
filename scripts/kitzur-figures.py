#!/usr/bin/env python3
"""The figures of a קיצור (scripts/build-kitzur.py), in Hebrew or English, drawn by code.

Every figure is computed from the library: the 72 as מפתח השמות prints them, the tables registered in
sources/figures.yaml, the words of חיי העולם הבא at their paragraphs, gematria by scripts/namelib.py. A
figure asserts what it shows (the letters equal, the numbers equal), so it cannot say what the computing
does not. The labels come in two languages; the letters of the Names stay Hebrew in both.

    python scripts/kitzur-figures.py [name ...] [--lang en]   → output/kitzur/fig/<lang>/<name>.svg (to look at)

The builder calls figure(name, lang, **args) and sets the SVG inside the page.
"""
from __future__ import annotations

import html
import importlib.util
import math
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import sourcelib as S  # noqa: E402
from namelib import distinct_permutations, gematria, letter_grid, name_grid, unweave  # noqa: E402

_spec = importlib.util.spec_from_file_location("nf", ROOT / "scripts" / "name-figures.py")
NF = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(NF)

INK, MID, PALE, MARK = "#111", "#5a5a5a", "#e9e9e9", "#c4c4c4"       # black, white and greys
LETTER_FONT = "Frank Ruhl Libre, serif"
LABEL_FONT = {"he": "David Libre, Frank Ruhl Libre, serif", "en": "EB Garamond, Frank Ruhl Libre, serif"}
CHAYEI = "chayei-haolam-haba"
FIN = str.maketrans("ךםןףץ", "כמנפצ")
HEB = re.compile(r"[א-ת][א-ת\"'״׳]*(?:[ \u05be][א-ת][א-ת\"'״׳]*)*")


class Fig:
    """An SVG in the making: letters in Frank Ruhl Libre, labels in the language's face."""

    def __init__(self, lang: str, w: float, h: float):
        self.lang, self.w, self.h, self.b = lang, w, h, []

    def L(self, he: str, en: str) -> str:
        return he if self.lang == "he" else en

    def letters(self, x, y, s, size=20, weight="bold", fill=INK, anchor="middle", rotate=None, central=False):
        r = f' transform="rotate({rotate:.2f} {x:.1f} {y:.1f})"' if rotate is not None else ""
        c = ' dominant-baseline="central"' if central else ""
        self.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{LETTER_FONT}" font-size="{size}" '
                      f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" direction="rtl"{r}{c}>'
                      f'{html.escape(s)}</text>')

    def headed(self, x, y, word, big, small, anchor="middle"):
        """A word whose first letter stands out: larger and bold, the rest after it in the same line."""
        self.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{LETTER_FONT}" font-size="{small}" fill="{INK}" '
                      f'text-anchor="{anchor}" direction="rtl"><tspan font-size="{big}" font-weight="bold">{word[0]}</tspan>'
                      f'<tspan>{word[1:]}</tspan></text>')

    def label(self, x, y, s, size=14, weight="normal", fill=INK, anchor="middle", italic=False, eq=False):
        """A label; eq=True: a reckoning, set left to right in both languages (its Hebrew words keep their own
        direction inside it)."""
        d = ' direction="rtl"' if self.lang == "he" and not eq else ' direction="ltr"'
        if self.lang != "he" and not eq:                  # a Hebrew run in English closed by a left-to-right mark,
            s = HEB.sub(lambda m: m.group(0) + "\u200e", s)   # so the comma after it stays in the English
        it = ' font-style="italic"' if italic else ""
        self.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{LABEL_FONT[self.lang]}" font-size="{size}" '
                      f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{d}{it}>{html.escape(s)}</text>')

    def rect(self, x, y, w, h, fill="none", stroke=INK, sw=1.0, rx=0, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
                      f'stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def circle(self, x, y, r, fill="none", stroke=INK, sw=1.0):
        self.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def line(self, x1, y1, x2, y2, sw=1.0, stroke=INK, dash="", arrow=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        a = ' marker-end="url(#ka)"' if arrow else ""
        self.b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
                      f'stroke-width="{sw}"{d}{a}/>')

    def path(self, d, sw=1.0, stroke=INK, fill="none", arrow=False):
        a = ' marker-end="url(#ka)"' if arrow else ""
        self.b.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{a}/>')

    def svg(self) -> str:
        defs = ('<defs><marker id="ka" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
                f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" '
                f'class="kfig">{defs}\n' + "\n".join(self.b) + "\n</svg>")

    def rx(self, x: float) -> float:
        """A horizontal place, mirrored for English: a row that runs right to left in Hebrew runs left to
        right in English, so the first of a sequence stands where the reader begins."""
        return x if self.lang == "he" else self.w - x


def the72() -> list[str]:
    return NF.the72()


def registry(key: str) -> dict:
    return yaml.safe_load((ROOT / "sources" / "figures.yaml").read_text(encoding="utf-8"))["figures"][key]


def twelve_words() -> list[str]:
    order = [w for col in range(3) for row in registry("chayei-haolam-haba-12")["rows"] for w in [row[col]]]
    assert sorted(order) == distinct_permutations("יהוה")
    return order


NAME42 = "אבגיתץ קרעשטן נגדיכש בטרצתג חקבטנע יגלפזק שקוצית".split()
VERSE42 = "בראשיתבראאלהימאתהשמימואתהארצוהארצהיתהתהווב"


def counter(s: str) -> Counter:
    return Counter(re.sub(r"[^א-ת]", "", s).translate(FIN))


# --- the cover: the root and its explanations, in the book's own circles ---------------------------

def rings(lang: str) -> str:
    """יהוה at the centre; round it the twelve orders (Gross p. יא), the 42 letters, the 72 names (1.19:
    each is the explanation of the one inside it). Each ring runs from the top to the left (NF.ring)."""
    assert sum(map(len, NAME42)) == 42 and len(the72()) == 72
    f = Fig(lang, 640, 640)
    cx = cy = 320
    for r, w in ((316, 1.5), (284, 0.6), (216, 0.6), (180, 0.6)):
        f.circle(cx, cy, r, stroke=INK if w > 1 else MID, sw=w)
    f.circle(cx, cy, 112, fill=PALE, stroke=INK, sw=1)
    f.letters(cx, cy, "יהוה", 48, central=True)

    def around(items, R, size, weight="bold", fill=INK):
        """Each item upright on the circle, its top outward on the upper half and inward on the lower,
        so every one reads without turning the page."""
        for (x, y), it, i in zip(NF.ring(cx, cy, R, items), items, range(len(items))):
            ang = (360 * i / len(items)) % 360        # counterclockwise from the top
            rot = -ang if (ang <= 90 or ang >= 270) else 180 - ang
            f.letters(x, y, it, size, weight=weight, fill=fill, rotate=rot, central=True)
    around(twelve_words(), 146, 21)
    around(list("".join(NAME42)), 250, 19, weight="normal")
    around(the72(), 300, 13)
    return f.svg()


# --- the chain of explanations, 1.19 --------------------------------------------------------------

def chain(lang: str) -> str:
    """Four Names, each the explanation of the one before it, the root first (1.19), with how each is made."""
    f = Fig(lang, 600, 210)
    boxes = [("ד'", f.L("אותיות", "letters"), "יהוה", f.L("השורש והעיקר", "the root")),
             ('י"ב', f.L("תיבות", "words"), "יהוה יההו יוהה …", f.L("כל סדרי ארבע האותיות", "every order of its letters")),
             ('מ"ב', f.L("אותיות", "letters"), "אבגיתץ קרעשטן …", f.L("מן ב' של בראשית עד ב' של בהו", "from the Torah’s first 42 letters")),
             ('ע"ב', f.L("שמות", "names"), "והו ילי סיט …", f.L("שלשה פסוקים ארוגים", "three verses woven"))]
    nums = ["4", "12", "42", "72"]
    bw, gap, top = 124, 26, 20
    for i, (heb, unit, sample, how) in enumerate(boxes):
        x0 = 600 - 8 - (i + 1) * bw - i * gap
        xl = x0 if lang == "he" else 600 - x0 - bw
        f.rect(xl, top, bw, 150, fill=PALE if i == 0 else "white", stroke=INK, sw=1.2 if i == 0 else 0.8, rx=6)
        c = xl + bw / 2
        if lang == "he":
            f.letters(c, top + 40, heb, 30)
        else:
            f.label(c, top + 40, nums[i], 30, weight="bold")
        f.label(c, top + 62, unit, 13, fill=MID)
        f.letters(c, top + 94, sample, 14, weight="normal")
        for k, part in enumerate(wrap(how, 17)):
            f.label(c, top + 122 + k * 15, part, 12.5, fill=MID)
        if i:
            xa, xb = (xl + bw + gap - 3, xl + bw + 3) if lang == "he" else (xl - gap + 3, xl - 3)
            f.line(xa, top + 75, xb, top + 75, sw=1.4, arrow=True)
    f.label(300, 200, f.L("כל שם מפרש את השם שלפניו; החיצים מן השורש אל פירושיו (פסקה 19)",
                          "each Name explains the one before it; the arrows run from the root to its explanations (§19)"),
            12.5, fill=MID)
    return f.svg()


def wrap(s: str, n: int) -> list[str]:
    out, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + ([cur] if cur else [])


# --- the twelve -------------------------------------------------------------------------------------

def twelve(lang: str) -> str:
    """Every order of יהוה once (Gross p. יא; 1.32), round a circle: “צירופם י"ב ומספרים שי"ב ואותיותיהם מ"ח”
    (1.210), and 48 is “כוכ"ב והוא יוב"ל ושמו חי"ל” (1.213)."""
    words = twelve_words()
    assert all(gematria(w) == 26 for w in words) and gematria("שיב") == 312 == 12 * 26
    assert gematria("כוכב") == gematria("יובל") == gematria("חיל") == 48 == 12 * 4
    f = Fig(lang, 420, 400)
    cx, cy, R = 210, 200, 150
    f.circle(cx, cy, R, stroke=MARK)
    for (x, y), w in zip(NF.ring(cx, cy, R, words), words):
        f.circle(x, y, 30, fill="white", stroke=INK, sw=0.9)
        f.letters(x, y + 7, w, 20)
    f.label(cx, cy - 16, "12 × 26 = 312 = שי\"ב", 23, weight="bold", eq=True)
    f.label(cx, cy + 24, f.L("12 × 4 = 48 אותיות", "12 × 4 = 48 letters"), 18)
    f.label(cx, cy + 52, "48 = כוכב = יובל = חיל", 18, eq=True)
    return f.svg()


# --- the 42 ----------------------------------------------------------------------------------------

def name42(lang: str) -> str:
    """The Torah's first 42 letters (1.33) and the Name of 42 as פרדס רמונים prints it (21.12.3), seven of six."""
    assert len(VERSE42) == 42 and len("".join(NAME42)) == 42
    f = Fig(lang, 600, 215)
    cw = 38
    for r in range(3):
        y = 14 + r * 36
        for k in range(14):
            x = 600 - 34 - (k + 1) * cw
            f.rect(x, y, cw, 32, stroke=MARK, sw=0.6)
            f.letters(x + cw / 2, y + 23, VERSE42[r * 14 + k], 19, weight="normal")
    f.label(300, 136, f.L("בראשית ברא אלהים את השמים ואת הארץ והארץ היתה תהו וב…: 42 אותיות",
                          "בראשית ברא אלהים את השמים ואת הארץ והארץ היתה תהו וב…: 42 letters"), 12.5, fill=MID)
    xs = [600 - 50 - i * 83 for i in range(7)]
    for i, w in enumerate(NAME42):
        x = xs[i]
        f.rect(x - 38, 152, 76, 40, fill=PALE, stroke=INK, sw=0.8, rx=5)
        f.letters(x, 180, w, 18)
    f.label(300, 210, f.L("השם בן מ\"ב: שבע תיבות של שש", "the Name of 42: seven words of six"), 12.5, fill=MID)
    return f.svg()


# --- the 72 woven -----------------------------------------------------------------------------------

def weave(lang: str) -> str:
    """1.35, 1.107: heads from ויסע straight, middles from ויבא reversed, ends from ויט straight; the
    first eight names, letter by letter."""
    N = the72()
    a, b, c = unweave(N)
    k, cw = 8, 58
    f = Fig(lang, 600, 290)
    rows = [(f.L("ויסע ישר", "forward"), a[:k], 1), (f.L("ויבא הפוך", "reversed"), b[::-1][:k], -1),
            (f.L("ויט ישר", "forward"), c[:k], 1)]
    xs = [600 - 120 - j * cw for j in range(k)]
    for i, (lab, letters, way) in enumerate(rows):
        y = 34 + i * 58
        f.label(540, y + 6, lab, 15, weight="bold")
        for j, ch in enumerate(letters):
            f.rect(xs[j] - cw / 2 + 6, y - 20, cw - 12, 34, stroke=MID, sw=0.6)
            f.letters(xs[j], y + 6, ch, 20, weight="normal")
        x0, x1 = xs[0], xs[-1]
        if way < 0:
            x0, x1 = x1, x0
        dx = 1 if x1 > x0 else -1
        f.line(x0 - dx * 18, y + 22, x1 + dx * 18, y + 22, sw=0.8, stroke=MID, arrow=True)
    y = 34 + 3 * 58 + 22
    for j in range(k):
        f.line(xs[j], 34 + 2 * 58 + 26, xs[j], y - 24, sw=0.6, stroke=MID, dash="3 3")
        f.rect(xs[j] - cw / 2 + 3, y - 22, cw - 6, 38, fill=PALE, stroke=INK, sw=1)
        f.letters(xs[j], y + 6, N[j], 21)
    f.label(540, y + 6, f.L("השמות", "the names"), 15, weight="bold")
    f.label(300, 282, f.L("השם הראשון: ו מראש ויסע, ה מסוף ויבא, ו מראש ויט",
                          "the first name: ו from the head of ויסע, ה from the end of ויבא, ו from the head of ויט"),
            12.5, fill=MID)
    return f.svg()


def table72(lang: str, marks: str = "") -> str:
    """The 72, eight to a row, nine rows, three bands of three (1.108; 1.169: a band is a verse of 24
    names). marks="corners": the four corner names and the corners of the rectangle inside them (1.35-1.37)."""
    g = name_grid(the72())
    cw, ch, gap = 70, 34, 10
    f = Fig(lang, 600, 9 * ch + 2 * gap + 10)

    def xy(r, c):
        x = 600 - 20 - (c + 1) * cw if lang == "he" else 20 + c * cw
        return x, 5 + r * ch + (r // 3) * gap
    for r, row in enumerate(g):
        for c, n in enumerate(row):
            x, y = xy(r, c)
            corner = marks == "corners" and r in (0, 8) and c in (0, 7)
            inner = marks == "corners" and r in (1, 7) and c in (0, 7)
            fill = "#9a9a9a" if corner else (MARK if inner else "none")
            f.rect(x + 2, y + 2, cw - 4, ch - 4, fill=fill, stroke=MARK, sw=0.5, rx=3)
            f.letters(x + cw / 2, y + ch / 2 + 7, n, 19, weight="bold" if corner or inner else "normal")
        if marks != "corners":
            xl = 600 - 14 if lang == "he" else 14
            f.label(xl, xy(r, 0)[1] + ch / 2 + 5, str(8 * r + 1), 10, fill=MID, anchor="start")
    return f.svg()


def corners(lang: str) -> str:
    """The 216 letters as nine rows of 24 (1.35-1.37): the four outer corner letters make מדתו, the next
    column in from each side מהוה, the next בכמו; 54 words of four take every letter once."""
    G = letter_grid(the72())
    cw, ch, top = 23.5, 25, 8
    f = Fig(lang, 600, top + 9 * ch + 92)
    words = ["מדתו", "מהוה", "בכמו"]
    shades = ["#8f8f8f", MARK, PALE]
    for k, w in enumerate(words):                     # the computing: corner letters of columns k and 23-k
        got = [G[8][23 - k], G[8][k], G[0][23 - k], G[0][k]]
        assert counter("".join(got)) == counter(w), (w, got)
    for r, row in enumerate(G):
        for j, chh in enumerate(row):
            x = 600 - 18 - (j + 1) * cw if lang == "he" else 18 + j * cw
            y = top + r * ch
            k = j if j < 3 else (23 - j if j > 20 else None)
            fill = shades[k] if (k is not None and r in (0, 8)) else "none"
            f.rect(x, y, cw, ch, fill=fill, stroke=MARK if j % 3 else MID, sw=0.45)
            f.letters(x + cw / 2, y + ch / 2 + 6, chh, 15, weight="bold" if fill != "none" else "normal")
    yb = top + 9 * ch + 18
    for i, w in enumerate(words):
        x = 300 + (1 - i) * 150 * (1 if lang == "he" else -1)
        f.rect(x - 55, yb, 110, 34, fill=shades[i], stroke=INK, sw=0.8, rx=4)
        f.letters(x, yb + 24, w, 20)
    f.label(300, yb + 62, f.L("54 מלים × 4 אותיות = 216 = 72 × 3: כל אות פעם אחת",
                              "54 words × 4 letters = 216 = 72 × 3: every letter once"), 13.5, fill=MID)
    return f.svg()


def symmetry(lang: str) -> str:
    """Why 54: the grid has two mirrors (top/bottom, right/left). A letter off the middle row has three
    partners, four in all: 192 / 4 = 48; a letter of the middle row one partner: 24 / 2 = 12 pairs, 6
    words. 48 + 6 = 54 (the edition, ch. 21)."""
    assert (9 * 24 - 24) // 4 + 24 // 4 == 54
    f = Fig(lang, 600, 186)
    cw, ch = 17, 14
    x0, y0 = 300 - 12 * cw, 6
    for r in range(9):
        for j in range(24):
            mirror = {(r, j), (8 - r, j), (r, 23 - j), (8 - r, 23 - j)}
            fill = "#8f8f8f" if (2, 4) in mirror else (MARK if r == 4 and j in (6, 17) else "none")
            f.rect(x0 + j * cw, y0 + r * ch, cw, ch, fill=fill, stroke=MARK, sw=0.4)
    f.line(x0 - 8, y0 + 4.5 * ch, x0 + 24 * cw + 8, y0 + 4.5 * ch, sw=0.9, dash="5 3")
    f.line(300, y0 - 4, 300, y0 + 9 * ch + 4, sw=0.9, dash="5 3")
    f.label(300, y0 + 9 * ch + 24, f.L("שתי מראות: ארבע אותיות שעומדות זו כנגד זו (כהה), ובשורה האמצעית שתים (בהיר)",
                                       "two mirrors: four letters facing each other (dark); in the middle row, two (light)"),
            15, fill=MID)
    f.label(300, y0 + 9 * ch + 48, "(216 − 24) ÷ 4 = 48   ·   24 ÷ 4 = 6   ·   48 + 6 = 54", 18, weight="bold", eq=True)
    return f.svg()


# --- combining ---------------------------------------------------------------------------------------

def pairs(lang: str) -> str:
    """1.92 on a name of three, סיט: head with end, end with head, head with middle ... six pairs."""
    f = Fig(lang, 600, 172)
    pts = {"ס": (f.rx(150), 30), "י": (f.rx(90), 120), "ט": (f.rx(210), 120)}
    tags = {"ס": f.L("ראש", "head"), "י": f.L("תוך", "middle"), "ט": f.L("סוף", "end")}
    for a, b in (("ס", "י"), ("י", "ט"), ("ס", "ט")):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        f.line(x1, y1, x2, y2, sw=0.9, stroke=MID)
    for chh, (x, y) in pts.items():
        f.circle(x, y, 22, fill=PALE, stroke=INK, sw=1)
        f.letters(x, y + 8, chh, 24)
        if y > 60:
            f.label(x, y + 40, tags[chh], 12, fill=MID)
        else:
            f.label(x + (40 if lang == "he" else -40), y + 6, tags[chh], 12, fill=MID)
    got = []
    for a, b in (("ס", "ט"), ("ס", "י"), ("ט", "י")):
        got += [a + b, b + a]
    assert len(set(got)) == 6
    xs = [f.rx(560 - i * 56) for i in range(6)]
    for i, w in enumerate(got):
        f.rect(xs[i] - 24, 52, 48, 40, fill="white", stroke=INK, sw=0.8, rx=4)
        f.letters(xs[i], 80, w, 22)
    f.label(f.rx(420), 122, f.L("ששה צירופים, פנים ואחור", "six combinations, front and back"), 13, fill=MID)
    return f.svg()


def house(lang: str) -> str:
    """1.107: the second name comes out of the first, ninth and seventeenth names, one under another (a
    house of nine letters), made into words: האלוה זיוו."""
    N = the72()
    src = [N[0], N[8], N[16]]
    assert src == ["והו", "הזי", "לאו"]
    out = ["האל", "והז", "יוו"]
    assert counter("".join(src)) == counter("".join(out)) and "".join(out) == "האלוהזיוו"
    f = Fig(lang, 600, 170)
    xs, xo = f.rx(470), f.rx(130)
    for i, w in enumerate(src):
        f.rect(xs - 46, 12 + i * 48, 92, 40, fill="white", stroke=INK, sw=0.9, rx=4)
        f.letters(xs, 41 + i * 48, w, 22, weight="normal")
        f.label(xs + (82 if lang == "he" else -82), 38 + i * 48, ["1", "9", "17"][i], 12, fill=MID)
    f.rect(xs - 54, 6, 108, 150, stroke=INK, sw=1.6, rx=6)
    f.label(xs, 168 - 2, f.L("בית: ט' אותיות", "a house: nine letters"), 12, fill=MID)
    f.line(xs + (-70 if lang == "he" else 70), 82, xo + (70 if lang == "he" else -70), 82, sw=1.4, arrow=True)
    f.label(300, 72, f.L("אותן תשע אותיות", "the same nine letters"), 12.5, fill=MID)
    for i, w in enumerate(out):
        f.rect(xo - 46, 12 + i * 48, 92, 40, fill=PALE, stroke=INK, sw=0.9, rx=4)
        f.letters(xo, 41 + i * 48, w, 22)
    f.label(xo, 166, f.L("השם השני: האלוה זיוו", "the second name: האלוה זיוו"), 12, fill=MID)
    return f.svg()


def anagram(lang: str, a: str = "", b: str = "", la: str = "", lb: str = "") -> str:
    """Two readings of the same letters, each letter of the first joined to its place in the second; the
    figure as wide as its letters (and its labels, `la` / `lb`, beside the lines)."""
    A, B = [c for c in a if c != " "], [c for c in b if c != " "]
    assert Counter(x.translate(FIN) for x in A) == Counter(x.translate(FIN) for x in B), (a, b)
    n = len(A)
    cw = min(46, 520 / n)

    def total(word: str) -> float:
        ws = word.split()
        return sum(len(w) for w in ws) * cw + (len(ws) - 1) * cw * 0.6
    pad = 150 if (la or lb) else 14
    W = max(total(a), total(b)) + 2 * pad
    f = Fig(lang, W, 150)
    cx = W / 2

    def xs(word: str) -> list[float]:
        """Each letter's place, a gap between words, the whole line centred; right to left in both languages."""
        x, out = cx + total(word) / 2 - cw / 2, []
        for w in word.split():
            for _ in w:
                out.append(x)
                x -= cw
            x -= cw * 0.6
        return out
    XA, XB = xs(a), xs(b)
    used = [False] * n
    for i, ch in enumerate(A):
        j = next(j for j in range(n) if not used[j] and B[j].translate(FIN) == ch.translate(FIN))
        used[j] = True
        f.line(XA[i], 52, XB[j], 98, sw=0.8, stroke=MID)
    for x, ch in zip(XA, A):
        f.rect(x - cw / 2 + 3, 12, cw - 6, 40, fill="white", stroke=INK, sw=0.9, rx=3)
        f.letters(x, 41, ch, 24)
    for x, ch in zip(XB, B):
        f.rect(x - cw / 2 + 3, 98, cw - 6, 40, fill=PALE, stroke=INK, sw=0.9, rx=3)
        f.letters(x, 127, ch, 24)
    lx = W - 8 if lang == "he" else 8                   # the labels on the side the reader begins
    if la:
        f.label(lx, 38, la, 13, fill=MID, anchor="start", italic=lang == "en")
    if lb:
        f.label(lx, 124, lb, 13, fill=MID, anchor="start", italic=lang == "en")
    return f.svg()


def avot(lang: str) -> str:
    """1.123: the last letters of אברהם יצחק יעקב, read backwards, בקם; in את"ב ש, שדי."""
    names = ["אברהם", "יצחק", "יעקב"]
    ends = "".join(n[-1] for n in names)[::-1].translate(FIN)
    assert ends == "בקמ"
    from namelib import atbash_table, substitute
    assert substitute(ends, atbash_table()) == "שדי"
    f = Fig(lang, 600, 236)
    xs = [f.rx(470 - i * 150) for i in range(3)]
    for x, n in zip(xs, names):                       # the last letter boxed, the rest of the name to its right
        f.rect(x - 20, 10, 40, 42, fill=PALE, stroke=INK, sw=1.1, rx=3)
        f.letters(x, 41, n[-1], 26)
        f.letters(x + 24, 41, n[:-1], 26, weight="normal", anchor="end")
    f.label(300, 74, f.L("סופי השמות, למפרע", "the last letters, read backwards"), 12.5, fill=MID)
    cols = [f.rx(380 - i * 80) for i in range(3)]
    src, dst = "בקם", "שדי"
    for x, a, b in zip(cols, src, dst):
        f.rect(x - 24, 86, 48, 46, fill="white", stroke=INK, sw=1, rx=3)
        f.letters(x, 120, a, 28)
        f.line(x, 136, x, 166, sw=1.4, arrow=True)
        f.rect(x - 24, 170, 48, 46, fill=PALE, stroke=INK, sw=1, rx=3)
        f.letters(x, 204, b, 28)
    f.letters(f.rx(520), 121, "בקם", 22, weight="normal", fill=MID)
    f.label(f.rx(520), 158, 'את"ב ש', 15, weight="bold")
    f.letters(f.rx(520), 205, "שדי", 22, weight="normal", fill=MID)
    f.label(f.rx(110), 158, 'א"ת ב"ש … ד"ק … י"מ', 13, fill=MID)
    return f.svg()


def fan(lang: str, center: int = 0, words: str = "", glosses: str = "") -> str:
    """Words of one number round it (each computed; the figure fails if one is not equal)."""
    ws = [w.strip() for w in words.split("|")]
    gl = [g.strip() for g in glosses.split("|")] if glosses else [""] * len(ws)
    for w in ws:
        parts = [p.strip() for p in w.split("+")]
        assert sum(gematria(p) for p in parts) == center, (w, center)
    f = Fig(lang, 600, 230)
    cx, cy = 300, 112
    f.circle(cx, cy, 38, fill=PALE, stroke=INK, sw=1.2)
    f.label(cx, cy + 9, str(center), 26, weight="bold", eq=True)
    n = len(ws)
    for i, (w, g) in enumerate(zip(ws, gl)):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + 215 * math.cos(a), cy + 92 * math.sin(a)
        f.line(cx + 40 * math.cos(a), cy + 40 * math.sin(a), x - 0.55 * (x - cx) * 0.35, y - (y - cy) * 0.3, sw=0.6, stroke=MID)
        f.letters(x, y + 7, w, 20)
        if g:
            f.label(x, y + 25, g, 11.5, fill=MID, italic=True)
    return f.svg()


def ladder(lang: str) -> str:
    """1.157: “והצירוף מגלגל האותיות והניקוד מגלגל הצירוף ורוח האדם … מגלגל הניקוד”; אצ"ן → צאן."""
    assert counter("אצן") == counter("צאן")
    rungs = [("רוח האדם", "the human spirit"), ("הניקוד", "the vowels"), ("הצירוף", "the combining"), ("האותיות", "the letters")]
    f = Fig(lang, 600, 250)
    x0 = f.rx(380) - 115
    for i, (he, en) in enumerate(rungs):
        y = 10 + i * 60
        f.rect(x0, y, 230, 40, fill=PALE if i == 0 else "white", stroke=INK, sw=1, rx=5)
        if lang == "he":
            f.letters(x0 + 115, y + 29, he, 21)
        else:
            f.label(x0 + 115, y + 27, en, 18, weight="bold")
        if i < 3:
            f.line(x0 + 115, y + 42, x0 + 115, y + 58, sw=1.3, arrow=True)
            f.label(x0 + 115 + (-12 if lang == "he" else 12), y + 54, f.L("מגלגל את", "turns"), 11.5, fill=MID, anchor="start")
    side = f.rx(110)
    f.letters(side, 70, "א  צ  ן", 26)
    for k, w in enumerate(f.L("אותיות · צירופים · נקודות", "letters · combinations · vowels").split(" · ")):
        f.label(side, 96 + k * 15, w, 11.5, fill=MID)
    f.line(side, 146, side, 176, sw=1.3, arrow=True)
    f.letters(side, 208, "צאן", 28)
    f.label(side, 232, f.L("“משה רועה צאן”", "“Moses, shepherd of the flock”"), 11.5, fill=MID)
    return f.svg()


def squares(lang: str) -> str:
    """1.160: מקום from יהוה in the squared reckoning, 10² + 5² + 6² + 5² = 186; שכינה = 1² + … + 10² = 385."""
    assert sum(gematria(c) ** 2 for c in "יהוה") == gematria("מקום") == 186
    assert sum(k * k for k in range(1, 11)) == gematria("שכינה") == 385
    k = 8.0
    f = Fig(lang, 600, 268)
    base = 96
    seq = [("י", 10), ("ה", 5), ("ו", 6), ("ה", 5)]
    x = 600 - 30
    for ch, v in seq:
        sd = v * k
        xl = x - sd
        f.rect(xl, base - sd, sd, sd, fill=PALE, stroke=INK, sw=0.9)
        f.letters(xl + sd / 2, base - sd / 2, ch, 20, central=True)
        f.label(xl + sd / 2, base + 16, f"{v}²", 12, fill=MID, eq=True)
        x = x - sd - 10
    f.label(170, 44, "10² + 5² + 6² + 5²", 15, weight="bold", eq=True)
    f.label(170, 70, f.L("= 186 = מקום", "= 186 = מקום, place"), 18, weight="bold", eq=True)
    base2 = 238
    x = 600 - 30
    for v in range(1, 11):
        sd = v * k * 0.66
        xl = x - sd
        f.rect(xl, base2 - sd, sd, sd, fill=PALE if v % 2 else "white", stroke=INK, sw=0.7)
        f.label(xl + sd / 2, base2 + 15, str(v), 11, fill=MID, eq=True)
        x = x - sd - 5
    f.label(105, 176, "1² + 2² + … + 10²", 15, weight="bold", eq=True)
    f.label(105, 202, f.L("= 385 = שכינה", "= 385 = שכינה, Shechinah"), 18, weight="bold", eq=True)
    return f.svg()


# --- the recitation ----------------------------------------------------------------------------------

VOWEL_CLASS = {"חולם": "יק", "קמץ": "אדוזכלסעצת", "צירי": "בהחטמפר", "חיריק": "ש", "שורק": "נ"}
MARKS = {"חולם": "ֹ", "קמץ": "ָ", "צירי": "ֵ", "חיריק": "ִ", "שורק": "ֻ"}
VSO = {"חולם": "o", "קמץ": "ah", "צירי": "eh", "חיריק": "ee", "שורק": "oo"}
VEN = {"חולם": "holam", "קמץ": "kamatz", "צירי": "tzere", "חיריק": "hirik", "שורק": "shuruk"}
HEAD = {"חולם": ("up", "למעלה", "up"), "חיריק": ("down", "למטה", "down"), "קמץ": ("lr", "משמאל לימין", "left to right"),
        "צירי": ("rl", "מימין לשמאל", "right to left"), "שורק": ("fwd", "קדימה", "forward")}


def vowel_of(ch: str) -> str:
    """Each letter is said with the vowel at the head of its own name (1.170; Gross p. ע)."""
    t = S.clean(S.paragraphs(CHAYEI)["1.170"])
    for v, ls in VOWEL_CLASS.items():
        if len(ls) > 2:
            assert " ".join(ls) in t, (v, ls)
    return next(v for v, ls in VOWEL_CLASS.items() if ch in ls)


def head(lang: str) -> str:
    """The head moves with the vowel, the one who says the Name facing east (1.171-1.180), seen from behind."""
    f = Fig(lang, 600, 360)
    cx, cy = 300, 176
    f.circle(cx, cy, 44, fill=PALE, stroke=INK, sw=1.3)
    f.label(cx, cy + 5, f.L("הראש", "head"), 13, fill=MID)
    f.line(cx, cy - 50, cx, cy - 108, sw=2, arrow=True)
    f.line(cx, cy + 50, cx, cy + 108, sw=2, arrow=True)
    f.line(cx - 120, cy + 22, cx + 120, cy + 22, sw=2, arrow=True)        # kamatz: from left to right
    f.line(cx + 120, cy - 22, cx - 120, cy - 22, sw=2, arrow=True)        # tzere: from right to left
    fx, fy = cx + 92, cy - 92                                               # shuruk: forward, into the page
    f.circle(fx, fy, 13, stroke=INK, sw=1.6)
    f.circle(fx, fy, 3.2, fill=INK, stroke=INK)
    spots = {"חולם": (cx, cy - 140, "middle"), "חיריק": (cx, cy + 132, "middle"),
             "קמץ": (cx - 132, cy + 60, "middle"), "צירי": (cx + 132, cy - 60, "middle"),
             "שורק": (fx + 118, fy - 8, "middle")}
    for v, (x, y, anc) in spots.items():
        name = v                                    # the vowel's name stays in Hebrew; only its movement is translated
        how = HEAD[v][1] if lang == "he" else HEAD[v][2]
        f.label(x, y, f"{name}: {how}", 14.5, weight="bold", anchor=anc)
        f.letters(x, y + 20, " ".join(VOWEL_CLASS[v]), 15, weight="normal", fill=MID)
    f.label(cx - 168, cy + 5, f.L("שמאל", "left"), 12.5, fill=MID)
    f.label(cx + 168, cy + 5, f.L("ימין", "right"), 12.5, fill=MID)
    f.label(300, 344, f.L("המזכיר פונה למזרח, והציור מאחוריו; כל אות נאמרת בנקודה שבראש שמה",
                          "facing east, drawn from behind; each letter is said with the vowel that heads its name"),
            12.5, fill=MID)
    return f.svg()


def headbig(lang: str) -> str:
    """head() with lettering that reads on a folded A5 page; what the drawing's foot said goes in the caption."""
    f = Fig(lang, 600, 312)
    cx, cy = 300, 156
    f.circle(cx, cy, 42, fill=PALE, stroke=INK, sw=1.3)
    f.label(cx, cy + 6, f.L("הראש", "the head"), 19, fill=MID)
    f.line(cx, cy - 47, cx, cy - 92, sw=2.2, arrow=True)
    f.line(cx, cy + 47, cx, cy + 92, sw=2.2, arrow=True)
    f.line(cx - 112, cy + 21, cx + 112, cy + 21, sw=2.2, arrow=True)      # kamatz: from left to right
    f.line(cx + 112, cy - 21, cx - 112, cy - 21, sw=2.2, arrow=True)      # tzere: from right to left
    f.circle(cx - 90, cy - 88, 14, stroke=INK, sw=1.7)                    # shuruk: forward, into the page
    f.circle(cx - 90, cy - 88, 3.5, fill=INK)
    f.label(cx + 150, cy + 6, f.L("ימין", "right"), 18, fill=MID)
    f.label(cx - 150, cy + 6, f.L("שמאל", "left"), 18, fill=MID)
    spots = {"חולם": (cx, 22), "חיריק": (cx, 274), "קמץ": (cx - 190, cy + 72), "צירי": (cx + 190, cy - 88),
             "שורק": (cx - 200, cy - 92)}
    for v, (x, y) in spots.items():
        f.label(x, y, f"{v}: {HEAD[v][1]}" if lang == "he" else f"{VEN[v]} ({VSO[v]}): {HEAD[v][2]}", 21 if lang == "he" else 18.5, weight="bold")
        f.letters(x, y + 25, " ".join(VOWEL_CLASS[v]), 20, weight="normal", fill=MID)
    return f.svg()


def voweled(lang: str, big: int = 0) -> str:
    """The first six names, each letter on its vowel, with the head's movement (1.169-1.171)."""
    N = the72()[:6]
    f = Fig(lang, 600, 150)
    cw = 96
    for i, n in enumerate(N):
        x = 600 - 10 - (i + 0.5) * cw
        f.rect(x - 44, 8, 88, 132, stroke=MARK, sw=0.7, rx=5)
        f.letters(x, 54, "".join(ch + MARKS[vowel_of(ch)] for ch in n), 30)
        for k, ch in enumerate(n):
            xx = x + 26 - k * 26
            d = HEAD[vowel_of(ch)][0]
            y0 = 96
            if d == "up":
                f.line(xx, y0 + 14, xx, y0 - 12, sw=1.5, arrow=True)
            elif d == "down":
                f.line(xx, y0 - 12, xx, y0 + 14, sw=1.5, arrow=True)
            elif d == "lr":
                f.line(xx - 11, y0, xx + 11, y0, sw=1.5, arrow=True)
            elif d == "rl":
                f.line(xx + 11, y0, xx - 11, y0, sw=1.5, arrow=True)
            else:
                f.circle(xx, y0, 8, stroke=INK, sw=1.3)
                f.circle(xx, y0, 2, fill=INK, stroke=INK)
        f.label(x, 130, f.L(f"נשימות {3 * i + 1}-{3 * i + 3}", f"breaths {3 * i + 1}–{3 * i + 3}"), 15 if big else 11, fill=MID)
    return f.svg()


def limbs(lang: str) -> str:
    """The nine points of the body, each with its letter, in the order the text names them (1.187-1.195):
    ה א ל ו ה ז י ו ו, the first house of the second name."""
    f = Fig(lang, 600, 330)
    rows = [f.L("ראש", "head"), f.L("גויה", "trunk"), f.L("בטן", "belly")]
    cols = [f.L("פנים", "front"), f.L("אמצע", "middle"), f.L("אחור", "back")]
    where = {(0, 1): f.L("אמצע המוח", "mid-brain"), (1, 1): f.L("אמצע הלב", "mid-heart"),
             (2, 0): f.L("הטבור", "navel")}
    said = [((0, 1), "ה"), ((2, 1), "א"), ((2, 0), "ל"), ((2, 2), "ו"), ((1, 0), "ה"), ((1, 1), "ז"),
            ((1, 2), "י"), ((0, 0), "ו"), ((0, 2), "ו")]
    assert "".join(c for _, c in said) == "האלוהזיוו"
    cw, rh, x0, y0 = 138, 92, 84, 36
    for c, cn in enumerate(cols):
        x = f.rx(600 - x0 - (c + 0.5) * cw)
        f.label(x, y0 - 12, cn, 13.5, weight="bold")
    for r, rn in enumerate(rows):
        y = y0 + r * rh
        f.label(f.rx(600 - 40), y + rh / 2 + 5, rn, 14, weight="bold")
        for c in range(3):
            x = f.rx(600 - x0 - (c + 1) * cw) - (0 if lang == "he" else cw)
            f.rect(x + 5, y + 5, cw - 10, rh - 10, stroke=MARK, sw=0.8, rx=4)
            if (r, c) in where:
                f.label(x + cw / 2, y + rh - 14, where[(r, c)], 11, fill=MID)
    for k, ((r, c), chh) in enumerate(said, 1):
        x = f.rx(600 - x0 - (c + 0.5) * cw)
        y = y0 + r * rh + rh / 2 - 4
        f.circle(x, y - 8, 21, fill=PALE, stroke=INK, sw=1.1)
        f.letters(x, y + 1, chh, 24)
        f.label(x + 32, y - 18, str(k), 12, weight="bold")
    f.label(300, 322, f.L("בסדר ההזכרה: ה א ל ו ה ז י ו ו, האל והז יוו", "in the order said: ה א ל ו ה ז י ו ו, that is האל והז יוו"),
            12.5, fill=MID)
    return f.svg()


def seals(lang: str) -> str:
    """The six seals of יה"ו on the six ends (Gross pp. פז-פח; ספר יצירה 1.13): each axis opens with one letter."""
    rows = registry("chayei-haolam-haba-seals")["rows"]
    st, inv = rows["straight"], rows["inverted"]
    assert sorted(st.values()) == distinct_permutations("יהו")
    for a, b in (("up", "down"), ("front", "back"), ("right", "left")):
        assert st[a][0] == st[b][0]
    names = {"up": ("מעלה", "up"), "down": ("מטה", "down"), "front": ("פנים", "front"), "back": ("אחור", "back"),
             "right": ("ימין", "right"), "left": ("שמאל", "left")}
    ends = {"up": (0, -1), "down": (0, 1), "right": (-1.6, 0), "left": (1.6, 0), "front": (-0.85, 0.72), "back": (0.85, -0.72)}
    f = Fig(lang, 600, 340)
    cx, cy, L = 300, 160, 108
    f.circle(cx, cy, 5, fill=INK)
    for k, (dx, dy) in ends.items():
        n = math.hypot(dx, dy)
        f.line(cx, cy, cx + dx / n * (L * n - 34 if n > 1.2 else L - 34), cy + dy / n * (L * n - 34 if n > 1.2 else L - 34),
               sw=1.1, arrow=True)
        x, y = cx + dx * L, cy + dy * L
        f.letters(x, y + 2, st[k], 25, central=True)
        nm = names[k][0] if lang == "he" else names[k][1]
        f.label(x, y + 30, f"{nm} · {f.L('הפוך', 'inverted')} {inv[k]}", 12, fill=MID)
    f.label(300, 330, f.L("6 × 21 = 126 = עבדים · שתי הצורות 252 = רבים", "6 × 21 = 126 = עבדים · both forms, 252 = רבים"),
            13, fill=MID, eq=True)
    return f.svg()


def mimino(lang: str) -> str:
    """The thirteen letters of מימינו אש דת למו as tiles (1.203)."""
    v = "מימינו אש דת למו"
    f = Fig(lang, 600, 70)
    ws = v.split()
    cw = 38
    total = sum(len(w) for w in ws) * cw + (len(ws) - 1) * 18
    x = 300 + total / 2 - cw / 2
    for w in ws:
        for chh in w:
            f.rect(x - cw / 2 + 2, 8, cw - 4, 50, fill=PALE, stroke=INK, sw=1, rx=4)
            f.letters(x, 44, chh, 28)
            x -= cw
        x -= 18
    return f.svg()


def readings() -> list[str]:
    """The readings of 1.203 that are the letters of מימינו אש דת למו, as the paragraph gives them in turn
    (computed: consecutive words whose letters are the verse's thirteen, the verse itself first)."""
    t = S.text(CHAYEI, "1.203")
    words = re.sub(r"[^א-ת ]", "", t.replace('"', "").replace("'", "")).split()
    target = counter("מימינו אש דת למו")
    i, found = words.index("מימינו"), []
    while i < len(words):
        hit = None
        for j in range(i + 1, min(i + 8, len(words)) + 1):
            c = counter("".join(words[i:j]))
            if c == target:
                hit = j
                break
            if sum(c.values()) > 13:
                break
        if hit:
            found.append(" ".join(words[i:hit]))
            i = hit
        else:
            i += 1
    return found


# --- the four Names (kitzur/arbaah-shemot.md) -------------------------------------------------------------

HOUSES12 = registry("chayei-haolam-haba-12")["rows"]


def ring12(lang: str) -> str:
    """The twelve as they stand in the ring of the cover. The first letters, read round from the top, are the
    Name three times (פרדס רימונים 21.9.4: “וראשי אותיות של י"ב צרופים … שהם ג' שמות”)."""
    words = twelve_words()
    assert "".join(w[0] for w in words) == "יהוה" * 3
    f = Fig(lang, 600, 372)
    cx, cy, RX, RY = 300, 186, 236, 162
    f.b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{RY}" fill="none" stroke="{MARK}"/>')
    for i, w in enumerate(words):
        t = 2 * math.pi * i / 12
        x, y = cx - RX * math.sin(t), cy - RY * math.cos(t)
        f.rect(x - 45, y - 21, 90, 42, fill=(PALE, "white", MARK)[i // 4], stroke=INK, sw=0.9, rx=6)
        f.headed(x, y + 10, w, 32, 21)
    for k in range(3):
        f.letters(cx, cy - 24 + 36 * k, "יהוה", 30)
    return f.svg()


def seasons(lang: str) -> str:
    """The twelve in the four rows חיי העולם הבא prints (Gross p. יא), each row headed by one letter; and the
    season and months פרדס רימונים gives that letter (21.16.1, 21.16.9)."""
    months = [("תקופת ניסן", "ניסן · אייר · סיון"), ("תקופת תמוז", "תמוז · אב · אלול"),
              ("תקופת תשרי", "תשרי · מרחשון · כסלו"), ("תקופת טבת", "טבת · שבט · אדר")]
    if lang == "en":
        months = [("season of Nisan", "Nisan · Iyar · Sivan"), ("season of Tammuz", "Tammuz · Av · Elul"),
                  ("season of Tishrei", "Tishrei · Marcheshvan · Kislev"), ("season of Tevet", "Tevet · Shevat · Adar")]
    assert [{w[0] for w in r} for r in HOUSES12] == [{c} for c in "יהוה"]
    f = Fig(lang, 600, 4 * 50 + 8)
    for i, (row, (t, m)) in enumerate(zip(HOUSES12, months)):
        y = 4 + i * 50
        f.rect(4, y, 592, 46, fill=PALE if i % 2 == 0 else "white", stroke=MARK, sw=0.6, rx=4)
        f.letters(570, y + 34, row[0][0], 33)
        for j, w in enumerate(row):
            f.letters(490 - j * 88, y + 31, w, 24, weight="normal")
        f.label(128, y + 21, t, 17, weight="bold")
        f.label(128, y + 39, m, 14.5, fill=MID)
    return f.svg()


def cube(lang: str) -> str:
    """The twelve edges of a house (פרדס רימונים 21.7.1-2): six faces, and an edge wherever two of them meet. The
    house is seen from the south: east on the right, west on the left."""
    f = Fig(lang, 600, 268)
    x0, y0, w, h, dx, dy = 100, 80, 250, 172, 150, -66
    A, B, C, D = (x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)          # the south face
    a, b, c, d = [(x + dx, y + dy) for x, y in (A, B, C, D)]                       # the north face
    edges = [(A, B, "דרומית רומית"), (D, C, "דרומית תחתית"), (A, D, "מערבית דרומית"), (B, C, "מזרחית דרומית"),
             (a, b, "צפונית רומית"), (d, c, "צפונית תחתית"), (a, d, "מערבית צפונית"), (b, c, "מזרחית צפונית"),
             (A, a, "מערבית רומית"), (B, b, "מזרחית רומית"), (D, d, "מערבית תחתית"), (C, c, "מזרחית תחתית")]
    t = S.clean(S.text("pardes-rimonim", "21.6.1"))
    sides = {frozenset(e[2].split()) for e in edges}
    assert len(sides) == 12 and all(f"גבול {e[2]}" in t for e in edges)
    for p, q, _ in edges:
        hidden = d in (p, q)
        f.line(*p, *q, sw=0.9 if hidden else 1.7, stroke=MID if hidden else INK, dash="5 4" if hidden else "")
    for p, q, name in edges:
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        if (p, q) == (a, d):                    # four labels stand off the middle, clear of a line that crosses
            my += 34
        elif (p, q) == (B, C):
            my -= 34
        elif (p, q) == (A, B):
            mx -= 62
        elif (p, q) == (d, c):
            mx += 58
        hw = 47 if lang == "he" else 60
        f.rect(mx - hw, my - 13, 2 * hw, 26, fill="white", stroke="none", sw=0)
        en = dict(zip("דרומית צפונית מזרחית מערבית רומית תחתית".split(), "south north east west top bottom".split()))
        f.label(mx, my + 5, f.L(name, " ".join(en[x] for x in name.split())), 15.5 if lang == "he" else 21)
    return f.svg()


def blessing(lang: str) -> str:
    """The priestly blessing (1.244): the Name once in each verse; 3, 5, 7 words; 15, 20, 25 letters, which
    שבע נתיבות התורה (1.158) writes י"ה, הי"ה, יה"י."""
    verses = ["יברכך יהוה וישמרך", "יאר יהוה פניו אליך ויחנך", "ישא יהוה פניו אליך וישם לך שלום"]
    n = [len(v.replace(" ", "")) for v in verses]
    assert n == [15, 20, 25] == [gematria(x) for x in ("יה", "היה", "יהי")] and [len(v.split()) for v in verses] == [3, 5, 7]
    f = Fig(lang, 600, 196)
    for i, (v, k, sign) in enumerate(zip(verses, n, ('י"ה', 'הי"ה', 'יה"י'))):
        y = 6 + i * 62
        width = 50 + 380 * k / 25
        f.rect(592 - width, y, width, 50, fill=PALE, stroke=INK, sw=0.8, rx=5)
        f.letters(592 - width / 2, y + 34, v, 25)
        f.label(82, y + 24, f.L(f"{k} אותיות", f"{k} letters"), 17, weight="bold")
        f.label(82, y + 43, f.L(f"{sign} · {len(v.split())} תיבות", f"{sign} · {len(v.split())} words"), 14.5, fill=MID)
    return f.svg()


def ana(lang: str) -> str:
    """The Name of 42 as חיי העולם הבא prints it (Gross p. יא): seven rows of six words; the first letters are
    the Name."""
    rows = registry("chayei-haolam-haba-42")["rows"]
    assert ["".join(w[0] for w in r).translate(FIN) for r in rows] == [w.translate(FIN) for w in NAME42]
    f = Fig(lang, 600, 7 * 34 + 6)
    for i, r in enumerate(rows):
        y = 3 + i * 34
        f.rect(4, y, 592, 31, fill=PALE if i % 2 == 0 else "white", stroke="none", sw=0)
        f.letters(585, y + 23, NAME42[i], 22, anchor="start")
        for j, w in enumerate(r):
            f.headed(470 - j * 77, y + 23, w, 25, 17, anchor="start")
    return f.svg()


def hands(lang: str) -> str:
    """The Torah's first 42 letters and the 42 of its last verse, each three hands of fourteen
    (פרדס רימונים 21.12.5-6)."""
    end = "ולכל היד החזקה ולכל המורא הגדול אשר עשה משה לעיני כל".replace(" ", "")
    assert len(end) == len(VERSE42) == 42 == 3 * gematria("יד")
    f = Fig(lang, 600, 304)
    cw = 33
    for t, (word, title) in enumerate(((VERSE42, f.L("ראש התורה", "the beginning of the Torah")), (end, f.L("סוף התורה", "the end of the Torah")))):
        y0 = 6 + t * 154
        f.label(596, y0 + 14, title, 18, weight="bold", anchor="start" if lang == "he" else "end")
        for r, name in enumerate(("יד הגדולה", "יד רמה", "יד החזקה")):
            y = y0 + 24 + r * 38
            for k in range(14):
                x = 596 - (k + 1) * cw
                f.rect(x, y, cw, 33, fill=PALE if r % 2 == 0 else "white", stroke=MARK, sw=0.6)
                f.letters(x + cw / 2, y + 24, word[r * 14 + k], 21, weight="normal")
            en = (("the right hand", "the raised hand", "the strong hand"), ("the first hand", "the second hand", "the third hand"))[t][r]
            f.label(64, y + 22, f.L(name if t == 0 else ("יד אחת", "יד שנייה", "יד שלישית")[r], en), 16)
    return f.svg()


def verses3(lang: str) -> str:
    """The three verses, 72 letters each, with the way each is read and the measure פרדס רימונים gives it (21.5.4)."""
    from collections import OrderedDict
    v = OrderedDict([
        ("ויסע", "ויסע מלאך האלהים ההלך לפני מחנה ישראל וילך מאחריהם ויסע עמוד הענן מפניהם ויעמד מאחריהם"),
        ("ויבא", "ויבא בין מחנה מצרים ובין מחנה ישראל ויהי הענן והחשך ויאר את הלילה ולא קרב זה אל זה כל הלילה"),
        ("ויט", "ויט משה את ידו על הים ויולך יהוה את הים ברוח קדים עזה כל הלילה וישם את הים לחרבה ויבקעו המים")])
    strings = [t.replace(" ", "") for t in v.values()]
    assert [len(t) for t in strings] == [72] * 3
    a, b, c = strings
    assert ["".join(x).translate(FIN) for x in zip(a, b[::-1], c)] == [x.translate(FIN) for x in the72()]
    f = Fig(lang, 600, 3 * 82 + 4)
    for i, ((name, t), meas, way) in enumerate(zip(v.items(), ("חסד", "גבורה", "תפארת"), ("ביושר", "להפך", "ביושר"))):
        y = 4 + i * 82
        f.rect(4, y, 592, 74, fill=PALE if i == 1 else "white", stroke=MARK, sw=0.8, rx=5)
        ws, half = t.split(), 0
        while sum(map(len, ws[:half])) < 36:
            half += 1
        f.letters(586, y + 25, " ".join(ws[:half]), 17.5, weight="normal", anchor="start")
        f.letters(586, y + 49, " ".join(ws[half:]), 17.5, weight="normal", anchor="start")
        x0, x1 = (586, 150) if way == "ביושר" else (150, 586)
        f.line(x0, y + 62, x1, y + 62, sw=1.5, arrow=True)
        if lang == "he":
            f.letters(74, y + 35, meas, 24)
            f.label(74, y + 58, way, 15.5, fill=MID)
        else:
            f.label(74, y + 34, {"חסד": "Kindness", "גבורה": "Might", "תפארת": "Beauty"}[meas], 21, weight="bold")
            f.label(74, y + 57, "forward" if way == "ביושר" else "reversed", 15.5, fill=MID)
    return f.svg()


def stones(lang: str) -> str:
    """The 72 in their order, six to a set, twelve sets: the sets of the recitation (1.169), and the count of
    the Bahir, six on each of the twelve stones (פרדס רימונים 21.6.1)."""
    N = the72()
    assert len(N) == 12 * 6 and sum(map(len, N)) == 216
    f = Fig(lang, 600, 404)
    bw, bh = 194, 96
    for i in range(12):
        x, y = 600 - 2 - (i % 3 + 1) * bw - (i % 3) * 6, 2 + (i // 3) * (bh + 5)
        f.rect(x, y, bw, bh, fill=PALE if (i // 3 + i % 3) % 2 == 0 else "white", stroke=INK, sw=0.8, rx=7)
        for k, n in enumerate(N[6 * i:6 * i + 6]):
            f.letters(x + bw - 36 - (k % 3) * 61, y + 41 + (k // 3) * 37, n, 25, weight="normal")
    return f.svg()


def triangle(lang: str) -> str:
    """The Name written out letter after letter: י, יה, יהו, יהוה = 10 + 15 + 21 + 26 = 72 (1.165)."""
    steps = ["י", "יה", "יהו", "יהוה"]
    v = [gematria(x) for x in steps]
    assert v == [10, 15, 21, 26] and sum(v) == 72 == gematria("חסד")
    f = Fig(lang, 600, 218)
    for i, (w, k) in enumerate(zip(steps, v)):
        y = 4 + i * 42
        for j, ch in enumerate(w):
            x = 520 - (j + 1) * 58
            f.rect(x, y, 54, 38, fill=PALE if j == i else "white", stroke=INK, sw=0.9, rx=4)
            f.letters(x + 27, y + 29, ch, 27)
        f.label(170, y + 28, str(k), 24, weight="bold", eq=True)
    f.line(120, 176, 220, 176, sw=1.4)
    f.label(170, 207, "72", 31, weight="bold", eq=True)
    f.letters(404, 206, "ע\"ב", 30)
    return f.svg()


FIGURES = {"rings": rings, "chain": chain, "twelve": twelve, "name42": name42, "weave": weave, "table72": table72,
           "corners": corners, "symmetry": symmetry, "pairs": pairs, "house": house, "anagram": anagram,
           "avot": avot, "fan": fan, "ladder": ladder, "squares": squares, "head": head, "voweled": voweled,
           "limbs": limbs, "seals": seals, "mimino": mimino, "ring12": ring12, "seasons": seasons,
           "cube": cube, "blessing": blessing, "ana": ana, "hands": hands, "verses3": verses3, "stones": stones,
           "triangle": triangle, "headbig": headbig}


def figure(name: str, lang: str, **args) -> str:
    return FIGURES[name](lang, **args)


def main(argv: list[str]) -> int:
    lang = "en" if "--lang" in argv and argv[argv.index("--lang") + 1] == "en" else "he"
    names = [a for a in argv if not a.startswith("--") and a not in ("he", "en")] or [n for n in FIGURES if n not in ("anagram", "fan")]
    out = ROOT / "output" / "kitzur" / "fig" / lang
    out.mkdir(parents=True, exist_ok=True)
    for n in names:
        (out / f"{n}.svg").write_text(figure(n, lang), encoding="utf-8")
        print(out / f"{n}.svg")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
