"""Part Three: the pictures in which letters do the work. Over animation/ (the engine and its parts)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import *  # noqa: E402,F401,F403
from animation.parts import ASH, BLUE, C, FIRE, GOLD, IVORY, PLAIN, RED, VAL, W, WHITE, YX, Scene, Sums, ease, glyphs, ground, mix, noise, np, num, pair, rolled, same, soft, spread  # noqa: E402,F401


class Tongues(Sums):
    """31.2: 1214; and out of the joined letters seventy tongues go out."""
    ROWS = [("צירוף האותיות", "the joining of the letters", "Add up the letters"), ("שבעים לשונות", "seventy tongues", "Then add up the words")]
    TOTAL = "Each comes to one thousand"

    def setup(self):
        super().setup()
        self.go = self.t("which are read as seventy names") - .2

    def fade(self, t):
        return 1 - .72 * float(ease((t - self.go) / 1.5))

    def draw(self, cv, t):
        super().draw(cv, t)
        a = self.whole(t, 1.0)
        for i in range(70):
            k = (t - self.go - .035 * i)
            if k > 0:
                th = 2 * np.pi * (i * .618034 % 1)
                q = float(ease(k / 2.6))
                x, y = C + (260 + 680 * (i % 7 + 3) / 9) * q * np.cos(th) * 1.0, 440 + (120 + 290 * (i % 7 + 3) / 9) * q * np.sin(th)
                self.orb(cv, x, min(y, 838), 5.5, a * float(ease(k / .5)), mix(GOLD, WHITE, .4), 3)


class Smooth(Scene):
    """31.5: חלק, smooth; חלק, a portion: the points change and not a letter."""
    def setup(self):
        t = self.t
        self.a, self.b = t("Jacob calls himself a smooth man") - .2, t("he has a portion") - .3
        self.x = self.row("חלק", C, 400)
        self.g = soft(C, 430, 800, 340)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = float(ease((t - self.b) / 1.0))
        self.glow(t, a, (self.g, .5 + .8 * k))
        for c, x in zip("חלק", self.x):
            self.ch(cv, c, x, 500, 400, a, mix(GOLD, WHITE, .6 * k), .3 + .2 * k, 24)
        v = float(ease((t - self.a) / .7))
        for kind, x, s in (("kamatz", self.x[0], 0), ("kamatz", self.x[1], 0), ("tzere", self.x[0], 1), ("segol", self.x[1], 1)):
            self.mark(cv, kind, x, 510, 330, a * (k if s else v * (1 - k)), WHITE)
        self.en(cv, "smooth", C, 760, 84, a * v * (1 - k))
        self.en(cv, "a portion", C, 760, 84, a * k)


class Acquired(Scene):
    """31.5: זקן, an elder: one who קנה, has acquired."""
    def setup(self):
        t = self.t
        self.b, self.g_ = t("one who has acquired wisdom") - .3, t("If you have acquired knowledge") - .2
        self.p = [(C + 690 * np.sin(i * 2.39996) * (.95 + .25 * ((i * 7) % 10) / 10), 430 + 330 * np.cos(i * 2.39996) * (.95 + .12 * ((i * 3) % 10) / 10)) for i in range(26)]
        self.g = soft(C, 430, 800, 340)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = float(np.clip((t - self.b) / 1.6, 0, 1))
        self.glow(t, a, (self.g, .5 + .7 * ease(k)))
        self.gather(cv, 26, self.p, float(np.clip((t - self.g_) / 5.0, 0, 1)), a * .9, 8)
        self.word(cv, "זקן", C, 330, 230, a * (1 - .45 * ease(k)), GOLD)
        self.en(cv, "an elder", C + 420, 300, 60, a)
        if k > 0:
            self.morph(cv, "זקן", "קנה", k, 330, 230, a * min(1, k * 3), y2=640, goes={1: 0, 2: 1})
            self.en(cv, "has acquired", C + 470, 610, 60, a * ease((k - .5) / .5))


class Measure(Scene):
    """Deuteronomy 31:16-18, as 31.4 sets them: three against three."""
    P = [("וזנה", "he will stray", "וחרה", "My anger will burn", "He will stray", "My anger will burn"), ("ועזבני", "he will forsake Me", "ועזבתים", "I will forsake them", "He will forsake Me", "I will forsake them"),
         ("והפר", "he will break", "והסתרתי", "I will hide", "He will break My covenant", "I will hide My face")]

    def setup(self):
        self.s = [(self.t(a) - .1, self.t(b) - .2) for *_, a, b in self.P]
        self.c = self.t("is the knowledge of Him") - .3
        self.g, self.r = soft(C, 430, 380, 380, 1.5), soft(C + 520, 430, 420, 400, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        h = [float(ease((t - x) / .9)) for x, _ in self.s]
        k = [float(ease((t - y) / .9)) for _, y in self.s]
        c = float(ease((t - self.c) / 1.5))
        dim = 1 - .30 * sum(k)
        self.glow(t, a, (self.g, 2.6 * dim + 2.2 * c))
        for i, (w1, e1, w2, e2, *_) in enumerate(self.P):
            y = 200 + 235 * i
            self.word(cv, w1, C + 560, y, 150, a * h[i] * (1 - .7 * c), mix(RED, ASH, .35 * k[i]), .25)
            self.en(cv, e1, C + 560, y + 66, 46, a * h[i] * (1 - .7 * c))
            self.word(cv, w2, C - 560, y, 150, a * k[i] * (1 - .7 * c), IVORY, .25)
            self.en(cv, e2, C - 560, y + 66, 46, a * k[i] * (1 - .7 * c))
            if k[i] > 0:
                self.line(cv, C + 330, y - 40, C + 330 - 660 * k[i], y - 40, a * k[i] * .35 * (1 - c), 3, ASH)


class Secrets(Scene):
    """31.8: סתרי: סתרים, hidden things; סותרים, things that contradict."""
    def setup(self):
        t = self.t
        self.a, self.b = t("One can read it the hidden") + .4, t("And one can read it the things") + .5
        self.g = soft(C, 430, 900, 360)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        h, c = float(np.clip((t - self.a) / 1.5, 0, 1)), float(np.clip((t - self.b) / 1.5, 0, 1))
        self.glow(t, a, (self.g, .5 + .4 * h + .4 * c))
        self.word(cv, "סתרי", C, 260, 230, a * (1 - .35 * max(h, c)), GOLD)
        if h > 0:
            self.morph(cv, "סתרי", "סתרים", h, 260, 230, a * min(1, 3 * h), cx2=C + 480, y2=640)
            self.en(cv, "hidden things", C + 480, 745, 62, a * ease((h - .5) / .5))
        if c > 0:
            self.morph(cv, "סתרי", "סותרים", c, 260, 230, a * min(1, 3 * c), cx2=C - 480, y2=640)
            self.en(cv, "things that contradict", C - 480, 745, 62, a * ease((c - .5) / .5))


class Eagle(Scene):
    """32.2: נשר, an eagle; נושר, he drops."""
    def setup(self):
        t = self.t
        self.up, self.dr, self.fa = t("he goes up quickly") - .2, t("and drops") - .3, t("and falls") - .2
        self.w = t("With one small letter more") - .2
        self.g = soft(C, 200, 900, 300)
        self.gr = ground(740, 7)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        u, d, f, w = [float(ease((t - s) / x)) for s, x in ((self.up, 1.0), (self.dr, .8), (self.fa, 1.1), (self.w, 1.4))]
        self.light((self.g[:, :, None] * np.array([26, 24, 20], np.float32) * (.6 + u) + spread(self.gr, (.42, .62, .85))) * a, t)
        y = 600 - 400 * u + 30 * d + 420 * f * f - 230 * w
        tilt = -7 * u * (1 - d) + 9 * f * (1 - w)
        cv.save()
        cv.rotate(float(tilt), C, float(y))
        self.morph(cv, "נשר", "נושר", float(np.clip((t - self.dr) / .9, 0, 1)), y, 260, a)
        cv.restore()
        self.en(cv, "eagle", C, 330 if u < .5 else 330, 0.1, 0)
        self.en(cv, "eagle", C + 560, 200, 66, a * u * (1 - d))
        self.en(cv, "he drops", C + 560, 560, 66, a * d)


class Point(Scene):
    """32.3: the letter is as matter, and its point is as form, which moves it: אדם."""
    def setup(self):
        t = self.t
        self.s = [t("A Hebrew letter is only a body") + 1.4, t("as small points") - .1, t("are like the soul of life") - .2]
        self.x = self.row("אדם", C, 330)
        self.gr = ground(735, 9)
        self.g = soft(C, 400, 700, 320)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        v = [float(ease((t - s) / 1.3)) for s in self.s]
        self.light((self.g[:, :, None] * np.array([9, 19, 30], np.float32) * (.3 + 1.3 * v[2]) + spread(self.gr, (.42, .6, .82))) * a, t)
        for i, (c, x) in enumerate(zip("אדם", self.x)):
            up = v[1] if i == 0 else v[2]
            cv.save()
            cv.rotate(float((78 if i % 2 else -82) * (1 - up)), float(x), 660)
            self.ch(cv, c, x, 740 - 230 * up + (14 * np.sin(t * 2 + i) * up), 330, a * (.35 + .65 * up), mix(ASH, mix(GOLD, WHITE, .5), up), .3 * up, 22)
            cv.restore()
            if i < 2:
                p = float(ease((t - (self.s[1] if i == 0 else self.s[2]) + .8) / .9))
                self.mark(cv, "kamatz", x, 300 + 230 * p + (14 * np.sin(t * 2 + i) * up), 300, a * p, WHITE)
        self.en(cv, "man", C, 130, 76, a * ease((t - self.s[2] - 1.2) / .8))


class Mezuzah(Scene):
    """32.3: מזוזה = מזו זה, this from this; and 65 = אדני."""
    def setup(self):
        t = self.t
        self.op, self.cl, self.n = t("Open the word in the middle") - .1, t("And it closes") - .1, t("add up its letters") - .1
        self.s65, self.nm = t("Sixty-five") - .2, t("the number of the name Adonai") - .1
        assert num("מזוזה") == num("אדני") == 65 and "מזו" + "זה" == "מזוזה"
        self.g = soft(C, 430, 800, 340)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = float(ease((t - self.op) / 1.2) * (1 - ease((t - self.cl) / 1.2)))
        n, m = float(ease((t - self.s65) / .6)), float(ease((t - self.nm) / 1.0))
        self.glow(t, a, (self.g, .5 + .5 * k + .6 * m))
        for x in (C - 760, C + 760):                                    # the doorposts
            self.line(cv, x, 60, x, 850, a * .5, 26, (74, 58, 42))
        self.line(cv, C - 790, 60, C + 790, 60, a * .5, 26, (74, 58, 42))
        y = 430 - 150 * m
        xs = self.row("מזוזה", C, 300)
        for i, (c, x) in enumerate(zip("מזוזה", xs)):
            self.ch(cv, c, x + (130 if i < 3 else -130) * k, y, 300, a, mix(GOLD, WHITE, .5 * k + .3 * m), .3, 22)
            self.en(cv, str(VAL[c]), x, y + 100, 46, a * float(ease((t - self.n - .2 * i) / .3)) * (1 - k))
        self.en(cv, "from this", C + 330, 560, 60, a * k)
        self.en(cv, "this", C - 350, 560, 60, a * k)
        self.en(cv, "65", C - 560, y - 20, 110, a * n * (1 - k), GOLD)
        self.word(cv, "אדני", C, 690, 250, a * m, WHITE, .5)
        self.en(cv, "65", C - 560, 670, 110, a * m, GOLD)


class HeadHand(Sums):
    """32.4: 515."""
    ROWS = [("ראש יד", "head, hand", "Head and hand are"), ("תפלה", "prayer", "And prayer is"), ("שני הפכים", "two opposites", "And there is a third")]


class FatherMother(Sums):
    """32.5: 44: father, mother; blood; and with א, man, 45."""
    ROWS = [("אב אם", "father, mother", "And what else is forty-four"), ("דם", "blood", "He weighs the word blood")]

    def setup(self):
        super().setup()
        self.m = self.t("And put the letter that is one") - .2
        self.mz = self.t("and it says man") - .2
        assert num("אדם") == 45

    def draw(self, cv, t):
        k = float(ease((t - self.m) / 1.0))
        if k < 1:
            super().draw(cv, t)
        a = self.whole(t, 1.0)
        if k >= 1:
            self.glow(t, a, (self.g, 1.2))
            self.word(cv, "אב אם", C + 230, self.y[0], self.S, a * .25)
        if k > 0:
            xs = self.row("אדם", C + 230, self.S)
            xd = self.row("דם", C + 230, self.S)
            z = float(ease((t - self.mz) / .6))
            if k >= 1:
                self.ch(cv, "ד", xs[1], self.y[1], self.S, a, WHITE, .5)
                self.ch(cv, "ם", xs[2], self.y[1], self.S, a, WHITE, .5)
            self.ch(cv, "א", xs[0] + 420 * (1 - k), self.y[1], self.S, a * k, WHITE, .5)
            _ = xd
            self.en(cv, "man", C + 230, self.y[1] + 130, 60, a * z)
            self.en(cv, "45", C - 690, self.y[1] - 16, 118, a * z, GOLD)


class Dust(Scene):
    """32.6: 355: העפר, the dust; השכל, the intellect; drawn by one and the same dust."""
    N = 1500

    def setup(self):
        t = self.t
        self.s = [t("he hears a promise in it") - .2, t("The dust three hundred") - .4, t("The intellect the same") - .6]
        self.all, self.hap = t("For all is from it") - .1, t("and happy is he") if False else 0
        assert num("העפר") == num("השכל") == 355
        r = np.random.default_rng(4)
        self.p0 = np.stack([np.sort(r.uniform(120, 1800, self.N)), r.uniform(770, 838, self.N)], 1)
        self.p1, self.p2 = glyphs(self, "העפר", C, 520, 340, self.N), glyphs(self, "השכל", C, 520, 340, self.N, 2)
        self.d = r.uniform(0, 1, self.N)
        self.w = r.uniform(-1, 1, (self.N, 2))
        self.gr = ground(780, 5, bright=40)
        self.g = soft(C, 430, 850, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.6)
        k1 = np.clip((t - self.s[1]) / 1.8, 0, 1)
        k2 = np.clip((t - self.s[2]) / 1.9, 0, 1)
        self.light((self.g[:, :, None] * np.array([9, 19, 30], np.float32) * (.4 + .5 * k1 + .8 * k2) + spread(self.gr, (.5, .66, .82))) * a, t)
        q1, q2 = ease(k1 * 1.5 - .5 * self.d)[:, None], ease(k2 * 1.5 - .5 * self.d)[:, None]
        sw = np.sin(np.pi * q1) * self.w * np.array([120, 90]) + np.sin(np.pi * q2) * self.w * np.array([150, 170])
        p = self.p0 + (self.p1 - self.p0) * q1 + (self.p2 - self.p1) * q2 + sw
        col = mix(mix((150, 128, 96), GOLD, .5 * float(k1)), WHITE, .6 * float(k2))
        pt = self.paint(col, a * .85)
        for x, y in p:
            cv.drawCircle(float(x), float(y), 2.6, pt)
        self.en(cv, "the dust", C, 660, 70, a * ease((k1 - .6) / .4) * (1 - ease(k2 * 3)))
        self.en(cv, "the intellect", C, 660, 70, a * ease((k2 - .6) / .4))
        self.en(cv, "355", C - 720, 480, 124, a * ease((t - self.s[1] - 1.6) / .5), GOLD)


class SonOfEarth(Scene):
    """34.2: אדמה, the earth; אדם stands up out of it."""
    def setup(self):
        t = self.t
        self.up = t("for he is a son of the earth") + .2 if False else .8
        self.g = soft(C, 380, 700, 320)
        self.gr = ground(700, 11, bright=70)
        self.u = 2.2

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        k = float(ease((t - self.u) / 1.8))
        self.light((self.g[:, :, None] * np.array([9, 19, 30], np.float32) * (.3 + 1.1 * k) + spread(self.gr, (.40, .60, .84))) * a, t)
        xa, xb = self.row("אדמה", C, 230), self.row("אדם", C, 330)
        for i, c in enumerate("אדמה"):
            if i < 3:
                x, y, S = xa[i] + (xb[i] - xa[i]) * k, 800 - 330 * k, 230 + 100 * k
                self.ch(cv, c, x, y, S, a * (1 if i < 2 else 1 - ease((k - .4) / .2)), mix(mix(ASH, GOLD, .4), WHITE, .7 * k), .3 * k, 20)
                if i == 2:
                    self.ch(cv, "ם", x, y, S, a * ease((k - .4) / .2), mix(mix(ASH, GOLD, .4), WHITE, .7 * k), .3 * k, 20)
            else:
                self.ch(cv, c, xa[i], 800, 230, a * (1 - .4 * k), mix(ASH, GOLD, .4), .1)
        self.en(cv, "the earth", C + 640, 790, 60, a * ease((t - .5) / .6))
        self.en(cv, "man", C + 640, 430, 70, a * k)


class Inclinations(Scene):
    """37.4: יצרים, inclinations; יצורים, formed things; ציורים, pictures."""
    W_ = [("יצרים", "inclinations"), ("יצורים", "formed things"), ("ציורים", "pictures")]

    def setup(self):
        t = self.t
        self.s = [t("almost one word inclinations") + .9, t("inclinations formed things") + .6, t("formed things pictures") + .8]
        self.y = [215, 460, 705]
        self.g = soft(C, 430, 900, 380)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = [float(np.clip((t - s) / 1.1, 0, 1)) for s in self.s]
        self.glow(t, a, (self.g, .5 + .3 * sum(k)))
        cx = C + 200
        v0 = float(ease((t - .4) / .8))
        self.word(cv, self.W_[0][0], cx, self.y[0], 220, a * v0, mix(GOLD, WHITE, .4 * k[0]))
        if k[1] > 0:
            self.morph(cv, "יצרים", "יצורים", k[1], self.y[0], 220, a * min(1, 3 * k[1]), cx=cx, y2=self.y[1])
        if k[2] > 0:
            self.turn(cv, "יצורים", "ציורים", k[2], self.y[1], 220, a * min(1, 3 * k[2]), y2=self.y[2], cx=cx, lift=.4)
        for (w, e), y, q in zip(self.W_, self.y, (k[0], k[1], k[2])):
            self.en(cv, e, C - 580, y - 20, 68, a * ease((q - .3) / .7))


class AngelSatan(Sums):
    """37.7: 466."""
    ROWS = [("המלאך והשטן", "the angel and the Satan", "The angel and the Satan are"), ("שכל ודמיון", "intellect and imagination", "to intellect and imagination"), ("וזכות וחובה", "and merit and guilt", "And merit and guilt are")]
    TOTAL = "Four hundred and sixty-six"


class Banner(Scene):
    """37.5: נסיון, a trial; נס, a banner."""
    def setup(self):
        t = self.t
        self.up = t("in the sense of the word banner") + .4
        self.g = soft(C, 200, 700, 260)
        self.gr = ground(770, 13)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = float(ease((t - self.up) / 1.6))
        self.light((self.g[:, :, None] * np.array([9, 19, 30], np.float32) * (.4 + 1.6 * k) + spread(self.gr, (.42, .6, .82))) * a, t)
        xs = self.row("נסיון", C, 250)
        for i, (c, x) in enumerate(zip("נסיון", xs)):
            if i > 1:
                self.ch(cv, c, x, 690, 250, a * (1 - .5 * k), GOLD)
        x2 = self.row("נס", C, 290)
        px = C + 175
        if k > 0:
            self.line(cv, px, 700, px, 700 - 600 * k, a * .8, 8, mix(ASH, GOLD, .5))
            p = self.sk.Path()                                          # the cloth
            w, y0 = 390 * k, 700 - 600 * k
            p.moveTo(float(px), float(y0))
            n = 24
            for i in range(n + 1):
                q = i / n
                p.lineTo(float(px - w * q), float(y0 + 16 * np.sin(q * 6 - t * 4) * q))
            for i in range(n, -1, -1):
                q = i / n
                p.lineTo(float(px - w * q), float(y0 + 250 * k + 16 * np.sin(q * 6 - t * 4 + .4) * q))
            p.close()
            cv.drawPath(p, self.paint((92, 66, 40), a * k * .75))
            cv.drawPath(p, self.paint(GOLD, a * k * .5, 0, 3))
        for i, c in enumerate("נס"):
            y = 690 + (308 - 690) * k + (10 * np.sin((px - x2[i]) / 390 * 6 - t * 4) * k)
            self.ch(cv, c, xs[i] + (x2[i] - 25 - xs[i]) * k, y, 250 - 30 * k, a, mix(GOLD, WHITE, k), .3 + .3 * k, 20)
        self.en(cv, "a trial", C + 560, 680, 64, a * (1 - .5 * k))
        self.en(cv, "a banner", C + 480, 240, 68, a * k)


class NamesOpen(Scene):
    """37.7: גמל, גלם; חומר, חמור; נחש: נח, חש."""
    def setup(self):
        t = self.t
        self.a, self.b, self.c = t("Camel and a raw lump") + .8, t("Matter and donkey") + .8, t("at times at rest") - .3
        assert same("גמל", "גלם") and same("חומר", "חמור")
        self.g = soft(C, 430, 950, 380)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        ka, kb, kc = [float(np.clip((t - s) / 1.4, 0, 1)) for s in (self.a, self.b, self.c)]
        self.glow(t, a, (self.g, .5 + .25 * (ka + kb + kc)))
        cx, S = C + 330, 190
        for (x, y_), k, y, e1, e2, s in ((("גמל", "גלם"), ka, 220, "camel", "a raw lump", .4), (("חומר", "חמור"), kb, 460, "matter", "donkey", self.b - 1.4)):
            v = float(ease((t - s) / .7))
            self.word(cv, x, cx, y, S, a * v * (1 - .5 * ease(k)), GOLD)
            self.en(cv, e1, cx + 400, y - 15, 54, a * v)
            if k > 0:
                self.turn(cv, x, y_, k, y, S, a * min(1, 3 * k), cx=cx, cx2=C - 330, lift=.5)
                self.en(cv, e2, C - 330 - 400, y - 15, 54, a * ease((k - .5) / .5))
        v = float(ease((t - self.c + 1.6) / .7))
        self.word(cv, "נחש", cx, 700, S, a * v * (1 - .5 * ease(kc)), GOLD)
        self.en(cv, "serpent", cx + 400, 685, 54, a * v)
        if kc > 0:
            x0, e = self.row("נחש", cx, S), float(ease(kc))
            xl, xr = self.row("נח", C - 150, S), self.row("חש", C - 560, S)
            jit = 16 * np.sin(t * 17) * float(ease((t - self.c - 1.3) / .4))
            for c, i, xe, j in (("נ", 0, xl[0], 0), ("ח", 1, xl[1], 0), ("ח", 1, xr[0], jit), ("ש", 2, xr[1], jit)):
                self.ch(cv, c, x0[i] + (xe - x0[i]) * e + j, 700, S, a * min(1, 3 * kc), mix(GOLD, WHITE, .6), .35)
            self.en(cv, "at rest", C - 150, 800, 48, a * ease((kc - .5) / .5))
            self.en(cv, "swift", C - 560, 800, 48, a * ease((t - self.c - 1.2) / .5))


class Strait(Scene):
    """38.3: מצרים, Egypt; מצר, a strait; and the open place."""
    def setup(self):
        t = self.t
        self.s, self.o = t("there is a narrow place") - .2 if False else 1.6, t("from the strait to the open place") + .9
        self.g = soft(C, 430, 950, 380, 2)
        self.n = noise(880, W, 20, 17, 6, 2.2, .6)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        o = float(ease((t - self.o) / 2.0))
        half = 250 + 900 * o
        d = np.abs(YX[1] - C)
        wall = np.clip((d - half) / 26, 0, 1) * np.clip((884 - YX[0]) / 100, 0, 1)
        edge = np.exp(-((d - half) / 34) ** 2)
        self.light((spread(wall * (16 + 78 * (self.n - .3)), (.5, .64, .8)) + spread(edge * (1 - o), (20, 34, 48)) + self.g[:, :, None] * np.array([12, 26, 40], np.float32) * (.25 + 1.6 * o)) * a, t)
        S = 150 + 110 * o
        xs = self.row("מצרים", C, S, gap=-14 + 70 * o)
        on = float(ease((t - self.s) / .8))
        for i, (c, x) in enumerate(zip("מצרים", xs)):
            h = on * (1 if i < 3 else 0) * (1 - o)
            self.ch(cv, c, x, 470, S, a, mix(GOLD, WHITE, max(.8 * h, .6 * o)), .25 + .4 * h + .2 * o, 18)
        self.en(cv, "Egypt", C, 620, 56, a * (1 - on) * ease((t - .3) / .6))
        self.en(cv, "strait", C, 620, 56, a * on * (1 - o))
        self.en(cv, "the open place", C, 690, 74, a * o)


class Maker(Scene):
    """38.3: יצרם, their inclination; יוצרם, their Maker."""
    def setup(self):
        t = self.t
        self.k = t("The Maker has one letter more") - .2
        self.g = soft(C, 300, 800, 330)

    def draw(self, cv, t):
        a = self.whole(t, .9)
        k = float(np.clip((t - self.k) / 1.5, 0, 1))
        self.glow(t, a, (self.g, .5 + 1.0 * ease(k)))
        dn = float(ease(k))
        y = 430 + 230 * dn
        self.word(cv, "יצרם", C, y, 260, a * (1 - .35 * dn), GOLD)
        self.en(cv, "their inclination", C, y + 100, 62, a * (1 - .2 * dn))
        if k > 0:
            self.morph(cv, "יצרם", "יוצרם", k, 430, 260, a * min(1, 2 * k), y2=300)
            self.en(cv, "their Maker", C, 395, 62, a * ease((k - .6) / .4))


class SixNames(Scene):
    """39.2: והו ילי סיט עלם מהש ללה: שסה יום ולילה מעלה טל, and one י is left."""
    A, B = "והו ילי סיט עלם מהש ללה", "שסה יום ולילה מעלה טל"

    def setup(self):
        t = self.t
        self.n, self.g1, self.z = t("These are the first six") - .2, t("Now join their letters") + .4, t("raising dew") - .2
        self.l, self.d = t("one letter Yud is left") - .3, t("the days of the year") - .2
        pa, pb = [i for i, c in enumerate(self.A) if c != " "], [j for j, c in enumerate(self.B) if c != " "]
        left, self.go = list(pa), {}
        for j in pb:
            q = [i for i in left if self.A[i].translate(PLAIN) == self.B[j].translate(PLAIN)]
            i = min(q, key=lambda i: abs(i - j))
            self.go[i] = j
            left.remove(i)
        assert [self.A[i] for i in left] == ["י"] and len(pa) == 18 and num("שסה") == 365
        self.left = left[0]
        self.xa, self.xb = self.row(self.A, C, 170), self.row(self.B, C, 180)
        self.g = soft(C, 430, 1000, 360, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = float(np.clip((t - self.g1) / (max(3.5, self.z - self.g1)), 0, 1))
        self.glow(t, a, (self.g, .5 + .7 * ease(k)))
        order = sorted(self.go, key=lambda i: self.go[i])
        for i, c in enumerate(self.A):
            if c == " ":
                continue
            v = float(ease((t - self.n - .06 * i) / .5))
            if i == self.left:
                l = float(ease((t - self.l) / .6))
                self.ch(cv, c, self.xa[i], 300, 170, a * v, mix(GOLD, WHITE, l), .3 + .4 * l)
                self.orb(cv, self.xa[i], 235, 9, a * l * 0)
                continue
            m = order.index(i)
            q = float(ease(k * 2.2 - 1.2 * m / 17))
            j = self.go[i]
            x = self.xa[i] + (self.xb[j] - self.xa[i]) * q
            y = 300 + 290 * q - 60 * np.sin(np.pi * q) * (1 if m % 2 else -.4)
            hot = float(np.sin(np.pi * q))
            ch = self.B[j] if q > .5 else c
            self.ch(cv, ch, x, y, 170 + 10 * q, a * v, mix(GOLD, WHITE, max(hot, .4 * q)), .25 + .4 * hot)
        e = float(ease((t - self.z - .6) / .8))
        self.en(cv, "365, day and night, raising dew", C, 725, 72, a * e)
        d = float(ease((t - self.d) / .6))
        self.en(cv, "365", self.xb[1], 815, 74, a * d, GOLD)


class Pillars(Scene):
    """39.2: עמוד הענן, נענוע הדם; עמוד האש, הוד עם אש: the same letters."""
    def setup(self):
        t = self.t
        self.c, self.f = t("A pillar of cloud") - .3, t("and a pillar of fire by") - .3
        self.k1, self.k2 = t("comes the moving of the blood") - .2, t("of the pillar of fire is splendor") + 1.0
        assert same("עמוד הענן", "נענוע הדם") and same("עמוד האש", "הוד עם אש")
        self.n1, self.n2 = noise(1760, W, 14, 21, 6, 1.0, .55), noise(1760, W, 22, 22, 6, .7, .6)
        self.gr = ground(800, 19, bright=34)
        self.night = float(self.t("the night became for them") - .2)

    def pillar(self, x, w):
        return np.exp(-np.abs((YX[1] - x) / w) ** 3) * np.clip((830 - YX[0]) / 60, 0, 1)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.6)
        c, f = float(ease((t - self.c) / 1.6)), float(ease((t - self.f) / 1.6))
        day = float(ease((t - self.night) / 2.0))
        n1, n2 = rolled(self.n1, t * 26), rolled(self.n2, t * 190)
        img = spread(self.pillar(C + 480, 200 + 20 * np.sin(YX[0] / 90 + t)) * np.clip(n1 * 1.9 - .35, 0, 1.2), (120, 112, 100)) * c
        fl = self.pillar(C - 480, 190 + 26 * np.sin(YX[0] / 60 - t * 2)) * np.clip(n2 * 2.3 - .5, 0, 1.3)
        img += np.stack([fl ** 2.4 * 40, fl ** 1.3 * 118, fl * 208], -1) * f
        img += spread(self.gr, (.42, .56, .74)) * (1 + 2 * day)
        img += soft(C, 700, 1300, 700, 2)[:, :, None] * np.array([26, 44, 60], np.float32) * day
        self.light(img * a, t)
        self.stars(cv, t, a * (1 - day), low=600)
        k1, k2 = float(np.clip((t - self.k1) / 1.8, 0, 1)), float(np.clip((t - self.k2) / 1.8, 0, 1))
        for x, v, k, A, B, ea, eb, col in ((C + 480, c, k1, "עמוד הענן", "נענוע הדם", "the pillar of cloud", "the moving of the blood", IVORY), (C - 480, f, k2, "עמוד האש", "הוד עם אש", "the pillar of fire", "splendor with fire", WHITE)):
            r = self.sk.Rect.MakeLTRB(float(x - 440), 350, float(x + 440), 610)
            cv.drawRect(r, self.paint((16, 14, 13), a * v * .55, 40))
            self.turn(cv, A, B, k, 500, 170, a * v, cx=x, col=col, lift=.6)
            self.en(cv, ea, x, 590, 50, a * v * (1 - ease(k * 3)), WHITE)
            self.en(cv, eb, x, 590, 50, a * ease((k - .7) / .3), WHITE)


class Pines(Scene):
    """40.7: כלה: He completed; and it is the word of one who pines."""
    def setup(self):
        t = self.t
        self.b = t("and to pine") - .2
        self.go = t("My soul longs") - .2 if False else self.b + 1.2
        self.g, self.far = soft(C + 260, 480, 520, 300), soft(C - 620, 260, 420, 330, 1.5)

    def draw(self, cv, t):
        a = self.whole(t, 1.1, 1.8)
        k = float(ease((t - self.b) / 1.2))
        g = float(ease((t - self.go) / 4.5))
        self.glow(t, a, (self.g, .5 + .3 * k), (self.far, 2.4 * k + 1.6 * g))
        self.word(cv, "כלה", C + 260, 560, 360, a, mix(GOLD, WHITE, .5 * k), .3 + .3 * k)
        self.en(cv, "He completed", C + 260, 720, 78, a * (1 - k))
        self.en(cv, "she pines", C + 260, 720, 78, a * k)
        self.orb(cv, C - 620, 260, 34 + 10 * g, a * k, mix(GOLD, WHITE, .5), 5)
        for i in range(16):
            q = (g * 1.6 - .6 * i / 16)
            if 0 < q < 1.05 and k > .5:
                q = float(ease(q))
                self.orb(cv, C + 100 + (-720) * q, 440 - 180 * q - 90 * np.sin(np.pi * q), 6, a * (1 - .3 * q), WHITE, 3)


class Shins(Scene):
    """32.6: ש on the two sides of the box, ד in the straps of the head, י in the strap of the hand: שדי (the book's figures n32)."""
    def setup(self):
        t = self.t
        self.s3, self.s4 = t("with three heads") - .3, t("and with four") - .2
        self.d, self.y, self.w = t("the form of Dalet is drawn") - .2, t("the form of Yud is drawn") - .2, t("And the whole is") - .2
        self.g = soft(C, 380, 900, 380, 2)

    def shin(self, cv, x, y, s, n, al, col):
        """The letter as it stands out of the leather: a floor and n heads."""
        if al <= .004:
            return
        for bl, q, w in ((16, .45, 30), (0, 1, 20)):
            pt = self.paint(col, al * q, bl, w * s)
            top, bot = y - 105 * s, y + 95 * s
            p = self.sk.Path()
            half = 100 * s
            for i in range(n):
                u = (i / (n - 1) - .5) * 2
                p.moveTo(float(x + u * half * 1.12), float(top))
                p.quadTo(float(x + u * half * 1.05), float(y + 20 * s), float(x + u * half * .45), float(bot))
            cv.drawPath(p, pt)
            cv.drawLine(float(x - half * .5), float(bot), float(x + half * .5), float(bot), pt)
            for i in range(n):
                u = (i / (n - 1) - .5) * 2
                cv.drawCircle(float(x + u * half * 1.12), float(top), float(15 * s), self.paint(col, al * q, bl))

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.6)
        d, y, w = [float(ease((t - s) / 1.2)) for s in (self.d, self.y, self.w)]
        turn = float(ease((t - self.s4) / 1.4))
        self.glow(t, a, (self.g, .4 + .8 * w))
        bx, by, S = C + 380 + 60 * w, 330, 190
        q = 1 - .30 * max(d, 0) * (1 - w)
        # the box, that turns from its one side to the other
        cs = abs(np.cos(np.pi * turn))
        for sg, off in ((1, 0),):
            cv.drawRect(self.sk.Rect.MakeLTRB(float(bx - S * max(.06, cs)), by - S, float(bx + S * max(.06, cs)), by + S), self.paint((30, 26, 24), a))
            cv.drawRect(self.sk.Rect.MakeLTRB(float(bx - S * max(.06, cs)), by - S, float(bx + S * max(.06, cs)), by + S), self.paint((92, 80, 66), a, 0, 4))
        cv.drawRect(self.sk.Rect.MakeLTRB(float(bx - S - 46), by + S, float(bx + S + 46), by + S + 34), self.paint((30, 26, 24), a))
        cv.drawRect(self.sk.Rect.MakeLTRB(float(bx - S - 46), by + S, float(bx + S + 46), by + S + 34), self.paint((92, 80, 66), a, 0, 4))
        cv.save()
        cv.translate(float(bx), 0)
        cv.scale(float(max(.04, cs)), 1)
        v = float(ease((t - self.s3) / .8))
        self.shin(cv, 0, by, 1.25, 3 if turn < .5 else 4, a * (.35 + .65 * v), mix((120, 104, 84), mix(GOLD, WHITE, .5 * w), max(v, w)))
        cv.restore()
        # ד in the knot of the strap, י at the end of the strap of the hand
        x2, x3 = C - 170, C - 610
        for bl, k, wd in ((16, .4, 34), (0, 1, 24)):
            c = mix((58, 50, 44), mix(GOLD, WHITE, .4), .35 + .65 * w)
            if d > 0:
                pt = self.paint(c if not bl else GOLD, a * k * (1 if not bl else w), bl, wd)
                p = self.sk.Path()
                p.moveTo(float(x2 - 140), 210)
                p.lineTo(float(x2 - 140 + 280 * min(1, d * 2)), 210)
                cv.drawPath(p, pt)
                if d > .5:
                    cv.drawLine(float(x2 + 96), 210, float(x2 + 96), float(210 + 300 * (d - .5) * 2), pt)
            if y > 0:
                pt = self.paint(c if not bl else GOLD, a * k * (1 if not bl else w), bl, wd)
                p = self.sk.Path()
                p.moveTo(float(x3 - 70), 214)
                p.quadTo(float(x3 + 62 * y), 196, float(x3 + 52 * y), float(214 + 60 * y))
                p.quadTo(float(x3 + 46 * y), float(214 + 120 * y), float(x3 + 6), float(214 + 150 * y))
                cv.drawPath(p, pt)
        for l, x, v in (("on the head", bx, 1.0), ("the straps of the head", x2, d), ("the strap of the hand", x3, y)):
            self.en(cv, l, x, 625, 46, a * v * (1 - w))
        self.word(cv, "שדי", C, 800, 210, a * w, WHITE, .5)


