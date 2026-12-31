"""Part Three: light, earth, water and the things of the world. Over animation/ (the engine and its parts)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import *  # noqa: E402,F401,F403
from animation.parts import ASH, BLUE, C, FADE, FIRE, GOLD, GREEN, IVORY, RED, W, WHITE, YX, Scene, Steps, ease, ground, mix, noise, np, soft, spread  # noqa: E402,F401


class LightDown(Steps):
    """30.4: from the light of God to the wise soul, the living, the growing; the skies; fire, wind, water, earth."""
    STEPS = [("", "God is high above"), ("the soul that is wise", "through the soul that is wise"), ("the living", "light to the living one"), ("the growing", "raises up the growing one"),
             ("the skies", "the skies came to be"), ("fire", "of the skies fire came"), ("wind", "and wind"), ("water", "and water"), ("earth", "and earth")]

    def places(self):
        return [(C - 260, 75), (C - 260, 190), (C - 260, 300), (C - 260, 405), (C - 260, 520), (C - 620, 700), (C - 230, 745), (C + 160, 745), (C + 550, 700)]

    def r(self, i):
        return [40, 26, 21, 17, 15, 12, 12, 12, 12][i]

    def setup(self):
        super().setup()
        self.gr = ground(800, 23, bright=26)
        self.st = self.t("and the stars and the moon") - .3
        self.top = soft(C - 260, 60, 520, 260, 1.5)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        lit = [float(ease((t - s) / 1.0)) for s in self.s]
        self.light((self.top[:, :, None] * np.array([26, 56, 88], np.float32) * lit[0] + self.g[:, :, None] * np.array([9, 19, 30], np.float32) * .5 + spread(self.gr, (.45, .62, .8)) * lit[8]) * a, t)
        sk = float(ease((t - self.st) / 1.5))
        r = np.random.default_rng(6)
        for i in range(90):
            x, y = r.uniform(60, W - 60), 520 + 70 * r.normal() * .9
            cv.drawCircle(float(x), float(y), float(r.uniform(1, 2.6)), self.paint((236, 226, 206), a * sk * .55))
        self.orb(cv, C + 420, 500, 20, a * sk, GOLD, 4)
        self.orb(cv, C + 640, 540, 13, a * sk, (206, 212, 222), 3)
        src = [None, 0, 1, 2, 3, 4, 4, 4, 4]
        for i in range(1, 9):
            (x0, y0), (x1, y1) = self.p[src[i]], self.p[i]
            self.beam(cv, x0, y0, x1, y1, float(ease((t - self.s[i] + .7) / .8)), a * .9, t, GOLD, 7, 7)
        cols = [WHITE, mix(GOLD, WHITE, .6), GOLD, GREEN, mix(BLUE, WHITE, .4), FIRE, IVORY, BLUE, (150, 118, 80)]
        for i, ((l, _), (x, y)) in enumerate(zip(self.STEPS, self.p)):
            self.orb(cv, x, y, self.r(i), a * lit[i], cols[i], 3.6)
            f = self.font(48, True)
            if l and i < 5:
                self.en(cv, l, x + self.r(i) + 50 + f.measureText(l) / 2, y + 14, 48, a * lit[i])
            elif l:
                self.en(cv, l, x, y + 62, 44, a * lit[i])


class SheGoesUp(Scene):
    """30.4: the soul goes back up by the steps down which the light came, to the light she was hewn from."""
    CUES = ("she will return to her Maker", "And when she says on her way", "in the Garden of Eden", "And you will go to the light")
    END = "the glory within"
    LAST = False

    def setup(self):
        t = self.t
        s = [t(c) - .2 for c in self.CUES]
        self.k = [0, *s, t(self.END, end=True) + .3]
        self.y = [770, 610, 455, 310, 180, 70]
        self.top = soft(C, 40, 620, 330, 1.5)
        self.gr = ground(800, 23, bright=30)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 2.2)
        j = float(np.interp(t, self.k, range(len(self.k))))
        n = len(self.y) - 1
        y = float(np.interp(j, range(n + 1), self.y))
        near = float(ease((j - n + 1.3) / 1.2))
        self.light((self.top[:, :, None] * np.array([26, 58, 92], np.float32) * (1 + .9 * near) + spread(self.gr, (.45, .62, .8)) * (1 - .5 * j / n)) * a, t)
        for i, yy in enumerate(self.y[1:], 1):
            v = float(ease((j - i + .25) / .3))
            w = 420 - 46 * i
            self.ring(cv, C, yy, w, 26, a * (.14 + .55 * v), 3, mix(ASH, GOLD, v))
            if v > 0:
                self.ring(cv, C, yy, w, 26, a * v * .30, 14, GOLD, 12)
        self.orb(cv, C, self.y[-1], 42, a, mix(GOLD, WHITE, .6), 5)
        x = C + 24 * np.sin(t * .9) * (1 - near)
        self.line(cv, x, min(830, y + 200), x, y, a * .16, 9, GOLD)
        self.orb(cv, x, y, 15 + 8 * near, a * (1 - .8 * float(ease((near - .8) / .2))), WHITE, 5)


class Home(SheGoesUp):
    """The same way, at the end of the book."""
    CUES = ("This book asked", "The final purpose of the whole Torah", "The one who serves from love is alive", "And you will go to the light")
    END = "you were hewn from"


class GoldChain(Scene):
    """30.2: the yoke of Torah, which is in truth a chain of gold."""
    def setup(self):
        t = self.t
        self.k = t("which is in truth the chain of gold") - .3
        self.g = soft(C, 400, 900, 300, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = float(np.clip((t - self.k) / 1.8, 0, 1))
        self.glow(t, a, (self.g, .3 + 1.6 * ease(k)))
        n = 15
        pts = []
        for i in range(n):
            u = (i / (n - 1) - .5) * 2
            sag = 250 * (1 - u * u) * float(ease(k)) + 5 * np.sin(t * 1.4 + i * .5) * k
            pts.append((C + 800 * u, 300 + sag))
        bar = 1 - float(ease(k * 2.2))
        if bar > 0:
            cv.drawRoundRect(self.sk.Rect.MakeLTRB(C - 830, 262, C + 830, 338), 30, 30, self.paint((56, 48, 42), a * bar))
            cv.drawRoundRect(self.sk.Rect.MakeLTRB(C - 830, 262, C + 830, 338), 30, 30, self.paint((104, 90, 74), a * bar, 0, 3))
        for i in range(n):
            v = float(ease(k * 2.4 - .5 - .9 * abs(i - n // 2) / (n // 2)))
            if v <= 0:
                continue
            x, y = pts[i]
            x0, y0 = pts[max(0, i - 1)]
            x1, y1 = pts[min(n - 1, i + 1)]
            th = np.degrees(np.arctan2(y1 - y0, x1 - x0))
            cv.save()
            cv.translate(float(x), float(y))
            cv.rotate(float(th))
            rx, ry = (72, 30) if i % 2 == 0 else (72, 13)
            sh = .5 + .5 * np.sin(t * 2.2 - i * .7)
            r = self.sk.Rect.MakeLTRB(-rx, -ry, rx, ry)
            cv.drawOval(r, self.paint(GOLD, a * v * .35, 14, 18))
            cv.drawOval(r, self.paint(mix((176, 132, 62), WHITE, .55 * sh), a * v, 0, 13))
            cv.restore()


class Bat(Scene):
    """31.2: the sun at midday, and an eye that is dim."""
    def setup(self):
        t = self.t
        self.o, self.c = t("whose eyes are dim") - .8, t("The light is hidden") - .2
        self.sun = np.exp(-np.hypot((YX[1] - C) / 1150, (YX[0] + 40) / 620) ** 1.3)
        self.z = t("strength of its brightness") - .5

    def draw(self, cv, t):
        a = self.whole(t, 1.6, 1.8)
        op = float(ease((t - self.o) / .9))
        cl = float(ease((t - self.c) / 1.1))
        self.light(self.sun[:, :, None] * np.array([92, 158, 208], np.float32) * (1.0 + .12 * np.sin(t * .8)) * a, t)
        self.orb(cv, C, 60, 74, a, WHITE, 4)
        h = 118 * op * (1 - .93 * cl)
        cx, cy, w = C, 610, 330
        p = self.sk.Path()
        p.moveTo(cx - w, cy)
        p.cubicTo(cx - w * .45, cy - h * 1.35, cx + w * .45, cy - h * 1.35, cx + w, cy)
        p.cubicTo(cx + w * .45, cy + h * 1.15, cx - w * .45, cy + h * 1.15, cx - w, cy)
        p.close()
        al = a * float(ease((t - self.o + 1.0) / .8))
        dark = self.sk.Rect.MakeLTRB(cx - 560, cy - 230, cx + 560, cy + 230)
        cv.drawOval(dark, self.paint((14, 12, 12), al * .85, 60))
        cv.save()
        cv.clipPath(p, True)
        cv.drawRect(dark, self.paint((92, 84, 74), al))
        cv.drawCircle(cx, cy, 104, self.paint((58, 44, 34), al))
        cv.drawCircle(cx, cy, float(74 - 40 * op), self.paint((10, 8, 8), al))
        cv.drawCircle(cx - 30, cy - 34, 12, self.paint(WHITE, al * .5 * (1 - cl), 4))
        cv.restore()
        cv.drawPath(p, self.paint((150, 134, 112), al, 0, 5))


class Crucible(Scene):
    """31.2: the crucible for silver and the furnace for gold."""
    def setup(self):
        t = self.t
        self.f, self.s, self.p = t("It was in the ore") - 1.2, t("The fire takes away") - .3, t("he alone is worthy") - .4
        self.n1, self.n2 = noise(1760, W, 15, 5, 3, .30, .42), noise(1760, W, 34, 6, 3, .34, .42)
        r = np.random.default_rng(9)
        self.sm = [(r.uniform(-170, 170), r.uniform(0, 1), r.uniform(18, 46), r.uniform(-60, 60)) for _ in range(46)]
        self.g = soft(C, 430, 620, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.6)
        f, s, p = [float(ease((t - x) / d)) for x, d in ((self.f, 2.0), (self.s, 3.0), (self.p, 1.6))]
        fl = flames(self.n1, self.n2, t, 60 + 270 * f * (1 - .5 * p))
        self.light((fl * np.exp(-((YX[1] - C) / 420) ** 4)[:, :, None] + self.g[:, :, None] * np.array([10, 24, 40], np.float32) * (.3 + 1.8 * s)) * a, t)
        q = self.sk.Path()
        q.moveTo(C - 260, 330)
        q.cubicTo(C - 235, 560, C - 170, 690, C - 110, 700)
        q.lineTo(C + 110, 700)
        q.cubicTo(C + 170, 690, C + 235, 560, C + 260, 330)
        q.close()
        cv.save()
        cv.clipPath(q, True)
        cv.drawRect(self.sk.Rect.MakeLTRB(C - 280, 320, C + 280, 710), self.paint((26, 22, 20), a))
        lv = 470
        r = np.random.default_rng(2)
        for i in range(60):                                          # the ore, that melts into one
            x, y, R = C + r.uniform(-210, 210), r.uniform(lv, 700), r.uniform(26, 60)
            cv.drawCircle(float(x), float(y), float(R), self.paint(mix((74, 64, 54), mix(FIRE, GOLD, .5), .75 * s), a * (1 - ease((s - .5) / .5))))
        w = self.sk.Path()
        w.moveTo(C - 300, 720)
        for i in range(31):
            w.lineTo(float(C - 300 + 20 * i), float(lv + 5 * np.sin(i * .8 + t * 2)))
        w.lineTo(C + 300, 720)
        w.close()
        cv.drawPath(w, self.paint(mix(FIRE, mix(GOLD, WHITE, .5), s), a * ease((s - .4) / .6)))
        cv.restore()
        cv.drawPath(q, self.paint((132, 104, 78), a, 0, 8))
        for x, u, R, dx in self.sm:                                   # the dross goes up
            k = ((t - self.s) * .32 + u) % 1
            v = s * (1 - p) * np.sin(np.pi * k)
            cv.drawCircle(float(C + x + dx * k), float(450 - 430 * k), float(R * (.6 + k)), self.paint((66, 60, 56), a * v * .30, 14))
        if p > 0:
            cv.drawOval(self.sk.Rect.MakeLTRB(C - 200, lv - 30, C + 200, lv + 40), self.paint(WHITE, a * p * .5, 26))


class Womb(Scene):
    """31.5: the children struggled within her; and his hand holds the heel."""
    def setup(self):
        t = self.t
        self.st, self.o = t("the children struggled") - .3, t("two peoples from within you") - .2
        self.nm = t("The righteous one is named Jacob") + .6, t("the wicked one is named Esau") + .8
        n = noise(880, W, 9, 31, 4, 1, .5)
        self.skin = np.exp(-(np.abs(np.hypot((YX[1] - C) / 470, (YX[0] - 420) / 360) - 1) / .10) ** 2) * (.6 + .8 * n)
        self.inn = np.exp(-np.hypot((YX[1] - C) / 470, (YX[0] - 420) / 360) ** 4)

    def draw(self, cv, t):
        a = self.whole(t, 1.3)
        s, o = float(ease((t - self.st) / 1.0)), float(ease((t - self.o) / 2.2))
        push = s * (1 - o) * np.sin(t * 5) * .5
        self.light((spread(self.skin, (34, 44, 88)) * (1 - .7 * o) * (1 + .3 * push) + spread(self.inn, (16, 18, 40)) * (1 - .6 * o)) * a, t)
        th = t * (.7 + 1.5 * s * (1 - o)) + .6 * np.sin(t * 2.3) * s
        R = 120 + 90 * s * (.5 + .5 * np.sin(t * 3.1)) * (1 - o)
        ex, ey = C + R * 1.5 * np.cos(th), 420 + R * np.sin(th)
        jx, jy = C - R * 1.3 * np.cos(th + .25), 420 - R * .95 * np.sin(th + .25)
        ex, ey = ex + (C - 560 - ex) * o, ey + (420 - ey) * o
        jx, jy = jx + (C + 560 - jx) * o, jy + (420 - jy) * o
        if o < 1:                                                       # his hand holds on
            p = self.sk.Path()
            p.moveTo(float(jx), float(jy))
            p.quadTo(float((jx + ex) / 2 + 50 * np.sin(t * 4)), float((jy + ey) / 2 + 60), float(ex), float(ey))
            cv.drawPath(p, self.paint(WHITE, a * .55 * (1 - .4 * o), 0, 5))
        self.orb(cv, ex, ey, 34, a, RED, 3.6)
        self.orb(cv, jx, jy, 28, a, WHITE, 4)
        self.en(cv, "Jacob", C + 560, 560, 76, a * ease((t - self.nm[0]) / .6))
        self.en(cv, "Esau", C - 560, 560, 76, a * ease((t - self.nm[1]) / .6))


class Dew(Scene):
    """31.5: the dew of heaven is above him, but not upon him."""
    def setup(self):
        t = self.t
        self.j, self.e = t("Jacob heard May God") + .5, t("The dew of heaven is above") - .3
        self.gr = ground(720, 29, bright=70)
        r = np.random.default_rng(12)
        self.d = [(r.uniform(60, W - 60), r.uniform(0, 1), r.uniform(4, 8), r.uniform(180, 330)) for _ in range(90)]
        self.right = np.clip((YX[1] - C + 60) / 120, 0, 1)
        self.g = soft(C + 480, 700, 560, 260)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.6)
        j, e = float(ease((t - self.j) / 2.0)), float(ease((t - self.e) / 1.2))
        img = spread(self.gr, (.36, .44, .54)) * (1 - self.right[:, :, None] * .0) + spread(self.gr * self.right, (-.02, .34, .05)) * j
        img += self.g[:, :, None] * np.array([12, 40, 30], np.float32) * j
        self.light(img * a, t)
        for x, u, r, y0 in self.d:
            if x > C:                                                # it falls, and where it falls it is green
                k = (t * .33 + u) % 1
                y = 60 + 680 * k * k
                self.orb(cv, x, y, r, a * j * float(ease((1 - k) / .08) * ease(k / .1)), mix(BLUE, WHITE, .6), 2.6)
                g = j * (.4 + .6 * u)
                p = self.sk.Path()
                p.moveTo(float(x), 742)
                p.quadTo(float(x + 6), float(742 - 60 * g), float(x + 16 * np.sin(u * 9 + t * .6)), float(742 - 118 * g))
                cv.drawPath(p, self.paint(GREEN, a * g, 0, 4))
            else:                                                    # it hangs, and does not come down
                y = y0 + 90 + 9 * np.sin(t * 1.1 + u * 9)
                self.orb(cv, x, y, r, a * float(ease(t / 1.2)) * (.7 + .3 * e), mix(BLUE, WHITE, .4), 2.6)
        self.line(cv, C, 140, C, 830, a * .12, 2)


class JacobHouse(Scene):
    """31.6: the intellect, four spirits, twelve thoughts, and one daughter, one thought that strays (the book's figure n31)."""
    def setup(self):
        t = self.t
        self.w, self.m, self.s, self.d = t("Two are high and excellent") - .2, t("And two are lower") - .2, t("divided into twelve") - .3, t("it has one daughter only") - .2
        self.st = t("and which strays") - .3
        self.g = soft(C, 400, 760, 340)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        w, m, s, d = [float(ease((t - x) / 1.0)) for x in (self.w, self.m, self.s, self.d)]
        st = float(np.clip((t - self.st) / 4.5, 0, 1))
        self.glow(t, a, (self.g, .5 + .35 * s))
        x0, y0 = C, 250
        self.orb(cv, x0, y0, 34, a, mix(GOLD, WHITE, .6), 4)
        self.en(cv, "Jacob: the mind that understands", x0, 150, 58, a * ease((t - .5) / .8))
        for i, (dx, v, r) in enumerate(((-170, w, 20), (170, w, 20), (-400, m, 14), (400, m, 14))):
            x, y = x0 + dx * v, y0 + 190 * v
            self.beam(cv, x0, y0, x, y, v, a * .8, t, GOLD, 5, 5)
            self.orb(cv, x, y, r, a * v, GOLD, 3.4)
        self.en(cv, "four spirits", C + 640, 450, 48, a * m)
        for i in range(12):
            v = float(ease((t - self.s - .12 * i) / .8))
            x, y = C + 605 - 110 * i, 660 + 26 * np.cos((i - 5.5) / 5.5 * 1.5)
            sx = x0 + (-170, 170, -400, 400)[(0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 3, 3)[i]]
            self.line(cv, sx, y0 + 190, sx + (x - sx) * v, y0 + 190 + (y - y0 - 190) * v, a * v * .22, 2.5, GOLD)
            self.orb(cv, x, y, 13, a * v, mix(GOLD, WHITE, .25), 3)
        self.en(cv, "twelve thoughts", C, 770, 54, a * s * (1 - .0 * d))
        if d > 0:
            x = C + 60 + 830 * st
            y = 575 + 26 * np.sin(st * 9) + 10 * st
            self.orb(cv, x, y, 13, a * d, mix(BLUE, WHITE, .3), 4)
            self.en(cv, "one thought", min(x, C + 800), y - 36, 46, a * d)


class Apples(Scene):
    """31.9: golden apples stored away inside silver settings (Proverbs 25:11)."""
    def setup(self):
        t = self.t
        self.n = t("golden apples stored") - 1.2
        self.z = t("better than its revealed side", end=True) if False else self.length - 1.5
        self.g = soft(C, 430, 520, 360)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.6)
        k = float(ease((t - self.n) / 7.0))
        R = 150 + 210 * k
        self.glow(t, a, (self.g, .3 + 1.7 * k))
        self.orb(cv, C, 430, R * .60, a * (.05 + .95 * k), mix(GOLD, FIRE, .25), 1.9)
        cv.drawCircle(float(C), 430.0, float(R * .60), self.paint((222, 160, 66), a * k * .62))
        cv.drawCircle(float(C - R * .2), float(430 - R * .22), float(R * .15), self.paint(WHITE, a * k * .55, R * .08))
        rot = t * .22
        sil = (196, 202, 208)
        for i in range(12):                                          # the net: meridians and rows of one ball of fine work
            th = rot + np.pi * i / 12
            w = R * abs(np.cos(th))
            cv.drawOval(self.sk.Rect.MakeLTRB(float(C - w), float(430 - R), float(C + w), float(430 + R)), self.paint(sil, a * (.42 + .4 * abs(np.sin(th))), 0, 3.2))
        for i in range(-5, 6):
            ph = i / 6 * np.pi / 2
            w, y = R * np.cos(ph), 430 + R * np.sin(ph)
            cv.drawOval(self.sk.Rect.MakeLTRB(float(C - w), float(y - w * .09), float(C + w), float(y + w * .09)), self.paint(sil, a * .7, 0, 3))
        for i in range(12):
            for j in range(-5, 6):
                th, ph = rot + np.pi * 2 * i / 12, j / 6 * np.pi / 2
                z = np.sin(th) * np.cos(ph)
                if z > 0:
                    self.orb(cv, C + R * np.cos(th) * np.cos(ph), 430 + R * np.sin(ph) + R * .09 * z, 5 + 2 * k, a * z, sil, 1.8)


