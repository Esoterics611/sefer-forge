"""The letters at work: what the pictures of part two share, over those of Prophecy (../../video-prophecy/pictures/lib.py). A word turned into another, letter by letter; words weighed one against another;
a letter written out by its name. Nothing is drawn that does not hold: every turning and every sum is asserted."""
import importlib.util
import sys
from pathlib import Path

import numpy as np

_p = Path(__file__).resolve().parents[2] / "video-prophecy/pictures/lib.py"
_s = importlib.util.spec_from_file_location("prophecy_lib", _p)
_m = importlib.util.module_from_spec(_s)
sys.modules["prophecy_lib"] = _m
_s.loader.exec_module(_m)
W, H, GOLD, IVORY, FIRE, ASH, WHITE, WARM, FADE = _m.W, _m.H, _m.GOLD, _m.IVORY, _m.FIRE, _m.ASH, _m.WHITE, _m.WARM, _m.FADE
ease, noise, mix, soft, YX = _m.ease, _m.noise, _m.mix, _m.soft, _m._yx
BLUE, GREEN = (150, 184, 208), (122, 158, 92)
C = W / 2
PLAIN = str.maketrans("ךםןףץ", "כמנפצ")
VAL = dict(zip("אבגדהוזחטיכלמנסעפצקרשת", (*range(1, 11), *range(20, 100, 10), *range(100, 500, 100))))


def num(s):
    return sum(VAL.get(c, 0) for c in s.translate(PLAIN))


def same(a, b):
    f = lambda s: sorted(s.replace(" ", "").translate(PLAIN))                 # noqa: E731
    return f(a) == f(b)


def pair(a, b):
    """Each letter of a and its place in b: the same letters, in another order."""
    assert same(a, b), (a, b)
    left, out = [j for j, c in enumerate(b) if c != " "], {}
    for i, c in enumerate(a):
        if c == " ":
            continue
        js = [j for j in left if b[j].translate(PLAIN) == c.translate(PLAIN)]
        j = min(js, key=lambda q: abs(q - i))
        out[i] = j
        left.remove(j)
    return out


class Kit(_m.Base):
    def t(self, phrase, d=0.0, n=1, end=False, back=None):
        """When these words are said, moved by d; `back`: used if they are not said."""
        try:
            return self.at(phrase, n, end) + d
        except ValueError:
            if back is None:
                raise
            return back

    def glow(self, t, a, *pools):
        """The ground, with pools of warm light: (array, strength)."""
        img = 0
        for g, s in pools:
            img = img + g[:, :, None] * WARM * float(s) * a
        self.light(img if not isinstance(img, int) else np.zeros((880, W, 3), np.float32), t)

    def turn(self, cv, a, b, k, y, S, al, goes=None, col=GOLD, lift=1.0, y2=None, stagger=.05, cx=C, cx2=None):
        """Word a becomes word b as k goes from 0 to 1."""
        goes = goes or pair(a, b)
        xa, xb = self.row(a, cx, S), self.row(b, cx2 if cx2 is not None else cx, S)
        n = len(goes)
        for m, (i, j) in enumerate(sorted(goes.items(), key=lambda q: q[1])):
            q = float(ease((k * (1 + stagger * n) - stagger * m)))
            x = xa[i] + (xb[j] - xa[i]) * q
            far = abs(xb[j] - xa[i])
            h = np.sin(np.pi * q) * (40 + .34 * far) * lift * (1 if m % 2 else -1) if far > 2 else 0
            yy = y + ((y2 if y2 is not None else y) - y) * q + h
            hot = np.sin(np.pi * q) * .6
            if a[i] == b[j]:
                self.ch(cv, a[i], x, yy, S, al, mix(col, WHITE, hot))
            else:
                s = ease((q - .35) / .3)
                self.ch(cv, a[i], x, yy, S, al * (1 - s), mix(col, WHITE, hot))
                self.ch(cv, b[j], x, yy, S, al * s, mix(col, WHITE, hot))

    def weigh(self, cv, word, cx, y, S, al, t, t0, eng=None, side=-1, col=GOLD, per=.10, total=True, gap=0, small=40):
        """A word, its numbers coming in under it one after another, and what they come to beside it."""
        xs, i = self.row(word, cx, S, gap=gap), 0
        for c, x in zip(word, xs):
            self.ch(cv, c, x, y, S, al, col)
            if c != " ":
                self.en(cv, str(VAL[c.translate(PLAIN)]), x, y + .30 * S + 18, small, al * .75 * ease((t - t0 - i * per) / .3))
                i += 1
        if total:
            w = abs(xs[0] - xs[-1]) / 2 + .5 * S
            q = al * ease((t - t0 - i * per - .2) / .5)
            self.en(cv, str(num(word)), cx + side * (w + 105), y - .10 * S, 84, q, GOLD)
            if eng:
                self.en(cv, eng, cx - side * (w + 40 + self.font(56, True).measureText(eng) / 2), y - .12 * S, 56, al)

    def label(self, cv, s, x, y, size, al):
        self.en(cv, s, x, y, size, al)

    def line(self, cv, x0, y0, x1, y1, al, w=3, col=ASH):
        cv.drawLine(float(x0), float(y0), float(x1), float(y1), self.paint(col, al, 0, w))

    def ring(self, cv, x, y, rx, ry, al, w=3, col=ASH, blur=0):
        cv.drawOval(self.sk.Rect.MakeLTRB(float(x - rx), float(y - ry), float(x + rx), float(y + ry)), self.paint(col, al, blur, w))


def flames(n1, n2, t, tall, h=880):
    """Fire along the foot of the picture, `tall` rows high at the most."""
    y = np.arange(h)
    r = lambda v: np.abs((y + int(t * v)) % 3518 - 1759)                       # noqa: E731
    n = n1[r(250)] * .62 + n2[r(410)] * .38
    u = np.clip((h - y) / max(1.0, tall), 0, 3)[:, None]
    f = ease((n - .16 - .52 * u ** .8) * 2.6) * FADE ** .35
    return np.stack([f ** 4 * 95, f ** 2.1 * 165, f ** 1.1 * 215], -1)
