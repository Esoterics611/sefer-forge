"""The pictures drawn for the Guide pamphlets, on the library animation/. Each waits for words of its pamphlet; `again:` in the yaml tells one over other words."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from animation.parts import *  # noqa: E402,F401,F403
from animation.parts import ASH, C, FIRE, GOLD, IVORY, WHITE, YX, Scene, ease, ground, mix, np, soft, spread  # noqa: E402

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
