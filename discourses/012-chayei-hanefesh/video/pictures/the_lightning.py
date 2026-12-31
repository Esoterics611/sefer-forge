"""Guide, introduction 10-11: a country in the dark, and for a blink all of it is seen, bright as day. Then again; and for one, with so little between, that his night is like the day.
The flashes stand on the words ("flashes", "time after time", "again and again") and never come three to a second."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from PIL import Image  # noqa: E402
from lib import GROUND, W, ease, lay, noise  # noqa: E402

TALL = 900                                          # the country's rows; it goes into the ground before the words


class Picture:
    def __init__(self, film, said, length):
        self.film, self.length = film, length
        self.country()
        at = said.at
        day = at("flashes")                          # "the truth flashes to us, until we think it is day": it stands lit until "day"
        self.long = (day, max(day + 1.2, at("is day", end=True)), at("hide it"), at("dark night"))
        self.blinks = [(at("flashes", 2), 1), (at("after time", end=True), 2), (at("flashes", 3), 0), (at("and again", end=True) - .15, 2), (at("so little"), 1)]
        self.rise = (at("so little") + .2, at("constant light"))
        self.full = at("for him is", end=True)
        self.bolts = [self.bolt(3, .30), self.bolt(11, .71), self.bolt(26, .52)]

    # ------------------------------------------------ the country, as it is seen by the light of lightning
    def country(self):
        """A land made as a map of heights, seen in true perspective from a rise at its edge: ridges, a valley, and a road that goes through it to the end of sight."""
        N, S = 2048, 1.5                                                  # the map's side; drawn larger and brought down, so that no edge is rough
        w, h = int(W * S), int(TALL * S)
        rid = lambda c, s, o: 1 - np.abs(2 * noise(N, N, c, s, o, 1, .5) - 1)      # noqa: E731
        v, u = np.mgrid[0:N, 0:N].astype(np.float32) / N                  # v: into the distance, u: from left to right
        way = .5 + .020 * np.sin(v * 30 + .4) * np.exp(-v * 2.0) + .055 * np.sin(v * 8.0 + 3.4) * np.clip(v * 3, 0, 1) + .012 * np.sin(v * 47)      # the valley, and in it the road
        side = np.abs(u - way)
        tall = (.12 + 1.15 * np.clip((side - .012) / .25, 0, 1) ** 1.15) * (.35 + .95 * np.clip(v * 1.35, 0, 1))
        land = tall * (.64 * rid(5, 21, 6) ** 2.1 + .36 * noise(N, N, 9, 22, 6, 1, .50)) + .022 * noise(N, N, 30, 23, 3, 1, .5)
        land = land * 255.0
        gy, gx = np.gradient(land)
        n = 1 / np.sqrt(gx * gx + gy * gy + 1.6)
        light = np.clip((gx * 1.0 - gy * .42 + .62) * n, 0, None) ** 1.25         # it comes from the left, high, and a little from behind the hills
        grain = noise(N, N, 90, 24, 3, 1, .5)
        tone = .055 + .90 * light * (.86 + .28 * grain)
        wide = .0021
        road = np.clip((wide - side) / (wide * .35) + .5, 0, 1)
        land -= road * 1.0
        tone = tone * (1 - road) + road * 1.12
        deep = np.zeros((h, w), np.float32)                               # how far off is what each point shows
        low = np.full(w, h, np.float32)
        cols = (np.arange(w) - w / 2) / (w * .60)
        eye, horizon = 104.0, h * .515
        rows = np.arange(h, dtype=np.float32)[:, None]
        z, was, wasz, ends = 9.0, None, 0.0, 1500.0

        def take(m, x, d):                                                # the map at x across and d away, between its points
            iu, iv = np.clip(x, 0, N - 2), np.clip(d + 60, 0, N - 2)
            i, j = iu.astype(int), np.asarray(iv).astype(int)
            fu, fv = iu - i, iv - j
            return (m[j, i] * (1 - fu) + m[j, i + 1] * fu) * (1 - fv) + (m[j + 1, i] * (1 - fu) + m[j + 1, i + 1] * fu) * fv
        while z < ends:
            y = (horizon - (take(land, N / 2 + cols * z, z) - eye) * (w * .60) / z).astype(np.float32)
            c = np.nonzero(y < low)[0]
            if len(c) and was is not None:
                top, bot = y[c], low[c]
                y0, y1 = int(max(0, np.floor(top.min()))), int(min(h, np.ceil(bot.max())))
                if y1 > y0:
                    r = rows[y0:y1]
                    inside = (r >= np.floor(top)) & (r < np.floor(bot))
                    part = np.clip((was[c] - r) / np.maximum(was[c] - top, 1e-3), 0, 1)
                    deep[y0:y1, c] = np.where(inside, wasz + part * (z - wasz), deep[y0:y1, c])
            low = np.minimum(low, np.maximum(y, 0))
            was, wasz = y, z
            z *= 1.0015
        seen = deep > 0
        mist = 1 - np.exp(-(deep / 1150.0) ** 1.6)
        out = np.where(seen, take(tone, N / 2 + cols[None, :] * deep, deep) * (1 - mist) + .74 * mist, 0).astype(np.float32)
        y = np.arange(h, dtype=np.float32)[:, None]
        cloud = noise(h, w, 3.0, 5, 8, 2.4, .54)
        wisps = noise(h, w, 8, 9, 6, 4.2, .55)
        sky = .34 + 1.05 * np.clip(cloud * 1.55 - .43, 0, 1) ** 1.25 + .20 * (wisps - .5)
        sky *= .62 + .46 * (y / (h * .52))
        land_here = np.clip(rows - low + .5, 0, 1)
        img = sky[:, :, None] * (1 - land_here[:, :, None]) * np.array([1.05, 1.0, .94], np.float32) + (out * land_here)[:, :, None] * np.array([1.03, 1.0, .94], np.float32)
        small = np.stack([np.asarray(Image.fromarray(img[:, :, k]).resize((W, TALL), Image.LANCZOS)) for k in range(3)], 2)
        self.open = 1 - np.asarray(Image.fromarray(land_here.astype(np.float32)).resize((W, TALL), Image.LANCZOS))[:, :, None]
        y = np.arange(TALL, dtype=np.float32)[:, None]
        x = np.arange(W, dtype=np.float32)[None, :]
        small *= (np.clip((TALL - 25 - y) / 170, 0, 1) ** 1.2)[:, :, None]                 # and it goes into the dark before the words
        self.day = (np.clip(small, 0, 1.2) * np.clip(1.12 - ((x - W / 2) / (W * .70)) ** 2, .4, 1)[:, :, None]).astype(np.float32)

    def bolt(self, seed, where):
        """One stroke: a path that breaks as it falls, its branches, and the light round it; and how it lights the clouds near it."""
        r = np.random.default_rng(seed)
        sk = self.film.skia
        surf = sk.Surface(W, TALL)
        c = surf.getCanvas()
        c.clear(sk.ColorTRANSPARENT)

        def walk(x, y, to, lean, wide, deep):
            path = sk.Path()
            path.moveTo(x, y)
            while y < to:
                x += r.normal(lean, 15 * (.6 + .4 * wide))
                y += r.uniform(7, 22)
                path.lineTo(x, y)
                if deep and r.random() < .085:
                    walk(x, y, y + r.uniform(60, 210), r.choice([-1, 1]) * r.uniform(5, 13), wide * .5, deep - 1)
            for q, a in ((wide * 9, 26), (wide * 3.4, 80), (wide, 255)):
                c.drawPath(path, sk.Paint(AntiAlias=True, Style=sk.Paint.kStroke_Style, StrokeWidth=q, Color=sk.Color(236, 240, 255, a),
                                          StrokeJoin=sk.Paint.kRound_Join, MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, max(.4, q * .45))))
        walk(W * where, -20, 560, r.normal(0, 1.4), 3.6, 2)
        a = surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kBGRA_8888_ColorType).astype(np.float32)
        y, x = np.mgrid[0:TALL, 0:W].astype(np.float32)
        glow = np.exp(-((x - W * where) / 560) ** 2 - ((y - 120) / 420) ** 2)
        return a[:, :, :3] * (a[:, :, 3:] / 255) * np.clip(self.open, 0, 1), (.72 + .75 * glow)[:, :, None]

    def draw(self, canvas, t):
        a, b, gone, night = self.long
        light, near, stroke, floor = 0.0, None, None, 0.0
        if t >= a - .02:                                                  # the first: it comes at once and stays, and then it is hidden, slowly
            up = ease((t - a) / .06)
            held = 1.0 if t < b else np.exp(-(t - b) / .9) * .8 + .2
            light = up * held * (1 - ease((t - gone) / max(.4, night - gone)))
            if t - a < .5:
                stroke, near = (0, up * np.exp(-max(0, t - a - .08) / .13)), 0
        if t > self.rise[0]:
            floor = .62 * ease((t - self.rise[0]) / (self.rise[1] - self.rise[0])) + .42 * ease((t - self.rise[1]) / (self.full - self.rise[1] + .3))
        for when, k in self.blinks:
            d = t - when
            if -.02 <= d < 2:
                f = ease(d / .05) * (np.exp(-max(0, d - .10) / .22) + .12 * np.exp(-d / .8))
                if f > light:
                    light, near = f, k
                if d < .45:
                    stroke = (k, max(stroke[1] if stroke else 0, ease(d / .04) * np.exp(-max(0, d - .06) / .11)))
        light = max(light, floor) * ease((self.length - t) / 1.6)
        if light < .004:
            return
        img = self.day * light
        if near is not None and light > floor:
            img = img * self.bolts[near][1]
        warm = ease((t - self.full) / 2.0) if t > self.full else 0.0
        img = 310 * img / (1 + .30 * img) * (1 + warm * np.array([-.26, -.03, .11], np.float32))
        if stroke and stroke[1] > .01:
            img = img + self.bolts[stroke[0]][0] * stroke[1]
        lay(self.film, GROUND + img * (1 - GROUND / 255), 0, int(t * 30))
