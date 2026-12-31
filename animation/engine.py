"""The engine of the moving pictures: light on dark ground, Hebrew letters one by one, and what makes them move. Everything drawn for a narration stands on it (animation/README.md).

A picture is a module with a class Picture(film, said, length) and draw(canvas, t), t in seconds from its beginning. It lives above y = 850; the words of the narration stand below.
    class Mine(Engine):
        def setup(self): self.go = self.t("the words that are said") - .3
        def draw(self, cv, t):
            a = self.whole(t)                       # in at the beginning, out at the end
            self.glow(t, a, (self.pool, .6))        # the ground, always first
            self.word(cv, "אור", C, 430, 300, a)
Letters always run from right to left. Nothing is drawn that does not hold: a sum, an anagram, a verse is asserted. No picture may form a cross."""
from pathlib import Path

import numpy as np
from PIL import Image

FONTS = Path(__file__).resolve().parents[1] / "templates/fonts"

W, H = 1920, 1080
GROUND = np.array([20, 23, 26], np.float32)          # as the film keeps it: blue, green, red
GOLD, IVORY = (230, 198, 134), (228, 221, 207)


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def noise(h, w, cells, seed, octaves=5, stretch=1.0, fall=.5):
    """Clouds of soft noise, 0 to 1, `cells` across; the same for the same seed."""
    r = np.random.default_rng(seed)
    out, amp, tot = np.zeros((h, w), np.float32), 1.0, 0.0
    for o in range(octaves):
        cx = max(2, int(cells * 2 ** o)) + 3
        cy = max(2, int(cells * stretch * 2 ** o * h / w)) + 3
        if cx > w or cy > h * 2:
            break
        g = Image.fromarray(r.random((cy, cx), np.float32))
        out += amp * np.asarray(g.resize((w, h), Image.BICUBIC), np.float32)
        tot += amp
        amp *= fall
    return out / tot


def line(n, cells, seed, octaves=6, fall=.5):
    return noise(40, n, cells, seed, octaves, 0, fall)[20]


_grain = np.random.default_rng(1).random((H + 64, W + 64, 1), np.float32)


def lay(film, img, top=0, n=0):
    """Puts a picture (rows × width × 3, blue green red, 0-255 floats) on the film's ground; a grain finer than one step of brightness keeps soft light from breaking into rings."""
    h = img.shape[0]
    a, b = (n * 37) % 64, (n * 23) % 64
    film.buf[top:top + h, :, :3] = np.clip(img + _grain[a:a + h, b:b + W], 0, 255).astype(np.uint8)
    film.buf[top:top + h, :, 3] = 255


FIRE, ASH, WHITE = (240, 150, 70), (128, 118, 102), (252, 246, 232)
WARM = np.array([9, 19, 30], np.float32)            # soft light, blue green red
YX = np.mgrid[0:880, 0:W].astype(np.float32)
FADE = ease((880 - YX[0]) / 280)


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * float(k) for i in range(3))


def soft(cx, cy, rx, ry, p=1.7):
    """A pool of light about a point."""
    return np.exp(-np.hypot((YX[1] - cx) / rx, (YX[0] - cy) / ry) ** p) * FADE


