"""The pictures of the second part (secrets 1-10 of it, and its opening)."""
from kit import *  # noqa: F401,F403
from kit import Kit, C, W, GOLD, WHITE, IVORY, ASH, BLUE, GREEN, FIRE, FADE, YX, PLAIN, VAL, ease, mix, soft, noise, num, same, pair, flames, np


class Shadow(Kit):
    """17.2: "ימיו קלו מני רץ וכצל עובר": a shadow passes over lit ground, and where it was the ground is as it was."""
    def setup(self):
        self.go = self.t("have been swifter") - .4
        self.end = self.t("tomorrow is no more", end=True) + .8
        n = noise(880, W, 40, 3, 6, 2.0, .6)
        self.g = np.clip((YX[0] - 470) / 60, 0, 1) * np.clip((880 - YX[0]) / 90, 0, 1)
        self.n = (n - n.mean()) * self.g
        self.sky = soft(C, 470, 1100, 260, 2)

    def draw(self, cv, t):
        a = self.whole(t, 1.4, 1.8)
        k = (t - self.go) / (self.end - self.go)
        x = -350 + 2650 * k
        y = 640
        sh = np.exp(-(((YX[1] - x + (YX[0] - y) * .9) / 95) ** 2 + ((YX[0] - y) / 120) ** 2) ** 1.4)
        lie = self.g * (.75 + .25 * np.sin(YX[1] / 300 + 1))
        img = (lie * 54 + self.n * 90)[:, :, None] * np.array([.42, .72, 1.0], np.float32) * (1 - .93 * sh[:, :, None])
        img += self.sky[:, :, None] * np.array([12, 26, 42], np.float32) * (1 - self.g[:, :, None] * .6)
        self.light(img * a, t)


class Sword(Kit):
    """18.2: "להט החרב המתהפכת": one blade turns, and shows now its bright side and now its dark one, and never the two together."""
    def setup(self):
        t = self.t
        self.sw, self.dec, self.no = t("the flame of the turning sword") - .4, t("the intellect decides") - .2, t("it cannot be that a man") - .1
        self.n1, self.n2 = noise(1760, W, 15, 5, 3, .30, .42), noise(1760, W, 34, 6, 3, .34, .42)
        self.g = soft(C, 430, 420, 400, 1.6)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        th = t * 1.35 + .6 * np.sin(t * .45)
        c = float(np.cos(th))
        good = c > 0
        w = max(.03, abs(c))
        z = ease((t - self.dec) / 1.2)
        self.light((self.g[:, :, None] * (np.array([20, 46, 78], np.float32) if good else np.array([30, 12, 24], np.float32)) * (.3 + 1.1 * w)) * a, t)
        col = mix(GOLD, WHITE, .35) if good else (96, 64, 84)
        cv.save()                                                  # a blade of flame, leaning, with no guard: nothing in it lies across
        cv.rotate(24, C, 430)
        hw = 92 * w
        p = self.sk.Path()
        p.moveTo(C, 60)
        p.cubicTo(C + hw * .75, 190, C + hw * 1.25, 330, C + hw * .85, 500)
        p.cubicTo(C + hw * .60, 610, C + hw * .22, 690, C, 770)
        p.cubicTo(C - hw * .22, 690, C - hw * .60, 610, C - hw * .85, 500)
        p.cubicTo(C - hw * 1.25, 330, C - hw * .75, 190, C, 60)
        for b, al in ((34, .40), (0, 1.0)):
            cv.drawPath(p, self.paint(col, a * al * (.45 + .55 * w), b))
        self.line(cv, C, 120, C, 720, a * .45 * w, 3, mix(col, (20, 16, 14), .5))
        for i in range(34):                                       # the flame that runs along it
            k = (t * .7 + i / 34) % 1
            s = 1 if i % 2 else -1
            r = hw * 1.05 * np.sin(np.pi * min(1, .15 + .85 * (1 - k))) + 12 + 14 * np.sin(t * 5 + i)
            cv.drawCircle(float(C + s * r), float(740 - 690 * k), float(6 * (1 - k) + 1.4), self.paint(FIRE if good else (150, 84, 98), a * (1 - k) * .85, 3))
        cv.restore()
        e = "good" if good else "evil"
        self.en(cv, e, C + 430 * (1 if good else -1), 560, 66, a * ease((w - .45) / .3))
        if z > 0:
            self.orb(cv, C - 420, 150, 15, a * z, WHITE, 5)
            self.en(cv, "the intellect", C - 420, 225, 46, a * z * .9)