class Chambers(Scene):
    """31.9: the lamp that searches all the chambers."""
    def setup(self):
        t = self.t
        s, z = t("And whom does she search") - .6, self.length - 2.6
        self.cells = [(C - 700 + 280 * i, 90 + 250 * j) for j in range(3) for i in range(6)]
        self.path = [0, 1, 7, 6, 12, 13, 14, 8, 2, 3, 9, 15, 16, 10, 4, 5, 11, 17]
        self.tt = np.linspace(s, z, len(self.path))
        r = np.random.default_rng(8)
        self.th = [(r.integers(0, 4), r.uniform(.4, .8)) for _ in range(18)]

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.6)
        j = float(np.interp(t, self.tt, range(len(self.path))))
        i0, i1 = int(np.floor(j)), min(len(self.path) - 1, int(np.floor(j)) + 1)
        f = float(ease(j - i0))
        c = lambda n: (self.cells[n][0] + 0, self.cells[n][1] + 120)      # noqa: E731
        (x0, y0), (x1, y1) = c(self.path[i0]), c(self.path[i1])
        x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        lit = np.exp(-np.hypot((YX[1] - x) / 210, (YX[0] - y) / 175) ** 1.8)
        self.light(lit[:, :, None] * np.array([34, 86, 138], np.float32) * a, t)
        for q, n in enumerate(self.path):
            cx, cy = self.cells[n]
            seen = float(ease(j - q + .6))
            v = .10 + .28 * seen + .6 * float(np.exp(-(np.hypot(x - cx, y - cy - 120) / 170) ** 2))
            cv.drawRect(self.sk.Rect.MakeLTRB(float(cx - 134), float(cy), float(cx + 134), float(cy + 240)), self.paint(mix(ASH, GOLD, .4), a * v, 0, 4))
            k, h = self.th[n]
            col = self.paint(mix(ASH, GOLD, .5), a * v)
            bx, by = cx + 56 * (1 if n % 2 else -1), cy + 232
            if k == 0:
                cv.drawRect(self.sk.Rect.MakeLTRB(float(bx - 34), float(by - 90 * h), float(bx + 34), float(by)), col)
            elif k == 1:
                cv.drawOval(self.sk.Rect.MakeLTRB(float(bx - 30), float(by - 100 * h), float(bx + 30), float(by)), col)
            elif k == 2:
                for m in range(4):
                    cv.drawRect(self.sk.Rect.MakeLTRB(float(bx - 40 + 21 * m), float(by - 100 * h + 9 * (m % 2)), float(bx - 24 + 21 * m), float(by)), col)
            else:
                cv.drawCircle(float(bx), float(by - 34), 32, col)
        self.flame(cv, x, y + 22, 62, t, a, 1.0)


