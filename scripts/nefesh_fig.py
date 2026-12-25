"""Drawing the figures of חיי הנפש (discourse 012) in both editions from one description: the Hebrew one right to left, the English
one left to right. Black, white and one grey; the letters of the volume; every text is measured, and one that does not fit its place
stops the drawing.

A chapter's figures are functions in discourses/012-chayei-hanefesh/figures/fNN.py (NN = the chapter):

    from nefesh_fig import Fig
    def shalosh_hasagot(L):                 # → he/figures/shalosh_hasagot.svg and en/figures/shalosh_hasagot.svg
        f = Fig(620, 240, L)                # width, height; L is "he" or "en"
        f.box(20, 30, 170, 70, ("הרגש", "Sense"), sub=("מה שהעין רואה", "what the eye sees"), pale=True)
        f.arrow(190, 65, 240, 65)
        return f

x is measured from where the reading begins: the right edge in Hebrew, the left in English; so one description serves both.
A text is a pair (Hebrew, English), or one string that is the same in both (letters, numbers).

    python scripts/nefesh_fig.py [NN ...] [--png <folder>]      # draws the figures of these chapters (all, without a number);
                                                                # --png also makes pictures of them to look at

box(x, y, w, h, text, size=17, bold=True, sub=None, pale=False, round=6)   a frame with a text centred in it, `sub` smaller under it
text(x, y, text, size=15, bold=False, anchor="middle", soft=False, width=None)   a line of text (wrapped to `width`); anchor start|middle|end
circle(cx, cy, r, text=None, ...)      line(x1, y1, x2, y2, dash=False, w=1.2)      arrow(x1, y1, x2, y2, dash=False)
letters(x, y, "צלם", size=36)          a row of letters in squares, right to left in both editions; returns their centres
turn(a, b, total, ga, gb)              a whole figure: the letters of a moved to b, a line for each (their letters and number checked)
"""
import importlib.util
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

from PIL import ImageFont

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / "discourses" / "012-chayei-hanefesh"
FONTS = ROOT / "templates" / "fonts"
INK, SOFT, RULE, PALE = "#111", "#444", "#777", "#e8e8e8"
VAL = dict(zip("אבגדהוזחטיכלמנסעפצקרשתךםןףץ", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400,
                                               20, 40, 50, 80, 90]))
PLAIN = str.maketrans("ךםןףץ", "כמנפצ")
LEAST = 11.5                              # no letter smaller than this in a figure 620 wide


@lru_cache(None)
def _font(name: str, size: int):
    return ImageFont.truetype(str(FONTS / name), size)


def width(s: str, size: float, bold: bool = False) -> float:
    he = bool(re.search("[א-ת]", s))
    f = _font(("FrankRuhlLibre-Bold.ttf" if bold else "FrankRuhlLibre-Regular.ttf") if he else
              ("EBGaramond-SemiBold.ttf" if bold else "EBGaramond-Regular.ttf"), 100)
    return f.getlength(s) * size / 100