class Wings(Scene):
    """32.3 (Isaiah 6:2): two over the face, two over the feet, and with two it flies."""
    def setup(self):
        t = self.t
        self.f, self.b, self.y = t("With two it covers its face") - .2, t("And with two it covers its feet") - .2, t("And with two it flies") - .3
        self.g1, self.g2 = soft(C, 170, 330, 200, 1.6), soft(C, 700, 330, 180, 1.6)

    def wing(self, cv, x, y, sd, ang, L, al, col):
        """A wing of light from (x, y): feathers as long strokes, fanned from the shoulder."""
        for i in range(13):
            u = i / 12
            th = np.radians(ang + 62 * u)
            l = L * (1 - .52 * u)
            x1, y1 = x + sd * l * np.cos(th), y - l * np.sin(th)
            cx, cy = x + sd * l * .55 * np.cos(th + .35), y - l * .55 * np.sin(th + .35)
            p = self.sk.Path()
            p.moveTo(float(x), float(y))
            p.quadTo(float(cx), float(cy), float(x1), float(y1))
            cv.drawPath(p, self.paint(col, al * .20, 12, 16))
            cv.drawPath(p, self.paint(mix(col, WHITE, .35 * (1 - u)), al * (.85 - .45 * u), 0, 6.5 - 3 * u))

    def draw(self, cv, t):
        a = self.whole(t, 1.4, 1.8)
        f, b, y = [float(ease((t - s) / 1.4)) for s in (self.f, self.b, self.y)]
        rev = y * (.5 + .5 * np.sin(t * 1.9))
        self.glow(t, a, (self.g1, (1.6 + 1.6 * rev)), (self.g2, 1.0 + .8 * rev))
        self.orb(cv, C, 190, 42, a, WHITE, 5)                              # what is hidden above, and what is hidden beneath
        self.orb(cv, C, 700, 28, a, GOLD, 4)
        for sd in (-1, 1):
            self.wing(cv, C + sd * 40, 330, sd, 74 + 22 * f - 16 * rev, 330, a * (.3 + .7 * f), GOLD)
            self.wing(cv, C + sd * 40, 540, sd, -128 - 20 * b + 12 * rev, 320, a * (.3 + .7 * b), GOLD)
            self.wing(cv, C + sd * 56, 450, sd, -14 + 30 * y + y * (17 * np.sin(t * 3.4)), 760 * (.35 + .65 * y), a * (.25 + .75 * y), IVORY)