class Key(Scene):
    """32.2: the gates were locked, until he put into our hands the key of thought."""
    def setup(self):
        t = self.t
        self.k, self.tn = t("until the Rav arose") - .3, t("the key of thought") - .1
        self.o = self.tn + 1.0
        self.g = soft(C, 430, 420, 400, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        k, tn, o = float(ease((t - self.k) / 1.8)), float(ease((t - self.tn) / .8)), float(np.clip((t - self.o) / 4.0, 0, 1))
        self.glow(t, a, (self.g, .2 + 3.4 * ease(o)))
        for d in range(4, -1, -1):                                    # gate behind gate
            s = .82 ** d
            q = float(ease(o * 2.2 - .32 * d))
            w, h, cy = 420 * s, 660 * s, 440 + 14 * d
            for sd in (-1, 1):
                p = self.sk.Path()
                xo, xi = C + sd * w, C + sd * w * q * .97
                dy = 60 * q * s
                p.moveTo(float(xo), float(cy - h / 2))
                p.lineTo(float(xi), float(cy - h / 2 + dy))
                p.lineTo(float(xi), float(cy + h / 2 - dy))
                p.lineTo(float(xo), float(cy + h / 2))
                p.close()
                cv.drawPath(p, self.paint(mix((34, 29, 25), (58, 46, 34), d / 5), a))
                cv.drawPath(p, self.paint(mix(ASH, GOLD, .4 + .5 * o), a * .7, 0, 3))
        kx, ky = C + 700 - 640 * k, 470
        al = a * k * (1 - float(ease((o - .1) / .25)))
        if al > .01:
            cv.save()
            cv.translate(float(kx), float(ky))
            cv.scale(1, float(np.cos(tn * 1.25)))
            for b, c, q in ((14, GOLD, .6), (0, mix(GOLD, WHITE, .6), 1)):
                pt = self.paint(c, al * q, b, 16)
                cv.drawCircle(150, 0, 54, pt)
                cv.drawLine(96, 0, -70, 0, pt)
                cv.drawLine(-62, 0, -62, 44, pt)
                cv.drawLine(-24, 0, -24, 34, pt)
            cv.restore()


class Chair(Scene):
    """33.2: the wood is the matter of the chair; when the form comes it is a chair."""
    def setup(self):
        t = self.t
        self.k = t("until its form comes to it") - .2
        self.g = soft(C, 470, 620, 330)
        # (x, y, length, angle) lying; the same pieces standing in a chair
        self.a_ = [(-560, 770, 300, 4), (-210, 790, 300, -3), (150, 780, 300, 6), (520, 772, 300, -5), (-390, 700, 330, 9), (340, 706, 330, -8), (-60, 712, 300, 2), (30, 640, 300, -4), (-20, 800, 300, 0)]
        self.b_ = [(-140, 640, 300, 90), (140, 640, 300, 90), (-70, 600, 270, 90), (206, 600, 270, 90), (-105, 330, 330, 92), (175, 330, 330, 92), (34, 190, 300, 0), (34, 300, 290, 0), (30, 478, 390, 0)]

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        k = float(np.clip((t - self.k) / 2.8, 0, 1))
        self.glow(t, a, (self.g, .4 + 1.5 * ease(k)))
        for i, ((x0, y0, l0, r0), (x1, y1, l1, r1)) in enumerate(zip(self.a_, self.b_)):
            q = float(ease(k * 1.7 - .7 * i / 9))
            x, y, l, r = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 60 * np.sin(np.pi * q), l0 + (l1 - l0) * q, r0 + (r1 - r0) * q
            h = 22 + (12 if i == 8 else 0) * q
            cv.save()
            cv.translate(float(C + x), float(y))
            cv.rotate(float(r))
            R = self.sk.Rect.MakeLTRB(float(-l / 2), float(-h), float(l / 2), float(h * .4))
            cv.drawRoundRect(R, 7, 7, self.paint(GOLD, a * q * .30, 22))
            cv.drawRoundRect(R, 7, 7, self.paint(mix((104, 74, 48), (176, 128, 78), .6 * q), a))
            for m in range(3):
                cv.drawLine(float(-l / 2 + 12), float(-h + 9 + 9 * m), float(l / 2 - 20 * (m + 1)), float(-h + 8 + 9 * m), self.paint((70, 48, 32), a * .5, 0, 2))
            cv.restore()
        self.en(cv, "wood", C - 640, 560, 66, a * (1 - ease(k * 2)))
        self.en(cv, "a chair", C + 520, 420, 66, a * ease((k - .7) / .3))


class Rest(Scene):
    """35: the asking for a purpose comes to rest."""
    def setup(self):
        self.q = np.hypot((YX[1] - C) / 1.0, (YX[0] - 560) * 2.6)
        self.w = np.clip((YX[0] - 330) / 60, 0, 1) * FADE ** .5
        self.still = self.t("he will be at rest") - .5
        self.sky = np.random.default_rng(3)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 2.0)
        s = float(ease((t - self.still) / 3.0))
        ph = self.q / 46 - t * 2.4
        r = np.sin(ph) * np.exp(-self.q / 900) * (1 - s) * np.clip((t * 260 - self.q) / 200, 0, 1)
        self.light((spread(self.w * (24 + 40 * r + 10 * s), (.95, .72, .50))) * a, t)
        self.stars(cv, t, a * (.4 + 1.0 * s), 130, 14, 320)
        g = np.random.default_rng(14)
        for x, y, z in zip(g.uniform(0, W, 90), g.uniform(10, 300, 90), g.uniform(.8, 2.4, 90)):
            cv.drawCircle(float(x), float(340 + (300 - y) * 1.5), float(z * 1.2), self.paint((226, 222, 210), a * s * .45, 1))