class Face(Kit):
    """18.4 (the book's figure n18_panim): the word פנים, face, lies there unchanged; it is seen in clear water, in thick water, by a lamp, the moon, lightning, a cloudy sun, and noon."""
    def setup(self):
        t = self.t
        self.w = [(t("in clear water") - .3, "clear water"), (t("in thick water") - .3, "thick water"), (t("the light of a lamp") - .3, "a lamp"), (t("the light of the moon") - .3, "the moon"),
                  (t("the light of lightning") - .2, "lightning"), (t("a day of cloud") - .3, "cloud"), (t("another at midday") - .1, "midday")]
        sk = self.sk
        buf = np.zeros((880, W, 4), np.uint8)
        s = sk.Surface(buf, colorType=sk.ColorType.kBGRA_8888_ColorType)
        c, f = s.getCanvas(), self.font(420)
        for ch, x in zip("פנים", self.row("פנים", C, 420)):
            c.drawString(ch, float(x) - f.measureText(ch) / 2, 580, f, sk.Paint(AntiAlias=True, Color=sk.Color(255, 255, 255)))
        s.flushAndSubmit()
        self.m = buf[:, :, 2].astype(np.float32) / 255
        from PIL import Image, ImageFilter
        self.blur = [np.asarray(Image.fromarray((self.m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(b)), np.float32) / 255 for b in (7, 26)]
        self.lamp, self.moon, self.all = soft(C - 330, 430, 330, 330, 1.6), soft(C, 300, 900, 520, 2), soft(C, 440, 1200, 560, 2.4)
        self.n = noise(880, W, 5, 7, 5, 1.2, .55)

    def draw(self, cv, t):
        a = self.whole(t, 1.0, 1.8)
        i = max([j for j, (s, _) in enumerate(self.w) if t >= s] + [-1])
        yy, xx = YX
        m, tot = np.zeros((880, W, 3), np.float32), np.zeros((880, W, 3), np.float32)
        rows, cols = np.arange(880), np.arange(W)

        def wave(src, amp, per, sp):
            dx = (amp * np.sin(rows / per + t * sp) + amp * .5 * np.sin(rows / (per * .41) - t * sp * 1.7)).astype(int)
            return src[rows[:, None], (cols[None, :] + dx[:, None]) % W]
        for j in {i - 1, i}:
            if j < 0:
                continue
            s = self.w[j][0]
            v = float(ease((t - s) / .7))
            if j < len(self.w) - 1:
                v *= 1 - float(ease((t - self.w[j + 1][0]) / .7))
            if v <= 0:
                continue
            if j == 0:
                tot += v * (wave(self.m, 7, 26, 2.2)[:, :, None] * np.array([190, 200, 176], np.float32) + self.all[:, :, None] * np.array([46, 34, 14], np.float32))
            elif j == 1:
                tot += v * (wave(self.blur[1], 20, 40, 1.4)[:, :, None] * np.array([74, 100, 98], np.float32) + (self.all * (.5 + .6 * self.n))[:, :, None] * np.array([26, 42, 44], np.float32))
            elif j == 2:
                fl = .92 + .08 * np.sin(t * 11) * np.sin(t * 4.3)
                tot += v * fl * ((self.m * self.lamp)[:, :, None] * np.array([110, 190, 250], np.float32) + self.lamp[:, :, None] * np.array([16, 40, 72], np.float32) + self.m[:, :, None] * np.array([6, 10, 14], np.float32))
            elif j == 3:
                tot += v * ((self.m * self.moon)[:, :, None] * np.array([150, 128, 108], np.float32) + self.moon[:, :, None] * np.array([28, 20, 13], np.float32))
            elif j == 4:                                          # not more than two flashes in a second
                f = np.exp(-max(0, t - s - .15) / .22) + .75 * np.exp(-max(0, t - s - 1.15) / .3) * (t > s + 1.15)
                f = f if t > s + .15 else 0
                tot += v * float(f) * (self.m[:, :, None] * np.array([240, 226, 214], np.float32) + self.all[:, :, None] * np.array([70, 58, 48], np.float32))
            elif j == 5:
                f_ = np.abs((cols + int(t * 40)) % (2 * W - 2) - (W - 1))      # the cloud goes over without a seam
                c = np.clip(self.n[:, f_] * 1.8 - .45, 0, 1)
                tot += v * ((self.blur[0] * (1 - .75 * c))[:, :, None] * np.array([150, 166, 170], np.float32) + (self.all * (.35 + .5 * c))[:, :, None] * np.array([52, 54, 54], np.float32))
            else:
                tot += v * (self.m[:, :, None] * np.array([196, 238, 252], np.float32) + self.blur[1][:, :, None] * np.array([30, 80, 120], np.float32) + self.all[:, :, None] * np.array([34, 74, 104], np.float32))
        self.light(tot * a, t)
        for j, (s, e) in enumerate(self.w):
            v = ease((t - s) / .6) * (1 - (ease((t - self.w[j + 1][0]) / .5) if j < len(self.w) - 1 else 0))
            self.en(cv, e, C, 760, 58, a * v)


class Prison(Kit):
    """18.5: he labored all his life to go out of the prison house; and he does not turn back."""
    def setup(self):
        t = self.t
        self.bound, self.res, self.king = t("where he was bound") - .3, t("and rescued him") - .3, t("and made him king") - .2
        self.back = t("How should his heart") - .2
        self.g = soft(C, 460, 330, 330, 1.5)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        r, k, b = ease((t - self.res) / 3.0), ease((t - self.king) / 1.8), ease((t - self.back) / 2)
        grow = ease((t - 1) / 5)
        x = 560 + 860 * r
        y = 460 + 10 * np.sin(t * 1.4) - 110 * k
        d = np.exp(-np.hypot((YX[1] - x) / (190 + 160 * grow + 330 * k), (YX[0] - y) / (190 + 150 * grow + 240 * k)) ** 1.4) * FADE ** .5
        self.light(d[:, :, None] * np.array([34, 84, 138], np.float32) * a * (.5 + .4 * grow + .5 * k), t)
        for i in range(9):                                        # the bars: in his light they are shadows
            bx = 270 + i * 74
            v = 1 - .93 * ease((r - .15) / .6)
            cv.drawRect(self.sk.Rect.MakeLTRB(float(bx - 11), 110, float(bx + 11), 812), self.paint((9, 8, 8), a * v))
            near = np.exp(-((bx - x) / 210) ** 2)
            e = 11 if bx < x else -11
            self.line(cv, bx + e, 112, bx + e, 810, a * v * near * .8, 3, GOLD)
        for yy in (110, 812):
            cv.drawRect(self.sk.Rect.MakeLTRB(240, float(yy - 13), 892, float(yy + 13)), self.paint((14, 12, 11), a * (1 - .93 * ease((r - .15) / .6))))
        self.orb(cv, x, y, 15 + 6 * grow + 9 * k, a, mix(GOLD, WHITE, .4 * k), 3.6)
        if k > 0:                                                 # a crown of kingship
            p = self.sk.Path()
            w, h, cy = 78, 60 * k, y - 62 - 22 * k
            p.moveTo(float(x - w), float(cy))
            for i, (dx, up) in enumerate(((-1, 1), (-.5, .35), (0, 1.25), (.5, .35), (1, 1))):
                p.lineTo(float(x + dx * w * 1.08), float(cy - h * up))
            p.lineTo(float(x + w), float(cy))
            p.close()
            cv.drawPath(p, self.paint(GOLD, a * k * .3, 10))
            cv.drawPath(p, self.paint(GOLD, a * k, 0, 5))


class Lights(Kit):
    """20.2 (the book's figure n20_orot): the light of the day by one way, the light of the night by two; and one who gives them."""
    def setup(self):
        t = self.t
        self.s, self.m, self.o = t("by means of the sun") - .5, t("by means of the sun and the moon") - .4 if False else t("there is a light that He made") - .1, t("from the overflow of God") - .3
        self.last = t("even the last thing") - .1
        self.top = soft(C, 40, 620, 330, 1.4)
        self.gs, self.gm = soft(C + 420, 330, 330, 260, 1.5), soft(C - 420, 480, 240, 200, 1.5)

    def beam(self, cv, x0, y0, x1, y1, v, a, t, c, w=9):
        if v <= 0:
            return
        x, y = x0 + (x1 - x0) * v, y0 + (y1 - y0) * v
        self.line(cv, x0, y0, x, y, a * .28, w, c)
        for i in range(12):
            k = (t * .5 + i / 12) % 1
            if k < v:
                cv.drawCircle(float(x0 + (x1 - x0) * k), float(y0 + (y1 - y0) * k), 4.5, self.paint(mix(c, WHITE, .5), a * .95))

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        s, m, o = ease((t - self.s) / 1.2), ease((t - self.m) / 1.2), ease((t - self.o) / 1.5)
        self.glow(t, a, (self.top, 1.8 + 1.6 * o), (self.gs, 1.6 * s))
        sun, moon = (C + 420, 330), (C - 420, 470)
        self.beam(cv, C + 20, 30, sun[0] - 40, sun[1] - 40, s, a, t, GOLD)
        self.beam(cv, sun[0], sun[1] + 70, sun[0] + 60, 815, ease((t - self.s - 1.0) / 1), a, t, GOLD, 14)
        self.beam(cv, sun[0] - 70, sun[1] + 8, moon[0] + 58, moon[1] - 10, ease((t - self.m - .6) / 1.2), a, t, GOLD)
        self.beam(cv, moon[0], moon[1] + 55, moon[0] - 40, 815, ease((t - self.m - 1.8) / 1), a, t, (196, 206, 220), 12)
        self.orb(cv, *sun, 52, a * s, GOLD, 3)
        mv = ease((t - self.m - .3) / 1)
        self.orb(cv, *moon, 36, a * mv, (200, 208, 220), 2.6)
        cv.drawCircle(float(moon[0] - 20), float(moon[1] - 9), 34, self.paint((24, 23, 22), a * mv * .82))
        self.en(cv, "day", sun[0] + 210, 790, 58, a * ease((t - self.s - 1.6) / .8))
        self.en(cv, "night", moon[0] - 190, 790, 58, a * ease((t - self.m - 2.4) / .8))
        z = ease((t - self.last) / 1)
        self.orb(cv, C, 806, 5, a * z, GOLD, 5)


class Heads(Kit):
    """21.2: בראשית, 913, is בראשי שנים, at the heads of years, 913; and the letters of these, joined another way, are בשני ראשים, in two heads."""
    A, B, D = "בראשית", "בראשי שנים", "בשני ראשים"
    assert num(A) == num(B) == num(D) == 913 and same(B, D)

    def setup(self):
        t = self.t
        self.b, self.n = t("At the heads of years") - .3, t("one number with the words") - .6
        self.go, self.end = t("are joined another way") - .1, t("In two heads", end=True) + .5
        self.g = soft(C, 460, 820, 360)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        v, n = ease((t - self.b) / .8), ease((t - self.n) / .7)
        k = float(np.clip((t - self.go) / (self.end - self.go), 0, 1))
        self.glow(t, a, (self.g, .5 + .7 * k))
        out = 1 - .7 * ease(k * 3)
        y = 480 - 170 * v
        self.word(cv, self.A, C, y, 230 - 20 * v, a * out, GOLD)
        self.en(cv, "in the beginning", C, y + 90, 50, a * out)
        self.turn(cv, self.B, self.D, k, 650, 200, a * v, lift=.75)
        self.en(cv, "at the heads of years", C, 765, 50, a * v * (1 - ease(k / .3)))
        self.en(cv, "in two heads", C, 765, 50, a * ease((k - .75) / .25))
        self.en(cv, "913", C - 640, y - 15, 84, a * n * out, GOLD)
        self.en(cv, "913", C - 740, 635, 84, a * n, GOLD)


class Calendar(Kit):
    """21.2 (the book's figure n21_tishrei): ten days, י; five, ה; six, ו: "הרי יהו שהוא חתימת העולם"; and one, א, the day of the joy of the Torah."""
    D = [(10, "י", "ten"), (5, "ה", "five"), (6, "ו", "six"), (1, "א", "one")]
    assert all(VAL[c] == n for n, c, _ in D) and sum(n for n, *_ in D) == 22

    def setup(self):
        t = self.t
        self.s = [(.9, 5.2), (t("from the Day of Atonement to") - .1, t("are five days", end=True)), (t("from there to the Day") - .1, t("six days more", end=True)),
                  (t("is one day") - .3, t("is one day", end=True))]
        self.seal = t("the seal of the world") - .2
        self.g = soft(C, 350, 700, 280)
        self.x = [C + 850 - i * (1700 / 21) for i in range(22)]

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        sl = ease((t - self.seal) / 1.0) * np.exp(-max(0, t - self.seal - 3) / 3)
        self.glow(t, a, (self.g, .3 + 1.3 * sl + .3 * ease((t - self.s[0][1]) / 1)))
        i0 = 0
        for (n, c, e), (s, z) in zip(self.D, self.s):
            for i in range(n):
                v = ease((t - s - (z - s) * i / n) / .35)
                x = self.x[i0 + i]
                hot = np.exp(-max(0, t - s - (z - s) * i / n) / .5) * v
                self.line(cv, x, 720, x, 770, a * (.25 + .6 * v), 5, mix(ASH, GOLD, v))
                self.orb(cv, x, 700 - 3 * np.sin(t * 6 + i), 7 + 3 * v + 5 * hot, a * (.15 + .85 * v), mix(ASH, GOLD, v), 2.8)
            q = ease((t - z + .3) / 1.0)
            xm = (self.x[i0] + self.x[i0 + n - 1]) / 2
            tx = {"י": C + 330, "ה": C + 110, "ו": C - 130, "א": C - 400}[c]
            self.line(cv, self.x[i0] + 18, 800, self.x[i0 + n - 1] - 18, 800, a * q * .8, 3, GOLD)
            self.en(cv, e, xm, 850 - 4, 44, a * q)
            self.ch(cv, c, xm + (tx - xm) * q, 640 - 190 * q, 90 + 190 * q, a * q, mix(GOLD, WHITE, .5 * sl if c != "א" else 0), .3 + .3 * sl)
            i0 += n


class Sown(Kit):
    """Psalms 97:11, "אור זרוע לצדיק": small lights go down into dark ground and are gone; and the ground gives them back, more than went in; and it grows light until full day."""
    def setup(self):
        t = self.t
        self.sow, self.up, self.day = .8, t("and joy for the upright") - .1, t("that grows brighter") - .2
        r = np.random.default_rng(11)
        self.p = [(x + r.uniform(-20, 20), r.uniform(0, 1), r.uniform(150, 400), r.uniform(-.2, .2)) for x in np.linspace(150, 1770, 34)]
        self.g = np.clip((YX[0] - 690) / 12, 0, 1) * np.clip((880 - YX[0]) / 100, 0, 1)
        n = noise(880, W, 44, 4, 6, 2, .6)
        self.n = (n - n.mean()) * self.g
        self.sun = np.exp(-np.hypot((YX[1] - C) / 1250, (YX[0] - 700) / 640) ** 1.6) * FADE ** .3
        self.end = self.t("until the full day", end=True)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.8)
        d = ease((t - self.day) / max(2.5, self.end - self.day + .5))
        u = ease((t - self.up) / 1)
        self.light(((self.n * 60 + self.g * 12)[:, :, None] * np.array([.6, .8, 1], np.float32) + self.sun[:, :, None] * np.array([52, 118, 176], np.float32) * (.05 + .10 * u + 1.0 * d)) * a, t)
        for i, (x, p, h, lean) in enumerate(self.p):
            f = t - self.sow - p * 2.6
            y = 250 + 230 * max(0, f) ** 2 + 40 * max(0, f)
            if y < 705:
                self.orb(cv, x, y, 7, a * ease(f / .4), GOLD, 3)
            g = ease((t - self.up - .6 * p) / (3.0 + p))
            if g > 0:
                hh = h * g * (.75 + .25 * d)
                q = self.sk.Path()
                q.moveTo(float(x), 700)
                bend = lean * hh + 4 * np.sin(t + i)
                q.quadTo(float(x), float(700 - hh * .6), float(x + bend), float(700 - hh))
                cv.drawPath(q, self.paint(mix(GREEN, GOLD, .35), a * g, 0, 3))
                for m in range(7):                                # each gives back many
                    s = (m - 3) * .42
                    r = 34 * g
                    self.orb(cv, x + bend + r * np.sin(s) * 1.2, 700 - hh - r * np.cos(s) + 12, 4.6, a * ease((g - .5) / .5), GOLD, 2.6)


