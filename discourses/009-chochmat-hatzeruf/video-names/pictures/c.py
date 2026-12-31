"""Three Verses at the Sea, Why the Middle Verse Is Reversed, Twelve Stones, How It Was Said, All Goes to One Place."""
from base import *  # noqa: F401,F403
from base import (Names, NAME, N72, V1, V2, V3, A1, A2, A3, RED, fin, C, W, GOLD, WHITE, IVORY, ASH, BLUE, GREEN, FIRE, FADE, YX, VAL, PLAIN, ease, mix, soft, noise, num, np)

SIDE = (WHITE, (232, 134, 100), GOLD)                          # Kindness, Might, Beauty


class Weave(Names):
    """Exodus 14:19-21, seventy-two letters each: the first forward, the second from its end, the third forward (107)."""
    def setup(self):
        t = self.t
        self.v = [t("The angel of God moved") - .2, t("And he came between") - .2, t("And Moses stretched out") - .2]
        self.big = t("Lay them in three lines") - .2
        self.dirs = [t("Two of them are read") - .1, t("the middle one from its last") - .1]
        self.p = [t("The first letter of the first") - .1, t("The last letter of the second") - .1, t("The first letter of the third") - .1]
        self.n1 = t("these three are the first name") - .5
        self.n2, self.n3 = t("the second name") - .4, t("And the next the third") + .5
        self.go, self.z = t("Make of the three a name") + .2, t("are finished together") + .3
        f = self.font(40)
        self.k = [1780 / f.measureText(v) for v in (V1, V2, V3)]
        self.rows = [A1, A2[::-1], A3]
        self.g = soft(C, 430, 1000, 380, 2)
        self.stp = 128

    def count(self, t):
        """How many names are made."""
        n = float(ease((t - self.n1) / .6)) + float(ease((t - self.n2) / .6)) + float(ease((t - self.n3) / .6))
        k = float(np.clip((t - self.go) / (self.z - self.go), 0, 1))
        return n + 69 * k ** 1.35

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        b = float(ease((t - self.big) / 1.2))
        self.glow(t, a, (self.g, .5 + .2 * b))
        if b < 1:
            for i, v in enumerate((V1, V2, V3)):
                q = float(ease((t - self.v[i]) / 1.0))
                sh = float(np.clip((t - self.v[i]) / 2.2, 0, 1))
                S = 40 * self.k[i]
                f, x = self.font(S), C + 890
                for m, c in enumerate(v):
                    w = f.measureText(c)
                    if c != " ":
                        self.ch(cv, c, x - w / 2, 270 + 170 * i, S, a * (1 - b) * float(ease(sh * 1.3 * len(v) / 6 - m / 6)), GOLD, .15, 9)
                    x -= w
                self.en(cv, "72", C, 330 + 170 * i, 40, a * (1 - b) * ease((t - self.v[2] - 2.2 - .2 * i) / .5))
        if b <= 0:
            return
        n = self.count(t)
        X0 = C + 760
        sc = max(0.0, n - 5.5) * self.stp
        ys = [185, 335, 485]
        for i in range(72):
            x = X0 - i * self.stp + sc
            if not -90 < x < W + 90:
                continue
            made = float(ease((n - i) * 1.0)) if n > i else 0
            edge = float(ease((x + 40) / 120) * ease((W + 40 - x) / 120))
            for r in range(3):
                pick = float(ease((t - self.p[r]) / .5)) if i == 0 else made
                run = 0.0
                d = t - (self.dirs[1] if r == 1 else self.dirs[0])
                if 0 < d < 2.6:                                      # a light goes along the line, the way it is read
                    run = float(np.exp(-((i - (d * 6 if r != 1 else 13 - 0 + 0 - d * 6 + (0))) / 1.2) ** 2)) if r != 1 else float(np.exp(-((i - d * 6) / 1.2) ** 2))
                hot = max(run, pick * float(np.exp(-max(0, (n - i - 1)) / 2.0)) if (i or n > .5) else pick)
                self.ch(cv, self.rows[r][i], x, ys[r], 104, a * b * edge * (1 - .45 * made), mix(mix(SIDE[r], GOLD, .45), WHITE, .7 * hot), .15 + .45 * hot, 14)
                if 0 < made < 1:
                    yy = ys[r] + (715 - ys[r]) * made
                    xe = self.row(N72[i], x, 66)[r]
                    self.ch(cv, self.rows[r][i], x + (xe - x) * made, yy, 104 - 38 * made, a * edge * .9, WHITE, .5, 14)
            self.word(cv, fin(N72[i]), x, 715, 66, a * edge * float(ease((n - i - .85) / .15)), WHITE, .4)
        for r in range(3):                                          # which way each line is read
            d = float(ease((t - (self.dirs[1] if r == 1 else self.dirs[0])) / .5)) * (1 - float(ease((t - self.go) / .8)))
            self.line(cv, C + 840, ys[r] + 28, C - 840, ys[r] + 28, a * d * .18, 2)
        self.en(cv, "forward", C - 700, 560, 44, 0)
        c = int(min(72, round(n)))
        self.en(cv, str(c), C, 830, 88, a * ease((t - self.go) / .6), GOLD)