class Fig:
    def __init__(self, w: int, h: int, lang: str):
        self.w, self.h, self.lang, self.out = w, h, lang, []

    def s(self, t) -> str:
        return t if isinstance(t, str) else t[0 if self.lang == "he" else 1]

    def x(self, x: float, w: float = 0) -> float:
        return self.w - x - w if self.lang == "he" else x

    def _t(self, x, y, s, size, bold, anchor, fill):
        """x is a place on the page (already turned)."""
        if size * 620 / self.w < LEAST:
            raise ValueError(f"“{s}”: letters of {size} in a figure {self.w} wide are too small to read")
        he = bool(re.search("[א-ת]", s))
        if self.lang == "he" or he:
            anchor = {"start": "start", "end": "end"}.get(anchor, anchor)
        n = width(s, size, bold)
        left = x - n / 2 if anchor == "middle" else (x - n if (anchor == "start") == (self.lang == "he") else x)
        if left < -1 or left + n > self.w + 1:
            raise ValueError(f"“{s}” runs out of the figure ({left:.0f} to {left + n:.0f} of {self.w})")
        # placed by its left edge, whatever its direction: the same in every browser
        esc = s.replace("&", "&amp;").replace("<", "&lt;")
        self.out.append(f'<text x="{left + n / 2:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="middle"{" direction=" + chr(34) + "rtl" + chr(34) if he and (self.lang == "he" or not re.search("[A-Za-z]", s)) else ""}'
                        f' fill="{fill}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{esc}</text>')

    def wrap(self, s: str, size: float, bold: bool, wide: float) -> list[str]:
        rows = []
        for part in s.split("\n"):
            row = ""
            for word in part.split():
                if width(word, size, bold) > wide:
                    raise ValueError(f"“{word}” is wider than its place ({wide:.0f}) at size {size}")
                if row and width(f"{row} {word}", size, bold) > wide:
                    rows.append(row)
                    row = word
                else:
                    row = f"{row} {word}".strip()
            rows.append(row)
        return rows

    def text(self, x, y, t, size=15, bold=False, anchor="middle", soft=False, width=None):
        s = self.s(t)
        for i, row in enumerate(self.wrap(s, size, bold, width) if width else s.split("\n")):
            self._t(self.x(x), y + i * size * 1.25, row, size, bold, anchor, SOFT if soft else INK)
        return self

    def box(self, x, y, w, h, t=None, size=17, bold=True, sub=None, subsize=13.5, pale=False, round=6, heavy=False):
        X = self.x(x, w)
        self.out.append(f'<rect x="{X:.1f}" y="{y}" width="{w}" height="{h}" rx="{round}" fill="{PALE if pale else "white"}" stroke="{INK}" '
                        f'stroke-width="{1.8 if heavy else 0.9}"/>')
        rows = [(r, size, bold, INK) for r in self.wrap(self.s(t), size, bold, w - 12)] if t else []
        rows += [(r, subsize, False, SOFT) for r in self.wrap(self.s(sub), subsize, False, w - 12)] if sub else []
        tall = sum(r[1] * 1.25 for r in rows)
        if tall > h - 4:
            raise ValueError(f"“{self.s(t or sub)}” is taller ({tall:.0f}) than its box ({h})")
        top = y + (h - tall) / 2
        for r, z, b, fill in rows:
            self._t(X + w / 2, top + z * 0.97, r, z, b, "middle", fill)
            top += z * 1.25
        return self

    def circle(self, cx, cy, r, t=None, size=17, bold=True, sub=None, subsize=13.5, pale=False, heavy=False, fill=None):
        self.out.append(f'<circle cx="{self.x(cx):.1f}" cy="{cy}" r="{r}" fill="{fill or (PALE if pale else "white")}" stroke="{INK}" stroke-width="{1.8 if heavy else 0.9}"/>')
        rows = [(z, size, bold, INK) for z in self.wrap(self.s(t), size, bold, r * 1.75)] if t else []
        rows += [(z, subsize, False, SOFT) for z in self.wrap(self.s(sub), subsize, False, r * 1.75)] if sub else []
        tall = sum(q[1] * 1.25 for q in rows)
        if rows and tall > r * 1.8:
            raise ValueError(f"“{self.s(t or sub)}” does not fit its circle")
        top = cy - tall / 2
        for s, z, b, f in rows:
            self._t(self.x(cx), top + z * 0.97, s, z, b, "middle", f)
            top += z * 1.25
        return self

    def line(self, x1, y1, x2, y2, dash=False, w=1.2):
        self.out.append(f'<line x1="{self.x(x1):.1f}" y1="{y1}" x2="{self.x(x2):.1f}" y2="{y2}" stroke="{RULE}" stroke-width="{w}"'
                        f'{" stroke-dasharray=" + chr(34) + "4 4" + chr(34) if dash else ""}/>')
        return self

    def arrow(self, x1, y1, x2, y2, dash=False, w=1.4):
        import math
        a, b = self.x(x1), self.x(x2)
        n = math.hypot(b - a, y2 - y1) or 1
        ux, uy = (b - a) / n, (y2 - y1) / n
        tx, ty = b - ux * 9, y2 - uy * 9
        self.out.append(f'<line x1="{a:.1f}" y1="{y1:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{INK}" stroke-width="{w}"'
                        f'{" stroke-dasharray=" + chr(34) + "4 4" + chr(34) if dash else ""}/>')
        self.out.append(f'<path d="M {b:.1f} {y2:.1f} L {tx - uy * 4.5:.1f} {ty + ux * 4.5:.1f} L {tx + uy * 4.5:.1f} {ty - ux * 4.5:.1f} Z" fill="{INK}"/>')
        return self

    def path(self, d: str, w=1.2, fill="none"):
        """A drawn line in the page's own coordinates (not turned)."""
        self.out.append(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}"/>')
        return self

    def letters(self, cx, y, word, size=36, pale=False, numbers=False, step=None):
        """A word's letters in squares centred at cx, always right to left. Returns [(letter, x on the page, y)]."""
        step = step or size + 10
        chars = list(word)
        total = sum(step if c != " " else step * 0.5 for c in chars)
        x, out = self.x(cx) + total / 2, []
        for c in chars:
            if c == " ":
                x -= step * 0.5
                continue
            mid = x - step / 2
            self.out.append(f'<rect x="{mid - size / 2:.1f}" y="{y - size / 2}" width="{size}" height="{size}" fill="{PALE if pale else "white"}" stroke="{INK}" stroke-width="0.9"/>')
            self._t(mid, y + size * 0.22, c, size * 0.62, True, "middle", INK)
            if numbers:
                self._t(mid, y - size * 0.68, str(VAL[c]), max(12, size * 0.34), False, "middle", SOFT)
            out.append((c, mid, y))
            x -= step
        if out and (out[-1][1] - size / 2 < 0 or out[0][1] + size / 2 > self.w):
            raise ValueError(f"the letters of {word} run out of the figure")
        return out

    def svg(self) -> str:
        face = "Frank Ruhl Libre, David Libre, serif" if self.lang == "he" else "EB Garamond, Frank Ruhl Libre, serif"
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'font-family="{face}">\n' + "\n".join(self.out) + "\n</svg>\n")