class Flames(Scene):
    """36.3: the kind is kept always, each man for a time, and the one who succeeds, always (the book's figure n36)."""
    def setup(self):
        t = self.t
        self.one, self.up = t("the keeping of its single ones") - .2, t("the one who succeeds") - .2
        self.n = 11
        self.g = soft(C, 640, 950, 260)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        self.glow(t, a, (self.g, 1.0))
        T = 1.25
        for i in range(60):
            s = .4 + T * i                                             # each is lit from the one before it, and goes out in its time
            if s > t:
                break
            x = C + 800 - ((i * 160) % 1760)
            life = float(ease((t - s) / .5) * (1 - ease((t - s - 3.6) / 1.0)))
            self.flame(cv, x, 730, 130, t, a * life, i * .7)
            self.line(cv, x, 742, x, 800, a * (.2 + .5 * life), 13, mix(ASH, IVORY, .4))
            if t - s < .8 and i and (i * 160) % 1760:
                q = float(ease((t - s) / .5))
                self.orb(cv, x + 160 * (1 - q), 640 - 30 * np.sin(np.pi * q), 7, a * (1 - q * .8), WHITE, 3)
            if i % 4 == 2:
                k = (t - s - 3.4) / 3.0
                if k > 0:
                    e = float(ease(k))
                    self.orb(cv, x, 640 - 480 * e, 10 + 3 * e, a * min(1, k * 3) * float(ease((t - self.up + 1.5) / 1.0) * .8 + .2), WHITE, 4.5)


