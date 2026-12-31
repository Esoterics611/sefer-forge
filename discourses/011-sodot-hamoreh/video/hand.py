"""The pictures drawn for the Guide pamphlets, on the library animation/. Each waits for words of its pamphlet; `again:` in the yaml tells one over other words."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from animation.parts import *  # noqa: E402,F401,F403
from animation.parts import ASH, C, FIRE, GOLD, IVORY, WHITE, YX, Scene, Steps, ease, ground, mix, np, soft, spread  # noqa: E402

GREEN, WOOD = (120, 150, 92), (120, 86, 58)


def branches(seed=4, depth=7, x=0.0, y=0.0, L=150.0, th=np.pi / 2):
    """A tree as lines from the foot up: (x0, y0, x1, y1, width, level)."""
    r, out = np.random.default_rng(seed), []

    def go(x, y, L, th, k):
        x1, y1 = x + L * np.cos(th), y - L * np.sin(th)
        out.append((x, y, x1, y1, 26 * .64 ** k, k))
        if k < depth - 1:
            for d in (-1, 1):
                go(x1, y1, L * r.uniform(.70, .84), th + d * r.uniform(.28, .52), k + 1)
    go(x, y, L, th, 0)
    return out


class FormOfTree(Scene):
    """Guide 1.68.3: the mind strips the form of the tree from its matter, and the form that it has in act is the tree, stripped bare."""
    def setup(self):
        t = self.t
        self.s, self.p = t("has stripped its form") - .3, t("has pictured the form") - .2
        self.act = t("in act and the intellect") - .1
        self.b = branches()
        self.gr = ground(770, 8, bright=44)
        self.g1, self.g2 = soft(C + 430, 400, 380, 330), soft(C - 430, 400, 430, 360, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        s, k, z = float(ease((t - self.s) / 1.4)), float(ease((t - self.p) / 2.4)), float(ease((t - self.act) / 1.2))
        self.light((spread(self.gr, (.4, .55, .66)) + self.g2[:, :, None] * np.array([12, 27, 44], np.float32) * (.15 + 1.6 * z)) * a, t)
        up = float(ease(t / 2.2)) * 7
        x0, x1 = C + 430, C - 430
        for ax, ay, bx, by, w, lev in self.b:                                   # the tree that is pointed to: matter
            v = float(ease(up - lev))
            self.line(cv, x0 + ax, 775 + ay, x0 + ax + (bx - ax) * v, 775 + ay + (by - ay) * v, a * v * (1 - .45 * s), w, mix(WOOD, GREEN, lev / 8))
        if s > 0:                                                               # and its form, lifted off it
            for ax, ay, bx, by, w, lev in self.b:
                q = float(ease(k * 1.5 - .5 * lev / 7))
                x, y = x0 + (x1 - x0) * q, 775 - 20 * s - 40 * np.sin(np.pi * q)
                self.line(cv, x + ax, y + ay, x + bx, y + by, a * s * .95, 2.6, mix(GOLD, WHITE, .4 + .5 * z))
                if lev == 6:
                    cv.drawCircle(float(x + bx), float(y + by), 3.4, self.paint(WHITE, a * s * (.4 + .6 * z)))
        self.ring(cv, x1, 400, 420, 395, a * k * .5, 2.5, GOLD, 0)
        self.en(cv, "the tree outside", x0, 850, 48, a * ease((t - 1) / .8) * (1 - .4 * k))
        self.en(cv, "the form, in the mind", x1, 850, 48, a * z)


class Cedar(Scene):
    """Ezekiel 31:8, in Guide 1.1.8: no tree in the garden was like it in its beauty: a likeness in one respect."""
    def setup(self):
        self.s = self.t("No tree in the garden") - .3
        self.b = [branches(20 + i, 6, 0, 0, 150) for i in range(5)]
        self.gr = ground(770, 9, bright=44)
        self.g = soft(C, 330, 420, 400, 1.7)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.2), float(ease((t - self.s) / 2.0))
        self.light((spread(self.gr, (.4, .55, .6)) + self.g[:, :, None] * np.array([12, 30, 44], np.float32) * (.2 + 1.3 * k)) * a, t)
        for i, dx in enumerate((-760, -400, 400, 760, 0)):
            tall = .62 + .06 * (i % 3) if i < 4 else .8 + .42 * k
            for ax, ay, bx, by, w, lev in self.b[i]:
                sw = 3 * np.sin(t * .8 + i) * lev / 6
                self.line(cv, C + dx + ax * tall + sw, 780 + ay * tall, C + dx + bx * tall + sw, 780 + by * tall, a * (1 if i == 4 else .8 - .35 * k), w * tall, mix(WOOD, GREEN if i < 4 else mix(GREEN, GOLD, k), lev / 7))


class WholePart(Scene):
    """3.2: the word "create" is said of the whole, of one part among the living creatures, and of man."""
    def setup(self):
        t = self.t
        self.s = [t("God created the heavens") - .2, t("God created the great sea") - .2, t("God created man in His") - .2]
        r = np.random.default_rng(3)
        n = 420
        self.p = np.stack([r.uniform(0, 6.28, n), r.uniform(0, 1, n) ** .55, r.uniform(1.5, 4.2, n), r.uniform(0, 6, n)], 1)
        self.g = soft(C, 420, 760, 380, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        w, sea, man = [float(ease((t - s) / 1.3)) for s in self.s]
        self.glow(t, a, (self.g, .3 + .9 * w))
        for th, q, r, ph in self.p:
            x, y = C + 760 * q * np.cos(th + t * .02), 400 + 330 * q * np.sin(th + t * .02)
            cv.drawCircle(float(x), float(y), float(r), self.paint(IVORY, a * w * (.35 + .25 * np.sin(t + ph)) * (1 - .35 * max(sea, man))))
        self.ring(cv, C, 400, 790, 350, a * w * .6, 2.5)
        for v, x, y, c, l, s in ((sea, C + 330, 520, (120, 170, 205), "a part: the sea monsters", 44), (man, C - 330, 330, WHITE, "a part: man, in His image", 44)):
            self.orb(cv, x, y, 9 + 12 * v, a * v, c, 6)
            self.en(cv, l, x, y + 74, s, a * v)
        self.en(cv, "the whole: the heavens and the earth", C, 822, 50, a * w)


class Nested(Scene):
    """3.2: the body is a part joined with the soul, a whole; so the soul is a part that will cleave to the intellect, a whole."""
    def setup(self):
        t = self.t
        self.b, self.s, self.i = t("body which is a part") - .2, t("is joined with the soul") - .2, t("will cleave to the intellect") - .2
        self.f = t("after it has separated") - .2
        self.g = soft(C, 420, 620, 380, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        b, s, i, f = [float(ease((t - x) / 1.8)) for x in (self.b, self.s, self.i, self.f)]
        self.glow(t, a, (self.g, .3 + 1.4 * i))
        bx, sx, ix = C + 640 - 640 * 0, C + 180, C - 560
        sx = sx + (ix - sx) * i * .86                                            # the soul goes over to the intellect
        bx = bx + (C + 180 - bx + 74) * s * (1 - f)                              # the body joins the soul, and is left
        self.ring(cv, ix, 400, 300, 300, a * (.3 + .6 * i), 3, mix(GOLD, WHITE, i))
        self.orb(cv, ix, 400, 78, a * (.5 + .5 * i), WHITE, 4.5)
        self.orb(cv, bx, 400, 30, a * (1 - .5 * f), mix(WOOD, ASH, .4), 2.4)
        self.orb(cv, sx, 400, 44, a, mix(GOLD, WHITE, .3 + .5 * i), 4)
        for l, x, v in (("the body, a part", bx if f > .02 else max(bx, C + 640 * (1 - s) + (C + 330 - C) * s), b), ("the soul", sx, max(b * 0, float(ease((t - self.s) / 1)))), ("the intellect, a whole", ix, i)):
            y = 760 if l.startswith("the int") else 560 if l == "the soul" else 640
            self.en(cv, l, x, y, 50, a * v * (1 - .4 * f if l.startswith("the body") else 1))


class Serpent(Scene):
    """3.3 and Guide 2.30: the serpent never came near Adam; it came to Eve, and through her he was harmed."""
    def setup(self):
        t = self.t
        self.e, self.z = t("Its effort was directed") - .2, t("through Eve Adam was harmed") - .1
        self.g = soft(C - 420, 420, 520, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        k, z = float(np.clip((t - .6) / max(2.0, self.z - .6), 0, 1)), float(ease((t - self.z) / 1.6))
        ax, ex, y = C - 620, C - 220, 420
        self.glow(t, a, (self.g, .9 * (1 - .75 * z)))
        self.orb(cv, ax, y, 46, a * (1 - .72 * float(ease((t - self.z - .5) / 1.6))), WHITE, 4.6)
        self.orb(cv, ex, y, 38, a * (1 - .60 * z), mix(GOLD, FIRE, .15 + .6 * z), 4)
        self.en(cv, "Adam: the intellect", ax, 620, 48, a * ease((t - .8) / .8))
        self.en(cv, "Eve: matter", ex, 560, 48, a * ease((t - 1.2) / .8))
        head = C + 900 + (ex + 120 - C - 900) * float(ease(k))
        n = 90
        for i in range(n):                                                      # a long body, that winds as it comes
            u = i / n
            x = head + 760 * u
            yy = y + 30 + (26 + 60 * u) * np.sin(x / 88 + t * 1.6)
            r = (15 * np.sin(np.pi * min(1, .16 + u * .84)) + 3) * (1 if i > 6 else 1.05)
            cv.drawCircle(float(x), float(yy), float(r), self.paint(mix((52, 84, 58), (118, 134, 72), .5 + .5 * np.sin(i * .9)), a))
            if i == 0:
                cv.drawCircle(float(x - 4), float(yy - 5), 3.6, self.paint((226, 120, 70), a))
        self.en(cv, "the serpent: the imagination", max(min(head + 420, C + 520), C + 330), 700, 48, a * ease((t - self.e) / .8))


class TreeOfLife(Scene):
    """3.3: one who has eaten of the tree of life: the filth ceases from him."""
    def setup(self):
        self.k = self.t("he has taken from the tree") - .3
        self.b = branches(11, 8, 0, 0, 165)
        self.g = soft(C, 330, 620, 400, 1.8)
        self.gr = ground(800, 12, bright=30)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.2, 1.8), float(ease((t - self.k) / 2.4))
        self.light((spread(self.gr, (.4, .55, .66)) + self.g[:, :, None] * np.array([14, 34, 52], np.float32) * (.25 + 1.5 * k)) * a, t)
        up = float(ease(t / 3)) * 8
        for ax, ay, bx, by, w, lev in self.b:
            v = float(ease(up - lev))
            self.line(cv, C + ax, 805 + ay, C + ax + (bx - ax) * v, 805 + ay + (by - ay) * v, a * v, w, mix(WOOD, mix(GOLD, WHITE, .3), min(1, .25 + k) * lev / 7))
            if lev == 7:
                self.orb(cv, C + bx, 805 + by, 3.5 + 3 * k, a * v * (.3 + .7 * k), mix(GREEN, WHITE, k), 3)


class Joinings(Scene):
    """3.3, the book's figure: three joinings. The first two join and come apart; the third, once it is joined, never comes apart."""
    def setup(self):
        t = self.t
        self.s = [t("The joining that is sensed") - .2, t("The joining that is imagined") - .2, t("the joining that is understood") - .2]
        self.o = t("The first two joinings") - .1
        self.n = t("never comes apart") - .3
        self.g = soft(C, 680, 720, 170, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        n = float(ease((t - self.n) / 1.0))
        o = float(ease((t - self.o - .7) / 1.6))
        self.glow(t, a, (self.g, .2 + 2.0 * n))
        rows = (("a man and his wife", "sense", GOLD, mix(GOLD, FIRE, .5)), ("form and matter", "imagination", WHITE, WOOD), ("the intellect and the soul", "intellect", WHITE, GOLD))
        for i, (l, by, c1, c2) in enumerate(rows):
            y, v, j = 150 + 265 * i, float(ease((t - self.s[i]) / .8)), float(ease((t - self.s[i] - .9) / 1.3))
            d = 250 * (1 - j) + (30 if i < 2 else 0) + (250 * o if i < 2 else 0)
            x = C + 330
            self.orb(cv, x + d, y, 34, a * v, c1, 4 + 1.5 * n * (i == 2))
            self.orb(cv, x - d, y, 34 + 10 * n * (i == 2), a * v, mix(c2, WHITE, n * (i == 2)), 4)
            self.en(cv, l, x, y + 104, 46, a * v)
            self.en(cv, by, C - 560, y + 16, 62, a * v, GOLD)


class Living(Scene):
    """3.3 with Ezekiel 1: the living beings, over them a firmament, over it a throne, and the likeness of a man; and he is among those below and among those above."""
    def setup(self):
        t = self.t
        self.b, self.u = t("among the living beings that") - .3, t("among those who sit") - .3
        self.g1, self.g2 = soft(C, 640, 820, 200, 1.8), soft(C, 160, 420, 240, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        b, u = float(ease((t - self.b) / 1.4)), float(ease((t - self.u) / 1.8))
        self.glow(t, a, (self.g1, .3 + .5 * b), (self.g2, .4 + 1.9 * u))
        for i, x in enumerate((C + 570, C + 190, C - 190, C - 570)):
            v = float(ease((t - .5 - .25 * i) / .9))
            me = i == 2
            self.orb(cv, x, 640 + 8 * np.sin(t * 1.4 + i), 32, a * v, mix(mix(GOLD, FIRE, .35), WHITE, .9 * b * me), 4 + 1.6 * b * me)
        w = float(ease((t - 1.4) / 1.6))
        p = self.sk.Path()                                                      # the firmament, bent over their heads
        p.moveTo(float(C - 780 * w), 440)
        p.quadTo(float(C), 350, float(C + 780 * w), 440)
        for bl, q in ((14, .35), (0, .8)):
            cv.drawPath(p, self.paint((150, 190, 215), a * w * q, bl, 5))
        self.orb(cv, C, 190, 40 + 16 * u, a * (.35 + .65 * u), WHITE, 5)
        self.en(cv, "the living beings that bear the throne", C, 778, 48, a * ease((t - self.b) / .8))
        self.en(cv, "the likeness of a man, upon the throne", C, 312, 48, a * ease((t - self.u) / .8))


class TrueFine(Scene):
    """Guide 1.2.5: of round and flat it is said true and false; of the ugly and the fine, people have agreed."""
    def setup(self):
        t = self.t
        self.r, self.f = t("the heavens are round") - .2, t("the earth is flat") - .2
        self.j = t("the one is true") - .1
        self.k = t("the other false") - .1
        self.g = soft(C + 430, 390, 420, 330, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        r, f, j, k = [float(ease((t - s) / 1.0)) for s in (self.r, self.f, self.j, self.k)]
        self.glow(t, a, (self.g, .3 + 1.5 * j))
        x = C + 430
        for i in range(7):                                                      # a globe that turns: its circles as they are seen
            th = np.pi * ((i / 7 + t * .03) % 1)
            self.ring(cv, x, 390, abs(230 * np.cos(th)), 230, a * r * .5, 2.5, mix(GOLD, WHITE, .6 * j))
        self.ring(cv, x, 390, 230, 230, a * r, 4, mix(GOLD, WHITE, .6 * j))
        p, x = self.sk.Path(), C - 430
        p.moveTo(x - 280, 430)
        p.lineTo(x + 180, 430)
        p.lineTo(x + 280, 350)
        p.lineTo(x - 180, 350)
        p.close()
        cv.drawPath(p, self.paint(ASH, a * f * .35 * (1 - .6 * k)))
        cv.drawPath(p, self.paint(ASH, a * f * (1 - .5 * k), 0, 4))
        self.en(cv, "true", C + 430, 740, 84, a * j, mix(GOLD, WHITE, .5))
        self.en(cv, "false", C - 430, 740, 84, a * k, ASH)


class Hosts(Scene):
    """3.4: the many are like the hosts above and below; the one who is singled out is a likeness to the First Cause among them."""
    def setup(self):
        t = self.t
        self.h, self.o = t("like the hosts above") - .3, t("the one man who is") - .3
        self.g = soft(C, 420, 460, 340, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.6)
        h, o = float(ease((t - self.h) / 1.4)), float(ease((t - self.o) / 2.0))
        self.glow(t, a, (self.g, .2 + 2.2 * o))
        for up in (0, 1):
            for row in range(4):
                for i in range(23):
                    x = C + (i - 11) * 78 + (39 if row % 2 else 0)
                    y = (60 + row * 62) if up else (830 - row * 62)
                    v = float(ease((t - .4 - .03 * abs(i - 11) - .2 * row) / 1.0)) * (1 if not up else h)
                    cv.drawCircle(float(x), float(y + 5 * np.sin(t * 1.2 + i * .4 + row)), 7.5, self.paint(mix(GOLD, IVORY, .4 if up else 0), a * v * (.8 - .3 * o)))
        self.orb(cv, C, 440, 12 + 46 * o, a * o, WHITE, 5.5)


class Lights(Scene):
    """Guide 1.7.2: whoever teaches a man, it is as if he had begotten him: a flame gives of itself and is not less."""
    CUES = ("whoever teaches", "gives him knowledge", "the students of the prophets")

    def setup(self):
        self.s = [self.t(c) - .2 for c in self.CUES]
        self.g = soft(C, 520, 900, 300, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k, m = float(ease((t - self.s[1]) / 1.2)), float(np.clip((t - self.s[2]) / 3.0, 0, 1))
        self.glow(t, a, (self.g, .3 + .5 * k + 1.0 * m))
        xs = [C + 640 - 160 * i for i in range(9)]
        for i, x in enumerate(xs):
            v = 1.0 if i == 0 else k if i == 1 else float(ease(m * 7 - (i - 2)))
            self.line(cv, x, 640, x, 760, a * (.35 + .5 * v), 16, mix(ASH, IVORY, .3 + .5 * v))
            self.flame(cv, x, 632, (150 if i == 0 else 120) * (.3 + .7 * v), t, a * v, i)


class Family(Scene):
    """4.2: whom Abraham begot, and whom his sons begot: each name comes with its light, under the one it came from."""
    TREE = (("Abraham", 0, 90, None, "Abraham begot Isaac"), ("Isaac", 430, 290, 0, "Isaac from Sarah"), ("Ishmael", -160, 290, 0, "begot Ishmael from Hagar"), ("the sons of Keturah", -640, 290, 0, "begot many sons from another"),
            ("Jacob", 640, 500, 1, "begot Jacob and Esau"), ("Esau", 230, 500, 1, "Esau from Rebecca"))

    def setup(self):
        self.s = [self.t(x[4]) - .1 for x in self.TREE]
        self.many = {5: self.t("Esau begot a number of chiefs"), 2: self.t("Ishmael too begot twelve"), 4: self.t("Jacob too begot twelve")}
        self.g = soft(C, 90, 800, 420, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        self.glow(t, a, (self.g, .9))
        for (l, dx, y, up, _), s in zip(self.TREE, self.s):
            v = float(ease((t - s) / .9))
            if up is not None and v > 0:
                x0, y0 = C + self.TREE[up][1], self.TREE[up][2]
                self.beam(cv, x0, y0 + 26, C + dx, y - 26, float(ease((t - s + .4) / .8)), a, t, GOLD, 5, 8)
        for i, s in self.many.items():
            _, dx, y, *_ = self.TREE[i]
            n = 7 if i == 5 else 12
            for j in range(n):
                q = float(ease((t - s - .12 * j) / .7))
                x = C + dx + (j - (n - 1) / 2) * (34 if n == 12 else 40)
                self.line(cv, C + dx, y + 74, x, y + 176, a * q * .3, 2, GOLD)
                self.orb(cv, x, y + 184, 9, a * q, mix(GOLD, IVORY, .5), 2.8)
        for (l, dx, y, up, _), s in zip(self.TREE, self.s):
            v = float(ease((t - s) / .9))
            self.orb(cv, C + dx, y, 26 if up is None else 20, a * v, mix(GOLD, WHITE, .5), 3.6)
            self.en(cv, l, C + dx, y + 66, 44, a * v)


class Mountain(Scene):
    """4.3 with Guide 1.8, 1.10: Moses went up the mountain, and he went up in the divine rank: one going up, revealed and hidden."""
    def setup(self):
        t = self.t
        self.s = t("Moses went up the mountain") - .2
        self.h = t("he also went up in the") - .2
        self.r = t("the hidden is the rank") - .2
        x = np.linspace(0, 1, 241)
        r = np.random.default_rng(6)
        self.m = [(C - 860 + 1720 * u, 800 - 470 * (1 - abs(2 * u - 1)) ** 1.35 + r.uniform(-9, 9) * (0 < u < 1)) for u in x]
        self.g = soft(C, 250, 560, 330, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.7)
        k, h, r = float(ease((t - self.s) / 4.2)), float(ease((t - self.h) / 3.5)), float(ease((t - self.r) / 1.6))
        self.glow(t, a, (self.g, .25 + 1.0 * h + 1.0 * r))
        p = self.sk.Path()
        p.moveTo(*self.m[0])
        for q in self.m[1:]:
            p.lineTo(float(q[0]), float(q[1]))
        p.close()
        cv.drawPath(p, self.paint((34, 30, 28), a))
        cv.drawPath(p, self.paint((98, 86, 72), a * .8, 0, 3))
        j = int(k * 120)
        for i in range(0, j, 6):
            cv.drawCircle(float(self.m[i][0]), float(self.m[i][1] - 6), 3, self.paint(GOLD, a * .5))
        x, y = self.m[j]
        self.orb(cv, x, y - 20, 14 + 6 * r, a, mix(GOLD, WHITE, .3 + .7 * h), 4)
        for i in range(5):                                                      # and over it, what the climb does not reach by its feet
            v = float(ease(h * 5 - i)) if i < 4 else r
            self.ring(cv, C, 300 - 62 * i, 250 - 38 * i, 26 - 3 * i, a * v * .75, 3, mix(GOLD, WHITE, .2 * i))
        self.en(cv, "revealed: the climbing of the mountain", C, 846, 46, a * ease((t - self.t("the revealed is the climbing")) / .8))
        self.en(cv, "hidden: the rank of prophecy", C + 560, 130, 46, a * r)


class NineSpheres(Scene):
    """Guide 1.18.5: at the center of the earth or at the top of the ninth sphere, he is not farther from God and not nearer."""
    def setup(self):
        t = self.t
        self.c, self.o, self.n = t("at the center of the earth") - .3, t("at the top of the ninth") - .3, t("Nearness to Him") - .2
        self.g = soft(C, 430, 1100, 520, 1.4)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.6)
        n = float(ease((t - self.n) / 2.0))
        self.light(self.g[:, :, None] * np.array([18, 40, 62], np.float32) * (.55 + .5 * n) * a, t)      # the light is everywhere the same, and stays so
        for i in range(9):
            v = float(ease((t - .15 * i) / 1.0))
            self.ring(cv, C, 430, 82 + 84 * i, 42 + 43 * i, a * v * .5, 2.5, mix(ASH, GOLD, .5))
        k = float(ease((t - self.o) / 2.0))
        th = -np.pi / 2 + .35
        x, y = C + (82 + 84 * 8) * np.cos(th) * k, 430 + (42 + 43 * 8) * np.sin(th) * k
        self.orb(cv, x, y, 16 + 8 * n, a * ease((t - self.c) / .8), WHITE, 4.5)


class Brothers(Scene):
    """4.5, the book's figure: Cain, Abel and Seth: a murderer who wanders, one murdered who is breath, and the one in whom existence was kept."""
    def setup(self):
        t = self.t
        self.k = t("neither of them is called") - .2
        self.s = t("Seth alone is called so") - .3
        self.g = soft(C - 560, 380, 460, 340, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k, s = float(ease((t - self.k) / 1.6)), float(ease((t - self.s) / 1.4))
        self.glow(t, a, (self.g, .1 + 1.9 * s))
        for l, x, c, r in (("Cain", C + 560, mix(FIRE, ASH, .3), 40), ("Abel", C, IVORY, 34)):
            wx = 70 * np.sin(t * .9) * k if l == "Cain" else 0
            up = 200 * k if l == "Abel" else 0
            self.orb(cv, x + wx, 400 - up, r * (1 + .8 * k * (l == "Abel")), a * (1 - (.55 if l == "Cain" else .85) * k), c, 3.6 + 3 * k * (l == "Abel"))
            self.en(cv, l, x, 600, 60, a * (1 - .45 * k))
        self.orb(cv, C - 560, 400, 26 + 26 * s, a * (.35 + .65 * s), WHITE, 5)
        self.en(cv, "Seth", C - 560, 600, 60, a * (.4 + .6 * s), mix(IVORY, GOLD, s))
        self.en(cv, "“and she bore a son”", C - 560, 690, 46, a * ease((t - self.t("and she bore a son", back=900)) / .8))


class Flock(Scene):
    """4.5: his powers are his flock, for he leads them; and he is alive, and all his powers are alive with him."""
    def setup(self):
        self.s = self.t("his powers are his flock") - .3
        r = np.random.default_rng(12)
        self.p = np.stack([r.normal(0, 1, 46), r.normal(0, 1, 46), r.uniform(0, 6, 46), r.uniform(6, 11, 46)], 1)
        self.gr = ground(620, 21, bright=36)
        self.g = soft(C, 420, 760, 330, 1.7)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.1), float(ease((t - self.s) / 2.2))
        self.light((spread(self.gr, (.42, .62, .50)) + self.g[:, :, None] * np.array([9, 21, 32], np.float32)) * a, t)
        hx, hy = C + 420 - 62 * t, 470 + 22 * np.sin(t * .7)
        for dx, dy, ph, r in self.p:
            x = hx + 230 + (240 - 90 * k) * dx + 10 * np.sin(t * 2 + ph)
            y = 560 + (80 - 30 * k) * dy + 5 * np.sin(t * 5 + ph)
            self.orb(cv, x, y, r, a * (.35 + .65 * k), mix(IVORY, GOLD, .3), 2 + k)
        self.orb(cv, hx, hy, 26, a, WHITE, 4.5)


class Camel(Scene):
    """4.5: the serpent is of the size of a camel, a body that carries a heavy load; his cunning rides upon him; and the gaze of the Maker is upon the camel and its rider."""
    def setup(self):
        t = self.t
        self.r, self.m = t("the name of his rider") - .2, t("the gaze of the Maker") - .3
        self.gr = ground(720, 31, bright=48)
        self.g = soft(C, 60, 620, 430, 1.5)

    def draw(self, cv, t):
        a, r, m = self.whole(t, 1.1), float(ease((t - self.r) / 1.2)), float(ease((t - self.m) / 2.2))
        self.light((spread(self.gr, (.38, .52, .68)) + self.g[:, :, None] * np.array([12, 28, 42], np.float32) * (.1 + 2.1 * m)) * a, t)
        x, y = C + 230 - 30 * t, 722
        st = np.sin(t * 2.0)
        p = self.sk.Path()                                                      # a camel, as a shape against the ground
        p.moveTo(float(x + 230), float(y - 215))
        p.cubicTo(float(x + 170), float(y - 250), float(x + 120), float(y - 262), float(x + 70), float(y - 340))
        p.cubicTo(float(x + 40), float(y - 385), float(x + 5), float(y - 385), float(x - 25), float(y - 335))
        p.cubicTo(float(x - 60), float(y - 262), float(x - 130), float(y - 250), float(x - 170), float(y - 225))
        p.cubicTo(float(x - 215), float(y - 190), float(x - 250), float(y - 200), float(x - 285), float(y - 330))
        p.cubicTo(float(x - 300), float(y - 372), float(x - 350), float(y - 372), float(x - 402), float(y - 340))
        p.lineTo(float(x - 396), float(y - 318))
        p.cubicTo(float(x - 350), float(y - 322), float(x - 330), float(y - 318), float(x - 318), float(y - 290))
        p.cubicTo(float(x - 300), float(y - 170), float(x - 250), float(y - 120), float(x - 180), float(y - 130))
        p.lineTo(float(x + 190), float(y - 130))
        p.cubicTo(float(x + 226), float(y - 140), float(x + 240), float(y - 180), float(x + 230), float(y - 215))
        p.close()
        col = (74, 58, 44)
        for dx, ph in ((-170, 0), (-128, 1), (158, 1), (200, 0)):
            q = 26 * (st if ph else -st)
            self.line(cv, x + dx, y - 150, x + dx + q * .4, y - 74, a, 22, col)
            self.line(cv, x + dx + q * .4, y - 74, x + dx + q, y, a, 16, col)
        cv.drawPath(p, self.paint(col, a))
        cv.drawPath(p, self.paint((128, 102, 76), a * .7, 0, 3))
        self.orb(cv, x + 22, y - 425 + 4 * st, 24, a * r, FIRE, 3.6)
        self.en(cv, "Samael", x + 190, y - 420, 50, a * r)
        self.orb(cv, C, 36, 34, a * m, WHITE, 5.5)


class Tower(Scene):
    """4.6: by the lasting of what he understood he is built, a building for all time: stones out of a ruin go up."""
    def setup(self):
        self.s, self.z = self.t("he too will last") - .3, self.t("a building for all time", end=True)
        r = np.random.default_rng(9)
        self.b = []
        for row in range(9):
            n = 5 - row // 3
            for i in range(n):
                self.b.append((C + (i - (n - 1) / 2) * 104, 740 - 66 * row, C + r.uniform(-820, 820), 770 + r.uniform(-14, 14), r.uniform(-50, 50), row))
        self.gr = ground(760, 17, bright=40)
        self.g = soft(C, 250, 420, 400, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.1, 1.8)
        k = float(np.clip((t - self.s) / max(1.5, self.z - self.s), 0, 1))
        self.light((spread(self.gr, (.4, .55, .7)) + self.g[:, :, None] * np.array([13, 30, 46], np.float32) * (.15 + 1.5 * k)) * a, t)
        for x1, y1, x0, y0, th, row in self.b:
            q = float(ease(k * 10.5 - row))
            x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 70 * np.sin(np.pi * q)
            cv.save()
            cv.translate(float(x), float(y))
            cv.rotate(float(th * (1 - q)))
            rc = self.sk.Rect.MakeLTRB(-49, -30, 49, 30)
            cv.drawRect(rc, self.paint(mix((62, 54, 47), (150, 122, 84), q), a))
            cv.drawRect(rc, self.paint(mix((96, 84, 70), mix(GOLD, WHITE, .3), q), a * .9, 0, 2.5))
            cv.restore()


class Encompass(Scene):
    """5.3: He encompasses and is not encompassed: every thing stands within the light, and the light within none."""
    def setup(self):
        t = self.t
        self.e, self.n = t("He encompasses and is not") - .3, t("nothing encompasses Him") - .3
        self.g = soft(C, 430, 1500, 760, 1.1)
        r = np.random.default_rng(15)
        self.p = [(r.uniform(-620, 620), r.uniform(-250, 250), r.uniform(26, 90)) for _ in range(15)]

    def draw(self, cv, t):
        a = self.whole(t, 1.4, 1.6)
        e, n = float(ease((t - self.e) / 2.5)), float(ease((t - self.n) / 2.0))
        self.light(self.g[:, :, None] * np.array([26, 58, 88], np.float32) * (.25 + .8 * e + .25 * n) * a, t)
        for i, (x, y, r) in enumerate(self.p):
            v = float(ease((t - .12 * i) / 1.2))
            self.ring(cv, C + x + 14 * np.sin(t * .4 + i), 430 + y, r, r * .92, a * v * .75, 3, mix(IVORY, WOOD, .4))
            self.orb(cv, C + x + 14 * np.sin(t * .4 + i), 430 + y, r * .16, a * v, mix(GOLD, IVORY, .5), 2.4)


class LadderWorld(Steps):
    """5.4: the whole world is like a ladder: from the utmost lowness, a footstool, to the utmost height, a throne."""
    STEPS = [("the height: a throne", "the height is called a throne"), ("", None), ("", None), ("the lowness: a footstool", "It begins from the utmost lowness")]
    UP, WALK = True, True

    def setup(self):
        super().setup()
        a, z = self.t("it goes up and rises") - .2, self.t("to the utmost height") - .2
        self.s[2], self.s[1], self.s[0] = a, (a + z) / 2, z
        self.s[3] = self.t("It begins from the utmost lowness") - .2


class SmallWorld(Scene):
    """5.4: the world is a great man, and man is a small world."""
    def setup(self):
        t = self.t
        self.w, self.m = t("the world is a great man") - .2, t("man is a small world") - .2
        r = np.random.default_rng(8)
        self.p = [(r.uniform(0, 6.28), k, r.uniform(3, 6)) for k in (.35, .55, .78, 1.0) for _ in range(9)]
        self.g = soft(C, 430, 900, 420, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        self.glow(t, a, (self.g, .8))
        for v, x, R, l in ((float(ease((t - self.w) / 1.2)), C + 380, 330, "the world"), (float(ease((t - self.m) / 1.2)), C - 560, 105, "man")):
            for k in (.35, .55, .78, 1.0):
                self.ring(cv, x, 400, R * k, R * k, a * v * .55, 2.5, mix(ASH, GOLD, .6))
            for th, k, r in self.p:
                q = th + t * .12 / k
                self.orb(cv, x + R * k * np.cos(q), 400 + R * k * np.sin(q), r * (.45 + .55 * R / 330), a * v, mix(GOLD, WHITE, .4), 2.4)
            self.orb(cv, x, 400, 15 * (.5 + .5 * R / 330), a * v, WHITE, 5)
            self.en(cv, l, x, 400 + R + 82, 54, a * v)


class Legs(Scene):
    """5.4: the Fathers are the Chariot, a throne of three legs; and David is the fourth leg."""
    def setup(self):
        t = self.t
        self.f, self.d = t("the Fathers of whom") - .2, t("David is the fourth leg") - .3
        self.g = soft(C, 170, 620, 260, 1.6)

    def draw(self, cv, t):
        a, d = self.whole(t, 1.1), float(ease((t - self.d) / 1.4))
        self.glow(t, a, (self.g, .5 + 1.5 * d))
        tilt = 26 * (1 - d)
        xs = (C + 480, C + 160, C - 160, C - 480)
        p = self.sk.Path()
        p.moveTo(float(C + 580), 262)
        p.lineTo(float(C - 580), float(262 + tilt))
        p.lineTo(float(C - 580), float(300 + tilt))
        p.lineTo(float(C + 580), 300)
        p.close()
        for bl, q in ((16, .35), (0, .95)):
            cv.drawPath(p, self.paint(mix(GOLD, WHITE, .4 * d), a * q, bl))
        for i, (x, l) in enumerate(zip(xs, ("Abraham", "Isaac", "Jacob", "David"))):
            v = float(ease((t - self.f - .5 * i) / .9)) if i < 3 else d
            for bl, q in ((14, .35), (0, 1)):
                cv.drawLine(float(x), float(306 + tilt * (i / 3)), float(x), float(306 + 330 * v), self.paint(mix(GOLD, WHITE, .5 if i == 3 else .1), a * v * q, bl, 22))
            self.en(cv, l, x, 730, 54, a * v)
        self.orb(cv, C, 150, 34 + 12 * d, a * (.5 + .5 * d), WHITE, 5)


class SixRanks(Steps):
    """5.2: the six ranks of the beginnings of existence, as al-Farabi counted them."""
    STEPS = [("God, blessed be He", "God blessed be He"), ("the angels", "and the angels"), ("the Active Intellect", "the Active Intellect which acts"), ("the souls", "also the souls"), ("the forms", "and the forms"), ("the matters", "and the matters")]


class FiveRanks(Steps):
    """5.6: from the elements to man: the more a thing is composed, the higher."""
    STEPS = [("man", "to man in whom"), ("animals", "the animals that do not speak"), ("plants", "the plants"), ("minerals", "they are the minerals"), ("elements", "they are from the elements")]
    UP = True


class FourPowers(Steps):
    """Guide 1.72.7: the four powers that come to this world from the spheres."""
    STEPS = [("speech, to every one that speaks", "a power that gives speech"), ("a living soul, to every animal", "a power that gives the living"), ("a growing soul, to every plant", "a power that gives the growing"), ("the mixing: the minerals", "a power that brings about")]
    UP = True


class Potter(Scene):
    """5.4: matter for Him is like clay in the hand of the potter: a lump turns, and takes the form that is willed."""
    def setup(self):
        self.s = self.t("like clay in the hand") - .3
        self.g = soft(C, 380, 520, 360, 1.7)
        y = np.linspace(0, 1, 60)
        self.lump = 250 * np.sqrt(np.clip(1 - (1 - y) ** 2, 0, 1)) * (1 - .1 * y)
        self.jar = 70 + 150 * np.sin(np.pi * np.clip(y * 1.12 - .05, 0, 1)) ** 1.2 + 40 * (y < .1)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.2), float(ease((t - self.s) / 6.0))
        self.glow(t, a, (self.g, .5 + .9 * k))
        h, foot = 210 + 330 * k, 720
        w = self.lump * (1 - k) + self.jar * k
        p = self.sk.Path()
        ys = foot - h + h * np.linspace(0, 1, 60)
        wob = 7 * (1 - k) * np.sin(t * 6 + np.linspace(0, 5, 60))
        p.moveTo(float(C - w[0]), float(ys[0]))
        for x, y in zip(C + w + wob, ys):
            p.lineTo(float(x), float(y))
        for x, y in zip((C - w + wob)[::-1], ys[::-1]):
            p.lineTo(float(x), float(y))
        p.close()
        cv.drawPath(p, self.paint(mix((92, 66, 48), (150, 104, 68), k), a))
        for i in range(4, 56, 4):                                               # the marks of the turning
            x = w[i] * np.cos(t * 3 + i * .7)
            cv.drawLine(float(C + x - 26), float(ys[i]), float(C + x + 26), float(ys[i] + 3), self.paint(mix(IVORY, WOOD, .4), a * .28, 0, 3))
        cv.drawPath(p, self.paint(mix(WOOD, GOLD, .5 + .5 * k), a * .8, 0, 3))
        self.ring(cv, C, foot + 12, 340, 34, a * .8, 4, ASH)


class Blend(Scene):
    """5.5: the four elements become partners, and are one thing, that is grasped by the intellect and not by the senses."""
    def setup(self):
        self.s, self.o = self.t("the four elements which became") - .2, self.t("receive a second composition") - .2
        self.g = soft(C, 420, 520, 330, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = float(ease((t - self.o) / 3.0))
        self.glow(t, a, (self.g, .3 + 1.3 * k))
        R = 330 * (1 - k)
        for i, (l, c) in enumerate((("fire", (232, 116, 50)), ("air", (206, 214, 222)), ("water", (92, 150, 200)), ("earth", (132, 98, 62)))):
            v, th = float(ease((t - self.s - .35 * i) / .8)), np.pi / 4 + i * np.pi / 2 + 2.2 * k + t * .1
            x, y = C + 1.7 * R * np.cos(th), 420 + .8 * R * np.sin(th)
            self.orb(cv, x, y, 60, a * v * (1 - .35 * k), c, 3)
            self.en(cv, l, x, y + 118, 50, a * v * (1 - float(ease(k * 3))))
        self.orb(cv, C, 420, 66, a * float(ease(k * 4 - 3)), mix(GOLD, WHITE, .35), 4)


class Dwell(Scene):
    """5.5: a tree is composed of the three compositions together: root and branch, leaf and fruit dwell as neighbors in it."""
    def setup(self):
        t = self.t
        self.s = [t("one body that has a root") + .5, t("and a branch") - .1, t("and leaves") - .1, t("and fruits") - .1]
        self.b = branches(31, 7, 0, 0, 140)
        self.r = [(x0, -y0 * .55, x1, -y1 * .55, w * .7, k) for x0, y0, x1, y1, w, k in branches(5, 5, 0, 0, 110)]
        self.gr = ground(560, 13, bright=46)
        self.g = soft(C, 300, 560, 360, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        r, b, l, f = [float(ease((t - s) / 1.0)) for s in self.s]
        self.light((spread(self.gr, (.35, .5, .62)) + self.g[:, :, None] * np.array([10, 24, 34], np.float32)) * a, t)
        for x0, y0, x1, y1, w, k in self.r:
            self.line(cv, C + x0, 566 + y0, C + x1, 566 + y1, a * (.4 + .6 * r), w, mix(WOOD, GOLD, .75 * r))
        for x0, y0, x1, y1, w, k in self.b:
            self.line(cv, C + x0, 566 + y0, C + x1, 566 + y1, a * (.45 + .55 * b), w, mix(WOOD, GOLD, .6 * b))
            if k == 6:
                self.orb(cv, C + x1, 566 + y1, 7, a * (.25 + .75 * l), mix((70, 88, 56), (150, 190, 96), l), 2)
        for i, (x0, y0, x1, y1, w, k) in enumerate(self.b):
            if k == 5 and i % 5 == 0:
                self.orb(cv, C + x1, 566 + y1 + 16, 12, a * f, (226, 120, 60), 3)
        for n, (s, v, y) in enumerate((("fruit", f, 170), ("leaf", l, 280), ("branch", b, 400), ("root", r, 700))):
            self.en(cv, s, C + 640, y, 58, a * v, mix(IVORY, GOLD, .3))


class Week(Scene):
    """5.6: the week has a hundred and sixty-eight hours, and each quarter of it is forty-two: a night, a day, a night and half a day."""
    def setup(self):
        self.s = self.t("the week is divided into four") - .3
        self.q = self.t("forty-two hours which are") - .2
        self.g = soft(C, 420, 1000, 330, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        w, q = float(ease((t - .4) / 3.0)), float(ease((t - self.s) / 1.6))
        self.glow(t, a, (self.g, .6))
        W0 = 1640
        gap = 46 * q
        for d in range(28):                                                     # quarters of a day: from the right; a night first
            night = (d // 2) % 2 == 0
            k = d // 7
            x1 = C + W0 / 2 - d * W0 / 28 + gap * (1.5 - k)
            v = float(ease(w * 28 - d))
            f = float(ease((t - self.q - .35 * (d % 7)) / .5)) if k == 0 else 0
            col = (44, 54, 86) if night else (206, 160, 82)
            cv.drawRect(self.sk.Rect.MakeLTRB(float(x1 - W0 / 28 + 1), 330, float(x1), 500), self.paint(mix(col, WHITE, .25 * f), a * v * (.8 + .2 * f)))
        for k in range(4):
            x = C + W0 / 2 - (k + .5) * W0 / 4 + gap * (1.5 - k)
            self.en(cv, "42", x, 610, 90, a * float(ease((t - self.q - .25 * k) / .8)), GOLD)


SIGNS = [("the Ram", 0), ("the Bull", 1), ("the Twins", 2), ("the Crab", 3), ("the Lion", 0), ("the Virgin", 1), ("the Scales", 2), ("the Scorpion", 3), ("the Archer", 0), ("the Goat", 1), ("the Water Bearer", 2), ("the Fish", 3)]
ELEMENT = [("fire", (232, 116, 50)), ("earth", (158, 122, 80)), ("air", (206, 214, 222)), ("water", (92, 150, 200))]


class Zodiac(Scene):
    """5.7, the book's figure: the twelve constellations, three to each element."""
    PAIRS = ()

    def setup(self):
        t = self.t
        self.s = [t("fire Ram") - .2, t("earth Bull") - .2, t("air Twins") - .2, t("water Crab") - .2] if not self.PAIRS else [-9] * 4
        self.p = [t(c) - .2 for *_, c in self.PAIRS]
        self.g = soft(C, 430, 620, 380, 1.8)

    def at_(self, i):
        th = -np.pi / 2 - (i + .5) * np.pi / 6
        return C + 640 * np.cos(th), 415 + 290 * np.sin(th)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        self.glow(t, a, (self.g, .7))
        self.ring(cv, C, 415, 640, 290, a * .45, 2.5, ASH)
        for (i, j, _), s in zip(self.PAIRS, self.p):
            v = float(ease((t - s) / 1.0))
            (x0, y0), (x1, y1) = self.at_(i), self.at_(j)
            self.beam(cv, x0, y0, x1, y1, v, a, t, WHITE, 4, 10, .3)
        for i, (l, e) in enumerate(SIGNS):
            v = float(ease((t - self.s[e] - .5 * (i // 4)) / .8))
            x, y = self.at_(i)
            f = max([float(ease((t - s) / .8)) for (p, q, _), s in zip(self.PAIRS, self.p) if i in (p, q)] or [0])
            self.orb(cv, x, y, 19 + 7 * f, a * (.18 + .82 * v), mix(mix(ASH, ELEMENT[e][1], v), WHITE, .3 * f), 3.4)
            self.en(cv, l, x + (46 + self.font(40, True).measureText(l) / 2) * np.cos(np.arctan2(y - 415, x - C)), y + 14 + 58 * np.sin(np.arctan2(y - 415, x - C)), 40, a * (.35 + .65 * v))
        if not self.PAIRS:
            for (l, c), s, dy in zip(ELEMENT, self.s, (-105, -35, 35, 105)):
                self.en(cv, l, C, 430 + dy, 54, a * ease((t - s) / .8), c)


class ZodiacPairs(Zodiac):
    """5.7: each two constellations of which the day of the one is as the night of the other."""
    PAIRS = ((4, 7, "And so the Water"), (5, 6, "And so the Water"), (11, 0, "the Ram and the Bull"), (10, 1, "the Ram and the Bull"), (8, 3, "the Twins and the Crab"), (9, 2, "the Twins and the Crab"))


class Staff(Scene):
    """5.9: the staff that was turned into a serpent; he holds it fast by its tail, and it is a staff in his palm."""
    def setup(self):
        t = self.t
        self.o, self.b = t("it became a serpent") - .2, t("it became a staff in his") - .2
        self.gr = ground(640, 27, bright=40)
        self.g = soft(C, 400, 620, 330, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = float(ease((t - self.o) / 1.6) * (1 - ease((t - self.b) / 1.4)))
        z = float(ease((t - self.b) / 1.4))
        self.light((spread(self.gr, (.4, .55, .7)) + self.g[:, :, None] * np.array([10, 24, 36], np.float32) * (.4 + 1.2 * z)) * a, t)
        n = 130
        for i in range(n):
            u = i / (n - 1)
            x = C + 560 - 1120 * u + 30 * k * np.sin(t * 2)
            y = 470 + k * (100 * np.sin(u * 11 - t * 3.2) * (.3 + .7 * u)) - 40 * (u - .5) * (1 - k)
            r = 13 * (1 - k) + k * (17 * np.sin(np.pi * (.12 + .84 * u)) + 3)
            cv.drawCircle(float(x), float(y), float(r), self.paint(mix(mix(WOOD, GOLD, .3 + .4 * z), mix((52, 84, 58), (118, 134, 72), .5 + .5 * np.sin(i * .8)), k), a))


class Atbash(Scene):
    """5.10: א for ת, ב for ש: the alphabet is folded in two; and throne, כסא, exchanged letter for letter, is tablets, לחת."""
    PAIRS = "אבגדהוזחטיכ", "תשרקצפעסנמל"

    def setup(self):
        t = self.t
        self.f = t("each letter is exchanged") - .2
        self.s = t("Alef for Tav") - .3
        a, b = self.PAIRS
        assert all(a.index(x) == b.index(y) if x in a else b.index(x) == a.index(y) for x, y in zip("כסא", "לחת"))
        self.g = soft(C, 600, 620, 230, 1.7)

    def draw(self, cv, t):
        a, f = self.whole(t, 1.1), float(ease((t - self.f) / 2.0))
        k = float(ease((t - self.s) / 1.0))
        w = float(ease((t - self.s - 1.4) / 2.0))
        self.glow(t, a, (self.g, .3 + 1.4 * w))
        for i, (x, y) in enumerate(zip(*self.PAIRS)):
            xx = C + 750 - 150 * i
            hot = x + y in ("אתבש", "את", "חס", "כל")
            for c, yy, dy in ((x, 170, -30), (y, 330, 30)):
                self.ch(cv, c, xx, yy + dy * (1 - f), 104, a * f * (1 - .45 * w * (not hot)), mix(GOLD, WHITE, .8 * k * hot), .3 + .3 * k * hot)
        S = 210
        a1, b1 = self.row("כסא", C + 420, S), self.row("לחת", C - 420, S)
        for i, (c, d) in enumerate(zip("כסא", "לחת")):
            v = float(ease((t - self.s - .8 - .3 * i) / .8))
            q = float(ease((t - self.s - 1.8 - .4 * i) / 1.2))
            self.ch(cv, c, a1[i], 660, S, a * v)
            self.ch(cv, c, a1[i] + (b1[i] - a1[i]) * q, 660 - 60 * np.sin(np.pi * q), S, a * v * (1 - q) * (q > 0), WHITE)
            self.ch(cv, d, a1[i] + (b1[i] - a1[i]) * q, 660 - 60 * np.sin(np.pi * q), S, a * q, mix(GOLD, WHITE, .7), .5)
        self.en(cv, "throne", C + 420, 790, 54, a * ease((t - self.s - .8) / .8))
        self.en(cv, "tablets", C - 420, 790, 54, a * w)


class LampLight(Scene):
    """6.6: the commandment is a lamp, and the Torah is light."""
    def setup(self):
        t = self.t
        self.a, self.b = t("the commandment is a lamp") - .2, t("the Torah is light") - .2
        self.g1, self.g2 = soft(C + 430, 520, 300, 260, 1.8), soft(C - 260, 760, 1500, 900, 1.2)

    def draw(self, cv, t):
        a, l, d = self.whole(t, 1.1, 1.6), float(ease((t - self.a) / 1.0)), float(ease((t - self.b) / 2.6))
        self.light((self.g1[:, :, None] * np.array([14, 36, 62], np.float32) * l * (1 - .5 * d) + self.g2[:, :, None] * np.array([40, 92, 142], np.float32) * d) * a, t)
        x = C + 430
        p = self.sk.Path()
        p.moveTo(x - 130, 640)
        p.quadTo(x - 100, 720, x, 720)
        p.quadTo(x + 100, 720, x + 130, 640)
        p.close()
        cv.drawPath(p, self.paint((112, 78, 50), a))
        self.flame(cv, x + 96, 640, 140, t, a * l)
        self.orb(cv, C - 260, 800 - 260 * d, 74, a * d, WHITE, 5)
        self.en(cv, "a lamp", x, 800, 56, a * l)


class Within(Scene):
    """6.8: as the form is in matter, so the soul is in the form, and the intellect in the soul."""
    def setup(self):
        t = self.t
        self.s = [t("the nature of the form is in matter") - .2, t("the soul was in the form") - .2, t("the intellect is in the soul") - .2]
        self.g = soft(C, 420, 620, 380, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        m, s, i = [float(ease((t - x) / 1.2)) for x in self.s]
        self.glow(t, a, (self.g, .3 + 1.6 * i))
        for v, r, l, c in ((1.0, 380, "matter", WOOD), (m, 285, "form", mix(WOOD, GOLD, .6)), (s, 190, "soul", GOLD), (i, 92, "intellect", WHITE)):
            for bl, q in ((16, .3), (0, .9)):
                cv.drawCircle(float(C), 430.0, float(r * (.8 + .2 * v)), self.paint(c, a * v * q, bl, 6))
            self.en(cv, l, C, 430 - r + 58, 44, a * v)
        self.orb(cv, C, 455, 30, a * i, WHITE, 6)


class SevenDays(Scene):
    """6.3: the weekdays have only a number, and of each it is said, there was evening and there was morning; the seventh is set apart as far as can be."""
    def setup(self):
        t = self.t
        self.s = [t(c) - .15 for c in ("day one", "day two", "day three", "day four", "day five", "the sixth day")]
        self.z = t("But the seventh") - .2
        self.g = soft(C - 640, 400, 460, 360, 1.7)

    def draw(self, cv, t):
        a, z = self.whole(t, 1.1), float(ease((t - self.z) / 2.0))
        self.glow(t, a, (self.g, 2.1 * z))
        for i, s in enumerate(self.s):
            x, v = C + 780 - 205 * i, float(ease((t - s) / .7))
            r = 74
            rc = self.sk.Rect.MakeLTRB(float(x - r), float(400 - r), float(x + r), float(400 + r))
            cv.drawArc(rc, 90, 180, True, self.paint((206, 160, 82), a * v * (.9 - .3 * z)))         # the day at its left, the evening first at its right
            cv.drawArc(rc, -90, 180, True, self.paint((44, 54, 86), a * v * (.9 - .3 * z)))
            self.en(cv, ("one", "two", "three", "four", "five", "the sixth")[i], x, 552, 48, a * v)
        self.orb(cv, C - 640, 400, 100, a * z, WHITE, 4)
        self.en(cv, "the seventh", C - 640, 640, 60, a * z, GOLD)


class DayNight(Scene):
    """6.7: from Nisan the day grows strong and the night weak, to Tammuz; then the matter turns, until Tishrei, in which they are equal."""
    def setup(self):
        t = self.t
        self.s, self.m, self.z = t("From Nisan the day") - .2, t("the turning of Tammuz") - .1, t("until Tishrei") + .4
        self.g = soft(C, 430, 1000, 380, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        self.glow(t, a, (self.g, .5))
        k = .5 * float(np.clip((t - self.s) / (self.m - self.s), 0, 1)) + .5 * float(np.clip((t - self.m) / (self.z - self.m), 0, 1))
        w = 1560
        n = 96
        for i in range(n):
            u = i / (n - 1)
            if u > k + .004:
                break
            x = C + w / 2 - w * u                                              # the months go from the right
            d = 300 + 110 * np.sin(np.pi * u)
            cv.drawRect(self.sk.Rect.MakeLTRB(float(x - w / n), 90, float(x + 1), float(90 + d)), self.paint((206, 160, 82), a * .85))
            cv.drawRect(self.sk.Rect.MakeLTRB(float(x - w / n), float(90 + d), float(x + 1), 690), self.paint((44, 54, 86), a * .95))
        self.en(cv, "the day", C + w / 2 - 150, 230, 56, a * ease((t - self.s) / 1), (58, 40, 20))
        self.en(cv, "the night", C + w / 2 - 170, 600, 56, a * ease((t - self.s) / 1))
        for l, u in (("Nisan", 0), ("Tammuz", .5), ("Tishrei", 1)):
            self.en(cv, l, C + w / 2 - w * u - (0 if u == .5 else 70 if u == 0 else -70), 770, 54, a * ease((k - u + .03) / .03 if u else (t - self.s) / .8), GOLD)


class Rainbow(Scene):
    """6.2: and I will see it, to remember the everlasting covenant."""
    def setup(self):
        self.s = self.t("The secret of the rainbow") - .2
        self.gr = ground(730, 41, bright=40)
        self.g = soft(C, 900, 1300, 700, 1.4)
        y, x = YX
        r = np.sqrt(((x - C) / 1.45) ** 2 + (y - 860) ** 2)
        u = (r - 470) / 130                                                     # from the inside out: violet to red
        self.b = np.zeros((880, 1920, 3), np.float32)
        for c, m, k, w in ((0, .20, .95, .22), (1, .52, .82, .25), (2, .84, 1.1, .30)):            # blue, green, red
            self.b[:, :, c] = np.exp(-((u - m) / w) ** 2) * k * 112
        self.b[:, :, 2] += 42 * np.exp(-((u - .02) / .12) ** 2)                  # a little violet at the inner edge
        self.b *= np.clip((760 - y) / 160, 0, 1)[:, :, None]
        self.x = np.broadcast_to(x, (880, 1920))

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        k = float(np.clip((t - self.s) / 4.0, 0, 1))
        cut = np.clip((self.x - (C + 1000 - 2300 * k)) / 300, 0, 1)[:, :, None]
        self.light((spread(self.gr, (.42, .56, .52)) + self.g[:, :, None] * np.array([26, 24, 22], np.float32) + self.b * cut * (.85 + .1 * np.sin(t * .8))) * a, t)


class Blasts(Scene):
    """6.13: the sounds in their forms, as he draws them: long; three broken; the trembling one; and the six joined."""
    CUES = (("They are the blast in this", 0), ("three broken blasts in this", 1), ("And next a blast like this", 0), ("the form of a trembling blast", 2))

    def setup(self):
        self.s = [self.t(c) - .1 for c, _ in self.CUES]
        self.last = self.t("comes to six blasts") - .4
        self.g = soft(C, 420, 1000, 360, 2)

    def shape(self, cv, kind, x, y, w, al, k, hot):
        c = mix(GOLD, WHITE, .7 * hot)
        for bl, q, th in ((14, .4, 26), (0, 1, 14)):
            pt = self.paint(c, al * q, bl, th)
            if kind == 0:
                cv.drawLine(float(x + w / 2), float(y), float(x + w / 2 - w * k), float(y), pt)
            elif kind == 1:
                for i in range(3):
                    v = float(ease(k * 3 - i))
                    x0 = x + w / 2 - i * w / 3
                    if v > 0:
                        cv.drawLine(float(x0), float(y), float(x0 - w / 3 * .7 * v), float(y), pt)
            else:
                p = self.sk.Path()
                n = 90
                for i in range(int(n * k) + 1):
                    u = i / n
                    q0 = (float(x + w / 2 - w * u), float(y - 24 * abs(np.sin(u * np.pi * 9))))
                    p.moveTo(*q0) if i == 0 else p.lineTo(*q0)
                cv.drawPath(p, pt)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        z = float(ease((t - self.last) / 1.0))
        self.glow(t, a, (self.g, .6 + .5 * z))
        names = ("the blast", "three broken blasts", "the blast", "the trembling blast")
        for i, ((_, kind), s) in enumerate(zip(self.CUES, self.s)):
            y = 130 + 195 * i
            v = float(ease((t - s) / .5))
            k = float(np.clip((t - s) / (1.6 if kind == 0 else 1.8), 0, 1))
            hot = float(np.clip(1.6 - (t - s) / 2.5, 0, 1)) if t > s else 0
            self.shape(cv, kind, C + 330, y, 900, a * v, k, max(hot, z))
            self.en(cv, names[i], C - 560, y + 16, 52, a * v)


class Wakes(Scene):
    """6.15: every man is as one asleep to the secrets of the Torah, and the shofar's voice wakes him: once, and again, and many times in haste."""
    def setup(self):
        t = self.t
        first = t("in one long voice") - .1
        self.c = [first, t("a second time") - .1, t("Simeon Simeon Simeon") - .1, t("many times in haste") - .1]
        self.w = self.t("force him to wake", end=True) - .6
        self.g = soft(C - 420, 440, 430, 340, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        w = float(ease((t - self.w) / 1.4))
        stir = sum(float(ease((t - s) / .8)) for s in self.c) / 4
        self.glow(t, a, (self.g, .12 + .35 * stir + 1.8 * w))
        hits = [self.c[0]] + [self.c[1]] + [self.c[2] + .5 * i for i in range(3)] + [self.c[3] + .28 * i for i in range(10)]
        for s in hits:
            k = (t - s) / 2.0
            if 0 < k < 1:
                r = 80 + 860 * k
                p = self.sk.Path()
                rc = self.sk.Rect.MakeLTRB(float(C + 700 - r), float(440 - r * .6), float(C + 700 + r), float(440 + r * .6))
                p.addArc(rc, 142, 76)
                cv.drawPath(p, self.paint(GOLD, a * (1 - k) * .8, 0, 5))
        x, y = C + 700, 440                                                     # a horn, its mouth to the sleeper
        p = self.sk.Path()
        p.moveTo(float(x - 70), float(y - 74))
        p.cubicTo(float(x + 40), float(y - 60), float(x + 130), float(y - 10), float(x + 170), float(y + 110))
        p.lineTo(float(x + 146), float(y + 118))
        p.cubicTo(float(x + 100), float(y + 50), float(x + 20), float(y + 30), float(x - 60), float(y + 42))
        p.close()
        cv.drawPath(p, self.paint((132, 104, 72), a))
        cv.drawPath(p, self.paint((196, 164, 116), a * .8, 0, 3))
        self.orb(cv, C - 420, 440, 30 + 22 * w, a * (.16 + .3 * stir + .54 * w), mix(ASH, WHITE, .3 * stir + .7 * w), 4)


class Moon(Scene):
    """6.15: if his moon is lacking it goes on and is lacking more; and if it grows strong it fills, until the utmost wholeness."""
    def setup(self):
        t = self.t
        self.a, self.b, self.z = t("grows weak and is lacking") - .2, t("if his moon grows strong") - .2, t("utmost wholeness is complete") + .6
        self.g = soft(C, 420, 560, 420, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.1, 1.8)
        f = 1 - .93 * float(ease((t - self.a) / max(1, self.b - self.a - .5))) if t < self.b else .07 + .93 * float(ease((t - self.b) / (self.z - self.b)))
        self.glow(t, a, (self.g, .15 + 1.2 * f))
        self.stars(cv, t, a * .5)
        R = 210
        cv.drawCircle(float(C), 420.0, float(R), self.paint((48, 46, 48), a))
        p = self.sk.Path()                                                      # the lit part: a half round, and the edge of the shadow as half an ellipse
        ys = np.linspace(-1, 1, 80)
        edge = np.sqrt(1 - ys ** 2)
        for i, yy in enumerate(ys):
            q = (float(C + R * edge[i]), float(420 + R * yy))
            p.moveTo(*q) if i == 0 else p.lineTo(*q)
        for yy, e in zip(ys[::-1], edge[::-1]):
            p.lineTo(float(C + R * e * (1 - 2 * f)), float(420 + R * yy))
        p.close()
        for bl, q in ((34, .35), (0, 1)):
            cv.drawPath(p, self.paint((240, 230, 204), a * q, bl))


class Gates(Scene):
    """Sefer Yetzirah's 231 gates: the twenty-two letters in a wheel, and a line from every letter to every other; forward and back, twice 231."""
    def setup(self):
        self.s = self.t("all the pairs of the letters") - .3
        self.b = self.t("forward and back") - .1
        self.L = "אבגדהוזחטיכלמנסעפצקרשת"
        self.pairs = [(i, j) for i in range(22) for j in range(i + 1, 22)]
        assert len(self.pairs) == 231
        self.g = soft(C, 430, 640, 400, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.0, 1.6)
        k, b = float(np.clip((t - self.s) / 4.0, 0, 1)), float(ease((t - self.b) / 1.2))
        self.glow(t, a, (self.g, .5 + .8 * k))
        R = 345
        P = [(C + 1.0 * R * np.cos(-np.pi / 2 - 2 * np.pi * i / 22), 430 + R * np.sin(-np.pi / 2 - 2 * np.pi * i / 22)) for i in range(22)]
        n = int(231 * ease(k))
        for i, j in self.pairs[:n]:
            self.line(cv, *P[i], *P[j], a * (.26 + .20 * b), 1.6, mix(GOLD, WHITE, .5 * b))
        for i, c in enumerate(self.L):
            th = -np.pi / 2 - 2 * np.pi * i / 22
            self.ch(cv, c, C + (R + 48) * np.cos(th), 430 + (R + 48) * np.sin(th) + 20, 62, a * ease((t - .05 * i) / .6), mix(GOLD, WHITE, .4))
        self.en(cv, "231", C - 720, 420, 120, a * ease((k - .9) / .1), GOLD)
        self.en(cv, "2 × 231 = 462", C - 720, 510, 56, a * b)