class Stones(Kit):
    """Sefer Yetzirah in 25.2: "שתי אבנים בונות שני בתים": two letters, set one way and the other: אב, בא."""
    def setup(self):
        t = self.t
        self.two, self.h, self.face, self.earth = .6, t("face and back") - 3.0, t("What God created") - .1, t("the earth is the back") - .2
        self.sky = t("The heavens are the face") - .2
        self.g, self.up, self.dn = soft(C, 440, 800, 330), soft(C, 120, 1000, 330, 2), soft(C, 860, 1000, 260, 2)

    def stone(self, cv, c, x, y, s, al, lit=0.0):
        r = s / 2
        p = self.sk.Path()
        p.addRoundRect(self.sk.Rect.MakeLTRB(float(x - r), float(y - r), float(x + r), float(y + r)), 14, 14)
        cv.drawPath(p, self.paint(mix((58, 52, 46), (120, 98, 66), lit), al))
        cv.drawPath(p, self.paint(mix(ASH, GOLD, lit), al * .9, 0, 3))
        self.ch(cv, c, x, y + s * .27, s * .82, al, mix(GOLD, WHITE, .4 * lit), .25)

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        h, f, e = ease((t - self.h) / 1.6), ease((t - self.sky) / 1.0), ease((t - self.earth) / 1.0)
        self.light((self.g[:, :, None] * np.array([9, 19, 30], np.float32) * .6 + self.up[:, :, None] * np.array([40, 60, 76], np.float32) * f + self.dn[:, :, None] * np.array([14, 26, 40], np.float32) * e) * a, t)
        s = 200
        # two stones; then the same two, twice: one house and the other
        y1, y2 = 470 - 190 * h, 470 + 180 * h
        self.stone(cv, "א", C + 112, y1, s, a, f)
        self.stone(cv, "ב", C - 112, y1, s, a, f)
        if h > 0:
            self.stone(cv, "א", C + 112 - 224 * h, y2, s, a * ease(h * 2), e * .5)
            self.stone(cv, "ב", C - 112 + 224 * h, y2, s, a * ease(h * 2), e * .5)
        for y, v, n in ((y1, f, "the heavens, the face"), (y2, e, "the earth, the back")):   # a roof over each house
            q = a * ease((h - .6) / .4)
            self.line(cv, C - 250, y - 112, C, y - 178, q, 5, mix(ASH, GOLD, .5 + .5 * v))
            self.line(cv, C, y - 178, C + 250, y - 112, q, 5, mix(ASH, GOLD, .5 + .5 * v))
            self.en(cv, n, C + 560, y + 16, 50, a * v)


