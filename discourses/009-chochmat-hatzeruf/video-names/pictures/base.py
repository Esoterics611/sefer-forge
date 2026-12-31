"""The letters of the Names, for the pictures of The Explicit Name: every name and verse computed here once and asserted, over the letter engine of discourse 012 (video-part-2/pictures/kit.py)."""
import sys
from itertools import permutations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "discourses/012-chayei-hanefesh/video-part-2/pictures"))
from kit import *  # noqa: E402,F401,F403
from kit import Kit, C, W, GOLD, WHITE, IVORY, ASH, BLUE, GREEN, FIRE, FADE, YX, PLAIN, VAL, ease, mix, soft, noise, num, same, pair, flames, np  # noqa: E402,F401

NAME = "יהוה"
RED = (226, 120, 92)
TWELVE = "יהוה הוהי והיה היהו יההו הויה וההי היוה יוהה ההיו ויהה ההוי".split()       # as they stand round the cover (Gross p. יא, column by column)
assert sorted(TWELVE) == sorted({"".join(p) for p in permutations(NAME)}) and "".join(w[0] for w in TWELVE) == NAME * 3
VERSE = "בראשיתבראאלהימאתהשמימואתהארצוהארצהיתהתהווב"
N42 = "אבגיתצקרעשטננגדיכשבטרצתגחקבטנעיגלפזקשקוצית"
assert len(VERSE) == len(N42) == 42
V1 = "ויסע מלאך האלהים ההלך לפני מחנה ישראל וילך מאחריהם ויסע עמוד הענן מפניהם ויעמד מאחריהם"
V2 = "ויבא בין מחנה מצרים ובין מחנה ישראל ויהי הענן והחשך ויאר את הלילה ולא קרב זה אל זה כל הלילה"
V3 = "ויט משה את ידו על הים ויולך יהוה את הים ברוח קדים עזה כל הלילה וישם את הים לחרבה ויבקעו המים"
A1, A2, A3 = (v.replace(" ", "").translate(PLAIN) for v in (V1, V2, V3))
assert len(A1) == len(A2) == len(A3) == 72
N72 = ["".join(x) for x in zip(A1, A2[::-1], A3)]
assert N72[0] == "והו" and N72[1] == "ילי" and N72[71] == "מומ" and sum(map(len, N72)) == 216
FIN = dict(zip("כמנפצ", "ךםןףץ"))


def fin(w):
    """The last letter as it is written at the end of a word."""
    return w[:-1] + FIN.get(w[-1], w[-1])


def round_(n, rx, ry, cx=C, cy=430, a0=0.0):
    """n places at equal steps along an ellipse, from the top and to the left."""
    th = np.linspace(0, 2 * np.pi, 4001)
    x, y = -rx * np.sin(th), -ry * np.cos(th)
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))])
    q = np.interp(((np.arange(n) / n + a0) % 1) * s[-1], s, th)
    return [(cx - rx * np.sin(v), cy - ry * np.cos(v)) for v in q]


class Names(Kit):
    def small(self, cv, w, cx, y, S, al, col=GOLD, glow=0.0):
        """A word drawn at once, for the many small ones."""
        if al > .004:
            f = self.font(S)
            x = self.row(w, cx, S)
            for c, xx in zip(w, x):
                if glow > 0:
                    cv.drawString(c, float(xx) - f.measureText(c) / 2, float(y), f, self.paint(col, al * glow, 9))
                cv.drawString(c, float(xx) - f.measureText(c) / 2, float(y), f, self.paint(col, al))
