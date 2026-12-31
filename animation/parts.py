"""Ready parts of a picture, over the engine: give them the words, the places and the moments, and they draw. Each says in a line what it is for; INDEX.md shows where each was used.

    from animation.parts import *            # the engine, the letters and the parts
    class Dust(Sums):                        # a whole picture that is only its data
        ROWS = [("העפר", "the dust", "The dust three hundred"), ("השכל", "the intellect", "The intellect the same")]
"""
from .data import *  # noqa: F401,F403
import re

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
    """Phrases of one number, up to seven: each is said, its letters are counted, and the same sum stands beside every one.
    ROWS = [(Hebrew, English, the words at which it comes[, which time they are said])]; TOTAL = the words at which the number is shown (or None: with each row); N: the number the text gives. The sums are asserted."""
    ROWS: list = []
    TOTAL = None
    N = None

    def setup(self):
        ns = {num(re.sub(r"[^א-ת]", "", r[0])) for r in self.ROWS}
        assert len(ns) == 1 and (self.N is None or ns == {self.N}), (self.N, {r[0]: num(re.sub(r"[^א-ת]", "", r[0])) for r in self.ROWS})
        self.n = ns.pop()
        self.s = [self.t(r[2], n=r[3] if len(r) > 3 else 1) - .25 for r in self.ROWS]
        self.tot = self.t(self.TOTAL) - .15 if self.TOTAL else None
        m = len(self.ROWS)
        self.S = {1: 250, 2: 200, 3: 140, 4: 112, 5: 92, 6: 78, 7: 66}[m]
        while max(self.font(self.S).measureText(r[0]) for r in self.ROWS) > 1060:
            self.S -= 4
        self.y = {1: [430], 2: [290, 610], 3: [180, 430, 680]}.get(m) or [130 + 700 * i / (m - .35) for i in range(m)]
        self.g = soft(C, 430, 1000, 380, 2)
        if m > 3:                                                               # many: two columns from the right, and the number once
            half = -(-m // 2)
            self.at_ = [(C + 520 if i < half else C - 210, 150 + 740 / half * (i % half)) for i in range(m)]
            self.S = min(118, 0.52 * 740 / half)
            while max(self.font(self.S).measureText(r[0]) for r in self.ROWS) > 660:
                self.S -= 2

    def many(self, cv, t, a):
        lit = 0
        for (h, e, *_), s, (cx, y) in zip(self.ROWS, self.s, self.at_):
            v, d = float(ease((t - s) / .7)), float(ease((t - s - .9) / .7))
            lit = max(lit, d)
            self.word(cv, h, cx, y, self.S, a * v, mix(GOLD, WHITE, .75 * d), .3 + .25 * d)
            i = 0
            for c, x in zip(h, self.row(h, cx, self.S)):
                if c.translate(PLAIN) in VAL:
                    self.en(cv, str(VAL[c.translate(PLAIN)]), x, y + .27 * self.S + 12, 26, a * .7 * ease((t - s - .4 - .05 * i) / .3))
                    i += 1
            size = 44
            while self.font(size, True).measureText(e) > 690:
                size -= 2
            self.en(cv, e, cx, y + .27 * self.S + 58, size, a * v)
        self.en(cv, f"{self.n}", C - 760, 470, 150, a * lit, GOLD)

    def fade(self, t):
        """How much of it stands: less than 1 when something else comes over it."""
        return 1.0

    def draw(self, cv, t):
        a = self.whole(t, 1.0) * self.fade(t)
        done = float(ease((t - (self.tot if self.tot is not None else self.s[-1] + 1.4)) / .8))
        self.glow(t, a, (self.g, .5 + .7 * done))
        if len(self.ROWS) > 3:
            return self.many(cv, t, a)
        many = False
        for (h, e, *_), s, y in zip(self.ROWS, self.s, self.y):
            v = float(ease((t - s) / .7))
            cx = C + 230
            self.word(cv, h, cx, y, self.S, a * v, mix(GOLD, WHITE, .55 * done), .3 + .25 * done)
            i = 0
            for c, x in zip(h, self.row(h, cx, self.S)):
                if c.translate(PLAIN) in VAL:
                    self.en(cv, str(VAL[c.translate(PLAIN)]), x, y + .27 * self.S + (8 if many else 14), 26 if many else 32, a * .7 * ease((t - s - .5 - .06 * i) / .3))
                    i += 1
            size = 48
            while self.font(size, True).measureText(e) > 1250:
                size -= 2
            self.en(cv, e, cx, y + .27 * self.S + (72 if len(self.ROWS) < 3 else 62 if not many else 50), min(size, 40) if many else size, a * v)
            q = float(ease((t - (self.tot if self.tot is not None else s + 1.3)) / .5))
            self.en(cv, f"{self.n}", C - 690, y - .08 * self.S + (14 if many else 0), 84 if many else 118, a * q, GOLD)


class Words(Scene):
    """The Hebrew words of a passage, each standing as its English is said. ROWS = [(Hebrew, English, words at which it comes, which time they are said)].
    Up to four stand together; then the next ones take their places. A word made of the very letters of one that stands is made of them before our eyes; the letters a word shares with the one before it, in their order, are lit."""
    ROWS: list = []

    def setup(self):
        rows = []
        for r in self.ROWS:                                                     # a word named twice in a breath stands once
            if not any(r[0] == q[0] for q in rows[-4:]):
                rows.append(r)
        self.s = [(self.t(r[2], n=r[3]) if r[2] not in (None, "?") else None) for r in rows]
        for i, s in enumerate(self.s):
            if s is None:
                self.s[i] = (self.s[i - 1] + .6) if i else .5
        self.s = [max(.3, s - .25) for s in self.s]
        self.pages = [list(range(i, min(i + 4, len(rows)))) for i in range(0, len(rows), 4)]
        if len(self.pages) > 1 and len(self.pages[-1]) == 1 and len(self.pages[-2]) == 4:
            self.pages[-1].insert(0, self.pages[-2].pop())
        self.rows, self.place = rows, {}
        for pg in self.pages:
            m = len(pg)
            grid = {1: [(C, 400)], 2: [(C + 430, 400), (C - 430, 400)], 3: [(C + 570, 400), (C, 400), (C - 570, 400)], 4: [(C + 430, 215), (C - 430, 215), (C + 430, 595), (C - 430, 595)]}[m]
            wide = {1: 1500, 2: 760, 3: 510, 4: 760}[m]
            S = {1: 300, 2: 230, 3: 190, 4: 170}[m]
            while S > 60 and max(self.font(S).measureText(rows[i][0]) for i in pg) > wide:
                S -= 4
            for i, (x, y) in zip(pg, grid):
                e = 54
                while e > 30 and self.font(e, True).measureText(rows[i][1]) > wide + 60:
                    e -= 2
                self.place[i] = (x, y + .3 * S, S, e)
        self.page = {i: k for k, pg in enumerate(self.pages) for i in pg}
        self.kin = {}
        for i, r in enumerate(rows):
            here = [j for j in self.pages[self.page[i]] if j < i]
            same_ = next((j for j in reversed(here) if sorted(self.flat(rows[j][0])) == sorted(self.flat(r[0])) and self.flat(rows[j][0]) != self.flat(r[0])), None)
            self.kin[i] = (same_, self.shared(rows[here[-1]][0], r[0]) if here else set())
        self.g = soft(C, 430, 1000, 400, 2)

    @staticmethod
    def flat(w):
        return re.sub("[^א-ת]", "", w).translate(PLAIN)

    @staticmethod
    def shared(a, b):
        """The places in b of the letters it has from a, in their order: two at the least, and the most of a."""
        x, y = a.translate(PLAIN), b.translate(PLAIN)
        L = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
        for i in range(len(x) - 1, -1, -1):
            for j in range(len(y) - 1, -1, -1):
                L[i][j] = L[i + 1][j + 1] + 1 if x[i] == y[j] and x[i] in VAL else max(L[i + 1][j], L[i][j + 1])
        n = sum(c in VAL for c in x)
        if L[0][0] < 2 or L[0][0] < .6 * min(n, sum(c in VAL for c in y)):
            return set()
        out, i, j = set(), 0, 0
        while i < len(x) and j < len(y):
            if x[i] == y[j] and x[i] in VAL:
                out.add(j)
                i, j = i + 1, j + 1
            elif L[i + 1][j] >= L[i][j + 1]:
                i += 1
            else:
                j += 1
        return out

    def draw(self, cv, t):
        a = self.whole(t, .9)
        self.glow(t, a, (self.g, .5 + .4 * ease((t - self.s[0]) / 2)))
        for k, pg in enumerate(self.pages):
            out = 1 - float(ease((t - self.s[self.pages[k + 1][0]] + .55) / .5)) if k + 1 < len(self.pages) else 1.0
            if out <= 0 or t < self.s[pg[0]] - .1:
                continue
            for i in pg:
                x, y, S, e = self.place[i]
                v = float(ease((t - self.s[i]) / .7))
                if v <= 0:
                    continue
                w, (src, lit) = self.rows[i][0], self.kin[i]
                f, xs = self.font(S), self.row(w, x, S)
                if src is not None:                                             # the same letters, gone to new places
                    x0, y0, S0, _ = self.place[src]
                    from_, left = self.row(self.rows[src][0], x0, S0), list(range(len(self.rows[src][0])))
                    q = float(ease((t - self.s[i]) / 1.6))
                    for n, (c, xx) in enumerate(zip(w, xs)):
                        if c.translate(PLAIN) not in VAL:
                            self.ch(cv, c, xx, y, S, a * out * q)
                            continue
                        j = next(j for j in left if self.rows[src][0][j].translate(PLAIN) == c.translate(PLAIN))
                        left.remove(j)
                        arc = np.sin(np.pi * q) * -60
                        self.ch(cv, c, from_[j] + (xx - from_[j]) * q, y0 + (y - y0) * q + arc, S0 + (S - S0) * q, a * out * min(1, 3 * v), mix(GOLD, WHITE, .6))
                else:
                    for n, (c, xx) in enumerate(zip(w, xs)):
                        self.ch(cv, c, xx, y, S, a * out * v, mix(GOLD, WHITE, .85) if n in lit else GOLD, .5 if n in lit else .3)
                self.en(cv, self.rows[i][1], x, y + .27 * S + 62, e, a * out * float(ease((t - self.s[i] - .15) / .7)))


class Table(Scene):
    """A table of two or three columns, each line as it is said. ROWS = [heads, line, ...]; CUES = [[(words, which time they are said) of each place] of each line]."""
    ROWS: list = []
    CUES: list = []

    def setup(self):
        self.s = [[self.t(c[0], n=c[1]) - .2 if c else 1e9 for c in line] for line in self.CUES]
        n, m = len(self.ROWS[0]), len(self.ROWS)
        self.w = 1720 / n
        self.x = [C - 860 + self.w * (i + .5) for i in range(n)]
        self.size = min(54, 640 / m * .62)
        self.lines = [[self.wrap(c, self.size) for c in r] for r in self.ROWS]
        high = [max(len(c) for c in r) * self.size * 1.18 + self.size * .75 for r in self.lines]
        k = min(1, 800 / sum(high))
        self.size *= k
        self.lines = [[self.wrap(c, self.size) for c in r] for r in self.ROWS]
        high = [max(len(c) for c in r) * self.size * 1.18 + self.size * .75 for r in self.lines]
        top = 430 - sum(high) / 2
        self.y = [top + sum(high[:i]) for i in range(m)]
        self.bottom = top + sum(high)
        self.g = soft(C, 430, 1000, 400, 2)

    def wrap(self, s, size):
        f, out = self.font(size, True), [""]
        for w in s.split():
            if out[-1] and f.measureText(out[-1] + " " + w) > self.w - 70:
                out.append("")
            out[-1] = (out[-1] + " " + w).strip()
        return out

    def draw(self, cv, t):
        a = self.whole(t, .9)
        self.glow(t, a, (self.g, .7))
        first = min(min(r) for r in self.s)
        for x, c in zip(self.x, self.lines[0]):
            for n, l in enumerate(c):
                self.en(cv, l, x, self.y[0] + self.size * (.9 + 1.18 * n), self.size, a, GOLD)
        for i in range(1, len(self.ROWS)):                                      # a line is drawn under a line; none goes upright through it
            y = self.y[i] - self.size * .02
            v = float(ease((t - min(first, .6)) / 1.2))
            self.line(cv, C - 860 * v, y, C + 860 * v, y, a * .35, 2)
        for r, cells, ss in zip(range(1, 99), self.lines[1:], self.s):
            for x, c, s in zip(self.x, cells, ss):
                for n, l in enumerate(c):
                    self.en(cv, l, x, self.y[r] + self.size * (.95 + 1.18 * n), self.size, a * float(ease((t - s) / .7)))


def again(path, cls, cues=None, labels=None):
    """A picture of another video, told over other words: its file (from the repo's root), its class, {the words it waited for: the words here, or [words, seconds after], or a second}, {a label: another}.
    A cue that is not given is looked for as it was; 900 is never."""
    import importlib.util
    import sys
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent
    f = root / path
    mine = {k: sys.modules.pop(k) for k in ("lib", "kit", "base") if k in sys.modules}
    sys.path.insert(0, str(f.parent))
    try:
        spec = importlib.util.spec_from_file_location(f"again_{f.parent.parent.name}_{f.stem}".replace("-", "_"), f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
    finally:
        sys.path.remove(str(f.parent))
        for k in ("lib", "kit", "base"):
            sys.modules.pop(k, None)
        sys.modules.update(mine)
    old, cues, labels = getattr(m, cls), cues or {}, labels or {}

    class Told:
        def __init__(self, said):
            self.said, self.words = said, getattr(said, "words", [])

        def at(self, phrase, n=1, end=False):
            c = cues.get(f"{phrase} #{n}", cues.get(phrase))
            if c is None:
                return self.said.at(phrase, n, end)
            if isinstance(c, (int, float)):
                return float(c)
            if isinstance(c, str):
                return self.said.at(c, 1 if f"{phrase} #{n}" in cues else n, end)
            return self.said.at(c[0], 1, end) + c[1]

    class Again(old):
        def __init__(self, film, said, length):
            super().__init__(film, Told(said), length)

        def en(self, cv, s, *a, **k):
            return super().en(cv, labels.get(s, s), *a, **k)

    Again.__name__ = cls
    return Again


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
            w = self.font(50, True).measureText(l)
            right = x + self.r(i) * 1.6 + 50 + w < W - 24                       # where there is no room at its right, at its left
            self.en(cv, l, x + (self.r(i) * 1.6 + 50 + w / 2) * (1 if right else -1), y + 14 - (0 if right else 26), 50, al)
