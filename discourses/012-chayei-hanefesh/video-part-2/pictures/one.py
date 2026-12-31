"""The pictures of the first half of part two (secrets 3-9 of the first part, and 6 before them)."""
from kit import *  # noqa: F401,F403
from kit import Kit, C, W, GOLD, WHITE, IVORY, ASH, BLUE, FIRE, FADE, YX, PLAIN, ease, mix, soft, noise, num, same, pair, np


class Angel(Kit):
    """8.2: מלאך נגזר ממלאכה. In מלאכתו, his work, the first four letters are מלאך."""
    def setup(self):
        self.show, self.four, self.end = self.t("the words His work") - .3, self.t("The first four letters") - .1, self.t("the word angel", end=True)
        self.g = soft(C, 430, 760, 330)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.2), ease((t - self.four) / 1.6)
        self.glow(t, a, (self.g, .5 + 1.0 * k))
        w, S, y = "מלאכתו", 280, 520
        xs, xb = self.row(w, C, S), self.row("מלאך", C, S)
        for i, c in enumerate(w):
            if i < 4:
                x = xs[i] + (xb[i] - xs[i]) * ease((t - self.four - 1.0) / 1.4)
                s = ease((t - self.four - 1.5) / .5) if i == 3 else 0
                col = mix(GOLD, WHITE, .5 * k)
                self.ch(cv, c, x, y, S, a * (1 - s), col, .3 + .2 * k)
                if i == 3:
                    self.ch(cv, "ך", x, y, S, a * s, col, .5)
            else:
                self.ch(cv, c, xs[i] - 60 * k, y, S, a * (1 - ease((t - self.four - .3) / 1.2)))
        self.en(cv, "his work", C, 660, 62, a * ease((t - self.show) / .6) * (1 - ease((t - self.four - .6) / .6)))
        self.en(cv, "angel", C, 660, 62, a * ease((t - self.four - 1.7) / .6))


class Worlds(Kit):
    """8.2-3: three times מלאכתו, three parts of the world; the two upper ones whole, and this one created "to make"."""
    def setup(self):
        a = self.t("the intellects that have no body")
        self.on = [a - .2, self.t("the bodies of the spheres") - .2, self.t("the bodies beneath") - .2]
        self.make, self.bless = self.t("to make") - .4, self.t("needs blessing") - .2
        r = np.random.default_rng(5)
        self.p = np.stack([r.uniform(0, 6.3, 260), r.uniform(0, 1, 260) ** .6, r.uniform(.3, 1.1, 260), r.uniform(0, 6.3, 260)], 1)
        self.g = [soft(C, 440, 640, 400, 3), soft(C, 440, 400, 300, 3), soft(C, 440, 190, 170, 2)]

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        k = [float(ease((t - o) / 1.0)) for o in self.on]
        self.glow(t, a, (self.g[0], .35 * k[0]), (self.g[1], .5 * k[1]), (self.g[2], .7 * k[2] + 1.2 * ease((t - self.bless) / 1.5)))
        for (rx, ry), q, n in (((800, 385), k[0], 60), ((540, 270), k[1], 40)):
            self.ring(cv, C, 440, rx, ry, a * (.25 + .7 * q), 3, mix(ASH, GOLD, q))
            for i in range(n):
                th = 2 * np.pi * i / n + t * (.03 if n == 60 else -.05)
                self.orb(cv, C + rx * np.cos(th), 440 + ry * np.sin(th), 4.5, a * q * .9, GOLD, 2.2)
        self.ring(cv, C, 440, 250, 150, a * (.25 + .5 * k[2]), 3, mix(ASH, GOLD, k[2]))
        life = ease((t - self.make) / 1.0)
        for th, r, v, p in self.p:                                    # here things come to be and pass away
            s = .5 + .5 * np.sin(t * v * (.5 + 1.2 * life) + p)
            cv.drawCircle(float(C + 236 * r * np.cos(th + .1 * t)), float(440 + 138 * r * np.sin(th + .1 * t)), float(1 + 4 * s), self.paint(mix(GOLD, FIRE, s), a * k[2] * s))
        for s, y, q in (("the angels", 100, k[0]), ("the spheres", 222, k[1]), ("this world", 345, k[2])):
            self.en(cv, s, C, y, 44, a * q)


