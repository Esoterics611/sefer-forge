"""The Blessing, The First Letters of the Torah, Three Hands, To Whom It Is Given."""
from base import *  # noqa: F401,F403
from base import (Names, NAME, VERSE, N42, RED, fin, C, W, GOLD, WHITE, IVORY, ASH, BLUE, FIRE, FADE, YX, VAL, PLAIN, ease, mix, soft, num, np)


class Blessing(Names):
    """Numbers 6:24-26: 15, 20, 25 letters = יה, היה, יהי; 3 + 5 + 7 = 15 words."""
    V = ["יברכך יהוה וישמרך", "יאר יהוה פניו אליך ויחנך", "ישא יהוה פניו אליך וישם לך שלום"]
    N = ["יה", "היה", "יהי"]
    assert [len(v.replace(" ", "")) for v in V] == [15, 20, 25] == [num(x) for x in N] and [len(v.split()) for v in V] == [3, 5, 7]

    def setup(self):
        t = self.t
        self.s = [(t("The Lord bless you") - .1, t("and keep you", end=True)), (t("The Lord make His face") - .1, t("and be gracious to you", end=True)), (t("The Lord lift up") - .1, t("and give you peace", end=True))]
        self.nm = t("in each of them the Name") - .1
        self.n = [t("The first verse has fifteen") + .5, t("The second has twenty") + .4, t("The third has twenty-five") + .4]
        self.wr, self.w = t("written with nothing but") - .2, t("Now count the words") - .1
        self.wn = [t("three and five and seven") + d for d in (-.1, .7, 1.4)]
        self.f, self.half = t("Fifteen again") - .1, t("the first half of the Name") - .2
        self.y, self.S = [235, 440, 645], 112
        self.g = soft(C, 440, 980, 360, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        nm = float(ease((t - self.nm) / .8))
        self.glow(t, a, (self.g, .5 + .4 * nm))
        w = float(ease((t - self.w) / .8))
        for i, v in enumerate(self.V):
            f = self.font(self.S)
            wd = f.measureText(v)
            xs = self.row(v, 1815 - wd / 2, self.S)
            s, z = self.s[i]
            k0 = v.index(NAME)
            word, m = 0, 0
            for j, (c, x) in enumerate(zip(v, xs)):
                if c == " ":
                    word += 1
                    continue
                q = float(ease((t - s - (z - s) * j / len(v)) / .35))
                isn = k0 <= j < k0 + 4
                cnt = t - self.n[i] - .035 * m
                tick = float(np.exp(-max(0, cnt) / .35)) if cnt > 0 else 0
                m += 1
                wt = t - self.wn[i] - .13 * word
                tick = max(tick, float(np.exp(-max(0, wt) / .5)) if wt > 0 else 0)
                self.ch(cv, c, x, self.y[i], self.S, a * q * (.6 + .4 * max(tick, nm if isn else 0) if t > self.nm else 1), mix(GOLD, WHITE, max(nm if isn else 0, tick)), .22 + (.4 * nm if isn else 0), 14)
            nn = float(ease((t - self.n[i] - .5) / .5))
            r = float(ease((t - self.wr - .5 * i) / .8))
            self.en(cv, str([15, 20, 25][i]), 210, self.y[i] - 12, 92, a * nn * (1 - r), WHITE)
            self.word(cv, self.N[i], 210, self.y[i], 128, a * r * (1 - w), WHITE, .45)
            self.en(cv, str([3, 5, 7][i]), 210, self.y[i] - 12, 92, a * ease((t - self.wn[i]) / .4), WHITE)
        h = float(ease((t - self.half) / .8))
        self.en(cv, "15", 210, 815, 100, a * ease((t - self.f) / .5) * (1 - h), GOLD)
        self.word(cv, "יה", 210, 825, 140, a * h, GOLD, .5)


class Temple(Names):
    """Ten times on the Day of Atonement (אור השכל 7:27)."""
    def setup(self):
        t = self.t
        self.s, z = t("On the Day of Atonement") - .1, t("the ten commandments", end=True)
        self.w = [t("the ten days of repentance") - .1, t("ten sefirot and the ten sayings") - .1, t("and the ten sayings and") + .2, t("and the ten commandments") - .1]
        self.l = ["ten days of repentance", "ten sefirot", "ten sayings", "ten commandments"]
        self.six = [t("The blessing and the") - .1, t("and the keeping") - .1, t("and the light and") - .1, t("and the grace") - .1, t("and the lifting up") - .1, t("and the wholeness") - .1]
        self.sl = ["the blessing", "the keeping", "the light", "the grace", "the lifting up", "the wholeness"]
        self.hor = np.exp(-np.hypot((YX[1] - C) / 1200, (YX[0] - 760) / 500) ** 1.6) * FADE ** .3
        self.g = soft(C, 400, 760, 300)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        z = self.six[0]
        k = float(np.clip((t - self.s) / (self.w[0] - self.s), 0, 1))
        six = float(ease((t - z + .8) / 1.0))
        day = np.sin(np.pi * (.12 + .76 * k))
        self.light((self.hor[:, :, None] * np.array([30, 66, 104], np.float32) * (day * (1 - .5 * six)) + self.g[:, :, None] * np.array([9, 19, 30], np.float32) * (.5 + six)) * a, t)
        n = k * 10
        for i in range(10):
            v = float(ease((n - i) / .6)) * (1 - six)
            x = C + (4.5 - i) * 182
            hot = float(np.exp(-max(0, n - i) / .8)) if n > i else 0
            self.word(cv, NAME, x, 430 - 80 * np.sin(np.pi * (i + .5) / 10), 78, a * v, mix(GOLD, WHITE, .3 + .7 * hot), .3 + .5 * hot)
        for i, (s, l) in enumerate(zip(self.w, self.l)):
            e = self.w[i + 1] if i < 3 else z - .8
            self.en(cv, l, C, 640, 74, a * ease((t - s) / .4) * (1 - ease((t - e) / .4)))
        for i, (s, l) in enumerate(zip(self.six, self.sl)):
            v = float(ease((t - s) / .6))
            x, y = C + (1 - i % 3) * -560 * -1, 260 + 360 * (i // 3)
            self.orb(cv, x, y - 60, 15, a * v, GOLD, 4)
            self.en(cv, l, x, y + 40, 66, a * v)
        self.word(cv, NAME, C, 480, 150, a * six, WHITE, .5)


class FortyTwo(Names):
    """The first forty-two letters of the Torah, three lines of fourteen (33)."""
    def setup(self):
        t = self.t
        s, z = t("In the beginning God created") - .2, t("without form and void", end=True)
        self.tm = [s + (z - s) * i / 41 for i in range(42)]
        self.bet = t("Stop at the letter Bet") - .1
        self.c0, self.c1 = t("The count runs through") - .1, t("Forty-two letters") - .1
        self.all = t("the whole Torah is the names") - .3
        self.x = [C + 845 - 130 * (i % 14) for i in range(42)]
        self.y = [270 + 200 * (i // 14) for i in range(42)]
        self.g = soft(C, 430, 1000, 380, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        k = float(np.clip((t - self.c0) / (self.c1 - self.c0), 0, 1)) * 42
        al = float(ease((t - self.all) / 1.5))
        self.glow(t, a, (self.g, .5 + .7 * al))
        for i, c in enumerate(VERSE):
            v = float(ease((t - self.tm[i]) / .4))
            on = float(np.exp(-abs(k - i - .5) / .8)) if 0 < k < 42 else 0
            last = float(ease((t - self.bet) / .4)) if i == 41 else 0
            self.ch(cv, c, self.x[i], self.y[i], 132, a * v, mix(GOLD, WHITE, max(on, last, .5 * al)), .25 + .5 * max(on, last) + .2 * al, 16)
        n = int(min(42, max(0, round(k))))
        self.en(cv, str(n), C, 825, 104, a * ease((t - self.c0) / .5), WHITE)


class Exchange(Names):
    """בראשית becomes אבגיתץ, as פרדס רימונים 21:13:2 gives it: ב→א; ר→ט→ב; א→י→ג; ש→י; י→א→ת; ת→כ→צ, each step in its table."""
    A = "אבגדהוזחטיכלמנסעפצקרשת"
    KIND = {"near": "neighbors", "half": "the two halves", "seven": "rows of seven", "digit": "one, ten, a hundred", "ends": "the first with the last"}
    PATH = [("ב", [("near", "א")]), ("ר", [("half", "ט"), ("seven", "ב")]), ("א", [("digit", "י"), ("seven", "ג")]), ("ש", [("half", "י")]), ("י", [("digit", "א"), ("ends", "ת")]), ("ת", [("half", "כ"), ("seven", "צ")])]

    @classmethod
    def table(cls, k):
        A = cls.A
        if k == "near":
            r = [A[0::2], A[1::2]]
        elif k == "half":
            r = [A[:11], A[11:]]
        elif k == "seven":
            r = [A[:7], A[7:14], A[14:21]]
        elif k == "digit":
            r = [A[:9], A[9:18], A[18:]]
        else:
            r = [A[:11], A[11:][::-1]]
        return r

    def setup(self):
        t = self.t
        for c, st in self.PATH:                                   # every step holds in its table: one stands under the other
            x = c
            for k, y in st:
                cols = [set(q) for q in zip(*[r.ljust(11) for r in self.table(k)])]
                assert any(x in q and y in q for q in cols), (x, k, y)
                x = y
        assert "".join(s[-1][1] for _, s in self.PATH) == N42[:6] and "".join(c for c, _ in self.PATH) == VERSE[:6]
        self.first = t("Take the first word") - .2
        p = [t("The first is Bet"), t("The second is Resh"), t("The third is Alef"), t("The fourth is Shin"), t("The fifth is Yud"), t("And the sixth is Tav")]
        self.p = [x - .2 for x in p] + [t("Alef Bet Gimel") - .3]
        # (letter, step): when its table opens, when the letter crosses
        self.st = [[(t("In this table neighbors") - .2, t("So Bet becomes Alef") - .2)],
                   [(t("Here one half of") - .2, t("Resh stands against Tet") - .1), (t("In the next table the") - .2, t("and Tet becomes Bet") - .2)],
                   [(t("Here one ten and a hundred") - .2, t("goes to Yud") - .2), (t("And in the rows of seven") - .2, t("Yud goes to Gimel") - .2)],
                   [(t("In the two halves it faces") - .2, t("So Shin becomes Yud") - .3)],
                   [(t("Ten goes back to one") - .3, t("to Alef And in") - .3), (t("And in the last table") - .2, t("So Alef becomes Tav") - .3)],
                   [(t("In the halves it faces Kaf") - .3, t("it faces Kaf") + .4), (t("and in the sevens") - .2, t("Kaf goes to Tsadi") - .1)]]
        self.end = self.p[6]
        self.first2 = t("This is the first name") - .2
        self.xt = [C + 575 - 230 * i for i in range(6)]
        self.g = soft(C, 300, 900, 260, 2)
        self.tg = soft(C, 640, 950, 230, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        fin_ = float(ease((t - self.end) / 1.2))
        self.glow(t, a, (self.g, .45 + .8 * fin_), (self.tg, .35 * (1 - fin_)))
        # the alphabet, before the first word is taken
        pre = 1 - float(ease((t - self.p[0] + .2) / .6))
        if pre > 0:
            for i, c in enumerate(self.A):
                v = float(ease((t - .3 - .06 * i) / .5))
                self.ch(cv, c, C + 840 - 80 * i, 690, 84, a * v * pre, mix(GOLD, ASH, .25), .1, 10)
        # above: the letters of the first word, and what each became
        cur = None
        for i, (c, st) in enumerate(self.PATH):
            v = float(ease((t - self.first - .3 - .22 * i) / .6))
            act = float(ease((t - self.p[i]) / .4) * (1 - ease((t - self.p[i + 1]) / .4)))
            done = float(ease((t - self.st[i][-1][1] - .9) / .6))
            y = 185
            yb = 185 + 175
            self.ch(cv, c, self.xt[i], y, 150, a * v * (1 - .45 * done * (1 - act)) * (1 - .4 * fin_), mix(GOLD, WHITE, .8 * act), .2 + .45 * act, 18)
            self.ch(cv, st[-1][1] if i < 5 else ("צ" if fin_ < .5 else "ץ"), self.xt[i] + (self.row("אבגיתץ", C, 230)[i] - self.xt[i]) * fin_, yb + 150 * fin_, 150 + 80 * fin_, a * done, WHITE, .35 + .2 * fin_, 18)
            if done > 0:
                self.line(cv, self.xt[i], y + 28, self.xt[i], y + 58, a * done * .5 * (1 - fin_), 3)
            if act > 0:
                cur = i
        if cur is not None and fin_ < 1:
            x = self.PATH[cur][0]
            for j, (kind, y_) in enumerate(self.PATH[cur][1]):
                o, cr = self.st[cur][j]
                nx = self.st[cur][j + 1][0] if j + 1 < len(self.st[cur]) else self.p[cur + 1]
                al = a * float(ease((t - o) / .45) * (1 - ease((t - nx + .15) / .35)))
                if al > .005:
                    rows = self.table(kind)
                    n = max(map(len, rows))
                    stp = 1640 / 11 if n > 9 else (1500 / 9 if n > 7 else 1300 / 7)
                    S = 100 if len(rows) == 2 else 82
                    ys = [600, 745] if len(rows) == 2 else [560, 670, 780]
                    pos = {}
                    for r, (row, yy) in enumerate(zip(rows, ys)):
                        for q, c in enumerate(row):
                            pos[c] = (C + (n - 1) / 2 * stp - q * stp, yy)
                    for c, (px, py) in pos.items():
                        hot = 1.0 if c in (x, y_) else 0.0
                        self.ch(cv, c, px, py, S, al * (.38 + .62 * hot), mix(mix(GOLD, ASH, .35), WHITE, hot), .5 * hot, 14)
                    (x0, y0), (x1, y1) = pos[x], pos[y_]
                    rt = self.sk.Path()                              # a frame about the ones that belong together
                    rt.addRoundRect(self.sk.Rect.MakeLTRB(float(x0 - 62), float(ys[0] - .82 * S), float(x0 + 62), float(ys[-1] + .28 * S)), 18, 18)
                    cv.drawPath(rt, self.paint(GOLD, al * .55, 0, 3))
                    k = float(ease((t - cr) / .8))
                    if 0 < k:
                        d = np.sin(np.pi * k)
                        self.orb(cv, x0 + 84 * d, (y0 + (y1 - y0) * k) - .30 * S, 9, al * d, WHITE, 4)
                    self.en(cv, self.KIND[kind], C, 480, 50, al * .95)
                x = y_


class Seven(Names):
    """The letters of the verse turn over, six by six (פרדס 21:13); of the last two, in doubt there, the crossing is only a fading."""
    def setup(self):
        t = self.t
        self.s, self.d = t("letter after letter") - .4, t("Only at the very end") - .1
        self.z = t("come seven words") - .2
        self.w = t("of six letters each") - .2
        self.xa = [C + 845 - 130 * (i % 14) for i in range(42)]
        self.ya = [250 + 200 * (i // 14) for i in range(42)]
        self.xb, self.yb = [], []
        for w in range(7):
            r, q = (0, w) if w < 4 else (1, w - 4)
            cx = C + 700 - 466 * q if r == 0 else C + 466 - 466 * q
            word = fin(N42[6 * w:6 * w + 6])
            xs = self.row(word, cx, 112)
            self.xb += xs
            self.yb += [330 + 270 * r] * 6
        self.g = soft(C, 430, 1000, 380, 2)

    def draw(self, cv, t):
        a = self.whole(t, .9)
        k = float(np.clip((t - self.z) / 2.2, 0, 1))
        self.glow(t, a, (self.g, .5 + .7 * ease(k)))
        for i, (c, n) in enumerate(zip(VERSE, N42)):
            t0 = self.s + (self.d - self.s) * i / 40 if i < 40 else self.d + 1.4 + .6 * (i - 40)
            v = float(np.clip((t - t0) / .55, 0, 1))
            n = N42[i] if (i + 1) % 6 or k < .5 else fin(N42[i])
            q = float(ease(k * 1.4 - .4 * i / 42))
            x, y = self.xa[i] + (self.xb[i] - self.xa[i]) * q, self.ya[i] + (self.yb[i] - self.ya[i]) * q
            S = 128 - 16 * q
            flip = abs(np.cos(np.pi * v)) if i < 40 else 1.0          # it turns about itself
            cv.save()
            cv.translate(float(x), 0)
            cv.scale(float(max(.04, flip)), 1)
            if i < 40:
                self.ch(cv, c if v < .5 else n, 0, y, S, a, GOLD if v < .5 else mix(GOLD, WHITE, .75), .22 + .4 * np.sin(np.pi * v), 14)
            else:
                e = float(ease(v))
                self.ch(cv, c, 0, y, S, a * (1 - e), GOLD, .2, 14)
                self.ch(cv, n, 0, y, S, a * e, mix(GOLD, ASH, .45), .15, 14)
            cv.restore()


class Prayer(Names):
    """אנא בכח: every letter of the forty-two at the head of a word (Gross p. יא)."""
    L = ["אנא בכח גדלת ימינך תתיר צרורה", "קבל רנת עמך שגבנו טהרנו נורא", "נא גבור דורשי יחודך כבבת שמרם", "ברכם טהרם רחמי צדקתך תמיד גמלם", "חסין קדוש ברוב טובך נהל עדתך", "יחיד גאה לעמך פנה זוכרי קדשתך", "שועתנו קבל ושמע צעקתנו יודע תעלומות"]
    assert "".join(w[0] for r in L for w in r.split()) == N42

    def setup(self):
        t = self.t
        self.s = t("Every letter becomes") - .2
        self.f = t("The first line says") - .1
        self.fz = t("untie the bound", end=True)
        self.l = t("is said by its first letters") - .3
        self.g = soft(C, 430, 1000, 400, 2)

    def draw(self, cv, t):
        a = self.whole(t, .9)
        l = float(ease((t - self.l) / 1.2))
        f = float(ease((t - self.f) / .6) * (1 - ease((t - self.fz - .3) / .8)))
        self.glow(t, a, (self.g, .5 + .4 * l))
        S = 82
        fo = self.font(S)
        for r, line in enumerate(self.L):
            y = 125 + 113 * r
            for q, w in enumerate(line.split()):
                right = C + 860 - 290 * q
                i = 6 * r + q
                v = float(ease((t - self.s - .4 - .07 * i) / .9))
                sp = float(ease((t - self.f - .2 - (self.fz - self.f) * q / 6.4) / .3)) if r == 0 else 0
                x = right
                for m, c in enumerate(w):
                    ww = fo.measureText(c)
                    al = 1.0 if m == 0 else float(ease(v * (len(w)) - m + .6))
                    dim = (1 - .75 * f) if r else 1.0
                    self.ch(cv, c, x - ww / 2, y, S, a * al * dim * (1 if m == 0 else 1 - .6 * l), mix(GOLD, WHITE, 1.0 if m == 0 else .7 * sp * f), (.35 + .3 * l) if m == 0 else .12, 12)
                    x -= ww


class Hands(Names):
    """42 = 3 × 14 = 3 × יד, at the head of the Torah and at its end (פרדס 21:12)."""
    E = "ולכלהידהחזקהולכלהמוראהגדולאשרעשהמשהלעיניכל"
    assert len(E) == 42 == 3 * num("יד")

    def setup(self):
        t = self.t
        self.n, self.w = t("three times fourteen") - .2, t("is the word hand") - .3
        self.h = [t("the right hand") - .1, t("the raised hand") - .1, t("and the strong hand") - .1]
        self.e, self.ez = t("And in all the strong hand") - .1, t("before the eyes of all", end=True)
        self.g3 = t("there are forty-two letters") - .1
        self.b = t("Three hands stand at the beginning") - .1
        self.b2 = t("and three at its end") - .1
        self.g = soft(C, 430, 1000, 400, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        u = float(ease((t - self.e + 1.2) / 1.2))                      # the first three go up, to make room for the last
        self.glow(t, a, (self.g, .5 + .4 * u))
        p = float(ease((t - self.n) / 1.2))
        for g, (txt, on) in enumerate(((VERSE, 1.0), (self.E, 0.0))):
            for i, c in enumerate(txt):
                r = i // 14
                S = 112 - 36 * u
                stp = 118 - 6 * u
                y1 = 270 + 190 * r - (18 - 18 * p) * (r - 1) * 2
                y = y1 + (105 + 100 * r - y1) * u if g == 0 else 530 + 100 * r
                x = C + 6.5 * stp - stp * (i % 14) + 60
                v = 1.0 if g == 0 else float(ease((t - self.e - (self.ez - self.e) * i / 42) / .35))
                hh = float(ease((t - self.h[r]) / .5)) * float(np.exp(-max(0, t - self.h[r]) / 1.8)) if g == 0 else 0
                bb = t - (self.b if g == 0 else self.b2)
                hh = max(hh, float(np.exp(-((bb - .3 - .45 * r) / .4) ** 2)) if bb > 0 else 0)
                self.ch(cv, c, x, y, S, a * v, mix(GOLD, WHITE, hh), .2 + .4 * hh, 14)
        w = float(ease((t - self.w) / .7))
        for r in range(3):
            for g in range(2):
                y1 = 270 + 190 * r
                y = y1 + (105 + 100 * r - y1) * u if g == 0 else 530 + 100 * r
                al = w if g == 0 else float(ease((t - self.g3 - .4 * r) / .6))
                x = 105
                self.word(cv, "יד", x, y, 112 - 36 * u if g == 0 else 76, a * al, WHITE, .45)
            q = float(ease((t - self.n - .2 * r) / .5)) * (1 - w)
            self.en(cv, "14", 105, 262 + 190 * r, 84, a * q, WHITE)


class Paths(Names):
    """Ten sayings and thirty-two paths are the forty-two (פרדס 21:12:4)."""
    def setup(self):
        t = self.t
        self.ten, self.th, self.j = t("made by ten sayings") - .1, t("by thirty-two paths") - .2, t("Ten and thirty-two are") - .1
        self.pw = t("each letter has one power") - .2
        self.x = [C + 845 - 130 * (i % 14) for i in range(42)]
        self.y = [270 + 200 * (i // 14) for i in range(42)]
        rng = np.random.default_rng(3)
        self.a0 = [(C + 700 - 155.5 * i, 220) for i in range(10)]
        self.b0 = [(C + 852 - 55 * i, 420 + 60 * np.sin(i * .55) + rng.uniform(-10, 10)) for i in range(32)]
        self.g = soft(C, 430, 1000, 380, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        k = float(np.clip((t - self.j) / 2.0, 0, 1))
        self.glow(t, a, (self.g, .5 + .6 * ease(k)))
        th = float(ease((t - self.th) / 1.6))
        for i, (x, y) in enumerate(self.b0):                       # paths go down into the ground
            if k < 1 and th > 0:
                p = self.sk.Path()
                v = float(ease(th * 1.8 - .8 * i / 32))
                p.moveTo(float(x), float(y))
                for s in range(1, 13):
                    q = s / 12 * v
                    p.lineTo(float(x + (C - x) * .35 * q + 14 * np.sin(6 * q + i)), float(y + (820 - y) * q))
                cv.drawPath(p, self.paint(mix(ASH, GOLD, .6), a * .7 * (1 - ease(k * 2)), 0, 3))
        for i in range(42):
            big = i < 10
            x0, y0 = self.a0[i] if big else self.b0[i - 10]
            v = float(ease((t - (self.ten + .16 * i if big else self.th + .05 * (i - 10))) / .5))
            q = float(ease(k * 1.5 - .5 * i / 42))
            x, y = x0 + (self.x[i] - x0) * q, y0 + (self.y[i] - 40 - y0) * q
            on = float(np.exp(-abs((t - self.pw) * 10 - i) / 3)) if t > self.pw else 0
            self.orb(cv, x, y, (22 if big else 7) * (1 - .6 * q), a * v * (1 - ease((q - .7) / .3)), GOLD, 3)
            self.ch(cv, N42[i], self.x[i], self.y[i], 128, a * ease((q - .6) / .4), mix(GOLD, WHITE, on), .25 + .5 * on, 16)
        self.en(cv, "10", C, 130, 96, a * ease((t - self.ten - .3) / .5) * (1 - ease(k * 3)), WHITE)
        self.en(cv, "32", C, 330, 96, a * ease((t - self.th - .5) / .5) * (1 - ease(k * 3)), WHITE)
        self.en(cv, "42", C, 830, 104, a * ease((k - .8) / .2), WHITE)


class Gifts(Names):
    """Five things in the hand of one who keeps it (19)."""
    def setup(self):
        t = self.t
        self.s = [t("is loved above") - .2, t("and cherished below") - .2, t("the awe of him is") - .2, t("his learning endures") - .2, t("he inherits two worlds") - .2]
        self.l = ["loved above", "cherished below", "the awe of him is upon people", "his learning endures", "two worlds"]
        self.x = [C + 640 - 320 * i for i in range(5)]
        self.g = soft(C, 560, 820, 260)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        n = sum(float(ease((t - s) / 1)) for s in self.s)
        self.glow(t, a, (self.g, .5 + .32 * n))
        self.word(cv, "יד", C, 800, 150, a * .55, mix(ASH, GOLD, .5), .2)
        for i, (s, l) in enumerate(zip(self.s, self.l)):
            k = float(ease((t - s) / 1.4))
            if k <= 0:
                continue
            x = C + (self.x[i] - C) * (.35 + .65 * k)
            ye = 540 + 50 * abs(i - 2) * -1 + 60
            y = -40 + (ye + 40) * k
            now = float(np.exp(-max(0, t - s - 1) / 1.5))
            if i < 4:
                self.orb(cv, x, y, 22 + 5 * now, a * k, GOLD, 3.6)
            else:
                self.orb(cv, x + 40, y, 22 + 5 * now, a * k, WHITE, 3.6)
                self.orb(cv, x - 40, y, 22 + 5 * now, a * k, GOLD, 3.6)
            e = self.s[i + 1] if i < 4 else 1e9
            self.en(cv, l, C, 260, 84, a * ease((t - s) / .5) * (1 - ease((t - e) / .4)))


class Chest(Names):
    """One chest: to the stranger, dark jars; one who knows comes by with a light, and they answer (148)."""
    def setup(self):
        t = self.t
        self.s, self.p = t("The physician opens") - .2, t("the healing of the sick") - .2
        self.n = t("are the medicines of life") - .3
        self.v = t("And they are vain names") - .2
        self.j = [(C + 720 - 240 * (i % 7), 330 + 250 * (i // 7)) for i in range(14)]
        r = np.random.default_rng(8)
        self.h = r.uniform(.45, .8, 14)
        self.names = ["והו", "ילי", "סיט", "עלמ", "מהש", "ללה", "אכא", "כהת", "הזי", "אלד", "לאו", "ההע", "יזל", "מבה"]
        self.g = soft(C, 430, 900, 360, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.6)
        n = float(ease((t - self.n) / 1.6)) * (1 - .85 * float(ease((t - self.v) / 1.5)))
        self.glow(t, a, (self.g, .25 + .9 * n))
        lx = 2050 - 2300 * float(np.clip((t - self.s) / 5.5, 0, 1))
        ly = 430 + 60 * np.sin(t * .9)
        for y in (345, 595):
            self.line(cv, C - 830, y, C + 830, y, a * .6, 5, (84, 70, 52))
        for i, (x, y) in enumerate(self.j):
            near = float(np.exp(-((x - lx) / 190) ** 2)) if t > self.s else 0
            lit = max(near, n)
            p = self.sk.Path()
            p.addRoundRect(self.sk.Rect.MakeLTRB(float(x - 62), float(y - 150), float(x + 62), float(y + 12)), 26, 26)
            p.addRoundRect(self.sk.Rect.MakeLTRB(float(x - 36), float(y - 182), float(x + 36), float(y - 150)), 8, 8)
            cv.drawPath(p, self.paint((40, 35, 30), a))
            f = self.sk.Path()
            top = y + 6 - 150 * self.h[i]
            f.addRoundRect(self.sk.Rect.MakeLTRB(float(x - 55), float(top), float(x + 55), float(y + 6)), 22, 22)
            if lit > .02:
                cv.drawPath(f, self.paint(GOLD, a * lit * .35, 22))
            cv.drawPath(f, self.paint(mix((58, 50, 42), mix(FIRE, GOLD, .6), lit), a))
            cv.drawPath(p, self.paint(mix((100, 88, 72), GOLD, lit), a * .8, 0, 3))
            self.small(cv, fin(self.names[i]), x, y - 45, 46, a * n, WHITE, .4)
        if self.s < t < self.s + 5.6:
            self.orb(cv, lx, ly, 14, a, WHITE, 5)
