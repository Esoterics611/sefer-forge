"""The figures of part I, secret 11 (nefesh 13): the twelve turnings of the Name (13.2) and half the Name that holds the whole (13.4)."""
import math
from itertools import permutations

from nefesh_fig import INK, PALE, RULE, VAL, Fig


def n13_shneim_asar(L):
    turns = sorted(set("".join(p) for p in permutations("יהוה")), key=lambda w: ("יהו".index(w[0]), w))
    num = lambda s: sum(VAL.get(c, 0) for c in s)      # noqa: E731
    assert len(turns) == 12 and all(num(w) == 26 for w in turns)
    assert num("אינו גוף") == num("ולא כח בגוף") == 6 * 26
    f = Fig(640, 330, L)
    cx, cy, r = 320, 165, 118
    f.circle(cx, cy, r + 34)
    f.line(cx, cy - r - 34, cx, cy + r + 34, w=1.4)
    for i, w in enumerate(turns):
        a = math.radians(15 + 30 * i)                  # six on the side the reading begins at, six on the other
        f.text(cx - r * math.sin(a), cy - r * math.cos(a) + 7, w, 20, bold=True)
    f.circle(cx, cy, 58, "312", 26, sub="12 × 26", subsize=17, pale=True)
    for x, he, en in ((78, "אינו גוף", "not a body"), (562, "ולא כח בגוף", "nor a power in a body")):
        f.text(x, 150, he, 19, bold=True)
        if L == "en":
            f.text(x, 174, en, 15, soft=True)
        f.text(x, 200 if L == "en" else 178, "6 × 26 = 156", 16)
    return f


def n13_chatzi(L):
    f = Fig(560, 292, L)
    top = f.letters(280, 62, "יוד הא", size=40, numbers=True, step=62)
    at = len(f.out)
    low = f.letters(280, 206, "יהוה", size=40, pale=True, numbers=False, step=74)
    goes = {0: 0, 1: 2, 2: 3, 3: 1, 4: 3}              # yod to yod, vav to vav, he to the first he, dalet and alef to the last
    for a, b in goes.items():
        joined = b == 3
        assert joined or top[a][0] == low[b][0]
        f.out.insert(at, f'<line x1="{top[a][1]:.1f}" y1="84" x2="{low[b][1]:.1f}" y2="185" stroke="{INK if joined else RULE}" stroke-width="{2 if joined else 1.2}"/>')
    assert VAL["ד"] + VAL["א"] == VAL["ה"]
    f.text(280, 256, ("ד' וא' הן ה'", "ד and א are ה"), 17, bold=True)
    f.text(280, 280, "4 + 1 = 5", 16)
    return f
