"""One Name, Four Letters, Was Is Will Be, Place, The Wheel, Twelve Months."""
from base import *  # noqa: F401,F403
from base import (Names, NAME, TWELVE, N42, N72, RED, round_, C, W, GOLD, WHITE, IVORY, ASH, BLUE, FIRE, FADE, YX, VAL, PLAIN, ease, mix, soft, num, same, np, permutations)


class Rings(Names):
    """The cover: 4, 12, 42, 72 (חיי העולם הבא 19)."""
    R = ((440, 205, 60), (668, 300, 42), (872, 388, 27))

    def setup(self):
        self.p = [round_(12, *self.R[0][:2]), round_(42, *self.R[1][:2]), round_(72, *self.R[2][:2])]
        self.items = [TWELVE, list(N42), N72]
        self.g = soft(C, 430, 330, 190)
        self.big = soft(C, 430, 900, 420, 2.2)
        self.times()

    def times(self):
        t = self.t
        self.o = [t("a ring of twelve words") - .3, t("a ring of forty-two letters") - .3, t("around them all") - .1]
        self.hot = [(t("The Name of seventy-two is the") - .1, 2), (t("And the Name of forty-two is") - .1, 1), (t("And the Name of twelve is") - .1, 0), (t("which is the root") - .1, -1)]
        self.wave = t("So each ring is") - .2

    def openness(self, i, t):
        return float(ease((t - self.o[i]) / 2.4))

    def center(self, t):
        return 1.0

    def draw(self, cv, t):
        a = self.whole(t, 1.4, 1.6)
        lit = [0.0, 0.0, 0.0, 0.0]                        # center, 12, 42, 72
        for j, (s, r) in enumerate(self.hot):
            z = self.hot[j + 1][0] if j + 1 < len(self.hot) else s + 4
            lit[r + 1] = max(lit[r + 1], float(ease((t - s) / .5) * (1 - ease((t - z) / .6))))
        w = t - self.wave
        for r in range(4):
            if 0 < w:
                lit[r] = max(lit[r], float(np.exp(-((w - .8 - 1.3 * r) / .75) ** 2)))
        self.glow(t, a, (self.g, .8 + 1.3 * lit[0]), (self.big, .5 * max(self.openness(2, t), 0) + .4 * max(lit)))
        for i, (rx, ry, S) in enumerate(self.R):
            k = self.openness(i, t)
            if k <= 0:
                continue
            r0 = (150, 60) if i == 0 else self.R[i - 1][:2]
            fx, fy = (r0[0] + (rx - r0[0]) * k) / rx, (r0[1] + (ry - r0[1]) * k) / ry
            self.ring(cv, C, 430, rx * fx, ry * fy, a * k * .16, 1.5)
            col = mix(mix(GOLD, ASH, .30 - .10 * i), WHITE, .75 * lit[i + 1])
            for (x, y), w_ in zip(self.p[i], self.items[i]):
                self.small(cv, w_, C + (x - C) * fx, 430 + (y - 430) * fy + S * .30, S * (.5 + .5 * k), a * k * (.80 + .20 * lit[i + 1]), col, .35 * lit[i + 1])
        self.word(cv, NAME, C, 430 + 44, 150, a * self.center(t), mix(GOLD, WHITE, .3 + .7 * lit[0]), .35 + .5 * lit[0])


class RingsClose(Rings):
    """And they go in again (אור השכל 7:27; אוצר עדן גנוז 29:13)."""
    def times(self):
        t = self.t
        self.o = [0, 0, 0]
        self.z = [t("And the Name of forty-two") + .4, t("For all came out") - .6, t("the Name of twelve is three") - 1.0]      # 12 goes in last
        self.z = [t("and all goes to one place") - .3, t("twice twenty-one is") + .2, t("And so are the others") + .1]
        self.hot = [(t("The Name of twelve is three") - .1, 0), (t("And the Name of forty-two") - .1, 1), (t("If you seek") - .2, -1)]
        self.wave = 1e9

    def openness(self, i, t):
        return float(1 - ease((t - self.z[i]) / 3.0))