class SeventyTwo(Names):
    """The names, nine rows of eight; 3 × 72 = 216; 5 × 216 = 1080 = אלף ונכ"י: אנכי (101)."""
    def setup(self):
        t = self.t
        self.n216 = t("Two hundred and sixteen letters") - .1
        self.five, self.k = t("Abulafia takes them five") - .1, t("a thousand and eighty") - .2
        self.al, self.ei, self.i = t("Alef is one") - .1, t("Eighty is three") - .1, t("Together they are Anochi") - .1
        assert 3 * 72 == 216 and 5 * 216 == 1080 == 1000 + num("נכי")
        self.g = soft(C, 430, 1000, 400, 2)

    def draw(self, cv, t):
        a = self.whole(t, .9)
        f, k, i_ = [float(ease((t - s) / 1.0)) for s in (self.five, self.k, self.i)]
        self.glow(t, a, (self.g, .5 + .5 * f + .3 * i_))
        for j, w in enumerate(N72):
            v = float(ease((t - .4 - .035 * j) / .5))
            x, y = C + 770 - 220 * (j % 8), 95 + 86 * (j // 8)
            for q in (range(5) if f > 0 else (2,)):
                dx, dy = (q - 2) * 18 * f, (q - 2) * -10 * f
                self.small(cv, fin(w), x + dx, y + dy, 66, a * v * ((.20 if q != 2 else .5) if f > 0 else 1) * (1 - k * .82) * (1 if q == 2 or f > 0 else 0) * (f if q != 2 else 1), mix(GOLD, WHITE, .2), .2 if f == 0 else 0)
        self.en(cv, "216", C, 470, 230, a * ease((t - self.n216) / .6) * (1 - f) * .0, WHITE)
        self.en(cv, "72 × 3 = 216", C, 845, 58, a * ease((t - self.n216) / .6) * (1 - f), WHITE)
        self.en(cv, "5 × 216 = 1080", C, 200, 110, a * k, WHITE)
        xs = self.row("אנכי", C, 330)
        al, ei = float(ease((t - self.al) / .7)), float(ease((t - self.ei) / .7))
        self.ch(cv, "א", xs[0] + 170 * (1 - i_), 580, 330, a * al, mix(GOLD, WHITE, .5 + .5 * i_), .4, 24)
        self.en(cv, "1000", xs[0] + 170 * (1 - i_), 690, 62, a * al * (1 - i_))
        for c, x in zip("נכי", xs[1:]):
            self.ch(cv, c, x - 60 * (1 - i_), 580, 330, a * ei, mix(GOLD, WHITE, .5 + .5 * i_), .4, 24)
        self.en(cv, "80", xs[2] - 60 * (1 - i_), 690, 62, a * ei * (1 - i_))
        self.en(cv, "I", C, 740, 110, a * i_, WHITE)


class Sides(Names):
    """Kindness from the right, Might from the left and against it, Beauty between (פרדס 21:5)."""
    def setup(self):
        t = self.t
        self.s = [t("The first in its hidden") - .2, t("The second reversed") - .2, t("And the third forward") - .2]
        self.j = t("So there is no name") + .4
        self.nk = t("So there is no name") - .2
        self.x = [C + 560, C - 560, C]
        self.l = ["Kindness", "Might", "Beauty"]
        self.g = [soft(C + 560, 430, 330, 420, 1.8), soft(C - 560, 430, 330, 420, 1.8), soft(C, 430, 330, 420, 1.8)]
        self.act = [(t("Kindness goes by a straight") - .1, 0), (t("Might reveals judgment") - .1, 1), (t("And Beauty is marked") - .1, 2)]
        self.actz = t("Its letters are again in order", end=True)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        v = [float(ease((t - s) / 1.0)) for s in self.s]
        j = float(np.clip((t - self.j) / 2.2, 0, 1))
        act = [0.0] * 3
        for q, (s, r) in enumerate(self.act):
            z = self.act[q + 1][0] if q < 2 else self.actz
            act[r] = float(ease((t - s) / .6) * (1 - ease((t - z) / .6)))
        img = sum(self.g[r][:, :, None] * (np.array([14, 15, 17], np.float32) if r == 0 else np.array([8, 12, 34], np.float32) if r == 1 else np.array([8, 24, 38], np.float32)) * (v[r] * (.8 + 1.0 * act[r]) * (1 - .5 * j)) for r in range(3))
        self.light(img * a, t)
        stp, n = 118, 72
        off = (t * 46) % (stp * n)
        for r, (row, sgn) in enumerate(((A1, 1), (A2, -1), (A3, 1))):            # sgn: the way the letters go
            if v[r] <= 0:
                continue
            for i in range(9):
                u = (i * stp + (off if sgn > 0 else -off)) % (9 * stp)
                y = u - 60
                ix = int((i - np.floor((i * stp + (off if sgn > 0 else -off)) / (9 * stp)) * 9)) % n
                e = float(ease((y + 40) / 160) * ease((900 - y) / 160))
                q = float(ease(j * 1.3 - .3 * i / 9))
                self.ch(cv, row[ix], self.x[r], y, 104, a * v[r] * e * (.55 + .45 * act[r]) * (1 - q), mix(SIDE[r], WHITE, .3 * act[r]), .2 + .3 * act[r], 14)
        for r in range(3):
            self.en(cv, self.l[r], self.x[r] + (205 if r != 1 else -200) * (1 if r != 2 else 1), 440, 58, a * v[r] * (1 - ease(j * 3)), SIDE[r])
        if j > 0:                                                    # and in every name the three stand together
            for m in range(12):
                cx, cy = C + 570 - 380 * (m % 4), 260 + 210 * (m // 4)
                xs = self.row(N72[m], cx, 130)
                for r, c in enumerate(fin(N72[m])):
                    side = r
                    q = float(ease(j * 1.6 - .6 * m / 12))
                    x0 = self.x[side]
                    self.ch(cv, c, x0 + (xs[r] - x0) * q, cy, 130, a * q, SIDE[side], .3, 14)


class Bridges(Names):
    """חסד = 72; seventy-two bridges in the sea, and the waters a wall on the right and on the left (שערי אורה)."""
    def setup(self):
        t = self.t
        assert num("חסד") == 72
        self.w, self.n = t("the word kindness") - .3, t("are seventy-two") - .1
        self.sea, self.b, self.z = t("It is a name of Kindness") - .4, t("which divides into") - .1, t("passed through the sea on dry land", end=True)
        self.walls = t("And the waters were a wall") - .2
        n1, n2 = noise(1760, W, 26, 60, 5, .9, .5), noise(1760, W, 12, 30, 7, .8, .5)
        self.n1, self.n2 = n1, n2
        yy, xx = YX
        d = np.abs(xx - C)
        hz = 175.0
        self.dep = np.clip((yy - hz) / (880 - hz), 0, 1)
        half = 60 + 560 * self.dep ** 1.15                             # the dry ground between
        self.wall = np.clip((d - half * np.clip((yy - 0) / 880, .1, 1) - 40) / 60, 0, 1)
        topw = 175 - (d - 60) * .16
        self.top = np.clip((yy - np.maximum(20, topw)) / 30, 0, 1)
        self.ground = (1 - self.wall) * np.clip((yy - hz) / 40, 0, 1)
        self.g = soft(C, 175, 420, 200, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.1, 1.8)
        s = float(ease((t - self.sea) / 2.0))
        wl = float(ease((t - self.walls) / 1.5))
        turn = lambda n, v: n[np.abs((np.arange(880) + int(t * v)) % 3518 - 1759)]       # turned back at its ends: no seam      # noqa: E731
        n = turn(self.n1, 34) * .6 + turn(self.n2, 60) * .4
        img = (self.wall * self.top * (.35 + 1.1 * n))[:, :, None] * np.array([118, 84, 40], np.float32) * s * (1 + .35 * wl)
        img += (self.ground * (.35 + .65 * self.dep))[:, :, None] * np.array([18, 30, 42], np.float32) * s
        img += self.g[:, :, None] * np.array([40, 84, 128], np.float32) * s
        img += soft(C, 430, 800, 330)[:, :, None] * np.array([9, 19, 30], np.float32) * .7 * (1 - s) if s < 1 else 0
        self.light(img * a, t)
        w0 = 1 - s
        self.weigh(cv, "חסד", C, 470, 330, a * float(ease((t - self.w) / .8)) * w0, t, self.n - .5, None, small=62)
        self.en(cv, "kindness", C, 700, 76, a * float(ease((t - self.w) / .8)) * w0)
        for i in range(71, -1, -1):                                   # from the far ones to the near
            t0 = self.b + (self.z - self.b) * (i / 71) ** .9 * .9
            v = float(ease((t - t0) / .7))
            if v <= 0:
                continue
            u = (1 - i / 74) ** 2.6
            yb = 185 + 640 * u
            half = 95 + 640 * u
            p = self.sk.Path()
            p.moveTo(float(C - half), float(yb))
            p.quadTo(float(C), float(yb - 170 * u - 14), float(C + half * (2 * v - 1)), float(yb if v > .98 else yb - 60 * u * (1 - v)))
            now = float(np.exp(-max(0, t - t0) / .8))
            cv.drawPath(p, self.paint(GOLD, a * v * (.12 + .25 * now), 6 * u + 2, 12 * u + 2))
            cv.drawPath(p, self.paint(mix(GOLD, WHITE, .3 + .6 * now), a * v * (.35 + .5 * (u > .12) + .1 * now), 0, 5 * u + 1.2))
            if i in (0, 4, 8, 12, 17, 22) and v > .9:
                self.word(cv, fin(N72[i]), C, yb - 85 * u - 12, 26 + 66 * u, a * float(ease((v - .9) / .1)), WHITE, .5)


class Stones(Names):
    """Six on each of twelve stones (הבהיר, in פרדס 21:6); יב נשימות = עב שמות = 818 (172)."""
    def setup(self):
        t = self.t
        self.st, self.gt = t("on twelve stones") - .2, t("seventy-two names are set") - .3
        self.six, self.br = t("Six names of three letters") - .2, t("and a breath for every") - .1
        self.brz = t("eighteen breaths", end=True)
        self.e, self.e2, self.n = t("The words twelve breaths") - .2, t("and the words seventy-two") - .2, t("both come to eight hundred") - .1
        assert num("יב נשימות") == num("עב שמות") == 818
        self.g = soft(C, 430, 1000, 400, 2)
        self.c = [(C + 600 - 600 * (i % 3), 120 + 205 * (i // 3)) for i in range(12)]
        self.a0 = [(C + 770 - 220 * (j % 8), 105 + 92 * (j // 8)) for j in range(72)]

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        st = float(ease((t - self.st) / 1.2))
        k = float(np.clip((t - self.gt) / 2.6, 0, 1))
        one = float(ease((t - self.six) / 1.0) * (1 - ease((t - self.e + .5) / .8)))
        e = float(ease((t - self.e) / .8))
        self.glow(t, a, (self.g, .5 + .5 * ease(k)))
        dim = (1 - .85 * one) * (1 - ease((t - self.e + .5) / .8))
        for i, (cx, cy) in enumerate(self.c):
            r = self.sk.Path()
            r.addRoundRect(self.sk.Rect.MakeLTRB(float(cx - 278), float(cy - 92), float(cx + 278), float(cy + 92)), 26, 26)
            v = float(ease(st * 1.6 - .6 * i / 12))
            hue = mix(mix((74, 58, 44), (66, 74, 84), (i % 4) / 3), (92, 66, 50), (i % 3) / 2)
            cv.drawPath(r, self.paint(hue, a * v * .75 * dim))
            cv.drawPath(r, self.paint(mix(ASH, GOLD, .5), a * v * .7 * dim, 0, 3))
        for j, w in enumerate(N72):
            cx, cy = self.c[j // 6]
            x1, y1 = cx + 172 - 172 * (j % 3), cy - 14 + 72 * (j % 6 // 3)
            q = float(ease(k * 1.6 - .6 * j / 72))
            x0, y0 = self.a0[j]
            pre = float(ease((t - .02 * j) / .5)) * (1 - .55 * st * (1 - q))
            self.small(cv, fin(w), x0 + (x1 - x0) * q, y0 + (y1 - y0) * q, 66 - 4 * q, a * pre * dim, mix(GOLD, WHITE, .25 + .4 * q), .15 * q)
        if one > 0:                                                    # one set, letter by letter, a breath to each
            for j in range(6):
                xs = self.row(N72[j], C + 520 - 520 * (j % 3), 200)
                for m, c in enumerate(fin(N72[j])):
                    b = t - self.br - (self.brz - self.br) * (3 * j + m) / 18
                    h = float(ease(b / .15)) * float(np.exp(-max(0, b) / .7))
                    y = 370 + 270 * (j // 3)
                    self.ch(cv, c, xs[m], y, 200, a * one, mix(GOLD, WHITE, h), .25 + .5 * h, 20)
                    self.orb(cv, xs[m], y + 55, 7 + 7 * h, a * one * float(ease(b / .15)), GOLD, 3)
        e2, n = float(ease((t - self.e2) / .8)), float(ease((t - self.n) / .7))
        for v, w, en, y in ((e, "יב נשימות", "twelve breaths", 300), (e2, "עב שמות", "seventy-two names", 620)):
            self.word(cv, w, C + 150, y, 210, a * v, WHITE if n else GOLD, .3 + .3 * n)
            self.en(cv, en, C + 150, y + 95, 62, a * v)
            self.en(cv, "818", C - 640, y - 15, 130, a * n, GOLD)


class Marks(Names):
    """The five vowels, drawn by hand so that a mark can move away from its letter."""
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
        elif kind == "shuruk":
            for i in (-1, 0, 1):
                d(x - 34 * k * i, y + (66 + 20 * -i) * k, 11)


class Vowel(Marks):
    """The vowel at the head of the letter's own name is the letter's vowel (170)."""
    EX = [("ו", "וו", "kamatz"), ("ה", "הא", "tzere"), ("י", "יוד", "holam")]

    def setup(self):
        t = self.t
        self.need = t("It needs a vowel") - .1
        self.nm, self.v, self.back = t("Every letter has a name") - .1, t("begins with that letter") - .1, t("Say the name of the letter") - .1
        self.b2 = t("the vowel that belongs to it") - .2
        self.x = [C + 560, C, C - 560]
        self.g = soft(C, 430, 900, 340)

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        n, v, b = [float(ease((t - s) / 1.0)) for s in (self.nm, self.v, self.back)]
        z = float(ease((t - self.b2) / 1.2))
        self.glow(t, a, (self.g, .5 + .5 * v))
        for i, (c, nm, k) in enumerate(self.EX):
            x = self.x[i]
            on = float(ease((t - .25 * i) / .8))
            y0 = 520 + (330 - 520) * n
            self.ch(cv, c, x, y0, 270, a * on, mix(GOLD, WHITE, .6 * z), .3 + .2 * z, 20)
            if n > 0:
                xs = self.row(nm, x, 190)
                for m, (q, xx) in enumerate(zip(fin(nm) if len(nm) > 2 and nm[-1] in "כמנפצ" else nm, xs)):
                    self.ch(cv, q, xx, 690, 190, a * float(ease(n * 2 - .5 * m)) * (1 if m == 0 else .6), mix(GOLD, WHITE, .5 * v if m == 0 else 0), .2, 14)
                mv = z
                self.mark(cv, k, xs[0] + (x - xs[0]) * mv, 690 + (330 - 690) * mv, 190 + 80 * mv, a * v * (1 if mv > 0 else 1), WHITE)
                if mv > 0:
                    self.mark(cv, k, xs[0], 690, 190, a * v * .8, GOLD)
            q = float(ease((t - self.need) / .6)) * (1 - n)
            self.en(cv, "?", x, 700, 110, a * q)


class Head(Marks):
    """The head draws the vowel (170-180): up, down, left to right, right to left, forward. Seen from behind, facing east."""
    def setup(self):
        t = self.t
        self.m = [(t("a dot over the letter") - .2, t("the head goes up") - .1, "holam", "י", (0, -1, 0)), (t("One is a dot under") - .2, t("the head goes down") - .1, "hirik", "ש", (0, 1, 0)),
                  (t("One is drawn as a line") - .2, t("from left to right") - .1, "kamatz", "ו", (1, 0, 0)), (t("One is two dots") - .2, t("from right to left") - .1, "tzere", "ה", (-1, 0, 0)),
                  (t("And one goes straight forward") - .3, t("And one goes straight forward") + .6, "shuruk", "נ", (0, 0, 1))]
        self.fz = t("before him and behind him", end=True) + .5
        self.six = [t("Up and down right and left") + d for d in (-.1, .4, .9, 1.3)] + [t("before and behind These") - .1, t("before and behind These") + .5]
        self.k = t("makes the Name King") - .2
        self.east = soft(C, 330, 700, 330, 1.7)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        king = float(ease((t - self.k) / 1.2))
        self.glow(t, a, (self.east, 1.1 + 1.0 * king))
        hx, hy, hs = C, 430, 1.0
        cur = None
        for i, (s, g, kind, c, (dx, dy, dz)) in enumerate(self.m):
            z = self.m[i + 1][0] if i < 4 else self.fz
            on = float(ease((t - s) / .4) * (1 - ease((t - z + .1) / .4)))
            u = t - g
            T = min(2.2, z - g - .5)
            if 0 < u < T + .8:
                p = float(ease(np.clip(u / (T * .55), 0, 1)) * (1 - ease(np.clip((u - T * .7) / (.5), 0, 1))))
                if dx:                                                 # it begins at one side and goes over to the other
                    q = float(ease(np.clip(u / (T * .7), 0, 1)))
                    r = float(ease(np.clip(u / .25, 0, 1)) * (1 - ease(np.clip((u - T * .8) / .5, 0, 1))))
                    hx += dx * (-150 + 300 * q) * r
                else:
                    hx, hy, hs = hx, hy + dy * 115 * p, hs * (1 - .32 * dz * p)
            if on > .01:
                cur = (on, kind, c, (dx, dy, dz), u, T)
        # shoulders, neck, head
        sh = self.sk.Path()
        sh.moveTo(C - 330, 850)
        sh.cubicTo(C - 310, 690, C - 160, 660, C - 62, 640)
        sh.lineTo(C + 62, 640)
        sh.cubicTo(C + 160, 660, C + 310, 690, C + 330, 850)
        sh.close()
        body = (34, 30, 27)
        rim = mix(ASH, GOLD, .7)
        nk = self.sk.Path()
        nk.moveTo(C - 60, 660)
        nk.lineTo(float(hx - 52), float(hy + 90))
        nk.lineTo(float(hx + 52), float(hy + 90))
        nk.lineTo(C + 60, 660)
        nk.close()
        cv.drawPath(sh, self.paint(rim, a * .5, 10, 8))
        cv.drawPath(sh, self.paint(body, a))
        cv.drawPath(nk, self.paint(body, a))
        rx, ry = 108 * hs, 138 * hs
        r = self.sk.Rect.MakeLTRB(float(hx - rx), float(hy - ry), float(hx + rx), float(hy + ry))
        cv.drawOval(r, self.paint(rim, a * .7, 14, 10))
        cv.drawOval(r, self.paint(body, a))
        cv.drawOval(r, self.paint(rim, a * .55, 0, 2.5))
        if cur:
            on, kind, c, (dx, dy, dz), u, T = cur
            self.ch(cv, c, C + 660, 480, 300, a * on, GOLD, .3, 20)
            self.mark(cv, kind, C + 660, 480, 300, a * on, WHITE)
            k = float(ease(np.clip(u / (T * .6), 0, 1))) if u > 0 else 0
            if k > 0:
                if dx:
                    x0, x1 = C - dx * 330, C - dx * 330 + dx * 660 * k
                    self.line(cv, x0, 250, x1, 250, a * on * .9, 5, WHITE)
                    self.orb(cv, x1, 250, 11, a * on, WHITE, 4)
                elif dy:
                    y0 = 280 if dy < 0 else 580
                    y1 = y0 + dy * (190 if dy < 0 else 200) * k
                    self.line(cv, C - 230, y0, C - 230, y1, a * on * .9, 5, WHITE)
                    self.orb(cv, C - 230, y1, 11, a * on, WHITE, 4)
                else:
                    for q in range(4):                                 # into the picture: rings going away
                        e = (k * 1.4 - q * .2)
                        if 0 < e < 1.2:
                            self.ring(cv, C, 400, 330 * (1.1 - .75 * e), 210 * (1.1 - .75 * e), a * on * .7, 3, WHITE)
        # the six ends of the world: a globe about the head, no line from end to end
        R, Ry = 560, 345
        pts = [(C, 430 - Ry), (C, 430 + Ry - 12), (C + R, 430), (C - R, 430), (C - 210, 430 - 62), (C + 210, 430 + 62)]
        g = [float(ease((t - s) / .8)) for s in self.six]
        col = mix(GOLD, WHITE, king)
        if g[0] > 0:
            self.ring(cv, C, 430, R, Ry, a * g[0] * .30, 2.5, col)
        if g[2] > 0:
            self.ring(cv, C, 430, R, 68, a * g[2] * .30, 2.5, col)
        for v, (x, y) in zip(g, pts):
            self.orb(cv, x, y, 13 + 7 * king, a * v, col, 4)


class InHand(Names):
    """ביד יהוה = 2 + 14 + 26 = 42, and its fellows of the same number (180)."""
    O = [("אלוה", "God"), ("יחידי", "my only One"), ("בם", "by them"), ("יזכה", "shall merit")]

    def setup(self):
        t = self.t
        self.w, self.c = t("In the hand of the Lord") - .3, t("Count it forty-two") - .1
        self.h = t("the word my heart") - .3
        assert all(num(x) == 42 for x in ["ביד יהוה", "לבי"] + [w for w, _ in self.O])
        self.g = soft(C, 430, 950, 360, 2)

    def draw(self, cv, t):
        a = self.whole(t, .9)
        w, c, h = [float(ease((t - s) / .8)) for s in (self.w, self.c, self.h)]
        self.glow(t, a, (self.g, .5 + .5 * c + .5 * h))
        y = 330
        self.word(cv, "ביד יהוה", C, y, 270, a * w, mix(GOLD, WHITE, .4 * c), .35)
        xs = self.row("ביד יהוה", C, 270)
        for m, (q, x) in enumerate(zip("ביד יהוה", xs)):
            if q != " ":
                self.en(cv, str(VAL[q]), x, y + 92, 48, a * float(ease((t - self.c - .1 * m) / .3)) * .85)
        self.en(cv, "in the hand of the Lord", C, y + 165, 60, a * w * (1 - .0 * h))
        self.en(cv, "42", C - 800, y - 20, 120, a * float(ease((t - self.c - .9) / .5)), GOLD)
        self.word(cv, "לבי", C, 745, 230, a * h, WHITE, .55)
        self.en(cv, "my heart", C - 370, 715, 70, a * h)
        self.en(cv, "42", C + 390, 725, 100, a * h, GOLD)


class Slowly(Names):
    """י, יה, יהו, יהוה: 10 + 15 + 21 + 26 = 72 (165)."""
    def setup(self):
        t = self.t
        self.s = [t("First one ten") - .2, t("Then two of them") - .2, t("Then three twenty-one") - .2, t("Then all four") - .2]
        self.add, self.z = t("Add the four lines") - .1, t("together Seventy-two") + .5
        self.r = [10, 15, 21, 26]
        assert [num(NAME[:i + 1]) for i in range(4)] == self.r and sum(self.r) == 72
        self.g = soft(C, 430, 700, 380, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        k, z = float(ease((t - self.add) / 1.2)), float(ease((t - self.z) / .6))
        self.glow(t, a, (self.g, .5 + .7 * z))
        S, R = 178, C + 470
        f = self.font(S)
        for i in range(4):
            y = 185 + 190 * i
            x = R
            for m, c in enumerate(NAME[:i + 1]):
                w = f.measureText(c) + 22
                v = float(ease((t - self.s[i] - .22 * m) / .5))
                self.ch(cv, c, x - w / 2, y, S, a * v, mix(GOLD, WHITE, .75 if m == i else .1), .3 if m == i else .15, 18)
                x -= w
            v = float(ease((t - self.s[i] - .5) / .5))
            yn = y - 20 + (430 - y + 20) * k
            self.en(cv, str(self.r[i]), C - 480, yn, 110, a * v * (1 - ease((k - .7) / .3)), IVORY)
        self.en(cv, "72", C - 480, 480, 230, a * z, WHITE)