class Found(Scene):
    """36.4: I will be found with the one who finds Me."""
    def setup(self):
        t = self.t
        self.s, self.z = t("What a man can become") - .3, t("with the one who finds Me", end=True) + .2
        self.g = soft(C, 430, 520, 300)
        r = np.random.default_rng(7)
        n = 9
        self.p = [(C + 720 - 720 * i / n, 640 - 210 * i / n + (26 * r.uniform(-1, 1) if 0 < i < n else 0)) for i in range(n + 1)]

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        k = float(np.clip((t - self.s) / (self.z - self.s), 0, 1)) * 9
        i = min(8, int(k))
        f = float(ease((k - i) * 1.5))
        (x0, y0), (x1, y1) = self.p[i], self.p[i + 1]
        x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        gx, gy = 2 * C - x, 860 - y
        one = float(ease((k - 8.3) / .7))
        self.glow(t, a, (self.g, .3 + 2.0 * one))
        for m, (px, py) in enumerate(self.p[:i + 1]):
            self.orb(cv, px, py, 4, a * .45, GOLD, 2)
            self.orb(cv, 2 * C - px, 860 - py, 7, a * .45, WHITE, 2.4)
        self.orb(cv, gx, gy, 46 + 20 * one, a, mix(GOLD, WHITE, .6), 5)
        self.orb(cv, x, y, 15, a, WHITE, 4)


class Birth(Scene):
    """36.4: out of the womb into this world; and out of this world."""
    def setup(self):
        t = self.t
        self.b, self.w = t("was made whole when he came out") + .6, t("when he goes out of this world") - .5
        self.e1, self.e2 = [np.hypot((YX[1] - C) / rx, (YX[0] - 430) / ry) for rx, ry in ((230, 210), (640, 390))]
        n = noise(880, W, 12, 41, 4, 1, .5)
        self.n = .7 + .6 * n
        self.out = np.exp(-np.hypot((YX[1] - C) / 1300, (YX[0] - 430) / 700) ** 1.5)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 2.0)
        b, w = float(ease((t - self.b) / 2.2)), float(ease((t - self.w) / 2.6))
        r1 = np.exp(-(np.abs(self.e1 - 1 - .5 * b) / (.10 + .2 * b)) ** 2) * (1 - b)
        r2 = np.exp(-(np.abs(self.e2 - 1 - .5 * w) / (.07 + .2 * w)) ** 2) * (1 - w) * (.25 + .75 * b)
        img = spread(r1 * self.n, (40, 46, 96)) + spread(np.exp(-self.e1 ** 4), (12, 14, 32)) * (1 - b)
        img += spread(r2 * self.n, (70, 74, 70)) + spread(np.exp(-self.e2 ** 4), (26, 34, 44)) * b * (1 - w)
        img += spread(self.out, (70, 140, 196)) * w
        self.light(img * a, t)
        for x, y, c in ((C - 330, 250, IVORY), (C + 350, 560, GREEN), (C + 300, 230, BLUE), (C - 300, 600, GOLD)):
            self.orb(cv, x, y, 9, a * b * (1 - w), c, 3)
        self.orb(cv, C + 8 * np.sin(t * 1.3), 430 + 8 * np.cos(t * 1.1), 20 + 10 * b + 16 * w, a, WHITE, 4)


class Spring(Scene):
    """The Guide 2:12: a spring that flows on every side."""
    def setup(self):
        t = self.t
        self.s, self.f = t("which flows out on every side") - .8, t("those near to it") - .2
        self.gr = ground(-20, 33, bright=46)
        self.q = np.hypot(YX[1] - C, (YX[0] - 430) * 1.7)
        ang = np.arctan2((YX[0] - 430) * 1.7, YX[1] - C)
        self.arm = .5 + .5 * np.cos(ang * 12 + .6 * np.sin(self.q / 90))
        self.n = noise(880, W, 30, 34, 4, 1, .5)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.6)
        R = 40 + 950 * float(np.clip((t - self.s) / 8.0, 0, 1)) ** .8
        wet = 1 / (1 + np.exp((self.q - R) / 30))
        run = np.sin(self.q / 22 - t * 6 + self.n * 5) * .5 + .5
        ch = np.clip(self.arm * 1.7 - .85, 0, 1) * wet
        pool = np.exp(-(self.q / 100) ** 4)
        w = np.clip(ch + pool, 0, 1)
        img = spread(self.gr * (1 - w), (.40, .54, .66)) + spread(self.gr * wet * (1 - w), (-.10, .34, -.10)) + spread(w * (46 + 60 * run), (1.0, .78, .46))
        self.light(img * a * FADE[:, :, None] ** .25, t)
        for i in range(26):
            k = (t * .9 + i / 26) % 1
            th = i * 2.39996
            self.orb(cv, C + 95 * k * np.cos(th), 430 - 90 * np.sin(np.pi * k) + 40 * k * np.sin(th), 5, a * (1 - k) * .9, WHITE, 2.4)


class Cloud(Scene):
    """The Guide 3:51: the bright light of the sun, and the cloud that parts it from him."""
    def setup(self):
        t = self.t
        self.c, self.o = t("is like one who is in a cloudy day") - .3, t("because of the cloud") + 2.2
        self.gr = ground(700, 37, bright=60)
        self.sun = np.exp(-np.hypot((YX[1] - C - 420) / 900, (YX[0] - 150) / 620) ** 1.4)
        n = noise(880, W, 7, 38, 6, 1.6, .55)
        self.cl = np.clip(n * 2.4 - .78, 0, 1) * np.exp(-((YX[0] - 210) / 200) ** 4) * ease(YX[1] / 420) * ease((W - YX[1]) / 420)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.8)
        x = 1900 * (1 - float(ease((t - self.c) / 3.2))) - 1900 * float(ease((t - self.o) / 3.6))
        sh = int(x)
        cl = np.zeros_like(self.cl)
        if abs(sh) < W:
            if sh >= 0:
                cl[:, sh:] = self.cl[:, :W - sh]
            else:
                cl[:, :W + sh] = self.cl[:, -sh:]
        cov = float(np.clip(cl[100:220, int(C + 340):int(C + 500)].mean() * 2.2, 0, 1))
        lit = 1 - .80 * cov
        img = spread(self.sun, (74, 128, 170)) * lit * (1 - .75 * cl[:, :, None]) + spread(cl, (62, 60, 58)) + spread(self.gr, (.42, .66, .78)) * (.30 + 1.5 * lit)
        self.light(img * a, t)
        self.orb(cv, C + 420, 150, 52, a * (1 - .88 * cov), WHITE, 4)
        self.line(cv, C - 260, 748, C - 260, 690, a, 15, mix((40, 36, 32), GOLD, .7 * lit))       # one who stands there
        cv.drawCircle(C - 260, 668, 15, self.paint(mix((40, 36, 32), GOLD, .7 * lit), a))