def turn(L: str, a: str, b: str, total: int, ga=None, gb=None) -> Fig:
    """The letters of a moved to b, a line for each letter; ga, gb: what each says (English edition)."""
    bare = lambda s: sorted(s.replace(" ", "").translate(PLAIN))      # noqa: E731
    assert bare(a) == bare(b), f"{a} / {b}: not the same letters"
    assert sum(VAL.get(c, 0) for c in a) == total, f"{a}: {sum(VAL.get(c, 0) for c in a)}, not {total}"
    n = max(len(a) + a.count(" ") * -0.5, len(b))
    f = Fig(int(max(330, 48 * n + 60)), 250 if L == "he" or not ga else 286, L)
    dy = 0 if L == "he" or not ga else 18
    mid = f.w / 2
    top = f.letters(mid, 52 + dy, a, numbers=True, step=46)
    at = len(f.out)
    low = f.letters(mid, 190 + dy, b, pale=True, step=46)
    used, lines = set(), []
    for c, x, y in top:
        k = next(i for i, (d, _, _) in enumerate(low) if i not in used and d.translate(PLAIN) == c.translate(PLAIN))
        used.add(k)
        lines.append(f'<line x1="{x:.1f}" y1="{y + 18}" x2="{low[k][1]:.1f}" y2="{low[k][2] - 18}" stroke="{RULE}" stroke-width="1.1"/>')
    f.out[at:at] = lines
    f.text(mid, 232 + dy, f"{total}", 15, True)
    if dy:
        f.text(mid, 18, ga, 15, soft=True)
        f.text(mid, 258 + dy, gb, 15, soft=True)
    return f


def main(argv: list[str]) -> int:
    png = Path(argv[argv.index("--png") + 1]) if "--png" in argv else None
    want = {int(a) for i, a in enumerate(argv) if a.isdigit() and (i == 0 or argv[i - 1] != "--png")}
    sys.modules.setdefault("nefesh_fig", sys.modules[__name__])
    made = 0
    for p in sorted((HOME / "figures").glob("f[0-9][0-9].py")):
        if want and int(p.stem[1:]) not in want:
            continue
        spec = importlib.util.spec_from_file_location(p.stem, p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        for name, fn in vars(m).items():
            if callable(fn) and getattr(fn, "__module__", "") == p.stem and not name.startswith("_"):
                for L in ("he", "en"):
                    try:
                        text = fn(L).svg()
                    except (ValueError, AssertionError) as e:
                        print(f"ERROR {p.name} {name} ({L}): {e}")
                        return 1
                    out = HOME / L / "figures" / f"{name}.svg"
                    if not out.exists() or out.read_text(encoding="utf-8") != text:
                        out.write_text(text, encoding="utf-8")
                    made += 1
                    if png:
                        spec2 = importlib.util.spec_from_file_location("bce", ROOT / "scripts" / "build-course-en.py")
                        e = importlib.util.module_from_spec(spec2)
                        spec2.loader.exec_module(e)
                        png.mkdir(parents=True, exist_ok=True)
                        (png / f"{name}-{L}.png").write_bytes(e.raster(out).read_bytes())
    print(f"{made} drawings")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