class Bride(Kit):
    """8.2: ויכולו, כלתה, כלה: completed, pines, bride. The two letters כל stand; what is about them changes."""
    def setup(self):
        self.pine, self.bride = self.t("For longing is") - .3, self.t("like a bride") - .3
        self.three = self.t("Completed pines and bride") - .1
        self.g = soft(C, 430, 720, 330)
        self.S = 290
        w = self.font(self.S).measureText
        k, l = C + 6 + w("כ") / 2, C - 6 - w("ל") / 2
        self.kl = (k, l)
        r, lft = k + w("כ") / 2, l - w("ל") / 2
        self.w1 = [("י", r + 6 + w("י") / 2), ("ו", r + 12 + w("י") + w("ו") / 2), ("ו", lft - 6 - w("ו") / 2)]
        self.w2 = [("ת", lft - 6 - w("ת") / 2), ("ה", lft - 14 - w("ת") - w("ה") / 2)]
        self.w3 = [("ה", lft - 6 - w("ה") / 2)]

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        k = [1 - ease((t - self.pine) / 1.0), ease((t - self.pine - .5) / 1.0) * (1 - ease((t - self.bride) / 1.0)), ease((t - self.bride - .5) / 1.0)]
        self.glow(t, a, (self.g, .5 + .9 * k[2]))
        y = 520 + (190 - 520) * 0
        q = ease((t - self.three) / 1.2)
        y = 520 - 130 * q * 0
        for c, x in zip("כל", self.kl):
            self.ch(cv, c, x, y, self.S, a, mix(GOLD, WHITE, .55), .5)
        for w, s in zip((self.w1, self.w2, self.w3), k):
            for c, x in w:
                self.ch(cv, c, x + (x - C) * .25 * (1 - s), y, self.S, a * s)
        for s, q in zip(("completed", "pines", "bride"), k):
            self.en(cv, s, C, 670, 62, a * q)
        for i, s in enumerate(("ויכלו", "כלתה", "כלה")):
            self.word(cv, s, C + 520 * (1 - i), 210, 96, a * q3(t, self.three, i), GOLD, .2)


def q3(t, t0, i):
    return float(ease((t - t0 - i * .45) / .6))


class Rider(Kit):
    """1.70.3: the rider moves what he rides, and is outside it. The highest sphere turns, and all in it; the light above it does not turn and does not touch it."""
    def setup(self):
        self.move, self.out, self.all = self.t("The rider moves") - .2, self.t("but outside it") - .3, self.t("carries all") - .3
        r = np.random.default_rng(8)
        self.s = np.stack([r.uniform(0, 6.3, 150), r.uniform(.15, .95, 150), r.uniform(1.5, 4, 150)], 1)
        self.top, self.low = soft(C, 130, 420, 190, 1.4), soft(C, 520, 620, 330, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.3)
        u = max(0.0, t - self.move)
        th = .22 * (u - 1.2 * (1 - np.exp(-u / 1.2)))
        o, al = ease((t - self.out) / 1.2), ease((t - self.all) / 1.6)
        self.glow(t, a, (self.top, 2.2 + .8 * o + 1.2 * al), (self.low, .25 + .5 * ease((t - self.move) / 2) + .8 * al))
        cx, cy, rx, ry = C, 545, 560, 250
        self.ring(cv, cx, cy, rx, ry, a * .9, 4, GOLD)
        self.ring(cv, cx, cy, rx, ry, a * .3, 12, GOLD, 10)
        for i in range(36):
            q = 2 * np.pi * i / 36 + th
            x, y = np.cos(q), np.sin(q)
            self.line(cv, cx + (rx - 20) * x, cy + (ry - 9) * y, cx + (rx - (60 if i % 3 == 0 else 38)) * x, cy + (ry - (27 if i % 3 == 0 else 17)) * y, a * .7, 3)
        for p, r, s in self.s:
            q = p + th
            cv.drawCircle(float(cx + rx * r * np.cos(q)), float(cy + ry * r * np.sin(q)), float(s), self.paint(IVORY, a * .7))
        self.orb(cv, C, 130, 26, a, GOLD, 4.2)
        self.en(cv, "outside it", C + 300, 145, 48, a * o * (1 - al))