class Mouth(Scene):
    """37.2: one mouth, and three springs behind it: the intellect, the imagination, habit (the book's figure n37)."""
    def setup(self):
        t = self.t
        self.s = [t("At times that speech follows") + .4, t("and at times the imagination’s") - .2, t("follows no picture at all") - .2]
        self.r = [t("then its matters are divine") - .5, t("then its matters are of the demons") - .5, t("it is only human") - .3]
        self.c = [WHITE, RED, (150, 144, 136)]
        self.l, self.m = ["the intellect", "the imagination", "habit"], ["divine", "of the demons", "human"]
        self.y = [190, 430, 670]
        self.g = soft(C, 430, 900, 360, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        self.glow(t, a, (self.g, .5))
        gx = C - 250
        for i, (s, r, c, y) in enumerate(zip(self.s, self.r, self.c, self.y)):
            v = float(ease((t - s) / 1.0))
            self.orb(cv, C + 680, y, 24, a * v, c, 3.6)
            self.en(cv, self.l[i], C + 680, y + 82, 50, a * v)
            nx = self.s[i + 1] if i < 2 else self.r[0]
            on = float(ease((t - s) / .5) * (1 - ease((t - nx) / .5)))
            rx = self.r[i + 1] if i < 2 else 1e9
            on = max(on, float(ease((t - r) / .5) * (1 - ease((t - rx) / .5))))
            for q in range(16):
                k = (t * .55 + q / 16) % 1
                x = C + 650 + (gx - C - 650) * k
                yy = y + (430 - y) * float(ease(k))
                self.orb(cv, x, yy, 6, a * on, c, 2.4)
                x2 = gx - 60 - 560 * k
                self.orb(cv, x2, 430 + (q % 5 - 2) * 30 * k, 6 * (1 - .4 * k), a * on * (1 - k), c, 2.4)
            self.en(cv, self.m[i], C - 620, 620, 74, a * float(ease((t - r) / .6) * (1 - ease((t - rx) / .4))), mix(IVORY, c, .5))
        for sgn in (-1, 1):                                            # the gates, which are the lips
            op = 34 + 22 * np.sin(t * 6)
            p = self.sk.Path()
            p.moveTo(float(gx + 34), float(430 + sgn * op))
            p.quadTo(float(gx - 26), float(430 + sgn * (op + 26)), float(gx + 10), float(430 + sgn * 210))
            cv.drawPath(p, self.paint(mix(ASH, GOLD, .5), a, 0, 13))


class Ladder(Scene):
    """37.3: one ladder of causes; from its top He is first, and from its foot He is last."""
    def setup(self):
        t = self.t
        self.d, self.f = .6, t("begins with Him") + .2
        self.u, self.l = t("from the last thing that is") - .2, t("He is the last cause of all") - .2
        self.y = np.linspace(90, 790, 9)
        self.g = soft(C, 60, 620, 340, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.7)
        dn = float(np.clip((t - self.d) / (self.f - self.d), 0, 1)) * 8
        up = float(np.clip((t - self.u) / (self.l - self.u), 0, 1)) * 8
        f, l = float(ease((t - self.f) / .6)), float(ease((t - self.l) / .6))
        self.glow(t, a, (self.g, 1.2 + 1.0 * max(f * (1 - ease((t - self.u) / 1)), l)))
        for i, y in enumerate(self.y):
            v = float(ease(dn - i + 1))
            hot = float(np.exp(-abs(up - (8 - i)) / .5)) if 0 < up < 8 else 0
            hot = max(hot, float(np.exp(-abs(dn - i) / .5)) if 0 < dn < 8 else 0)
            if i:
                self.line(cv, C, self.y[i - 1] + 20, C, y - 14, a * v * .35, 5, GOLD)
            self.orb(cv, C, y, 44 if i == 0 else 17 - .6 * i, a * (v if i else 1), mix(GOLD, WHITE, .6 if i == 0 else .7 * hot), 3.4 + 1.4 * hot)
        self.en(cv, "first", C + 330, 115, 96, a * f)
        self.en(cv, "last", C - 330, 115, 96, a * l)


class Loves(Scene):
    """37.5-6: two loves on one beam; and the beam hangs from one of them."""
    def setup(self):
        t = self.t
        self.w, self.v = t("And now the two powers") - .2, t("I will say to you it is true") - .3
        self.g = soft(C, 90, 560, 320, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.8)
        v = float(ease((t - self.v) / 2.2))
        self.glow(t, a, (self.g, .3 + 2.6 * v))
        sw = .15 * np.sin(t * .75) + .06 * np.sin(t * 1.9)
        sw *= 1 - .9 * v
        x0, y0, L = C, 250, 560
        lx, ly, rx, ry = x0 - L * np.cos(sw), y0 - L * np.sin(sw), x0 + L * np.cos(sw), y0 + L * np.sin(sw)
        self.line(cv, lx, ly, rx, ry, a * (.85 - .3 * v), 8, mix(ASH, GOLD, .6))
        self.line(cv, x0, y0, x0, 90, a * .5, 5, mix(ASH, GOLD, .6))
        for x, y, c, r, e in ((lx, ly, WHITE, 40, "the love of God"), (rx, ry, mix(GOLD, FIRE, .3), 34, "the love of his son")):
            for d in (-46, 46):
                self.line(cv, x, y, x + d, y + 190, a * .5, 2.5)
            self.orb(cv, x, y + 230, r, a, c, 4)
            self.en(cv, e, x, y + 345, 54, a * ease((t - 1.0) / .8))
        self.orb(cv, x0, 70, 30 + 22 * v, a * v, WHITE, 5)                 # and then it is seen from what the beam hangs


class War(Scene):
    """38.3: the heart is like a king at war (the book's figure n38)."""
    def setup(self):
        t = self.t
        self.h = t("It is right to help") - .2
        self.g = soft(C, 430, 420, 330)
        r = np.random.default_rng(15)
        self.r = [(r.uniform(0, 1), r.uniform(-330, 330), r.uniform(0, 6)) for _ in range(150)]

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        h = float(ease((t - self.h) / 4.0))
        push = 150 * np.sin(t * .8) * (1 - h) + 330 * h                       # where the line stands
        self.glow(t, a, (self.g, .5 + 1.2 * h))
        for i, (u, dy, p) in enumerate(self.r):
            sd = 1 if i % 2 else -1                                     # white from the right, red from the left
            n = (u * 900 + 60 * np.sin(t * .7 + p)) * (1 - .1 * (sd > 0) * h)
            x = C - push * .5 + sd * (110 + n * .86)
            y = 430 + dy + 14 * np.sin(t * 1.6 + p)
            fade = 1 if sd > 0 else 1 - .55 * h
            self.orb(cv, x, y, 6, a * fade * .85, WHITE if sd > 0 else RED, 2.4)
        kx = C + 40 * np.sin(t * .8) * (1 - h)
        self.orb(cv, kx, 430, 36, a, mix(GOLD, mix(WHITE, GOLD, .3), h), 4)
        k = float(np.clip((t - self.h) / 2.6, 0, 1))
        self.orb(cv, C + 920 - 760 * float(ease(k)), 430 - 90 * np.sin(np.pi * k), 14, a * float(ease(k * 4)), WHITE, 5)


class NightSpeech(Scene):
    """37.7: when a man sleeps his soul speaks to the angel, and the angel to the cherub."""
    def setup(self):
        t = self.t
        self.a_, self.b_ = t("his soul speaks to the angel") - .2, t("and the angel to the cherub") - .2
        self.gr = ground(800, 43, bright=22)
        self.g = soft(C, 120, 560, 280, 1.5)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.6)
        b = float(ease((t - self.b_) / 2.0))
        self.light((self.g[:, :, None] * np.array([30, 40, 46], np.float32) * (.3 + 1.4 * b) + spread(self.gr, (.62, .56, .5))) * a, t)
        self.stars(cv, t, a * .9, 150, 21, 640)
        P = [(C - 60, 745, 12, GOLD, "the soul"), (C + 60, 440, 24, IVORY, "the angel"), (C - 20, 130, 38, WHITE, "the cherub")]
        v = [1.0, float(ease((t - self.a_ + .6) / 1.0)), float(ease((t - self.b_ + .6) / 1.0))]
        for (x, y, r, c, l), q in zip(P, v):
            self.orb(cv, x, y, r * (1 + .06 * np.sin(t * 2 + y)), a * q, c, 4)
            self.en(cv, l, x + 260, y + 14, 56, a * q * ease((t - .8) / .8))
        for i, s in enumerate((self.a_, self.b_)):
            (x0, y0, *_), (x1, y1, *_) = P[i], P[i + 1]
            for q in range(5):
                k = ((t - s) / 2.0 - q * .24)
                if t > s and k > 0:
                    k = k % 1.3
                    if k < 1:
                        e = float(ease(k))
                        self.orb(cv, x0 + (x1 - x0) * e + 30 * np.sin(np.pi * e), y0 + (y1 - y0) * e, 5 + 5 * i + 5 * e, a * np.sin(np.pi * k), WHITE, 3)


