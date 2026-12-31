"""Ready parts of a picture, over the engine: give them the words, the places and the moments, and they draw. Each says in a line what it is for; INDEX.md shows where each was used.

    from animation.parts import *            # the engine, the letters and the parts
    class Dust(Sums):                        # a whole picture that is only its data
        ROWS = [("העפר", "the dust", "The dust three hundred"), ("השכל", "the intellect", "The intellect the same")]
"""
from .data import *  # noqa: F401,F403
from .engine import *  # noqa: F401,F403
from .engine import (ASH, C, FADE, FIRE, GOLD, GROUND, IVORY, PLAIN, VAL, W, WHITE, YX, Engine, ease, fin, flames, mix, noise, np, num, pair, rolled, round_, same, soft)  # noqa: F401


# ------------------------------------------------------------------ things of the world

def ground(top=690, seed=3, cells=44, bright=60.0):
    """Earth from `top` down, as rows × columns of brightness; colour it with a triple (blue, green, red) of 0 to 1."""
    n = noise(880, W, cells, seed, 6, 2.0, .6)
    g = np.clip((YX[0] - top) / 14, 0, 1) * np.clip((884 - YX[0]) / 90, 0, 1)
    return ((n - n.mean()) * bright + bright * .28) * g


def spread(img, colour):
    """One layer of brightness in a colour (blue, green, red)."""
    return img[:, :, None] * np.array(colour, np.float32)


class Scene(Engine):
    """What pictures of the world share: stars, small flames, a sun, a beam, sparks along a path, a hand of light, numbers that come together."""

    def stars(self, cv, t, al, n=130, seed=2, low=560):
        r = np.random.default_rng(seed)
        for x, y, s, p in zip(r.uniform(0, W, n), r.uniform(10, low, n), r.uniform(.8, 2.4, n), r.uniform(0, 6, n)):
            cv.drawCircle(float(x), float(y), float(s), self.paint((236, 226, 206), al * (.35 + .3 * np.sin(t * 1.3 + p))))

    def flame(self, cv, x, y, h, t, al, seed=0.0, col=FIRE):
        """A small flame standing on (x, y), h high."""
        if al <= .004:
            return
        s = np.sin(t * 7 + seed * 5) * .10 + np.sin(t * 11.3 + seed) * .06
        w, h = h * .24, h * (1 + .08 * np.sin(t * 9 + seed * 3))
        for k, c, b, q in ((1.0, col, h * .10, .55), (1.0, col, 0, .85), (.58, mix(GOLD, WHITE, .5), 0, .95)):
            p = self.sk.Path()
            p.moveTo(float(x), float(y))
            p.cubicTo(float(x - w * k * 1.5), float(y - h * .18 * k), float(x - w * k), float(y - h * .55 * k), float(x + s * h * k), float(y - h * k))
            p.cubicTo(float(x + w * k), float(y - h * .55 * k), float(x + w * k * 1.5), float(y - h * .18 * k), float(x), float(y))
            cv.drawPath(p, self.paint(c, al * q, b))

    def beam(self, cv, x0, y0, x1, y1, v, al, t, col=GOLD, w=8, n=12, speed=.5):
        """Light going along a line: v of the way is lit, sparks run in it."""
        if v <= 0 or al <= .004:
            return
        self.line(cv, x0, y0, x0 + (x1 - x0) * v, y0 + (y1 - y0) * v, al * .25, w, col)
        for i in range(n):
            k = (t * speed + i / n) % 1
            if k < v:
                cv.drawCircle(float(x0 + (x1 - x0) * k), float(y0 + (y1 - y0) * k), max(2.0, w * .5), self.paint(mix(col, WHITE, .5), al * .9))

    def morph(self, cv, a, b, k, y, S, al, cx=C, cx2=None, y2=None, col=GOLD, hot=WHITE, goes=None):
        """Word a becomes word b, k from 0 to 1: a letter they share goes over to its place; one that only a has is let go; one that only b has comes down bright.
        For words with a letter more or less, a word inside a word, a word that parts. (Exactly the same letters: `turn`.)"""
        cx2 = cx if cx2 is None else cx2
        y2 = y if y2 is None else y2
        if goes is None:                                              # the longest run of shared letters that keeps its order, then what is left by likeness
            pa, pb = a.translate(PLAIN), b.translate(PLAIN)
            L = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
            for i in range(len(a) - 1, -1, -1):
                for j in range(len(b) - 1, -1, -1):
                    L[i][j] = 1 + L[i + 1][j + 1] if pa[i] == pb[j] and pa[i] != " " else max(L[i + 1][j], L[i][j + 1])
            goes, i, j = {}, 0, 0
            while i < len(a) and j < len(b):
                if pa[i] == pb[j] and pa[i] != " ":
                    goes[i], i, j = j, i + 1, j + 1
                elif L[i + 1][j] >= L[i][j + 1]:
                    i += 1
                else:
                    j += 1
            for i in range(len(a)):
                if i not in goes and pa[i] != " ":
                    q = [j for j in range(len(b)) if j not in goes.values() and pb[j] == pa[i]]
                    if q:
                        goes[i] = q[0]
        xa, xb = self.row(a, cx, S), self.row(b, cx2, S)
        e = float(ease(k))
        for i, c in enumerate(a):
            if i in goes:
                j = goes[i]
                far = abs(xb[j] - xa[i])
                yy = y + (y2 - y) * e - (np.sin(np.pi * e) * .12 * far if far > S else 0)
                m = float(ease((k - .4) / .2)) if a[i] != b[j] else 0
                self.ch(cv, c, xa[i] + (xb[j] - xa[i]) * e, yy, S, al * (1 - m), mix(col, hot, .35 * np.sin(np.pi * e)))
                if m:
                    self.ch(cv, b[j], xa[i] + (xb[j] - xa[i]) * e, yy, S, al * m, mix(col, hot, .35 * np.sin(np.pi * e)))
            else:
                self.ch(cv, c, xa[i], y + 60 * ease(k * 1.6), S, al * (1 - ease(k * 1.8)), col)
        for j, c in enumerate(b):
            if j not in goes.values():
                v = float(ease((k - .45) / .5))
                self.ch(cv, c, xb[j], y2 - 90 * (1 - v), S, al * v, hot, .3 + .3 * (1 - v))
        return goes

    def gather(self, cv, n, places, k, al, r=6, col=GOLD, seed=1, wide=900):
        """n small lights come from everywhere to their places."""
        g = np.random.default_rng(seed)
        for i, (x, y) in enumerate(places[:n]):
            th = g.uniform(0, 2 * np.pi)
            q = float(ease(k * 1.6 - .6 * i / n))
            d = wide * (1 - q)
            self.orb(cv, x + d * np.cos(th), y + .5 * d * np.sin(th), r, al * min(1.0, 3 * q), col, 2.6)