class Ladders(Kit):
    """5.6 (the book's figure n05_sulam). On the right, from below: more and more gathered into one, until man. On the left, from the sphere up: one thing after another let go, until none is left."""
    LOW = ["elements", "minerals", "plants", "animals", "man"]

    def setup(self):
        ts = [self.t("the elements and minerals") - .1, self.t("and minerals"), self.t("and plants"), self.t("and the animals"), self.t("and man in whom") - .1]
        self.low = ts
        s, e = self.t("were stripped of the joinings"), self.t("after which there is none")
        self.up = [s, s + (e - s) * .35, s + (e - s) * .7, e]
        self.god, self.man = self.t("God is at the height") - .2, self.t("man is at the height") - .2
        r = np.random.default_rng(3)
        self.q = [(r.uniform(0, 6.3), r.uniform(.3, 1), r.uniform(.4, 1.2)) for _ in range(90)]
        self.gl, self.gr = soft(520, 190, 330, 240, 1.5), soft(1400, 330, 330, 260, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.3)
        g, m = ease((t - self.god) / 1.0), ease((t - self.man) / 1.0)
        self.glow(t, a, (self.gl, 2.4 * ease((t - self.up[3]) / 1.5) + g), (self.gr, 1.0 * ease((t - self.low[4]) / 1.5) + m))
        # gathering, from the ground up
        for i in range(5):
            y = 800 - 118 * i
            v = ease((t - self.low[i]) / .7)
            w = 110 + 42 * i
            self.line(cv, 1400 - w, y, 1400 + w, y, a * (.22 + .7 * v), 4, mix(ASH, GOLD, v))
            self.en(cv, self.LOW[i], 1400 + w + 100, y + 12, 44, a * v)
        k = sum(float(ease((t - x) / .8)) for x in self.low[1:])
        x, y, n = 1400, 800 - 118 * k - 44, int(1 + 88 * (k / 4) ** 1.5)
        on = ease((t - self.low[0]) / .6)
        for i in range(n):
            p, r, v = self.q[i]
            R = 10 + 44 * (k / 4)
            cv.drawCircle(float(x + R * r * np.cos(p + v * t)), float(y - 8 + R * .8 * r * np.sin(p + v * t)), 3.4, self.paint(mix(GOLD, WHITE, r * .5), a * on * .9))
        self.orb(cv, x, y - 8, 7 + 2.5 * k, a * on, GOLD, 3)
        # letting go, from the sphere up
        shed = [float(ease((t - u) / 1.2)) for u in self.up]
        h = (shed[1] + shed[2] + shed[3]) / 3
        x, y = 520, 560 - 370 * h
        for i, y0 in enumerate((620, 497, 374, 250)):
            v = shed[i]
            w = 200 - 46 * i
            self.line(cv, 520 - w, y0, 520 + w, y0, a * (.22 + .7 * v) * (1 if i < 3 else .0), 4, mix(ASH, GOLD, v))
        for i in range(3):                                      # three shells, and each stays behind
            q = shed[i + 1]
            R = 112 - 30 * i
            yy = y + 160 * q
            self.ring(cv, x, yy, R + 60 * q, (R + 60 * q) * .82, a * shed[0] * (1 - q) * .9, 4, GOLD)
        self.orb(cv, x, y, 13 + 9 * shed[3], a * shed[0], WHITE, 3 + 2.5 * shed[3])
        self.en(cv, "the sphere", 520, 690, 44, a * shed[0])
        self.en(cv, "one", 520 + 150, 205, 44, a * shed[3])


class Camp(Kit):
    """5.7-8 (the book's figure n05_degalim): the four living beings and the four banners at the four winds, and the camp of the Levites, holy, within the camps."""
    def setup(self):
        t = self.t
        self.w = [("אריה", "Judah", "lion", C + 610, 470, t("The lion is Judah")), ("שור", "Joseph", "ox", C - 610, 470, t("The ox is Joseph")),
                  ("נשר", "Reuben", "eagle", C, 760, t("The eagle")), ("אדם", "Dan", "man", C, 190, t("And the form of man") if self.has("And the form of man") else t("form of man"))]
        self.names = t("Now Dan is in the north") - .2
        self.dirs = [t("Judah is in the east"), t("Joseph’s banner"), t("Reuben is in the south"), t("Dan is in the north")]
        self.holy, self.all = t("is holy") - .5, t("were gathered into") - .2
        self.gc, self.gt = soft(C, 460, 260, 170, 1.8), soft(C, 150, 300, 160, 1.8)

    def has(self, s):
        try:
            self.at(s)
            return True
        except ValueError:
            return False

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        h, al = ease((t - self.holy) / 1.2), ease((t - self.all) / 1.5)
        self.glow(t, a, (self.gc, 2.0 * h), (self.gt, 1.6 * al))
        for (w, who, what, x, y, t0), d in zip(self.w, self.dirs):
            v, q = ease((t - t0) / .7), ease((t - d) / .6)
            lit = max(float(q) * np.exp(-max(0, t - d - 1.2) / 1.2), al if w == "אדם" else 0)
            x0, y0 = C + (x - C) * (.55 + .45 * v), 470 + (y - 470) * (.55 + .45 * v)
            if al > 0 and w != "אדם":                           # all the forms are gathered into the form of man
                for i in range(18):
                    k = (t * .45 + i / 18) % 1
                    cv.drawCircle(float(x + (C - x) * k), float(y - 40 + (170 - y) * k), 3.5, self.paint(GOLD, a * al * np.sin(np.pi * k) * .8))
            self.word(cv, w, x0, y0, 150, a * v, mix(GOLD, WHITE, .6 * lit))
            self.en(cv, what, x0, y0 + 62, 46, a * v * (1 - q))
            self.en(cv, who, x0, y0 + 62, 46, a * q)
        s = 118
        p = self.sk.Path()
        p.addRect(self.sk.Rect.MakeLTRB(C - 1.5 * s, 460 - s * .8, C + 1.5 * s, 460 + s * .8))
        cv.drawPath(p, self.paint(mix(ASH, GOLD, h), a * (.0 + .9 * h), 0, 4))
        self.word(cv, "קדש", C, 492, 120, a * h, WHITE, .5)
        self.en(cv, "holy", C, 535, 34, a * h * 0)