class Weight(Names):
    """10 + 5 + 6 + 5 = 26."""
    def setup(self):
        t = self.t
        self.n = [t("The first is ten") + .5, t("The second is five") + .6, t("The third is six") + .5, t("again: five") + .4]
        self.sum = t("Together, twenty-six") + .4
        self.g = soft(C, 420, 820, 330)
        self.x = self.row(NAME, C, 380, gap=70)
        assert num(NAME) == 26

    def draw(self, cv, t):
        a = self.whole(t, 1.4)
        s = ease((t - self.sum) / .9)
        self.glow(t, a, (self.g, .7 + .6 * s))
        for i, (c, x) in enumerate(zip(NAME, self.x)):
            v = float(ease((t - self.n[i]) / .5))
            hot = float(np.exp(-max(0, t - self.n[i]) / 1.2)) * v
            self.ch(cv, c, x, 500, 380, a, mix(GOLD, WHITE, .8 * hot + .4 * s), .3 + .4 * hot, 24)
            xx = x + (C - x) * ease((t - self.sum) / 1.0)
            self.en(cv, str(VAL[c]), xx, 660, 92, a * v * (1 - ease((t - self.sum - .45) / .5)), WHITE)
        self.en(cv, "26", C, 705, 170, a * ease((t - self.sum - .5) / .5), GOLD)


class Written(Names):
    """יהוה, אדני, אלהים: 26 + 65 + 86 = 177 = גן עדן (118, 120)."""
    def setup(self):
        t = self.t
        self.read = t("Another name is read") - .2
        self.n = [t("as it is written is twenty-six") + .8, t("is sixty-five") - .1, t("And a third") - .1]
        self.s, self.e = t("The three together") - .1, t("the Garden of Eden") - .4
        assert [num(NAME), num("אדני"), num("אלהים")] == [26, 65, 86] and 26 + 65 + 86 == num("גן עדן") == 177
        self.g = soft(C, 420, 900, 340)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        r = float(ease((t - self.read) / 1.0))
        k = float(ease((t - self.n[0] + .9) / 1.1))            # into three lines
        s, e = float(ease((t - self.s) / 1.4)), float(ease((t - self.e) / 1.0))
        self.glow(t, a, (self.g, .7 + .8 * e))
        out = 1 - s
        # first: one line, and the other over it
        yN, SN = 520 + (200 - 520) * k, 330 - 160 * k
        yA, SA = (300 if r < 1 or k < 1 else 0), 170
        yA = 250 + (430 - 250) * k
        if out > 0:
            self.word(cv, NAME, C + 130 * k, yN, SN, a * out * (1 - .55 * r * (1 - k)), GOLD)
            self.word(cv, "אדני", C + 130 * k, yA, SA, a * out * r, WHITE, .45)
            self.en(cv, "written", C + 560, 505, 52, a * r * (1 - k))
            self.en(cv, "read", C + 560, 235, 52, a * r * (1 - k))
            q = float(ease((t - self.n[2]) / .8))
            self.word(cv, "אלהים", C + 130 * k, 660, 170, a * out * q, GOLD)
        for i, (v, y) in enumerate(((26, 190), (65, 420), (86, 650))):
            q = float(ease((t - self.n[i]) / .5))
            yy = y + (430 - y) * s
            self.en(cv, str(v), C - 420 + 420 * s, yy, 110, a * q * (1 - ease((s - .7) / .3)), WHITE)
        self.en(cv, "177", C, 430 - 200 * e, 170 - 40 * e, a * ease((t - self.s - 1.1) / .5), GOLD)
        self.word(cv, "גן עדן", C, 560, 260, a * e, WHITE, .5)
        self.en(cv, "the Garden of Eden", C, 690, 64, a * e)