class Garment(Scene):
    """40.2: the body is not alive of itself, as clothes are not alive; they move with him who wears them."""
    def setup(self):
        t = self.t
        self.o = t("For if it were alive of itself") - .6
        self.g = soft(C, 430, 520, 380)
        self.gr = ground(800, 47, bright=30)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        o = float(ease((t - self.o) / 2.0))                              # the light goes out of it
        f = float(ease((t - self.o - .8) / 2.4))                         # and it sinks
        x = C + 210 * np.sin(t * .55) * (1 - o)
        self.light((self.g[:, :, None] * np.array([9, 19, 30], np.float32) * (1.2 - .7 * f) + spread(self.gr, (.45, .58, .72))) * a, t)
        lx, ly = x, 400 - 330 * o
        self.orb(cv, lx, ly, 52 - 22 * o, a, WHITE, 4.5)
        w = (1 - f) * 18 * np.sin(t * 2.2)
        top, bot = 210 + 520 * f, 800
        sh, hem = 150 + 40 * f, 230 + 130 * f
        p = self.sk.Path()
        p.moveTo(float(x - 48), float(top))
        p.cubicTo(float(x - 90), float(top + 6), float(x - sh), float(top + 22 * (1 - f)), float(x - sh - 14), float(top + (60) * (1 - f) + 14))
        arm = 270 * (1 - f)
        p.lineTo(float(x - sh - 110 - w - 60 * f), float(top + arm + 30))
        p.lineTo(float(x - sh - 40 - w - 40 * f), float(top + arm + 60 * (1 - f) + 40 * f))
        p.lineTo(float(x - sh + 26), float(top + 150 * (1 - f) + 34 * f))
        p.quadTo(float(x - sh - 10 + w), float((top + bot) / 2 + 40), float(x - hem + w), float(bot))
        for i in range(1, 9):
            p.lineTo(float(x - hem + w + 2 * hem * i / 8), float(bot + (10 if i % 2 else -4)))
        p.quadTo(float(x + sh + 10 + w), float((top + bot) / 2 + 40), float(x + sh - 26), float(top + 150 * (1 - f) + 34 * f))
        p.lineTo(float(x + sh + 40 - w + 40 * f), float(top + arm + 60 * (1 - f) + 40 * f))
        p.lineTo(float(x + sh + 110 - w + 60 * f), float(top + arm + 30))
        p.lineTo(float(x + sh + 14), float(top + 60 * (1 - f) + 14))
        p.cubicTo(float(x + sh), float(top + 22 * (1 - f)), float(x + 90), float(top + 6), float(x + 48), float(top))
        p.quadTo(float(x), float(top + 46 * (1 - f)), float(x - 48), float(top))
        p.close()
        lit = 1 - o
        cv.drawPath(p, self.paint(mix((62, 52, 46), (150, 116, 74), .7 * lit), a * (.94 - .34 * lit)))
        cv.drawPath(p, self.paint(mix(ASH, GOLD, .7 * lit), a * .9, 0, 3.5))
        for d in (-.5, -.15, .22, .56):
            cv.drawLine(float(x + sh * d), float(top + 190 * (1 - f) + 30 * f), float(x + hem * d + w), float(bot - 10), self.paint((40, 33, 28), a * .5, 2, 4))


class Seeing(Scene):
    """40.3-4: the light, the eye, and the sight that is born between them."""
    def setup(self):
        t = self.t
        self.e, self.m = .9, t("that power is a middle thing") - .4
        self.go = t("So three are needed") - .2
        self.sun = np.exp(-np.hypot((YX[1] - C - 640) / 560, (YX[0] - 330) / 480) ** 1.4)
        self.g = soft(C - 560, 440, 480, 300)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.6)
        e, go, m = float(ease((t - self.e) / 1.0)), float(ease((t - self.go) / 1.2)), float(ease((t - self.m) / 1.4))
        self.light((spread(self.sun, (60, 112, 160)) + self.g[:, :, None] * np.array([9, 19, 30], np.float32) * (.2 + 2.0 * m)) * a, t)
        self.orb(cv, C + 640, 330, 66, a, WHITE, 4)
        cx, cy, w, h = C - 560, 440, 260, 34 + 110 * go
        p = self.sk.Path()
        p.moveTo(cx - w, cy)
        p.cubicTo(cx - w * .45, float(cy - h * 1.3), cx + w * .45, float(cy - h * 1.3), cx + w, cy)
        p.cubicTo(cx + w * .45, float(cy + h * 1.15), cx - w * .45, float(cy + h * 1.15), cx - w, cy)
        p.close()
        self.beam(cv, C + 560, 345, cx + 60, cy - 10, float(ease((t - self.go - .3) / 1.4)), a * .9, t, GOLD, 12, 18, .7)
        cv.save()
        cv.clipPath(p, True)
        cv.drawRect(self.sk.Rect.MakeLTRB(cx - 300, cy - 200, cx + 300, cy + 200), self.paint(mix((58, 54, 50), (224, 216, 200), .85 * m), a * e))
        cv.drawCircle(cx, cy, 104, self.paint(mix((50, 42, 36), (150, 104, 56), m), a * e))
        cv.drawCircle(cx, cy, 50, self.paint((10, 9, 9), a * e))
        self.orb(cv, cx + 4, cy - 4, 17, a * m, WHITE, 3.4)
        cv.restore()
        cv.drawPath(p, self.paint(mix(ASH, GOLD, .4 + .5 * m), a * e, 0, 5))
        for l, x, y, v in (("the light", C + 640, 520, go), ("the eye", cx, 660, go), ("the sight", C + 60, 330, m)):
            self.en(cv, l, x, y, 62, a * v)


