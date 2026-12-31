"""The pictures of the Names (secrets 10-14 of the first part)."""
from kit import *  # noqa: F401,F403
from kit import Kit, C, W, GOLD, WHITE, IVORY, ASH, BLUE, FIRE, FADE, YX, PLAIN, VAL, ease, mix, soft, noise, num, same, pair, flames, np


class IWillBe(Kit):
    """12.3: אהיה אשר אהיה: the one described and what describes Him are the same. The second comes to the first, and is it."""
    def setup(self):
        t = self.t
        self.s = [t("I will be what") - .3, t("what I will be") - .1, t("what I will be", .5)]
        self.first, self.second, self.same = t("The first name") - .1, t("the second name") - .1, t("the very same") - .3
        self.g = soft(C, 440, 560, 300)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.0), ease((t - self.same) / 2.0)
        self.glow(t, a, (self.g, .4 + 1.6 * k))
        S, d = 190, 560 * (1 - k)
        f = ease((t - self.first) / .5) * (1 - ease((t - self.second) / .5))
        s = ease((t - self.second) / .5) * (1 - k)
        for i, (w, x, v) in enumerate((("אהיה", C + d, f), ("אשר", C, 0), ("אהיה", C - d, s))):
            q = ease((t - self.s[i]) / .6)
            al = a * q * ((1 - k) if i == 1 else 1)
            if i == 2:
                al *= 1 - .999 * ease((k - .9) / .1)
            self.word(cv, w, x, 500, S + 70 * k * (i != 1), al, mix(GOLD, WHITE, .6 * max(v, k)), .3 + .3 * k)
        self.en(cv, "what", C, 600, 46, a * ease((t - self.s[1]) / .6) * (1 - k))
        for x in (C + d, C - d):
            self.en(cv, "I will be", x, 600 + 20 * k, 46, a * (1 if k < .9 or x > C - 1 else 0) * ease((t - self.s[0 if x >= C else 2]) / .6))


class SixWorks(Kit):
    """1.53.2 (the book's figure n12_maasim): fire melts and hardens, cooks and burns, whitens and blackens; by one quality, heat."""
    def setup(self):
        t = self.t
        self.w = [("melts", C + 560, 200, t("Fire melts")), ("hardens", C - 560, 200, t("and hardens")), ("cooks", C + 680, 460, t("It cooks")), ("burns", C - 680, 460, t("it burns")),
                  ("whitens", C + 560, 720, t("It whitens")), ("blackens", C - 560, 720, t("it blackens"))]
        self.six, self.one = t("six different things") - .3, t("by one quality") - .2
        self.f1, self.f2 = noise(1760, 700, 6, 5, 4, .5, .45), noise(1760, 700, 14, 6, 3, .5, .45)
        yy, xx = np.mgrid[0:880, 0:W].astype(np.float32)
        self.u, self.x = (690 - yy[:, 610:1310]) / 470, np.abs(xx[:, 610:1310] - C)
        self.g = soft(C, 480, 520, 380, 1.5)

    def draw(self, cv, t):
        a, o = self.whole(t, 1.2), ease((t - self.one) / 1.2)
        y = np.arange(880)
        r = lambda v: np.abs((y + int(t * v)) % 3518 - 1759)                   # noqa: E731
        n = self.f1[r(230)] * .6 + self.f2[r(380)] * .4
        half = 150 * np.clip(np.sin(np.pi * np.clip(self.u, 0, 1) ** .62), 0, 1)
        f = ease((half * (.35 + 1.3 * n) - self.x) / 70) * (self.u > 0)
        c = ease((half * (.08 + .7 * n) - self.x) / 60) * (self.u > 0)
        img = self.g[:, :, None] * np.array([16, 44, 82], np.float32) * (1 + .8 * o)
        img[:, 610:1310] += f[:, :, None] * np.array([24, 88, 200], np.float32) + c[:, :, None] * np.array([60, 80, 34], np.float32)
        self.light(img * a, t)
        for s, x, yy, t0 in self.w:
            v = ease((t - t0) / .5)
            hot = np.exp(-max(0, t - t0 - .3) / .8)
            self.en(cv, s, x, yy, 72, a * v * (1 - .45 * o), mix(IVORY, FIRE, .7 * hot))
            for i in range(16):
                k = i / 15
                px, py = C + (x - C) * (.24 + .52 * k), 470 + (yy - 20 - 470) * (.24 + .52 * k)
                cv.drawCircle(float(px), float(py), 2.6, self.paint(GOLD, a * v * .7 * (.4 + .6 * np.sin(t * 3 - i * .5) ** 2)))
        self.en(cv, "heat", C, 790, 74, a * o, GOLD)