class Covering(Kit):
    """5.9: כסא מורה גם על כיסוי. In the word throne letters come and go, and it is covering."""
    def setup(self):
        self.k, self.end, self.sky = self.t("points also to the covering") - .1, self.t("covering of a thing", end=True) + .3, self.t("The heavens are") - .4
        self.g, self.arch = soft(C, 480, 640, 300), soft(C, 60, 1000, 520, 3)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.2), ease((t - self.k) / (self.end - self.k))
        s = ease((t - self.sky) / 1.8)
        self.glow(t, a, (self.g, .6 + .5 * k), (self.arch, .7 * s))
        S, y = 280, 560
        xa, xb = self.row("כסא", C, S), self.row("כיסוי", C, S)
        for c, i, j in (("כ", 0, 0), ("ס", 1, 2)):
            self.ch(cv, c, xa[i] + (xb[j] - xa[i]) * k, y, S, a, mix(GOLD, WHITE, .4))
        self.ch(cv, "א", xa[2] - 160 * k, y, S, a * (1 - ease(k / .6)))
        for c, j in (("י", 1), ("ו", 3), ("י", 4)):
            q = ease((k - .3) / .7)
            self.ch(cv, c, xb[j], y - 240 * (1 - q), S, a * q)
        self.en(cv, "throne", C, 695, 62, a * (1 - ease(k / .4)))
        self.en(cv, "covering", C, 695, 62, a * ease((k - .6) / .4))
        for i in range(5):                                      # and it goes over, from side to side
            r = 1 - i * .07
            p = self.sk.Path()
            p.addArc(self.sk.Rect.MakeLTRB(float(C - 860 * r), float(850 - 780 * r), float(C + 860 * r), float(850 + 780 * r)), 180, float(180 * ease((t - self.sky - i * .15) / 1.6)))
            cv.drawPath(p, self.paint(GOLD, a * s * (.55 - .09 * i), 0, 3))


class Loathe(Kit):
    """9.3 (the book's figure n09_chevel): חבל, to injure; the same letters, בחל, to loathe."""
    def setup(self):
        self.a, self.b = self.t("the word injure") - .1, self.t("the word loathe") - .5
        self.g = soft(C, 440, 640, 320)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.1), ease((t - self.b) / 1.5)
        self.glow(t, a, (self.g, .7 + .4 * k))
        self.turn(cv, "חבל", "בחל", k, 530, 320, a, lift=2.6)
        self.en(cv, "injure", C, 690, 62, a * ease((t - self.a) / .5) * (1 - ease(k / .4)))
        self.en(cv, "loathe", C, 690, 62, a * ease((k - .6) / .4))


class Conceived(Kit):
    """6.9: היום הרת עולם, today the world was conceived: the same letters, עולם המהירות, the world of swiftness."""
    A, B = "היום הרת עולם", "עולם המהירות"
    assert same(A, B)

    def setup(self):
        self.go, self.end = self.t("the world of swiftness") - .8, self.t("the world of swiftness", end=True) + 1.6
        self.count = self.t("The letters are the same")
        self.g, self.m = soft(C, 440, 860, 330), pair(self.A, self.B)

    def draw(self, cv, t):
        a, k = self.whole(t, 1.1), float(np.clip((t - self.go) / (self.end - self.go), 0, 1))
        self.glow(t, a, (self.g, .6 + .9 * np.sin(np.pi * k) + .4 * k))
        self.turn(cv, self.A, self.B, k, 500, 232, a, self.m, lift=1.5)
        if t > self.count:
            for i, x in enumerate(self.row(self.B, C, 232)):
                q = t - self.count - .14 * i
                if self.B[i] != " " and q > 0:
                    self.ch(cv, self.B[i], x, 500, 232, a * np.exp(-q / .5) * ease(q / .1), WHITE, .8, 24)
        self.en(cv, "today the world was conceived", C, 660, 58, a * (1 - ease(k / .3)))
        self.en(cv, "the world of swiftness", C, 660, 58, a * ease((k - .75) / .25))


