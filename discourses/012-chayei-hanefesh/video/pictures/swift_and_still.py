"""חיי הנפש 3.3 with Guide 3.7.7: חשמל comes apart, חש and מל. חש is swiftness: it is gone and back before it is seen going. מל is stopping: it has not moved.
The ear hears one foreign word; the eye sees that it is two, and what each of them does."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from lib import GOLD, GROUND, W, ease, lay  # noqa: E402

Y, SIZE = 520, 380


class Picture:
    def __init__(self, film, said, length):
        self.film, self.length = film, length
        at = said.at
        self.part = at("put together of two")
        self.name = at("chash"), at("mal")
        self.runs = [(at("swiftness") - .15, 1.25, 1), (at("He is swift") + .15, 1.0, -1), (at("He runs") + .1, 1.35, 1)]
        self.stop = at("stopping"), at("he halts")
        self.flash = at("lightning")
        self.night = at("on a dark night")
        sk = film.skia
        face = sk.Typeface.MakeFromFile(str(Path(__file__).resolve().parents[4] / "templates/fonts/FrankRuhlLibre-Regular.ttf"))
        self.font = sk.Font(face, SIZE)
        self.still, self.swift = "\u05dc\u05de", "\u05e9\u05d7"       # מל and חש, the letters of each laid from left to right
        self.ws, self.wr = self.font.measureText(self.still), self.font.measureText(self.swift)
        y, x = np.mgrid[0:880, 0:W].astype(np.float32)
        self.glow = np.exp(-np.hypot((x - W / 2) / 720, (y - Y + 120) / 330) ** 1.7) * ease((880 - y) / 300)

    def place(self, t):
        """How far חש is from its place at t."""
        for a, d, way in self.runs:
            k = (t - a) / d
            if 0 < k < 1:
                half = W * .5 + 620
                e = .5 - .5 * np.cos(np.pi * k)
                if way > 0:                                              # out at the right, and in again from the left, behind the one that stands
                    return (half * 2.0 * e) if e < .5 else (half * 2.0 * (e - 1))
                return -(half * 2.0 * e) if e < .5 else -(half * 2.0 * (e - 1))
        return 0.0

    def draw(self, canvas, t):
        sk = self.film.skia
        a = ease(t / .9) * ease((self.length - t) / 1.1)
        bolt = np.exp(-max(0, t - self.flash) / .30) * ease((t - self.flash) / .05) if t > self.flash else 0.0
        dusk = 1 - .72 * ease((t - self.night) / 1.2)
        lay(self.film, GROUND + self.glow[:, :, None] * a * (np.array([9, 19, 30], np.float32) * dusk + bolt * np.array([96, 88, 76], np.float32)), 0, int(t * 30))
        gap = 92 * ease((t - self.part) / 1.1)
        total = self.ws + self.wr
        xs = W / 2 - total / 2 - gap / 2
        xr = W / 2 - total / 2 + self.ws + gap / 2
        speak = lambda w, n: ease((t - w) / .15) * np.exp(-max(0, t - w - .5) / n)     # noqa: E731

        def ink(c, al, blur=None):
            return sk.Paint(AntiAlias=True, Color=sk.Color(*[int(v) for v in c], int(min(255, max(0, al)))), MaskFilter=blur)
        white = np.array([244, 246, 255], np.float32)
        gold = np.array(GOLD, np.float32)
        # מל, that stands
        k = min(1.0, .72 + .28 * speak(self.name[1], .9) + .28 * speak(self.stop[0], 1.4) + .28 * speak(self.stop[1], 1.4))
        c = gold + (white - gold) * min(1, bolt * 1.2)
        canvas.drawString(self.still, xs, Y, self.font, ink(c, 90 * a * k * dusk + 200 * bolt * a, sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 20)))
        canvas.drawString(self.still, xs, Y, self.font, ink(c, 255 * a * min(1, k * dusk + bolt)))
        # חש, that runs: drawn many times over the way it goes in one picture of the film, so that its speed is seen
        off = self.place(t)
        n = 26
        way = [self.place(t - i / n * .055) for i in range(n)]
        moving = max(way) - min(way) > 6 and max(way) - min(way) < W
        k = min(1.0, .72 + .28 * speak(self.name[0], .9) + (.28 if moving else 0))
        if moving:
            for w in way:
                canvas.drawString(self.swift, xr + w, Y, self.font, ink(c, 255 * a * 2.3 / n))
            for i in range(10):                                            # and a thin light left behind it
                w = self.place(t - .05 - i * .022)
                if abs(w - off) < W:
                    canvas.drawString(self.swift, xr + w, Y, self.font, ink(c, 20 * a * (1 - i / 10), sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 16)))
        else:
            canvas.drawString(self.swift, xr + off, Y, self.font, ink(c, 90 * a * k * dusk + 200 * bolt * a, sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 20)))
            canvas.drawString(self.swift, xr + off, Y, self.font, ink(c, 255 * a * min(1, k * dusk + bolt)))