class AlefLamed(Kit):
    """12.5 (the book's figure n12_el): א is one, before all; ל is thirty, three tens, the three parts of being. Reversed they are לא, no."""
    def setup(self):
        t = self.t
        self.three, self.thirty = t("three parts of existence") - .2, t("Three tens are thirty") - .1
        self.one, self.rev, self.back = t("the first letter") - .2, t("Turn the two letters") - .1, t("they say no", end=True) + 1.2
        self.g, self.r = soft(C, 430, 620, 330), self.row("אל", C, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        th, f = ease((t - self.thirty) / 1.2), ease((t - self.one) / 1.0)
        k = ease((t - self.rev) / 1.2) * (1 - ease((t - self.back) / 1.2))
        self.glow(t, a, (self.g, .5 + .7 * f))
        xa, xl = self.r
        S, y = 330, 540
        col = mix(GOLD, (170, 110, 96), k)
        lift = 120 * np.sin(np.pi * k)
        x = xa + (xl - xa) * k
        self.ch(cv, "א", x, y - lift, S, a, mix(col, WHITE, .6 * f * (1 - ease((t - self.rev) / .5))), .35)
        self.ch(cv, "ל", xl + (xa - xl) * k, y + lift, S, a * th, col)
        for i in range(3):                                        # three tens, that become the thirty
            v = ease((t - self.three - .45 * i) / .6)
            xx = xl - 25 - i * 165
            self.ch(cv, "י", xx + (xl - xx) * th, 520 - 30 * np.sin(np.pi * th), 200, a * v * (1 - th), GOLD)
            self.en(cv, "10", xx, 610, 46, a * v * (1 - ease(th / .4)))
        self.en(cv, "1", xa, 660, 54, a * f * (1 - ease((t - self.rev) / .4)))
        self.en(cv, "30", xl, 660, 54, a * th * (1 - ease((t - self.rev) / .4)))
        self.en(cv, "no", C, 670, 62, a * k)


class InFull(Kit):
    """12.6: the Name written by the names of its letters, יוד הא וו הא, is 44; and so is דם, blood."""
    FULL = "יוד הא וו הא"
    assert num(FULL) == num("דם") == 44

    def setup(self):
        t = self.t
        self.full = t("when each of its letters") - .2
        self.blood = t("in number to blood") - .2
        self.g, self.lo = soft(C, 330, 760, 260), soft(C, 700, 330, 180)
        self.x0, self.x1 = self.row("יהוה", C, 260), self.row(self.FULL, C, 210)

    def draw(self, cv, t):
        a, k, b = self.whole(t, 1.0), ease((t - self.full) / 1.6), ease((t - self.blood) / 1.0)
        self.light((self.g[:, :, None] * np.array([9, 19, 30], np.float32) * (.6 + .4 * k) + self.lo[:, :, None] * np.array([12, 14, 64], np.float32) * b) * a, t)
        head = {0: 0, 4: 1, 7: 2, 10: 3}                          # the letter of the Name each spelling opens with
        for i, c in enumerate(self.FULL):
            if c == " ":
                continue
            if i in head:
                x = self.x0[head[i]] + (self.x1[i] - self.x0[head[i]]) * k
                self.ch(cv, c, x, 440 - 60 * k, 260 - 50 * k, a, mix(GOLD, WHITE, .5 * k))
            else:
                j = max(h for h in head if h < i)
                self.ch(cv, c, self.x1[j] + (self.x1[i] - self.x1[j]) * k, 380, 210, a * ease((k - .4) / .6), GOLD)
            self.en(cv, str(VAL[c]), self.x1[i], 465, 42, a * .8 * ease((t - self.blood + .8 - .07 * i) / .3))
        self.en(cv, "44", C - 700, 365, 84, a * b, GOLD)
        self.word(cv, "דם", C, 730, 230, a * b, (214, 88, 74), .5)
        self.en(cv, "44", C - 330, 715, 84, a * b, GOLD)
        self.en(cv, "blood", C + 330, 712, 60, a * b)


class Flame(Kit):
    """12.6: שלהבתיה "היא שלהבת י"ה": the last word of the verse is two, a flame, and His name."""
    def setup(self):
        t = self.t
        self.fire, self.part, self.w = t("Its sparks") - .2, t("the flame of Yah", 2) - .2 if self.has2() else t("sparks of fire", end=True), t("many waters") - .1
        self.n1, self.n2 = noise(1760, W, 15, 5, 3, .30, .42), noise(1760, W, 34, 6, 3, .34, .42)
        r = np.random.default_rng(1)
        self.sp = np.stack([r.uniform(200, 1720, 90), r.uniform(0, 1, 90), r.uniform(.12, .3, 90), r.uniform(0, 6.3, 90)], 1)
        self.wave = soft(C, 900, 1200, 240, 2)

    def has2(self):
        try:
            self.at("the flame of Yah", 2)
            return True
        except ValueError:
            return False

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        k, w = ease((t - self.part) / 1.5), ease((t - self.w) / 2.0)
        after = ease((t - self.w - 3.0) / 3.0)
        tall = 300 + 130 * ease((t - self.fire) / 1.5) - 300 * w * (1 - after)
        img = flames(self.n1, self.n2, t, tall)
        if w > 0:                                                 # many waters come over it, and it burns
            y = YX[0]
            top = 700 + 14 * np.sin(YX[1] / 90 + t * 1.6) + 10 * np.sin(YX[1] / 37 - t * 2.3) + 160 * (1 - w) + 130 * after
            img += (np.clip((y - top) / 60, 0, 1) * FADE ** .4)[:, :, None] * np.array([78, 48, 22], np.float32) * w
        self.light(img * a, t)
        S = 250
        A, B = "שלהבתיה", "שלהבת"
        xs = self.row(A, C, S)
        for i, c in enumerate(A):
            d = 70 * k * (1 if i < 5 else -1)
            y = 440
            col = mix(mix(GOLD, FIRE, .55 * k), WHITE, 0) if i < 5 else mix(GOLD, WHITE, .75 * k)
            self.ch(cv, c, xs[i] + d, y, S, a, col, .35 + .3 * k, 20)
        self.en(cv, "a flame", (xs[0] + xs[4]) / 2 + 70, 560, 56, a * k)
        self.en(cv, "of Yah", (xs[5] + xs[6]) / 2 - 70, 560, 56, a * k)
        for x, p, v, q in self.sp:
            z = (p + t * v) % 1
            cv.drawCircle(float(x + 24 * np.sin(t * 2 + q)), float(860 - 700 * z), float(3.2 * (1 - z) + .8), self.paint(FIRE, a * (1 - z) * .9 * ease((t - self.fire) / 1)))


class What(Kit):
    """12.7-8: מה, what: its letters by their names, מם הא, are 86; and so is אלהים."""
    assert num("מם הא") == num("אלהים") == 86

    def setup(self):
        t = self.t
        self.ask, self.el = t("What is His name") - .1, t("its secret is Elohim") - .4
        self.by = t("by the names of its two letters") - .3
        self.g, self.x0, self.x1 = soft(C, 430, 700, 330), self.row("מה", C, 330), self.row("מם הא", C, 220)

    def draw(self, cv, t):
        a, e, k = self.whole(t, 1.0), ease((t - self.el) / 1.0), ease((t - self.by) / 1.4)
        self.glow(t, a, (self.g, .5 + .7 * k))
        y = 520 - 190 * e
        S = 330 - 110 * e
        x0 = [C + (x - C) * S / 330 for x in self.x0]
        for i, (c, j) in enumerate((("מ", 0), ("ה", 3))):
            self.ch(cv, c, x0[i] + (self.x1[j] - x0[i]) * k, y, S, a, mix(GOLD, WHITE, .4 * k))
        for c, j, h in (("ם", 1, 0), ("א", 4, 3)):
            self.ch(cv, c, self.x1[h] + (self.x1[j] - self.x1[h]) * k, y, S, a * ease((k - .4) / .6), GOLD)
        self.en(cv, "what", C, 660, 62, a * (1 - ease(e / .5)))
        n = self.by + 1.5
        for c, j in zip("מם הא", range(5)):
            if c != " ":
                self.en(cv, str(VAL[c.translate(PLAIN)]), self.x1[j], y + 90, 42, a * .8 * ease((t - n - .1 * j) / .3))
        self.en(cv, "86", C - 470, y - 20, 84, a * ease((t - n - .7) / .5), GOLD)
        self.word(cv, "אלהים", C, 680, 220, a * e, mix(GOLD, WHITE, .4), .4)
        xs = self.row("אלהים", C, 220)
        for i, (c, x) in enumerate(zip("אלהים", xs)):
            self.en(cv, str(VAL[c.translate(PLAIN)]), x, 770, 42, a * .8 * ease((t - n - .9 - .1 * i) / .3))
        self.en(cv, "86", C - 470, 660, 84, a * ease((t - n - 1.6) / .5), GOLD)


class Nature(Kit):
    """12.8: אלהים, הטבע, הכסא: God, nature, the throne: 86 each."""
    W3 = [("אלהים", "Elohim"), ("הטבע", "nature"), ("הכסא", "the throne")]
    assert {num(w) for w, _ in W3} == {86}

    def setup(self):
        t = self.t
        self.when = [t("Nature is Elohim") - .4, t("Nature is Elohim") - .1, t("the throne is nature") - .2]
        self.glory, self.one = t("dwells the glory") - .4, t("one number") - .4
        self.g, self.top = soft(C, 480, 700, 380), soft(C, 20, 760, 330, 1.4)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        gl, o = ease((t - self.glory) / 1.5), ease((t - self.one) / 1.0)
        self.glow(t, a, (self.g, .5 + .5 * o), (self.top, 2.2 * gl))
        for i, ((w, e), t0) in enumerate(zip(self.W3, self.when)):
            v, y = ease((t - t0) / .7), 270 + 230 * i
            self.word(cv, w, C, y, 190, a * v, mix(GOLD, WHITE, .5 * o))
            self.en(cv, e, C + 480, y - 18, 58, a * v)
            self.en(cv, "86", C - 470, y - 14, 84, a * ease((t - self.one - .35 * i) / .5), GOLD)


class Half(Kit):
    """13.4 (the book's figure n13_chatzi): half the Name, יה, written by its letters' names: יוד הא. ד and א are four and one; they become ה, and with the three that are left the Name is whole."""
    FIVE = "יוד הא"
    assert VAL["ד"] + VAL["א"] == VAL["ה"] and num(FIVE) == num("יהוה") == 26

    def setup(self):
        t = self.t
        self.half = t("Half the Name is") - .3
        self.spell = t("by their names") - 1.0
        self.two, self.one, self.join = t("Put two of them") - .1, t("Make of the two one letter") - .1, t("join it to the three") - .1
        self.S = 260
        self.x4, self.x5 = self.row("יהוה", C, self.S), self.row(self.FIVE, C, self.S)
        self.g, self.h = soft(C, 440, 700, 330), soft(C, 250, 260, 180)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        s, u, m, j = (float(ease((t - q) / d)) for q, d in ((self.spell, 1.5), (self.two, 1.2), (self.one, 1.2), (self.join, 1.7)))
        lose = ease((t - self.half) / 1.4)
        self.glow(t, a, (self.g, .5 + 1.4 * j), (self.h, 1.6 * m * (1 - j)))
        S, y = self.S, 560
        # at first the whole Name; its second half goes, and the first half stays
        for i in (2, 3):
            self.ch(cv, "יהוה"[i], self.x4[i], y, S, a * (1 - lose))
        # י and ה of the half; then ו ד with the first, and א with the second
        xi = [self.x4[0] + (self.x5[0] - self.x4[0]) * s, self.x4[1] + (self.x5[4] - self.x4[1]) * s]
        end = {"י": self.x4[0], "ה": self.x4[1], "ו": self.x4[2]}
        self.ch(cv, "י", xi[0] + (end["י"] - xi[0]) * j, y, S, a, mix(GOLD, WHITE, .4 * j))
        self.ch(cv, "ה", xi[1] + (end["ה"] - xi[1]) * j, y, S, a, mix(GOLD, WHITE, .4 * j))
        ap = ease((s - .4) / .6)
        xv = self.x5[0] + (self.x5[1] - self.x5[0]) * s
        self.ch(cv, "ו", xv + (end["ו"] - xv) * j, y, S, a * ap, mix(GOLD, WHITE, .4 * j))
        for c, i, side in (("ד", 2, 1), ("א", 5, -1)):
            h = 0 if c == "ד" else 4
            x = self.x5[h] + (self.x5[i] - self.x5[h]) * s
            x, yy = x + (C + side * 130 - x) * u, y + (290 - y) * u
            x += (C - x) * m
            self.ch(cv, c, x, yy, S, a * ap * (1 - ease((m - .4) / .5)), mix(GOLD, FIRE, .5 * u))
            self.en(cv, "4" if c == "ד" else "1", x + 0, 385, 50, a * u * (1 - ease(m / .5)))
        xn, yn = C + (self.x4[3] - C) * j, 290 + (y - 290) * j
        self.ch(cv, "ה", xn, yn, S, a * ease((m - .5) / .5), mix(FIRE, WHITE, .3 + .5 * j), .5)
        self.en(cv, "5", C, 385, 50, a * ease((m - .6) / .4) * (1 - ease(j / .3)))


class Denials(Kit):
    """13.2 (the book's figure n13_shneim_asar): twelve orders of the Name, 12 × 26 = 312; אינו גוף, 156, and ולא כח בגוף, 156."""
    H = ["יהוה", "יההו", "יוהה", "היהו", "היוה", "ההיו"]
    R = H + [w[::-1] for w in H]
    A, B = "אינו גוף", "ולא כח בגוף"
    assert len(set(R)) == 12 and num(A) == num(B) == 156 and 12 * 26 == 312

    def setup(self):
        t = self.t
        self.tw, self.sum = t("twelve turnings") - .2, t("the number of their letters") - .1
        self.a_, self.b_, self.eq = t("Not a body") - .2, t("and not a power in a body") - .2, t("is equal in number") - .2
        self.g = soft(C, 440, 800, 360)

    def draw(self, cv, t):
        a, m = self.whole(t, 1.0), ease((t - self.a_) / 1.2)
        self.glow(t, a, (self.g, .5 + .6 * m))
        for i, w in enumerate(self.R):
            v = ease((t - self.tw - .13 * i) / .5)
            x, y = C + (2.5 - i % 6) * 285, 300 if i < 6 else 560
            self.word(cv, w, x, y, 128, a * v * (1 - m), mix(GOLD, WHITE, .5 * np.exp(-max(0, t - self.tw - .13 * i) / .6)))
            self.en(cv, "26", x, y + 72, 40, a * .75 * ease((t - self.sum - .08 * i) / .3) * (1 - m))
        s = ease((t - self.sum - 1.3) / .6)
        self.en(cv, "312", C, 780, 96, a * s * (1 - m), GOLD)
        for w, e, t0, y in ((self.A, "not a body", self.a_, 330), (self.B, "and not a power in a body", self.b_, 640)):
            v = ease((t - t0) / .8)
            self.word(cv, w, C, y, 210, a * v, mix(GOLD, WHITE, .4 * ease((t - self.eq) / 1)))
            self.en(cv, e, C, y + 95, 52, a * v)
            self.en(cv, "156", C - 690, y - 20, 84, a * v, GOLD)


class OneOne(Kit):
    """13.5: אחד אחד is 26, and so is the Name. And אחד: א is one, ח ד are twelve, "ח for heaven and ד for earth, and One leads them all"."""
    assert num("אחד אחד") == num("יהוה") == 26 and VAL["ח"] + VAL["ד"] == 12

    def setup(self):
        t = self.t
        self.one, self.nm = .8, t("One one", end=True) - .6
        self.sec, self.two, self.h, self.e, self.l = t("the secret of the word one") - .2, t("the two that are left") - .1, t("Eight for heaven") - .1, t("four for earth") - .1, t("One leads them all") - .2
        self.g, self.x = soft(C, 440, 760, 340), self.row("אחד", C, 260, gap=26)

    def draw(self, cv, t):
        a, n, s, l = self.whole(t, 1.0), ease((t - self.nm) / .9), ease((t - self.sec) / 1.2), ease((t - self.l) / 1.2)
        self.glow(t, a, (self.g, .5 + .5 * n * (1 - s) + .9 * l))
        b = 1 - s
        for i in (1, -1):
            v = ease((t - self.one - (0 if i == 1 else .55)) / .5)
            x = C + i * 300
            self.word(cv, "אחד", x + (C - x) * s, 340 + 170 * s, 220 + 40 * s, a * v * (b if i == -1 else 1 - ease((s - .8) / .2)), GOLD)
            self.en(cv, "13", x, 440, 54, a * v * b)
        self.word(cv, "יהוה", C, 700, 230, a * n * b, WHITE, .45)
        self.en(cv, "26", C, 790, 60, a * n * b, GOLD)
        q = ease((s - .8) / .2)
        for c, x, v in zip("אחד", self.x, (l, ease((t - self.h) / .8), ease((t - self.e) / .8))):
            self.ch(cv, c, x, 510, 260, a * q, mix(GOLD, WHITE, .7 * v if c == "א" else .3 * v), .3 + .3 * l * (c == "א"))
        k8, k4 = (t - self.h) / 1.2, (t - self.e) / .9
        for i in range(8):
            v = ease(k8 * 2 - i * .2)
            x, y = C + (i - 3.5) * 190, 150 + 5 * (i - 3.5) ** 2
            self.orb(cv, self.x[1] + (x - self.x[1]) * v, 420 + (y - 420) * v, 14, a * v * q, BLUE, 3)
        for i in range(4):
            v = ease(k4 * 2 - i * .25)
            x, y = C + (i - 1.5) * 250, 745
            self.orb(cv, self.x[2] + (x - self.x[2]) * v, 520 + (y - 520) * v, 14, a * v * q, (196, 150, 104), 3)
        if l > 0:                                                 # and from the one a line to each of the twelve
            for i in range(12):
                x, y = (C + (i - 3.5) * 190, 150 + 5 * (i - 3.5) ** 2) if i < 8 else (C + (i - 9.5) * 250, 745)
                x0, y0 = self.x[0], 400 if i < 8 else 545
                self.line(cv, x0, y0, x0 + (x - x0) * l * .96, y0 + (y - y0) * l * .96, a * .45, 2, GOLD)


class Times(Kit):
    """13.7: היה הוה ויהיה: He was, and is, and will be; one over another they do not hide each other."""
    def setup(self):
        t = self.t
        self.w = [("היה", "was", t("He was and is") - .1), ("הוה", "is", t("and is and will be") + .2), ("יהיה", "will be", t("and will be") + .1)]
        self.no = t("with no change") - .6
        self.come = t("As He was") - .2
        self.g = soft(C, 440, 560, 320)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.0), ease((t - self.come) / max(2.5, self.no - self.come + 1))
        self.glow(t, a, (self.g, .3 + 1.7 * k))
        self.line(cv, C + 800, 690, C + 800 - 1600 * ease((t - self.come) / max(2.5, self.no - self.come + 1)), 690, a * .8, 4, GOLD)
        x0 = C + 800 - 1600 * float(np.clip((t - self.come) / max(2.5, self.no - self.come + 1), 0, 1))     # one light goes by all three, and is the same
        for i, (w, e, t0) in enumerate(self.w):
            v = ease((t - t0) / .7)
            x = C + (1 - i) * 560
            hot = max(np.exp(-max(0, t - t0 - .6) / 1.2), float(np.exp(-((x0 - x) / 190) ** 2)) * (t > self.come), ease((t - self.no) / 1.2))
            self.word(cv, w, x, 500, 240, a * v, mix(GOLD, WHITE, .7 * hot), .3 + .3 * hot)
            self.en(cv, e, x, 610, 58, a * v)
        self.orb(cv, x0, 690, 17, a * ease((t - self.come + .6) / .6), GOLD, 4)