def glyphs(eng, word, cx, y, S, n, seed=1):
    """n points inside the letters of a word, for dust, sparks or drops that draw it: an array (n, 2)."""
    buf = np.zeros((900, W, 4), np.uint8)
    sf = eng.sk.Surface(buf, colorType=eng.sk.ColorType.kBGRA_8888_ColorType)
    c, f = sf.getCanvas(), eng.font(S)
    for ch, x in zip(word, eng.row(word, cx, S)):
        if ch != " ":
            c.drawString(ch, float(x) - f.measureText(ch) / 2, float(y), f, eng.sk.Paint(AntiAlias=True, Color=eng.sk.Color(255, 255, 255)))
    sf.flushAndSubmit()
    ys, xs = np.nonzero(buf[:, :, 0] > 120)
    i = np.random.default_rng(seed).integers(0, len(xs), n)
    o = np.argsort(xs[i], kind="stable")
    return np.stack([xs[i][o], ys[i][o]], 1).astype(np.float32)


# ------------------------------------------------------------------ whole pictures that are only their data

class Sums(Scene):
    """Two or three phrases of one number: each is said, its letters are counted, and the same sum stands beside every one.
    ROWS = [(Hebrew, English, the words at which it comes)]; TOTAL = the words at which the number is shown (or None: with each row). The sums are asserted."""
    ROWS: list = []
    TOTAL = None

    def setup(self):
        ns = {num(h) for h, *_ in self.ROWS}
        assert len(ns) == 1, {h: num(h) for h, *_ in self.ROWS}
        self.n = ns.pop()
        self.s = [self.t(c) - .25 for *_, c in self.ROWS]
        self.tot = self.t(self.TOTAL) - .15 if self.TOTAL else None
        m = len(self.ROWS)
        self.S = {1: 250, 2: 200, 3: 140}[m]
        while max(self.font(self.S).measureText(h) for h, *_ in self.ROWS) > 1060:
            self.S -= 6
        self.y = {1: [430], 2: [290, 610], 3: [180, 430, 680]}[m]
        self.g = soft(C, 430, 1000, 380, 2)

    def fade(self, t):
        """How much of it stands: less than 1 when something else comes over it."""
        return 1.0

    def draw(self, cv, t):
        a = self.whole(t, 1.0) * self.fade(t)
        done = float(ease((t - (self.tot if self.tot is not None else self.s[-1] + 1.4)) / .8))
        self.glow(t, a, (self.g, .5 + .7 * done))
        for (h, e, _), s, y in zip(self.ROWS, self.s, self.y):
            v = float(ease((t - s) / .7))
            cx = C + 230
            self.word(cv, h, cx, y, self.S, a * v, mix(GOLD, WHITE, .55 * done), .3 + .25 * done)
            i = 0
            for c, x in zip(h, self.row(h, cx, self.S)):
                if c != " ":
                    self.en(cv, str(VAL[c.translate(PLAIN)]), x, y + .27 * self.S + 14, 32, a * .7 * ease((t - s - .5 - .06 * i) / .3))
                    i += 1
            self.en(cv, e, cx, y + .27 * self.S + (72 if len(self.ROWS) < 3 else 62), 48, a * v)
            q = float(ease((t - (self.tot if self.tot is not None else s + 1.3)) / .5))
            self.en(cv, f"{self.n:,}".replace(",", ""), C - 690, y - .08 * self.S, 118, a * q, GOLD)