class Year(Kit):
    """6.15 (the book's figure n06_shana_yom): the year as one day. The upper half is light, the lower dark; Nisan and Tishrei stand across from each other, where they are equal."""
    def setup(self):
        t = self.t
        self.at_ = [("Nisan", "ניסן", 0, t("Nisan is the head") - .2), ("Tammuz", "תמוז", 1, t("Tammuz is the middle") - .2), ("Tishrei", "תשרי", 2, t("Tishrei is the head") - .2), ("Tevet", "טבת", 3, t("Tevet is the middle") - .2)]
        self.day, self.night, self.know = t("from Nisan to Tishrei") - .2, t("from Tishrei to Nisan") - .2, t("you will understand") - .3
        self.cx, self.cy, self.r = C, 450, 300
        d = np.hypot(YX[1] - self.cx, YX[0] - self.cy)
        self.disc = np.clip((self.r - d) / 3, 0, 1)
        up = np.clip((self.cy - YX[0]) / 5 + .5, 0, 1)
        depth = np.clip((self.cy - YX[0]) / self.r, -1, 1)
        self.up, self.dn = self.disc * up * (.55 + .45 * depth), self.disc * (1 - up) * (.55 - .45 * depth)
        self.halo = soft(self.cx, self.cy - 150, 620, 330)

    def pt(self, q, r):
        th = np.pi - q * np.pi / 2                                # from the right hand round over the top: the day goes up from Nisan
        return self.cx - r * np.cos(th), self.cy - r * np.sin(th) * (1 if True else 1)

    def draw(self, cv, t):
        a = self.whole(t, 1.3)
        dn = [float(ease((t - s) / .7)) for *_, s in self.at_]
        d, n = ease((t - self.day) / 1.5), ease((t - self.night) / 1.5)
        b = .30 + .35 * dn[1] + .5 * d * (1 - .5 * n)
        img = self.up[:, :, None] * np.array([70, 140, 205], np.float32) * b + self.dn[:, :, None] * np.array([58, 36, 22], np.float32) * (.5 + .7 * n) + self.halo[:, :, None] * np.array([12, 28, 44], np.float32) * b
        self.light(img * a, t)
        self.ring(cv, self.cx, self.cy, self.r, self.r, a, 4, GOLD)
        self.line(cv, self.cx - self.r, self.cy, self.cx + self.r, self.cy, a * (.4 + .6 * ease((t - self.know) / 1)), 3, GOLD)
        pos = {0: (self.cx + self.r, self.cy, 210, 14), 1: (self.cx, self.cy - self.r, 0, -40), 2: (self.cx - self.r, self.cy, -210, 14), 3: (self.cx, self.cy + self.r, 0, 0)}
        for (e, h, q, s), v in zip(self.at_, dn):
            x, y, dx, dy = pos[q]
            both = ease((t - self.know) / 1.0) if q in (0, 2) else 0
            self.orb(cv, x, y, 11 + 6 * both, a * v, GOLD, 3)
            if q in (0, 2):
                self.word(cv, h, x + dx, y + 20, 110, a * v, mix(GOLD, WHITE, .5 * both))
                self.en(cv, e, x + dx, y + 80, 46, a * v)
            else:
                self.word(cv, h, x + 330 * (1 if q == 1 else -1), y + (40 if q == 1 else 10), 96, a * v)
                self.en(cv, e, x + 330 * (1 if q == 1 else -1), y + (96 if q == 1 else 62), 46, a * v)
        go = ease((t - self.at_[0][3]) / 1.0)                     # the sun of the year goes round
        th = 2 * np.pi * ((t - self.at_[0][3]) / max(6.0, self.length - self.at_[0][3] - 2)) if t > self.at_[0][3] else 0
        self.orb(cv, self.cx + (self.r - 46) * np.cos(th), self.cy - (self.r - 46) * np.sin(th), 13, a * go, WHITE, 3.4)