class Measure(Kit):
    """13.7: מדה דרך תאר: the heads of the words are מדת, "the measure of"; what remains, דה רך אר, is 430, נפש, a soul."""
    W3 = ["מדה", "דרך", "תאר"]
    assert "".join(w[0] for w in W3) == "מדת" and sum(num(w[1:]) for w in W3) == num("נפש") == 430

    def setup(self):
        t = self.t
        self.e = [t("attribute way") - .1, t("way description") - .1, t("way description") + .6]
        self.heads = t("The first letter of each") - .1
        self.rest, self.whole_ = t("what remains is in number") - .1, t("the whole is") - .2
        self.S = 210
        self.xs, self.xm = [self.row(w, C + (1 - i) * 540, self.S) for i, w in enumerate(self.W3)], self.row("מדת", C + 230, 230)
        self.g = soft(C, 440, 800, 340)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        k, r, w = ease((t - self.heads) / 1.6), ease((t - self.rest) / 1.6), ease((t - self.whole_) / 1.2)
        self.glow(t, a, (self.g, .5 + .4 * k + .7 * w))
        xn = self.row("נפש", C - 270, 230)
        for i, word in enumerate(self.W3):
            v = ease((t - self.e[i]) / .5)
            for j, c in enumerate(word):
                x = self.xs[i][j]
                if j == 0:
                    self.ch(cv, c, x + (self.xm[i] - x) * k, 300 + 380 * k - 60 * np.sin(np.pi * k), self.S + 20 * k, a * v, mix(GOLD, WHITE, .7 * k), .3 + .2 * k)
                else:
                    self.ch(cv, c, x, 300, self.S, a * v * (1 - .55 * w), mix(GOLD, FIRE, .35 * r))
                    self.en(cv, str(VAL[c.translate(PLAIN)]), x, 390, 42, a * .8 * ease((t - self.rest - .12 * (i * 2 + j)) / .3) * (1 - .4 * w))
            self.en(cv, ("attribute", "way", "description")[i], C + (1 - i) * 540, 440 if r < .1 else 455, 46, a * v * (1 - .5 * r))
        q = ease((t - self.rest - 1.0) / .8)
        self.en(cv, "430", C - 730, 665, 84, a * q, GOLD)
        for c, x in zip("נפש", xn):
            self.ch(cv, c, x, 680, 230, a * q, WHITE, .5)
        self.en(cv, "the measure of", C + 230, 790, 50, a * ease((k - .7) / .3))
        self.en(cv, "a soul", C - 270, 790, 50, a * q)