class Water(Kit):
    """26.2: מים by the names of its letters, מם יוד מם, is 180: מים, 90, two times."""
    FULL = "מם יוד מם"
    assert num(FULL) == 2 * num("מים") == 180

    def setup(self):
        t = self.t
        self.two, self.write = t("Water water") - .2, t("Write the word water") - .1
        self.n, self.lo = t("the number of water") - .3, t("the upper in the lower") - 2.4
        self.x0, self.x1 = self.row("מים", C, 300), self.row(self.FULL, C, 210)

    def sea(self, t, y0, amp, up=False):
        y = YX[0] if not up else 880 - YX[0]
        top = y0 + amp * np.sin(YX[1] / 130 + t * 1.1) + amp * .6 * np.sin(YX[1] / 53 - t * 1.7)
        return np.clip((y - top) / 26, 0, 1) * (.55 + .45 * np.clip((y - top) / 200, 0, 1))

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        w = ease((t - self.write) / 1.6)
        n = ease((t - self.n) / .8)
        l = ease((t - self.lo) / 1.4)
        img = self.sea(t, 735, 9)[:, :, None] * np.array([84, 52, 22], np.float32) * FADE[:, :, None] ** .3
        img = img + self.sea(t + 9, 790 + 200 * (1 - l) - 55 * l, 7, True)[:, :, None] * np.array([92, 66, 36], np.float32) * l
        self.light(img * a, t)
        y = 480 - 90 * w
        head = {0: 0, 3: 1, 7: 2}
        for i, c in enumerate(self.FULL):
            if c == " ":
                continue
            j = max(h for h in head if h <= i)
            xh = self.x0[head[j]] + (self.x1[j] - self.x0[head[j]]) * w
            S = 300 - 90 * w
            if i in head:
                ch = "מים"[head[i]]
                s = ease((w - .4) / .3) if ch == "ם" else 0
                self.ch(cv, ch, xh, y, S, a * (1 - s), mix(GOLD, BLUE, .5))
                if s > 0:
                    self.ch(cv, "מ", xh, y, S, a * s, mix(GOLD, BLUE, .5))
            else:
                self.ch(cv, c, xh + (self.x1[i] - xh), y, S, a * ease((w - .4) / .6), GOLD)
            self.en(cv, str(VAL[c.translate(PLAIN)]), self.x1[i], y + 85, 42, a * .8 * ease((t - self.write - 1.6 - .08 * i) / .3))
        self.en(cv, "180", C - 560, y - 20, 84, a * ease((t - self.write - 2.4) / .5), GOLD)
        for s in (1, -1):
            v = a * ease((t - self.n - (0 if s == 1 else .5)) / .7)
            self.word(cv, "מים", C + s * 300, 640, 190, v, mix(GOLD, BLUE, .5))
            self.en(cv, "90", C + s * 300 + 230, 625, 66, v, GOLD)
        self.en(cv, "water", C, 620, 60, a * (1 - w))