class Dust(Kit):
    """6.9: the dust returns to the earth, and the spirit returns to God who gave it; נתנה, gave it, is 505, and so is גמול עונש, recompense, punishment."""
    A, B = "נתנה", "גמול עונש"
    assert num(A) == num(B) == 505

    def setup(self):
        t = self.t
        self.d, self.s, self.w = t("The dust returns") - .1, t("the spirit returns") - .1, t("He gave it") - .3
        self.n = t("recompense and punishment") - .2
        r = np.random.default_rng(2)
        self.p = np.stack([r.normal(0, 52, 420), r.normal(0, 60, 420), r.uniform(.4, 1, 420), r.uniform(1.5, 4, 420)], 1)
        self.g1, self.g2 = soft(C, 420, 330, 300), soft(C, 60, 420, 260, 1.4)

    def draw(self, cv, t):
        a = self.whole(t, 1.3)
        w = ease((t - self.w) / 1.0)
        b = a * (1 - w)
        s = ease((t - self.s) / 2.6)
        self.glow(t, a, (self.g1, 1.1 * (1 - s) * (1 - w)), (self.g2, 2.0 * s * (1 - .7 * w)))
        f = max(0.0, t - self.d)
        for x, y, v, r in self.p:                                 # the dust: it falls, and lies
            yy = 430 + y + 150 * v * f * f
            fl = 800 + 26 * (1 - v) - abs(x) * .05
            xx = C + x * (1 + .8 * ease(f / 2.5))
            cv.drawCircle(float(xx), float(min(yy, fl)), float(r), self.paint((168, 140, 104), b * .9))
        self.orb(cv, C, 430 - 480 * s, 20, b * (1 - ease((s - .75) / .25)), WHITE, 5)
        if w > 0:
            self.weigh(cv, self.A, C, 330, 210, a * w, t, self.w + .3, "gave it")
            q = ease((t - self.n) / .7)
            self.weigh(cv, self.B, C, 660, 190, a * w * q, t, self.n + .3)
            self.en(cv, "recompense, punishment", C, 795, 50, a * w * q)


class Fingers(Kit):
    """6.4: the two letters ה of the Name, five and five, "like ten fingers"; and they are seen only by a light that shines on them from outside."""
    def setup(self):
        t = self.t
        self.five, self.like, self.see = t("to point to five") - .2, t("like ten fingers") - .2, t("we look at our fingernails") - .2
        self.lamp = t("without a light") - .4
        self.xs = self.row("יהוה", C, 260)
        self.g, self.gl = soft(C, 330, 620, 280), soft(C, 860, 560, 330, 1.5)
        self.tip = []
        for s in (1, -1):                                         # two hands of lights, the thumb inward
            for i, (dx, up) in enumerate(((60, 40), (150, 150), (250, 185), (350, 160), (440, 90))):
                self.tip.append((C + s * (90 + dx), 800 - up - 60, s, i))

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        f, k, l = ease((t - self.five) / 1.0), ease((t - self.like) / 1.6), ease((t - self.lamp) / 1.6)
        dim = 1 - .55 * ease((t - self.see) / 1.0)
        self.glow(t, a, (self.g, (.7 + .5 * f) * dim), (self.gl, 2.2 * l))
        for i, (c, x) in enumerate(zip("יהוה", self.xs)):
            h = i in (1, 3)
            self.ch(cv, c, x, 340, 260, a * (1 if h else 1 - .45 * f) * dim, mix(GOLD, WHITE, .6 * f if h else 0), .3 + .3 * f * h)
        self.en(cv, "5", self.xs[1], 420, 54, a * f * (1 - k))
        self.en(cv, "5", self.xs[3], 420, 54, a * f * (1 - k))
        for x, y, s, i in self.tip:
            x0, y0 = self.xs[1 if s > 0 else 3], 300
            q = ease(k * 1.4 - .1 * i)
            xx, yy = x0 + (x - x0) * q, y0 + (y - y0) * q - 60 * np.sin(np.pi * q)
            seen = .30 + .70 * l if t > self.see else 1.0
            on = ease((t - self.five - .1 * i) / .4)
            if q > .98:
                self.line(cv, x, y + 26, C + s * (120 + 38 * i), 850, a * .5 * seen, 20, mix((60, 52, 44), GOLD, .35 * l))
            self.orb(cv, xx, yy, 13, a * on * seen, GOLD, 2.6)
        if l > 0:                                                 # the light of the fire, outside them
            self.orb(cv, C, 560, 18 + 2 * np.sin(t * 9), a * l, FIRE, 6)