class Anochi(Kit):
    """14.2 (the book's figure n14_anochi): אנכי: א at its head, י at its end, and כן, so, in the middle."""
    def setup(self):
        t = self.t
        self.o, self.e, self.m = t("whose beginning is one") - .2, t("whose end is ten") - .2, t("the word so") - .2
        self.g, self.x = soft(C, 440, 720, 330), self.row("אנכי", C, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        o, e, m = (float(ease((t - q) / 1.0)) for q in (self.o, self.e, self.m))
        self.glow(t, a, (self.g, .5 + .6 * m))
        d = 170 * max(o, e)
        kx = (self.x[1] + self.x[2]) / 2
        self.ch(cv, "א", self.x[0] + d * o, 540, 330, a, mix(GOLD, WHITE, .6 * o))
        self.ch(cv, "י", self.x[3] - d * e, 540, 330, a, mix(GOLD, WHITE, .6 * e))
        w = self.font(330).measureText
        r = self.row("כן", kx, 330)
        for c, i, j in (("נ", 1, 1), ("כ", 2, 0)):               # נכ turned is כן
            x = self.x[i] + (r[j] - self.x[i]) * m
            y = 540 + (-1 if c == "נ" else 1) * 110 * np.sin(np.pi * m)
            s = ease((m - .4) / .3) if c == "נ" else 0
            self.ch(cv, c, x, y, 330, a * (1 - s), mix(GOLD, WHITE, .4 * m))
            if s > 0:
                self.ch(cv, "ן", x, y, 330, a * s, mix(GOLD, WHITE, .4 * m))
        self.en(cv, "one", self.x[0] + d, 680, 58, a * o)
        self.en(cv, "ten", self.x[3] - d, 680, 58, a * e)
        self.en(cv, "so", kx, 680, 58, a * m)


class BlackFire(Kit):
    """14.2: the Torah, "כתובה באש שחורה על אש לבנה". A field of white fire; the letters are where it is dark, and they burn too."""
    def setup(self):
        t = self.t
        self.b, self.ink = t("in black fire") - .4, t("written in blood") - .3
        self.n1, self.n2 = noise(1760, W, 9, 15, 4, .5, .5), noise(1760, W, 26, 16, 3, .5, .5)
        sk = self.sk
        buf = np.zeros((880, W, 4), np.uint8)
        s = sk.Surface(buf, colorType=sk.ColorType.kBGRA_8888_ColorType)
        c, f = s.getCanvas(), self.font(430)
        for ch, x in zip("תורה", self.row("תורה", C, 430)):
            c.drawString(ch, float(x) - f.measureText(ch) / 2, 590, f, sk.Paint(AntiAlias=True, Color=sk.Color(255, 255, 255)))
        s.flushAndSubmit()
        self.m = buf[:, :, 2].astype(np.float32) / 255
        self.f = soft(C, 440, 900, 420, 2.4)

    def draw(self, cv, t):
        a, k, i = self.whole(t, 1.3), ease((t - self.b) / 1.8), ease((t - self.ink) / 2.0)
        y = np.arange(880)
        r = lambda v: np.abs((y + int(t * v)) % 3518 - 1759)                   # noqa: E731
        n = self.n1[r(120)] * .6 + self.n2[r(210)] * .4
        white = self.f * (.45 + .75 * n)
        # the letters: the light drawn away, their edge moving as a flame does
        sh = (9 * np.sin(y / 23 + t * 5)).astype(int)
        m = self.m
        lick = np.roll(m, -14, 0) * .5 * np.clip(n * 2 - .6, 0, 1)
        dark = np.clip(m + lick, 0, 1) * k
        img = white[:, :, None] * np.array([196, 214, 226], np.float32) * .92 * (1 - .97 * dark[:, :, None])
        edge = np.clip(np.roll(m, -10, 0) - m, 0, 1) * k
        img += edge[:, :, None] * np.array([20, 70, 170], np.float32) * (.6 + n[:, :, None])
        img += (m * i)[:, :, None] * np.array([18, 18, 92], np.float32) * (.7 + .5 * n[:, :, None])
        self.light(img * a, t)


class Many(Kit):
    """16.3 (the book's figure n16_minhag): one nation becomes two, and more; each with a colour of its own."""
    def setup(self):
        t = self.t
        self.sp = [t("they receive its opposite"), t("to be divided into two nations"), t("whose opinions are opposites") + .4, t("Until the nations hate") - .3, t("had become two kinds") - .2]
        self.col = [(230, 198, 134), (150, 184, 208), (214, 120, 92), (166, 190, 120), (190, 150, 200), (226, 170, 90), (120, 180, 176), (206, 140, 150)]
        self.g = soft(C, 440, 560, 320)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        k = [float(ease((t - s) / 2.4)) for s in self.sp]
        self.glow(t, a, (self.g, 1.8 * (1 - k[1])))
        n = [(C, 440, 0)]
        dx = [430 * k[1], 230 * k[2], 122 * k[3], 0]
        dy = [0, 150 * k[2], 110 * k[3], 0]
        pts = []
        for i in range(8):
            b = [(i >> q) & 1 for q in (0, 1, 2)]
            x = C + sum((1 if b[q] else -1) * dx[q] for q in range(3))
            y = 440 + sum((1 if b[q] ^ (b[0] if q else 0) else -1) * dy[q] for q in range(3))
            far = k[4] * 60
            ang = np.arctan2(y - 440, x - C)
            x, y = x + far * 1.6 * np.cos(ang) + 8 * np.sin(t * .8 + i), y + far * .6 * np.sin(ang) + 6 * np.sin(t * 1.1 + 2 * i)
            pts.append((x, y))
        diff = max(k[1] * .5, k[2] * .8, k[3])
        for i, (x, y) in enumerate(pts):
            c = mix(GOLD, self.col[(i * (1 if diff > .6 else 1)) % 8], diff if k[1] > 0 else .0)
            r = 46 - 24 * k[3] - 8 * k[2]
            self.orb(cv, x, y, r / (1 + 1.6 * (1 - max(k[1], .0)) * 0), a / (1 if k[1] > .2 else 8 ** (1 - k[1] * 5) if k[1] < .2 else 1), c, 3)
        if k[1] < .2:
            self.orb(cv, C, 440, 44, a * (1 - k[1] * 5), GOLD, 1.9)
        if k[4] > 0:                                              # and between them it is dark
            for i in range(8):
                for j in range(i):
                    (x0, y0), (x1, y1) = pts[i], pts[j]
                    if np.hypot(x1 - x0, y1 - y0) < 420:
                        mx, my, th = (x0 + x1) / 2, (y0 + y1) / 2, np.arctan2(y1 - y0, x1 - x0) + np.pi / 2
                        self.line(cv, mx - 60 * np.cos(th), my - 60 * np.sin(th), mx + 60 * np.cos(th), my + 60 * np.sin(th), a * k[4] * .8, 4, (120, 84, 72))


class Near(Kit):
    """Psalms 145:18, with which he seals the first part (16.4): from every side small lights come toward the verse, and as each comes near a word of it is lit."""
    L = ["קרוב יהוה לכל קראיו", "לכל אשר יקראהו באמת"]

    def setup(self):
        t = self.t
        s, e = t("The Lord is near") - .3, t("in truth", end=True) + .8
        ws = [w for l in self.L for w in l.split()]
        self.when = [s + (e - s) * i / len(ws) for i in range(len(ws))]
        self.at_ = []
        n = 0
        for l, y in zip(self.L, (400, 610)):
            xs, i = self.row(l, C, 170), 0
            for w in l.split():
                self.at_.append((w, xs[i:i + len(w)], y))
                i += len(w) + 1
                n += 1
        r = np.random.default_rng(6)
        self.p = np.stack([r.uniform(0, 6.3, 130), r.uniform(0, 1, 130), r.uniform(.10, .22, 130), r.integers(0, len(ws), 130)], 1)
        self.g = soft(C, 460, 860, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.0, 2.6)
        on = [float(ease((t - w) / .9)) for w in self.when]
        self.glow(t, a, (self.g, .3 + 1.6 * np.mean(on)))
        for th, p, v, w in self.p:
            k = (p + t * v) % 1
            _, xs, y = self.at_[int(w)]
            x1, y1 = np.mean(xs), y - 50
            x0, y0 = C + 1100 * np.cos(th), 450 + 620 * np.sin(th)
            q = k ** 1.3
            yy = y0 + (y1 - y0) * q
            if yy < 850:
                cv.drawCircle(float(x0 + (x1 - x0) * q), float(yy), float(3.4 - 1.2 * q), self.paint(GOLD, a * np.sin(np.pi * min(1, k * 1.05)) * .85))
        for (w, xs, y), v in zip(self.at_, on):
            for c, x in zip(w, xs):
                self.ch(cv, c, x, y, 170, a * (.13 + .87 * v), mix(GOLD, WHITE, .45 * v), .4 * v)