class Garden(Kit):
    """27.2: גן נעול, a locked garden, 209; לב גן עדן, the heart of the Garden of Eden, 209."""
    A, B = "גן נעול", "לב גן עדן"
    assert num(A) == num(B) == 209

    def setup(self):
        t = self.t
        self.lock, self.heart, self.sow = t("It is a locked place") - .1, t("The heart of the Garden") - .3, t("in the garden they sow") - .3
        r = np.random.default_rng(13)
        self.p = []
        for _ in range(150):
            x, y = r.uniform(-1, 1), r.uniform(-1, 1)
            if x * x + y * y < .92:
                self.p.append((C + 560 * x, 690 + 90 * y, r.uniform(40, 125), r.uniform(-.25, .25), r.random() < .4, r.uniform(0, 1)))
        self.p.sort(key=lambda p: p[1])
        self.g = soft(C, 560, 640, 330, 1.8)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        h, s = ease((t - self.heart) / 1.4), ease((t - self.sow) / 3.0)
        self.light((self.g[:, :, None] * (np.array([9, 19, 30], np.float32) * .5 + np.array([20, 46, 56], np.float32) * (.6 * h + .8 * s))) * a, t)
        for x, y, hh, lean, fl, d in self.p:
            k = ease((s * 1.6 + .25 * h - .6 * d) / .6)
            if k <= 0:
                continue
            q = self.sk.Path()
            z, b = hh * k, lean * hh * k + 3 * np.sin(t + 9 * d)
            q.moveTo(float(x), float(y))
            q.quadTo(float(x), float(y - z * .6), float(x + b), float(y - z))
            cv.drawPath(q, self.paint(GREEN, a * .95, 0, 3))
            for sd, u in ((-1, .3), (1, .5), (-1, .7)):
                l = z * .4 * (1.1 - u)
                lx, ly = x + b * u * u, y - z * u
                p = self.sk.Path()
                p.moveTo(float(lx), float(ly))
                p.quadTo(float(lx + sd * l * .5), float(ly - l * .3), float(lx + sd * l * .7), float(ly - l))
                p.quadTo(float(lx + sd * l * .1), float(ly - l * .55), float(lx), float(ly))
                cv.drawPath(p, self.paint(GREEN, a * .85))
            if fl:
                self.orb(cv, x + b, y - z, 5.5, a * ease((k - .6) / .4), GOLD, 2.6)
        # the wall, stone by stone, and no gate in it
        lw = ease((t - .3) / 1.5)
        for lay, (yy, off) in enumerate(((700, 0), (738, 34), (776, 0), (814, 34))):
            for i in range(26):
                th = np.pi * (i + (.5 if off else 0)) / 26
                x = C - 720 * np.cos(th)
                y = yy + 60 * np.sin(th) - 40
                w = 86 * max(.35, np.sin(th)) ** .6
                v = lw * (1 - .25 * s)
                cv.drawRect(self.sk.Rect.MakeLTRB(float(x - w / 2), float(y - 17), float(x + w / 2), float(y + 17)), self.paint(mix((54, 48, 42), (96, 78, 54), .5 * h), a * v))
                p = self.sk.Path()
                p.addRect(self.sk.Rect.MakeLTRB(float(x - w / 2), float(y - 17), float(x + w / 2), float(y + 17)))
                cv.drawPath(p, self.paint((22, 19, 17), a * v, 0, 3))
        up = 1 - s
        self.word(cv, self.A, C, 200, 170, a * (1 - .3 * s) * ease((t - .8) / .8), GOLD)
        self.en(cv, "a locked garden", C + 570, 185, 48, a * (1 - .3 * s))
        self.en(cv, "209", C - 480, 185, 76, a * ease((t - self.heart + .5) / .5) * (1 - .3 * s), GOLD)
        self.word(cv, self.B, C, 390, 160, a * h, WHITE, .5)
        self.en(cv, "the heart of the Garden of Eden", C, 455, 48, a * h)
        self.en(cv, "209", C - 560, 375, 76, a * h, GOLD)