class Tree(Names):
    """שערי אורה: the Name is the trunk; names are roots, names are branches."""
    def setup(self):
        t = self.t
        self.isv = t("It says that He is") - .2
        self.trunk, self.roots, self.br = t("the trunk of the tree") - .3, t("some of them are a root") - .1, t("some of them are branches") - .2
        self.hold = t("The trunk holds") - .1
        r = np.random.default_rng(5)
        self.b = []

        def grow(x, y, ang, L, d, t0):
            x1, y1 = x + L * np.cos(ang), y - L * np.sin(ang)
            self.b.append((x, y, x1, y1, d, t0, ang + r.uniform(-.25, .25)))
            if d < 4:
                for s in (-1, 1):
                    grow(x1, y1, ang + s * r.uniform(.22, .52), L * r.uniform(.66, .84), d + 1, t0 + .5)
        for y, sd, an in ((300, 1, .55), (250, -1, .62), (400, 1, .28), (380, -1, .30), (180, 1, .95), (170, -1, 1.0)):
            grow(C + sd * 60, y, an if sd > 0 else np.pi - an, 190, 1, (400 - y) / 400)
        self.rt = []
        for i in range(9):
            sd = 1 if i % 2 else -1
            self.rt.append((C + sd * 30, 770, C + sd * (120 + 95 * i), 835 + 8 * (i % 3), r.uniform(0, 1)))
        self.g = soft(C, 460, 300, 420, 1.8)
        self.up = soft(C, 260, 820, 260, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.6)
        k, b, rr, h = [float(ease((t - s) / d)) for s, d in ((self.trunk, 1.4), (self.br, 1), (self.roots, 1.6), (self.hold, 1.2))]
        one = float(ease((t - self.isv) / 1.0))
        self.glow(t, a, (self.g, .7 + .5 * one + .7 * h), (self.up, 1.0 * b))
        for x0, y0, x1, y1, q in self.rt:
            v = float(ease((t - self.roots - .5 * q) / 1.2))
            if v > 0:
                p = self.sk.Path()
                p.moveTo(float(x0), float(y0))
                p.quadTo(float(x0 + (x1 - x0) * .3 * v), float(y0 + 40 * v), float(x0 + (x1 - x0) * v), float(y0 + (y1 - y0) * v))
                cv.drawPath(p, self.paint(mix(ASH, GOLD, .5), a * v * .8, 0, 3))
        for x0, y0, x1, y1, d, t0, bend in self.b:
            v = float(ease((t - self.br - t0) / .8))
            if v <= 0:
                continue
            x, y = x0 + (x1 - x0) * v, y0 + (y1 - y0) * v
            self.line(cv, x0, y0, x, y, a * .75, 10 - 2.2 * d, mix(ASH, GOLD, .45))
            if d == 4:
                self.orb(cv, x1, y1, 5.5 + 1.2 * np.sin(t * 2 + x1), a * ease((v - .7) / .3), GOLD, 3)
        for i, c in enumerate(NAME):                             # from a line to a trunk
            xl = self.row(NAME, C, 300)[i]
            x, y = xl + (C - xl) * k, 520 + (205 + 180 * i - 520) * k
            self.ch(cv, c, x, y + 20 * k, 300 - 120 * k, a, mix(GOLD, WHITE, .3 + .5 * h), .35 + .3 * h, 22)