class Amalek(Kit):
    """6.13: עמלק and לעמק, for the depth: the same letters. Up, and he is weak; down, and he prevails."""
    A, B = "עמלק", "לעמק"
    assert same(A, B)

    def setup(self):
        t = self.t
        self.h, self.d, self.same = t("Heaven for height") - .1, t("the earth for depth") - .1, t("the letters are the same", back=0) or t("Amalek and for the depth")
        self.same = t("Amalek and") - .2
        self.f = t("his hands were faith") - .3
        self.g, self.top = soft(C, 700, 700, 260), soft(C, 40, 900, 330, 1.5)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        down = ease((t - self.d) / 1.4)
        up = ease((t - self.f) / 2.2)
        self.glow(t, a, (self.top, .8 + 1.6 * up + .5 * ease((t - self.h) / 1) * (1 - down)), (self.g, .5 * down * (1 - up)))
        k = down if t < self.same else 1 - ease((t - self.same) / 1.1) * (1 - ease((t - self.same - 1.7) / 1.1))
        y = 380 + 330 * down
        fade = 1 - .85 * up
        self.turn(cv, self.A, self.B, float(k), y, 230, a * fade, col=mix(GOLD, (150, 104, 92), .7 * down), lift=1.3)
        self.en(cv, "Amalek" if k < .5 else "for the depth", C, y + 100, 54, a * fade * abs(2 * float(k) - 1))
        for s in (-1, 1):                                         # the hands: two lights that are lifted
            hy = 560 - 60 * (1 - down) - 400 * up + 120 * down * (1 - up)
            self.orb(cv, C + s * 640, hy, 17 + 6 * up, a, GOLD, 4)
            self.line(cv, C + s * 640, hy + 40, C + s * 640, 850, a * .35, 5, GOLD)
        self.word(cv, "אמונה", C, 330, 210, a * ease((t - self.f - .8) / 1.4), WHITE, .5)
        self.en(cv, "faith", C, 430, 54, a * ease((t - self.f - 1.2) / 1.2))