class Freedom(Kit):
    """28.2 (Eruvin 54a on Exodus 32:16): חָרוּת, engraved; do not read it so, but חֵרוּת, freedom. The letters stand; the point under the first changes."""
    def setup(self):
        t = self.t
        self.no, self.free = t("Do not read engraved") - .1, t("but freedom") - .2
        self.x = self.row("חרות", C, 400)
        n = noise(880, W, 30, 21, 6, 1, .72)
        self.stone = (n - n.mean()) * FADE
        self.g = soft(C, 430, 820, 360)
        r = np.random.default_rng(4)
        self.d = np.stack([r.uniform(300, 1620, 260), r.uniform(200, 760, 260), r.uniform(-1, 1, 260), r.uniform(.4, 1.3, 260), r.uniform(2, 6, 260)], 1)

    def point(self, cv, x, y, kind, al, col):
        """The two points under ח: kamatz, a short line and a drop under it; tsere, two dots."""
        if kind == "a":
            self.line(cv, x - 34, y, x + 34, y, al, 13, col)
            cv.drawCircle(float(x), float(y + 27), 9, self.paint(col, al))
        else:
            for s in (-1, 1):
                cv.drawCircle(float(x + s * 26), float(y + 6), 12, self.paint(col, al))

    def draw(self, cv, t):
        a = self.whole(t, 1.1, 2.0)
        k, l = ease((t - self.no) / .8), ease((t - self.free) / 1.6)
        self.light(((self.stone * 74 * (1 - l))[:, :, None] * np.array([.8, .9, 1], np.float32) + self.g[:, :, None] * np.array([9, 19, 30], np.float32) * (.3 + 2.2 * l)) * a, t)
        S, y = 400, 540 - 34 * l
        f = self.font(S)
        for c, x in zip("חרות", self.x):
            xx = x - f.measureText(c) / 2
            if l < 1:
                cv.drawString(c, xx + 4, y + 5, f, self.paint((150, 138, 118), a * .55 * (1 - l)))
                cv.drawString(c, xx - 3, y - 4, f, self.paint((2, 2, 2), a * .9 * (1 - l)))
                cv.drawString(c, xx, y, f, self.paint((9, 8, 7), a * (1 - l)))
            self.ch(cv, c, x, y, S, a * l, mix(GOLD, WHITE, .5), .5, 24)
        base = mix((168, 152, 126), WHITE, l)
        self.point(cv, self.x[0], 640 - 34 * l, "a", a * (1 - k), base)
        self.point(cv, self.x[0], 640 - 34 * l, "e", a * ease((t - self.free + .2) / .7), base)
        cv.drawCircle(float(self.x[2] - 62), float(y - 120), 13, self.paint(base, a))            # the vav is said u in both
        for x, yy, vx, v, r in self.d:                          # and the stone lets it go
            q = max(0.0, t - self.free - .3)
            cv.drawCircle(float(x + 60 * vx * q), float(yy + 130 * v * q * q), float(r * (1 - .3 * min(1, q))), self.paint((120, 108, 92), a * ease(q / .2) * float(np.exp(-q / 1.1)) * .8))
        self.en(cv, "engraved", C, 790, 62, a * (1 - k))
        self.en(cv, "freedom", C, 790, 62, a * l)