class Steps(Scene):
    """Lights on steps, each lit by the one before it, down or up. STEPS = [(label, words at which it is lit)] from the top; UP: they are lit from the foot upward; WALK: one small light goes along with it."""
    STEPS: list = []
    UP = False
    WALK = False
    TOP = None                                  # words at which the first light is there

    def places(self):
        n = len(self.STEPS)
        return [(C + 620 - 1240 * i / max(1, n - 1) if n > 5 else C - 40 * 0, 110 + 640 * i / max(1, n - 1)) for i in range(n)]

    def setup(self):
        self.s = [self.t(c) - .3 if c else .6 for _, c in self.STEPS]
        self.p = self.places()
        self.g = soft(C, 100, 900, 420, 2)

    def r(self, i):
        return 30 - 18 * i / max(1, len(self.STEPS) - 1)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        lit = [float(ease((t - s) / 1.0)) for s in self.s]
        self.glow(t, a, (self.g, .6 + .8 * lit[0]))
        order = range(len(self.p)) if not self.UP else range(len(self.p) - 1, -1, -1)
        o = list(order)
        for i0, i1 in zip(o, o[1:]):
            (x0, y0), (x1, y1) = self.p[i0], self.p[i1]
            self.beam(cv, x0, y0, x1, y1, float(ease((t - self.s[i1] + .9) / .9)), a * .9, t, GOLD, 7, 9)
        for i, ((l, _), (x, y)) in enumerate(zip(self.STEPS, self.p)):
            self.orb(cv, x, y, self.r(i), a * (.10 + .90 * lit[i]), mix(ASH, mix(GOLD, WHITE, .3), lit[i]), 3.4)
            self.label_at(cv, l, x, y, i, a * lit[i])
        if self.WALK:
            k = sum(lit[i] for i in o) - 1
            j = int(np.clip(np.floor(k), 0, len(o) - 1))
            z = min(j + 1, len(o) - 1)
            f = float(np.clip(k - j, 0, 1))
            (x0, y0), (x1, y1) = self.p[o[j]], self.p[o[z]]
            self.orb(cv, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, 15, a, WHITE, 5)

    def label_at(self, cv, l, x, y, i, al):
        if l:
            f = self.font(50, True)
            self.en(cv, l, x + self.r(i) * 1.6 + 50 + f.measureText(l) / 2, y + 14, 50, al)