class Three(Names):
    """היה, והוה, ויהיה: 20 + 22 + 36 = 78 = 3 × 26 (164)."""
    WS = [("היה", "He was"), ("והוה", "and He is"), ("ויהיה", "and He will be")]

    def setup(self):
        t = self.t
        self.w = [t("He was") - .2, t("And He is") - .1, t("And He will be") - .1]
        self.n = [t("He was: twenty") + .2, t("And He is: twenty-two") + .2, t("And He will be: thirty-six") + .3]
        self.go = t("And seventy-eight is three") - .2
        self.s78 = t("they are seventy-eight") + .1
        self.nm = [t("is the Name the Name") - .1, t("the Name the Name the Name") + .75, t("the Name the Name the Name") + 1.4]
        assert [num(w) for w, _ in self.WS] == [20, 22, 36] and 78 == 3 * num(NAME)
        self.x = [C + 560, C, C - 560]
        self.pa, self.pb = [], []
        for i, (w, _) in enumerate(self.WS):
            m = num(w)
            for j in range(m):
                self.pa.append((self.x[i] + (j % 9 - 4) * 42, 600 + (j // 9) * 42, i, j))
        for g in range(3):
            for j in range(26):
                self.pb.append((self.x[g] + (j % 9 - 4 + (.5 if j >= 18 else 0)) * 42, 600 + (j // 9) * 42))
        self.g = soft(C, 430, 950, 340, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        k = float(np.clip((t - self.go) / 2.6, 0, 1))
        self.glow(t, a, (self.g, .5 + .7 * ease((k - .6) / .4)))
        nm = [float(ease((t - s) / .8)) for s in self.nm]
        for i, (w, e) in enumerate(self.WS):
            v = float(ease((t - self.w[i]) / .7))
            self.word(cv, w, self.x[i], 330, 210, a * v * (1 - nm[i]), GOLD)
            self.word(cv, NAME, self.x[i], 330, 210, a * nm[i], WHITE, .5)
            self.en(cv, e, self.x[i], 425, 54, a * v * (1 - nm[i]))
            q = float(ease((t - self.n[i]) / .5))
            self.en(cv, str(num(w)), self.x[i], 525, 74, a * q * (1 - ease(k * 4)), WHITE)
            self.en(cv, "26", self.x[i], 525, 74, a * ease((k - .85) / .15), GOLD)
        self.en(cv, "78", C, 810, 84, a * ease((t - self.s78) / .5) * (1 - ease((k - .9) / .1)), GOLD)
        for m, ((x0, y0, i, j), (x1, y1)) in enumerate(zip(self.pa, self.pb)):
            v = float(ease((t - self.n[i] - .5 - .035 * j) / .3))
            q = float(ease(k * 1.5 - .5 * m / 78))
            self.orb(cv, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 40 * np.sin(np.pi * q), 9, a * v, mix(GOLD, WHITE, .4 * np.sin(np.pi * q)), 2.2)


class Squares(Names):
    """10² + 5² + 6² + 5² = 186 = מקום (160)."""
    def setup(self):
        t = self.t
        self.g0 = t("as a line becomes a square") - .3
        self.n = [t("Ten times ten") - .1, t("Five times five is") - .1, t("Six times six") - .1, t("And five times five") - .1]
        self.s, self.p = t("The four squares are") - .1, t("the number of the word") + .4
        assert sum(VAL[c] ** 2 for c in NAME) == 186 == num("מקום")
        self.cell, gap = 33, 70
        w = [VAL[c] * self.cell for c in NAME]
        x = C + (sum(w) + 3 * gap) / 2
        self.x = []
        for k in w:
            self.x.append(x - k)
            x -= k + gap
        self.g = soft(C, 470, 900, 330, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        s, p = float(ease((t - self.s) / 1.2)), float(ease((t - self.p) / 1.0))
        self.glow(t, a, (self.g, .5 + .8 * p))
        c0, B = self.cell, 600
        for i, ch in enumerate(NAME):
            n, x = VAL[ch], self.x[i]
            line = float(ease((t - self.g0 + 1.6 + .1 * i) / .8))
            up = float(np.clip((t - self.n[i] - .2) / 1.2, 0, 1))
            hot = float(np.exp(-max(0, t - self.n[i]) / 1.5)) * (t > self.n[i])
            for r in range(n):
                for q in range(n):
                    v = line if r == 0 else float(ease(up * 1.4 - .4 * r / n) if up > 0 else 0)
                    if v <= 0 or p >= .5:
                        continue
                    y = B - r * c0
                    cv.drawRect(self.sk.Rect.MakeLTRB(float(x + (n - 1 - q) * c0 + 2), float(y - c0 + 2), float(x + (n - q) * c0 - 2), float(y - 2)), self.paint(mix((96, 78, 50), GOLD, .25 + .6 * hot), a * v * .8 * (1 - ease(p * 2))))
            self.ch(cv, ch, x + n * c0 / 2, B + 110, 130, a * (1 - ease(p * 2)), GOLD)
            self.en(cv, f"{n * n}", x + n * c0 / 2, B - n * c0 - 24, 70, a * ease((up - .8) / .2) * (1 - s), WHITE)
        self.en(cv, "186", C, 180 + 60 * p, 130, a * ease((t - self.s - .4) / .6), GOLD)
        if p > 0:
            p = float(ease((p - .4) / .6))
            self.word(cv, "מקום", C, 540, 300, a * p, WHITE, .5)
            for c, x in zip("מקום", self.row("מקום", C, 300)):
                self.en(cv, str(VAL[c.translate(PLAIN)]), x, 640, 52, a * p * .85)
            self.en(cv, "place", C, 740, 72, a * p)


class TenSquares(Names):
    """1² + 2² + … + 10² = 385 = שכינה (160)."""
    def setup(self):
        t = self.t
        self.y = .8
        self.up = t("Square each of them") - .1
        self.end = t("until ten times ten", end=True)
        self.s, self.p = t("three hundred and eighty-five") - .2, t("the word Shechinah") - .2
        assert sum(k * k for k in range(1, 11)) == 385 == num("שכינה")
        self.g = soft(C, 470, 900, 330, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        p = float(ease((t - self.p) / 1.0))
        self.glow(t, a, (self.g, .5 + .8 * p))
        self.ch(cv, "י", C, 420, 300, a * (1 - ease((t - self.up + 2.6) / 1.2)), GOLD)
        c0, gap = 25, 22
        x, tot = C + (55 * c0 + 9 * gap) / 2, 0
        for n in range(1, 11):
            t0 = self.up + .3 + (self.end - self.up) * ((n - 1) / 9.5) ** .8
            line = float(ease((t - self.up + 2.2 - .1 * n) / .5))
            v = float(np.clip((t - t0) / .7, 0, 1))
            x -= n * c0
            for r in range(n):
                q = line if r == 0 else float(ease(v * 1.3 - .3 * r / n) if v > 0 else 0)
                if q <= 0 or p >= .5:
                    continue
                for j in range(n):
                    cv.drawRect(self.sk.Rect.MakeLTRB(float(x + j * c0 + 1.5), float(610 - r * c0 - c0 + 1.5), float(x + (j + 1) * c0 - 1.5), float(610 - r * c0 - 1.5)),
                                self.paint(mix((96, 78, 50), GOLD, .35 + .5 * np.exp(-max(0, t - t0) / .8) * (v > 0)), a * q * .8 * (1 - ease(p * 2))))
            self.en(cv, str(n), x + n * c0 / 2, 665, 40, a * line * (1 - ease(p * 2)))
            self.en(cv, str(n * n), x + n * c0 / 2, 590 - n * c0, 40 if n > 2 else 34, a * ease((v - .7) / .3) * (1 - ease(p * 2)), WHITE)
            x -= gap
        self.en(cv, "385", C, 220, 140, a * ease((t - self.s) / .6), GOLD)
        if p > 0:
            p = float(ease((p - .4) / .6))
            self.word(cv, "שכינה", C, 540, 280, a * p, WHITE, .5)
            for c, xx in zip("שכינה", self.row("שכינה", C, 280)):
                self.en(cv, str(VAL[c]), xx, 635, 50, a * p * .85)
            self.en(cv, "the Presence that dwells", C, 740, 66, a * p)


class TwentyFour(Names):
    """4 × 6 = 24 orders; two equal letters, and 12 are left (סתרי תורה)."""
    def setup(self):
        t = self.t
        self.r0 = t("Put one letter at the head") + .2
        self.r1 = t("Four times six is") - .2
        self.n24, self.two, self.off = t("is twenty-four") + .1, t("two of the letters are the same") - .2, t("Take the colors away") + .1
        self.fall, self.st = t("every word falls") - .1, t("A letter is a stone") - .2
        L = [("י", 0), ("ה", 1), ("ו", 0), ("ה", 2)]
        self.p = []
        for h in range(4):
            rest = [i for i in range(4) if i != h]
            for q in permutations(rest):
                self.p.append((h, *q))
        self.words = ["".join(L[i][0] for i in q) for q in self.p]
        self.mark = [[L[i][1] for i in q] for q in self.p]
        uniq = list(dict.fromkeys(self.words))
        assert len(self.p) == 24 and len(uniq) == 12
        self.a_ = [(C + 750 - (j % 6) * 300, 175 + (j // 6) * 175) for j in range(24)]
        self.b_ = [(C + 750 - (uniq.index(w) % 6) * 300, 330 + (uniq.index(w) // 6) * 230) for w in self.words]
        self.g = soft(C, 430, 1000, 400, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        k = float(np.clip((t - self.fall) / 2.4, 0, 1))
        col = float(ease((t - self.two) / .8) * (1 - ease((t - self.off) / 1.2)))
        st = float(ease((t - self.st) / 1.0))
        self.glow(t, a, (self.g, .5 + .6 * ease(k)))
        S = 100 + 24 * float(ease(k))
        for j, (w, m) in enumerate(zip(self.words, self.mark)):
            h = j // 6
            t0 = self.r0 + (self.r1 - self.r0) * h / 4 + .55 * (j % 6) * (self.r1 - self.r0) / 24
            v = float(ease((t - t0) / .45))
            if v <= 0:
                continue
            q = float(ease(k * 1.5 - .5 * j / 24))
            (x0, y0), (x1, y1) = self.a_[j], self.b_[j]
            x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q
            if st > 0:
                f = self.font(S)
                ww = f.measureText(w) / 2 + 16
                r = self.sk.Path()
                r.addRoundRect(self.sk.Rect.MakeLTRB(float(x - ww), float(y - .80 * S), float(x + ww), float(y + .26 * S)), 10, 10)
                cv.drawPath(r, self.paint(mix(ASH, GOLD, .5), a * st * .5, 0, 2.5))
            for i, (c, xx) in enumerate(zip(w, self.row(w, x, S))):
                base = mix(GOLD, WHITE, .65 if i == 0 and k < .05 else .1)
                self.ch(cv, c, xx, y, S, a * v, mix(base, (0, 0, 0), 0) if m[i] == 0 or col <= 0 else mix(base, BLUE if m[i] == 1 else RED, col), .22, 12)
        self.en(cv, "24", C, 835, 96, a * ease((t - self.n24) / .5) * (1 - ease(k * 3)), WHITE)
        self.en(cv, "12", C, 190, 110, a * ease((k - .8) / .2), WHITE)


class Heads(Names):
    """The twelve in a ring: the heads, read around, are the Name three times (פרדס 21:9)."""
    RX, RY, S = 720, 330, 92

    def setup(self):
        t = self.t
        self.p = round_(12, self.RX, self.RY)
        self.q = [t("The first four heads") - .1, t("The next four are") - .1, t("And the last four") - .1]
        self.g = soft(C, 430, 480, 260)

    def draw(self, cv, t):
        a = self.whole(t, 1.3)
        d = max(0, sum(ease((t - s) / 1.5) for s in self.q))
        self.glow(t, a, (self.g, .5 + .35 * d))
        self.ring(cv, C, 430, self.RX, self.RY, a * .14, 1.5)
        for i, (w, (x, y)) in enumerate(zip(TWELVE, self.p)):
            v = float(ease((t - .12 * i) / .8))
            nx = self.q[i // 4 + 1] if i < 8 else self.q[2] + 2.2
            t0 = self.q[i // 4] + (nx - self.q[i // 4]) * (i % 4) / 4.4
            h = float(ease((t - t0) / .35))
            now = h * float(np.exp(-max(0, t - t0) / .9))
            for j, (c, xx) in enumerate(zip(w, self.row(w, x, self.S))):
                self.ch(cv, c, xx, y + 30, self.S, a * v * (1 if j == 0 else 1 - .45 * h), mix(mix(GOLD, ASH, .3), WHITE, (h if j == 0 else 0)), .2 + (.6 * now if j == 0 else 0), 14)
            f = float(ease((t - t0 - .1) / .7))                         # the head goes to its place in the middle
            if f > 0:
                xe = self.row(NAME, C, 150)[i % 4]
                xs = self.row(w, x, self.S)[0]
                ye = 300 + 150 * (i // 4)
                self.ch(cv, w[0], xs + (xe - xs) * f, y + 30 + (ye - y - 30) * f, self.S + (150 - self.S) * f, a * min(1, f * 3), WHITE, .45, 18)


class Year(Names):
    """The same words, gathered by their heads: four seasons, twelve months (פרדס 21:16); 12 × 26 = 312 = חדש."""
    M = [("spring", "Nisan Iyar Sivan"), ("summer", "Tammuz Av Elul"), ("autumn", "Tishrei Marcheshvan Kislev"), ("winter", "Tevet Shevat Adar")]
    ROWS = [["יהוה", "יההו", "יוהה"], ["הוהי", "הויה", "ההיו"], ["והיה", "וההי", "ויהה"], ["היהו", "היוה", "ההוי"]]          # Gross p. יא
    assert sorted(sum(ROWS, [])) == sorted(TWELVE)

    def setup(self):
        t = self.t
        self.p = round_(12, 720, 330)
        self.go = t("gather the words") - .1
        self.h = [t("Three begin with the first") - .1, t("three with the second") - .1, t("three with the third") - .1, t("and three with the last") - .1]
        self.s = [t("they are the season of Nisan") - .1, t("the summer") - .3, t("the autumn") - .3, t("the winter") - .3]
        self.once, self.w, self.mo = t("goes around once") - .1, t("Twelve times twenty-six") - .1, t("the number of the word month") - .1
        self.tw = t("Abulafia draws twelve") - .1
        assert 12 * num(NAME) == 312 == num("חדש")
        self.x = [C + 690 - 460 * i for i in range(4)]
        self.g = soft(C, 430, 1000, 380, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        z = float(ease((t - self.w) / 1.0))
        rg = float(ease((t - self.tw) / 1.2))
        self.glow(t, a, (self.g, .5 + .4 * z))
        o = a * (1 - .0 * z)
        for i, r in enumerate(self.ROWS):
            s = float(ease((t - self.s[i]) / .8))
            on = max(float(ease((t - self.h[i]) / .5)) * float(np.exp(-max(0, t - self.h[i]) / 1.4)), s * float(np.exp(-max(0, t - self.s[i]) / 2.5)))
            wv = t - self.once
            on = max(on, float(np.exp(-((wv - .35 - .45 * i) / .3) ** 2)) if wv > 0 else 0)
            up = 1 - .0 * z
            self.ch(cv, NAME[i], self.x[i], 190, 170, o * ease((t - self.h[i]) / .6) * up, mix(GOLD, WHITE, .3 + .7 * on), .3 + .5 * on, 20)
            self.en(cv, self.M[i][0], self.x[i], 285, 54, o * s)
            for j, w in enumerate(r):
                q = float(ease((t - self.go - .12 * (3 * i + j)) / 1.5))
                x0, y0 = self.p[TWELVE.index(w)]
                x, y = x0 + (self.x[i] - x0) * q, y0 + 30 + (400 + 132 * j - y0 - 30) * q
                S = 92 - 6 * q
                xs = self.row(w, x + (0 * q), S)
                for m, (c, xx) in enumerate(zip(w, xs)):
                    self.ch(cv, c, xx, y, S, o, mix(GOLD, WHITE, .9 * on if m == 0 else .35 * on), .2 + .3 * on, 12)
                self.en(cv, self.M[i][1].split()[j], self.x[i], y + 43, 36, o * s * .9)
        if z > 0:
            self.en(cv, "12 × 26 = 312", C + 330, 800, 62, a * z * (1 - rg), GOLD)
            m = float(ease((t - self.mo) / .7))
            self.word(cv, "חדש", C - 250, 805, 100, a * m * (1 - rg), WHITE, .4)
            self.en(cv, "month", C - 450, 798, 54, a * m * (1 - rg))
        if rg > 0:
            for i in range(12):
                cx = C + 803 - 146 * i
                v = float(ease((t - self.tw - .12 * i) / .5))
                for j in range(12):
                    th = 2 * np.pi * j / 12 + t * .5 * (1 if i % 2 else -1)
                    cv.drawCircle(float(cx + 44 * np.cos(th)), float(788 + 44 * np.sin(th)), 4.2, self.paint(mix(GOLD, WHITE, .3), a * v * .9))


class House(Names):
    """Six sides, twelve edges (פרדס 21:7)."""
    def setup(self):
        t = self.t
        self.f = t("It has six sides") - .2
        self.e = [t("Four around the ceiling") - .1, t("Four around the floor") - .1, t("And four standing") - .1]
        self.w = t("which are the twelve forms") - .4
        self.n = t("wall meets wall", end=True) + .2
        x0, y0, w, h, dx, dy = C - 480, 270, 620, 460, 330, -180
        A, B, D, E = (x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)
        a, b, d, e = [(x + dx, y + dy) for x, y in (A, B, D, E)]
        self.edges = [(B, A), (A, a), (a, b), (b, B), (D, E), (E, e), (e, d), (d, D), (B, D), (A, E), (a, e), (b, d)]
        self.V = [A, B, D, E, a, b, d, e]
        self.g = soft(C - 10, 430, 620, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        w = float(ease((t - self.w) / 1.2))
        self.glow(t, a, (self.g, .5 + .7 * w))
        fv = float(ease((t - self.f) / 1.5)) * (1 - float(ease((t - self.e[0]) / 1.0)))
        A, B, D, E, a_, b_, d_, e_ = self.V
        for k, q in enumerate(((a_, b_, d_, e_), (A, a_, e_, E), (E, D, d_, e_), (A, B, b_, a_), (B, b_, d_, D), (A, B, D, E))):
            v = float(ease((t - self.f - .25 * k) / .6)) * (1 - float(ease((t - self.e[0]) / 1.0)))
            p = self.sk.Path()
            p.moveTo(*map(float, q[0]))
            for z in q[1:]:
                p.lineTo(*map(float, z))
            p.close()
            cv.drawPath(p, self.paint(mix(GOLD, ASH, .4), a * v * .10))
            cv.drawPath(p, self.paint(ASH, a * v * .35, 0, 2))
        for i, (p, q) in enumerate(self.edges):
            t0 = self.e[i // 4] + .28 * (i % 4)
            v = float(ease((t - t0) / .7))
            if v <= 0:
                continue
            hid = i in (5, 6, 10)
            now = float(np.exp(-max(0, t - t0) / .9))
            x, y = p[0] + (q[0] - p[0]) * v, p[1] + (q[1] - p[1]) * v
            self.line(cv, *p, x, y, a * (.45 if hid else .9), 4, mix(GOLD, WHITE, now))
            self.line(cv, *p, x, y, a * now * .5, 14, mix(GOLD, WHITE, .3))
            if w > 0:
                f = {0: .75, 6: .40, 8: .38, 10: .62}.get(i, .5)
                mx, my = p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f
                r = self.sk.Path()
                r.addRoundRect(self.sk.Rect.MakeLTRB(float(mx - 86), float(my - 36), float(mx + 86), float(my + 34)), 12, 12)
                cv.drawPath(r, self.paint((22, 20, 18), a * w * .92))
                self.word(cv, TWELVE[i], mx, my + 22, 74, a * w, mix(GOLD, WHITE, .35), .25)
        self.en(cv, "12", C + 740, 470, 150, a * ease((t - self.n) / .6), WHITE)