class Scales(Kit):
    """6.17 (the book's figure n06_moznayim): the pan of merit and the pan of guilt, and the tongue between them; they come to stand level."""
    def setup(self):
        t = self.t
        self.m, self.g_, self.tg, self.eq = t("the pan of merit") - .1, t("the pan of guilt") - .1, t("the tongue of statute") - .2, t("they should be equal") - .6
        self.last = t("death and life") - .1
        self.gm, self.gt = soft(C, 470, 760, 330), soft(C, 200, 230, 200, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        calm = ease((t - self.eq) / 2.2)
        q = (.20 * ease((t - self.m) / 1.0) - .40 * ease((t - self.g_) / 1.2)) + .10 * np.sin(t * 1.5)
        th = float(q * (1 - calm)) + .035 * np.sin(t * 1.9) * (1 - calm)
        z = max(ease((t - self.tg) / .8) * np.exp(-max(0, t - self.tg - 2) / 1.5), ease((t - self.last) / 1.0))
        self.glow(t, a, (self.gm, .4 + .7 * calm), (self.gt, 2.2 * z))
        px, py, L = C, 240, 520
        col = mix(ASH, GOLD, .7)
        self.line(cv, px, py, px, 800, a * .9, 8, col)
        self.line(cv, px - 150, 802, px + 150, 802, a * .9, 8, col)
        self.line(cv, px - L * np.cos(th), py + L * np.sin(th), px + L * np.cos(th), py - L * np.sin(th), a, 8, col)
        tx, ty = px + 105 * np.sin(-th * 3.2), py - 105 * np.cos(th * 3.2)
        self.line(cv, px, py, tx, ty, a, 7, mix(GOLD, WHITE, z))
        self.orb(cv, tx, ty, 6 + 7 * z, a * (.6 + .4 * z), GOLD, 3)
        self.en(cv, "statute", px + 130, py - 85, 44, a * z)
        for s, n, t0, c in ((1, "merit", self.m, GOLD), (-1, "guilt", self.g_, (176, 116, 96))):
            x, y = px + s * L * np.cos(th), py - s * L * np.sin(th)
            v = ease((t - t0) / .7)
            for d in (-1, 1):
                self.line(cv, x, y, x + d * 150, y + 270, a * .7, 3, col)
            p = self.sk.Path()
            p.moveTo(float(x - 165), float(y + 270))
            p.quadTo(float(x), float(y + 380), float(x + 165), float(y + 270))
            p.close()
            cv.drawPath(p, self.paint(mix((58, 50, 42), c, .35 + .5 * v), a))
            for i in range(7):
                self.orb(cv, x + (i - 3) * 36, y + 252 - 10 * (3 - abs(i - 3)), 10, a * v * .9, c, 2)
            self.en(cv, n, x, y + 400, 50, a * v)


class Strike(Kit):
    """6.18: אף: "כמו שבאף מכה באף מרפא". Ten times for evil; and the same word heals."""
    def setup(self):
        self.ten, self.heal, self.this = self.t("ten times") - .6, self.t("so He heals") - .4, self.t("And this too") - .2
        self.g, self.xs = soft(C, 430, 620, 340), self.row("אף", C, 400)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        h = ease((t - self.heal) / 1.8)
        n = np.clip((t - self.ten) / .34, 0, 10)
        hit = max(0.0, np.exp(-((n % 1) * 3.2)) if 0 < n < 10 else 0)
        dark = float(np.floor(n) / 10) * (1 - h)
        self.glow(t, a, (self.g, .8 * (1 - dark) + 2.0 * h))
        dx = 9 * hit * (1 if int(n) % 2 else -1)
        col = mix(mix(GOLD, (92, 58, 50), dark), WHITE, .55 * h)
        for c, x in zip("אף", self.xs):
            self.ch(cv, c, x + dx, 560, 400, a, col, .3 + .4 * h, 22)
        for i in range(10):                                       # the ten marks
            v = ease((n - i) / .3)
            x = C + (4.5 - i) * 92
            self.line(cv, x, 700 - 26 * v, x - 16 * v, 700 + 26 * v, a * v * (1 - h), 8, (168, 92, 74))
        for i in range(3):                                        # "half of six times, and they are three"
            self.orb(cv, C + (1 - i) * 150, 700, 14, a * ease((t - self.heal - .5 - .4 * i) / .6), GOLD, 4)


class NoFace(Kit):
    """9.4: the sun, fire, water have no face and no back: whoever stands round them is lit alike."""
    def setup(self):
        self.t0 = self.t("from every corner") - .5
        self.no = self.t("There is no way") - .3
        self.g, self.c = soft(C, 440, 700, 420, 1.3), soft(C, 440, 150, 130, 1.3)

    def draw(self, cv, t):
        a, v = self.whole(t, 1.3), ease(t / 3)
        self.light((self.g[:, :, None] * np.array([30, 66, 104], np.float32) + self.c[:, :, None] * np.array([110, 150, 150], np.float32)) * a * (1 + .03 * np.sin(t * 2)), t)
        for i in range(48):                                       # its light goes out on every side alike
            th = 2 * np.pi * i / 48
            for m in range(3):
                k = (t * .22 + m / 3) % 1
                r = 130 + 330 * k
                cv.drawCircle(float(C + 1.55 * r * np.cos(th)), float(440 + .80 * r * np.sin(th)), 2.6, self.paint(WHITE, a * .55 * np.sin(np.pi * k) * v))
        turn = .16 * t
        for i in range(20):                                       # those who stand round it go round it, and nothing changes for them
            th = 2 * np.pi * i / 20 + turn
            x, y = C + 800 * np.cos(th), 440 + 375 * np.sin(th)
            s = .8 + .25 * np.sin(th)
            self.orb(cv, x, y, 13 * s, a, GOLD, 2.6)
            ux, uy = np.cos(th), .47 * np.sin(th)
            self.line(cv, x + 26 * ux, y + 26 * uy, x + 92 * ux, y + 92 * uy, a * .8 * ease((t - self.no) / 1.5), 9 * s, (9, 8, 7))


class Witnesses(Kit):
    """10.6, 10.9 (the book's figure n10_edim): what is sensed, understood, received stand; imagination takes the look of each in turn, and alone there is nothing in it."""
    def setup(self):
        t = self.t
        self.imag, self.aff, self.alone = t("imagination is") - .3, t("the intellect or the sense affirms") - .2, t("if it testifies alone") - .1
        self.fall = t("do not believe it") - .2
        self.X = [C + 560, C, C - 560]
        self.c = [(238, 190, 110), (196, 214, 232), (214, 226, 170)]
        self.g = [soft(x, 330, 260, 240) for x in self.X]
        self.start = max(.5, self.imag - 4)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        out = ease((t - self.fall) / 1.0)
        self.glow(t, a, *[(g, .9) for g in self.g])
        for x, n, c in zip(self.X, ("sensed", "understood", "received"), self.c):
            self.orb(cv, x, 330, 34, a, c, 3.6)
            self.en(cv, n, x, 455, 54, a)
        v = ease((t - self.imag) / .8)
        u = (t - self.imag) * .45
        i = int(np.floor(u)) % 3
        k = float(ease((u % 1 - .55) / .45))
        x = self.X[i] + (self.X[(i + 1) % 3] - self.X[i]) * k
        c = mix(self.c[i], self.c[(i + 1) % 3], k)
        y = 640 + 14 * np.sin(t * 2.1)
        if t > self.alone:
            q = ease((t - self.alone) / 1.2)
            x, c = x + (C - x) * q, mix(c, ASH, q)
        r = 30 * (1 + .12 * np.sin(t * 7))
        self.ring(cv, x, y, r, r, a * v * (1 - out), 5, c)
        self.orb(cv, x, y, 24, a * v * (1 - ease((t - self.alone) / 1.4)), c, 3)
        self.ring(cv, x, y, r + 260 * out, r + 260 * out, a * v * out * (1 - out) * 2, 3, ASH)
        self.en(cv, "imagined", x, y + 105, 54, a * v * (1 - out))