class Wheat(Scene):
    """40.4: a grain of wheat in the body of the earth."""
    def setup(self):
        t = self.t
        self.b, self.n, self.u, self.z = 1.2, t("by the power of the dust") - .3, t("she nurses the wheat") - .2, t("to bring forth its like") - .3
        self.gr = ground(470, 53, bright=62)
        self.g = soft(C, 640, 380, 200)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.8)
        b, n, u, z = [float(ease((t - x) / d)) for x, d in ((self.b, 1.6), (self.n, 2.0), (self.u, 3.4), (self.z, 1.6))]
        sky = spread(np.clip((480 - YX[0]) / 480, 0, 1) * 1.0, (26, 36, 44)) * u
        self.light((spread(self.gr, (.38, .56, .74)) * (1 - .25 * n) + self.g[:, :, None] * np.array([14, 34, 58], np.float32) * (.3 + 1.5 * n) + sky) * a, t)
        gy = 180 + 460 * b
        for i, c in enumerate(((150, 118, 80), BLUE, IVORY, FIRE)):          # dust and water, wind and fire
            for m in range(10):
                k = (t * .35 + m / 10 + i * .13) % 1
                th = np.pi / 4 + i * np.pi / 2 + .5 * np.sin(m * 2.1)
                d = 420 * (1 - k)
                self.orb(cv, C + d * 1.5 * np.cos(th), gy + .5 * d * np.sin(th), 5, a * n * (1 - .7 * u) * np.sin(np.pi * k), c, 2.6)
        for i in range(7):                                                # roots
            th = np.pi / 2 + (i - 3) * .33
            L = 170 * u * (1 - .1 * abs(i - 3))
            self.line(cv, C, gy + 14, C + L * np.cos(th) * 1.2, gy + 14 + L * np.sin(th) * .8, a * u * .7, 3.5, mix(ASH, GOLD, .4))
        top = gy - 545 * u
        if u > 0:
            self.line(cv, C, gy - 10, C + 8 * np.sin(t), top, a, 6, GREEN)
            for sd, q in ((-1, .45), (1, .62), (-1, .78)):
                y = gy - 545 * u * q
                p = self.sk.Path()
                p.moveTo(C, float(y))
                p.quadTo(float(C + sd * 90 * u), float(y - 90 * u), float(C + sd * 190 * u), float(y + 10))
                cv.drawPath(p, self.paint(GREEN, a * u, 0, 7))
        for i in range(15):
            v = float(ease(z * 2 - i / 15))
            sd = 0 if i == 14 else (1 if i % 2 else -1)
            x, y = C + 8 * np.sin(t) + sd * 24, top + 24 + 22 * (13 - i if i < 14 else -1)
            cv.save()
            cv.translate(float(x), float(y - 40))
            cv.rotate(float(sd * 24))
            cv.drawOval(self.sk.Rect.MakeLTRB(-12, -24, 12, 24), self.paint(GOLD, a * v))
            cv.restore()
        cv.save()
        cv.translate(C, float(gy))
        cv.rotate(18)
        for bl, q in ((16, .5), (0, 1)):
            cv.drawOval(self.sk.Rect.MakeLTRB(-17, -31, 17, 31), self.paint(mix(GOLD, WHITE, .2 + .4 * n), a * q * (1 - .55 * u), bl))
        cv.restore()


class Road(Scene):
    """40.6: no road is left between you and God but one."""
    def setup(self):
        t = self.t
        self.o = 1.4
        self.one = 3.2
        r = np.random.default_rng(31)
        self.p = []
        for i in range(13):
            x1 = C + (i - 6) * 150 + r.uniform(-20, 20)
            self.p.append((x1, r.uniform(.35, .8), r.uniform(-60, 60)))
        self.gr = ground(330, 57, bright=26) * ease((YX[0] - 380) / 480)          # no line of a horizon for the road to cross
        self.top = soft(C, 40, 460, 300, 1.5)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.8)
        o, k = float(ease((t - self.o) / 2.0)), float(np.clip((t - self.one) / 5.0, 0, 1))
        self.light((spread(self.gr * (.4 + .6 * (YX[0] / 880)), (.5, .6, .7)) + self.top[:, :, None] * np.array([26, 58, 92], np.float32) * (.3 + 1.3 * ease(k))) * a, t)
        for x1, end, bend in self.p:
            mid = abs(x1 - C) < 60
            p = self.sk.Path()
            p.moveTo(C, 850)
            g = float(ease(t / 2.5)) * (1.0 if mid else end)
            for s in range(1, 25):
                q = s / 24 * g
                y = 850 - 520 * q
                x = C + ((x1 - C) * 1.6 * q + bend * np.sin(q * 4)) * (0 if mid else 1)
                p.lineTo(float(x), float(y))
            if not mid:
                cv.drawPath(p, self.paint(ASH, a * .55 * (1 - .75 * o), 0, 5))
            else:
                cv.drawPath(p, self.paint(ASH, a * .55, 0, 5))
        y = 850 - 800 * float(ease(k))
        if k > 0:
            self.line(cv, C, 850, C, y, a * .45, 20, GOLD)
            self.line(cv, C, 850, C, y, a, 6, WHITE)
            self.orb(cv, C, y, 14, a, WHITE, 5)
        self.orb(cv, C, 45, 40, a * (.4 + .6 * k), mix(GOLD, WHITE, .6), 5)


class ToTheHand(Steps):
    """40.6: from the intellect to speech, to the will, to the imagination, to the sense, to the deed (the book's figure n40)."""
    STEPS = [("intellect", "And the intellect teaches"), ("speech", "teaches speech"), ("the stirring power", "the stirring power"), ("imagination", "and the stirring power the imagination"), ("the senses", "the imagination the sense"), ("the deed", "to do the commandment")]

    def places(self):
        return [(C - 330 + 0 * i, 90 + 138 * i) for i in range(6)]

    def r(self, i):
        return [34, 28, 24, 21, 18, 26][i]


class ThreeOne(Scene):
    """40.8: the one who understands, the understanding and what is understood are one."""
    def setup(self):
        t = self.t
        self.s, self.z = t("And here they become one") - .5, t("what is understood in act") - .2
        self.g = soft(C, 430, 560, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.9)
        k = float(np.clip((t - self.s) / (self.z - self.s), 0, 1))
        R = 300 * (1 - float(ease(k))) ** 1.1
        th = t * .7 + 9 * k ** 2.4
        one = float(ease((k - .86) / .14))
        self.glow(t, a, (self.g, .5 + 2.6 * one))
        for i, c in enumerate((GOLD, IVORY, mix(BLUE, WHITE, .3))):
            q = th + 2 * np.pi * i / 3
            for m in range(14):
                u = q - .07 * m * (1 + 2 * k)
                self.orb(cv, C + 1.5 * R * np.cos(u), 430 + .8 * R * np.sin(u), 5 * (1 - m / 15), a * .5 * (1 - m / 14) * (1 - one), c, 2)
            self.orb(cv, C + 1.5 * R * np.cos(q), 430 + .8 * R * np.sin(q), 27, a * (1 - .6 * one), c, 3.8)
        self.orb(cv, C, 430, 58, a * one, WHITE, 5)


class SevenSteps(Steps):
    """40.8: desire, learning, speech, intellect, prophecy, finding favor, life eternal (the book's figure n40_madregot)."""
    STEPS = [("life eternal", "to life eternal"), ("finding favor", "prophecy to finding favor"), ("prophecy", "intellect to prophecy"), ("intellect", None),
             ("speech", None), ("learning", None), ("desire", None)]
    UP = True

    def setup(self):
        super().setup()
        self.s[5], self.s[4], self.s[3], self.s[6] = 2.6, 4.0, 5.4, .9          # the three first were said before the picture came