class Base:
    """Fonts, paint, letters, light."""
    def __init__(self, film, said, length):
        self.film, self.length, self.at, self.sk = film, length, said.at, film.skia
        self._f, self._tf = {}, {}
        self.setup()

    def font(self, size, latin=False):
        k = (round(float(size), 1), latin)
        if k not in self._f:
            if latin not in self._tf:
                self._tf[latin] = self.sk.Typeface.MakeFromFile(str(FONTS / ("EBGaramond-Regular.ttf" if latin else "FrankRuhlLibre-Regular.ttf")))
            self._f[k] = self.sk.Font(self._tf[latin], k[0])
        return self._f[k]

    def whole(self, t, a=1.0, z=1.3):
        """In at the beginning, out at the end."""
        return float(ease(t / a) * ease((self.length - t) / z))

    def light(self, img, t):
        lay(self.film, GROUND + img, 0, int(t * 30))

    def paint(self, c, al, blur=0, stroke=0):
        sk = self.sk
        p = sk.Paint(AntiAlias=True, Color=sk.Color(*[int(max(0, min(255, v))) for v in c], int(max(0, min(255, 255 * float(al))))))
        if blur:
            p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, blur))
        if stroke:
            p.setStyle(sk.Paint.kStroke_Style)
            p.setStrokeWidth(stroke)
            p.setStrokeCap(sk.Paint.kRound_Cap)
        return p

    def row(self, text, cx, size, space=1.0, gap=0):
        """The middle of each letter, the word set from right to left about cx."""
        f = self.font(size)
        w = [f.measureText(c) * (space if c == " " else 1) + gap for c in text]
        x, out = cx + sum(w) / 2, []
        for k in w:
            out.append(x - k / 2)
            x -= k
        return out

    def ch(self, cv, c, x, y, size, al, col=GOLD, glow=.3, blur=16):
        if al <= .004 or c == " ":
            return
        f = self.font(size)
        x0 = float(x) - f.measureText(c) / 2
        if glow > 0:
            cv.drawString(c, x0, float(y), f, self.paint(col, al * glow, blur))
        cv.drawString(c, x0, float(y), f, self.paint(col, al))

    def word(self, cv, text, cx, y, size, al, col=GOLD, glow=.3):
        for c, x in zip(text, self.row(text, cx, size)):
            self.ch(cv, c, x, y, size, al, col, glow)

    def en(self, cv, s, cx, y, size, al, col=IVORY):
        if al > .004:
            f = self.font(size, True)
            cv.drawString(s, float(cx) - f.measureText(s) / 2, float(y), f, self.paint(col, al))

    def orb(self, cv, x, y, r, al, col=GOLD, halo=3.0):
        if al > .004:
            cv.drawCircle(float(x), float(y), float(r * halo), self.paint(col, al * .22, max(1, r * halo * .5)))
            cv.drawCircle(float(x), float(y), float(r * 1.5), self.paint(col, al * .45, max(.5, r * .6)))
            cv.drawCircle(float(x), float(y), float(r), self.paint(mix(col, WHITE, .5), al))


BLUE, GREEN, RED = (150, 184, 208), (122, 158, 92), (226, 120, 92)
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


class Kit(Base):
    """Letters at work: turning, weighing, fire."""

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


def rolled(n, off, h=880):
    """h rows of a tall field of noise, moved by `off` rows and turned back at its ends, so that no seam is ever seen."""
    m = len(n)
    return n[np.abs((np.arange(h) + int(off)) % (2 * m - 2) - (m - 1))]


def flames(n1, n2, t, tall, h=880):
    """Fire along the foot of the picture, `tall` rows high at the most."""
    y = np.arange(h)
    r = lambda v: np.abs((y + int(t * v)) % 3518 - 1759)                       # noqa: E731
    n = n1[r(250)] * .62 + n2[r(410)] * .38
    u = np.clip((h - y) / max(1.0, tall), 0, 3)[:, None]
    f = ease((n - .16 - .52 * u ** .8) * 2.6) * FADE ** .35
    return np.stack([f ** 4 * 95, f ** 2.1 * 165, f ** 1.1 * 215], -1)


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


class Engine(Kit):
    """What a new picture stands on."""

    def small(self, cv, w, cx, y, S, al, col=GOLD, glow=0.0):
        """A word drawn at once, for the many small ones."""
        if al > .004:
            f = self.font(S)
            x = self.row(w, cx, S)
            for c, xx in zip(w, x):
                if glow > 0:
                    cv.drawString(c, float(xx) - f.measureText(c) / 2, float(y), f, self.paint(col, al * glow, 9))
                cv.drawString(c, float(xx) - f.measureText(c) / 2, float(y), f, self.paint(col, al))

    def mark(self, cv, kind, x, y, S, al, col=WHITE):
        """About a letter standing on the line y; S its size."""
        k = S / 300
        if al <= .004:
            return
        d = lambda px, py, r=13: (cv.drawCircle(float(px), float(py), float(r * k * 2.2), self.paint(col, al * .3, 10 * k)), cv.drawCircle(float(px), float(py), float(r * k), self.paint(col, al)))      # noqa: E731
        if kind == "holam":
            d(x - 58 * k, y - 232 * k)
        elif kind == "hirik":
            d(x, y + 62 * k)
        elif kind == "tzere":
            d(x - 32 * k, y + 62 * k)
            d(x + 32 * k, y + 62 * k)
        elif kind == "kamatz":
            self.line(cv, x - 42 * k, y + 56 * k, x + 42 * k, y + 56 * k, al, 15 * k, col)
            self.line(cv, x, y + 60 * k, x, y + 84 * k, al, 13 * k, col)
        elif kind == "segol":
            d(x - 30 * k, y + 56 * k, 12)
            d(x + 30 * k, y + 56 * k, 12)
            d(x, y + 88 * k, 12)
        elif kind == "patah":
            self.line(cv, x - 42 * k, y + 60 * k, x + 42 * k, y + 60 * k, al, 15 * k, col)
        elif kind == "shuruk":
            for i in (-1, 0, 1):
                d(x - 34 * k * i, y + (66 + 20 * -i) * k, 11)
