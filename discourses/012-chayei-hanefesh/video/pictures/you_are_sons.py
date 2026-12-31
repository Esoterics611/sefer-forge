"""חיי הנפש 4.6: בנים אתם, you are sons; the same letters are מתנבאים, prophesying. The two words draw together, and each letter goes to its new place; none is added and none is left.
The final ם of the first word is an open מ when it stands at the head."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from lib import GOLD, GROUND, W, ease, lay  # noqa: E402

Y, SIZE = 500, 300
FIRST = "\u05d1\u05e0\u05d9\u05dd \u05d0\u05ea\u05dd"               # בנים אתם
THEN = "\u05de\u05ea\u05e0\u05d1\u05d0\u05d9\u05dd"                   # מתנבאים
GOES = {0: 3, 1: 2, 2: 5, 3: 0, 5: 4, 6: 1, 7: 6}                    # the letter at this place of the first, and its place in the second


class Picture:
    def __init__(self, film, said, length):
        self.film, self.length = film, length
        at = said.at
        self.come = at("You are sons") - .1
        self.join = at("joined together")
        self.move = at("joined together", end=True) - .25
        self.done = at("prophesying", end=True) + 1.0
        self.count = at("The same seven")
        sk = film.skia
        face = sk.Typeface.MakeFromFile(str(Path(__file__).resolve().parents[4] / "templates/fonts/FrankRuhlLibre-Regular.ttf"))
        self.font = sk.Font(face, SIZE)
        self.a, self.b = self.row(FIRST, 0), self.row(THEN, 0)
        self.tight = self.row(FIRST, -.96)
        y, x = np.mgrid[0:880, 0:W].astype(np.float32)
        self.glow = np.exp(-np.hypot((x - W / 2) / 760, (y - Y + 100) / 330) ** 1.7) * ease((880 - y) / 300)

    def row(self, text, squeeze):
        """The left side of each letter, the word set from right to left about the middle; `squeeze` takes that part of the space away."""
        w = [self.font.measureText(c) * (1 + squeeze if c == " " else 1) for c in text]
        x, out = W / 2 + sum(w) / 2, []
        for k in w:
            x -= k
            out.append(x)
        return out

    def draw(self, canvas, t):
        sk = self.film.skia
        a = ease((t - self.come) / 1.0) * ease((self.length - t) / 1.4)
        lay(self.film, GROUND + self.glow[:, :, None] * a * np.array([9, 19, 30], np.float32), 0, int(t * 30))
        near = ease((t - self.join) / max(.5, self.move - self.join + .25))
        span = self.done - self.move
        order = sorted(GOES, key=lambda i: GOES[i])
        for i, j in GOES.items():
            n = order.index(i)
            k = ease((t - self.move - n * span * .06) / (span * .64))
            x0 = self.a[i] + (self.tight[i] - self.a[i]) * near
            x1 = self.b[j]
            far = (x1 - x0) / W
            up = -1 if n % 2 else 1
            rise = np.sin(np.pi * k) * (95 + 620 * abs(far)) * up * .62
            x, y = x0 + (x1 - x0) * k, Y - rise
            lit = ease((t - self.count - j * .20) / .16) * np.exp(-max(0, t - self.count - j * .20 - .22) / .6) if t > self.count else 0.0
            c = [int(GOLD[q] + (252 - GOLD[q]) * .75 * lit) for q in range(3)]
            shapes = [(FIRST[i], 1.0)] if FIRST[i] == THEN[j] else [(FIRST[i], 1 - ease((k - .35) / .3)), (THEN[j], ease((k - .35) / .3))]
            for ch, s in shapes:
                if s <= 0:
                    continue
                al = 255 * a * s
                canvas.drawString(ch, x, y, self.font, sk.Paint(AntiAlias=True, Color=sk.Color(*c, int(al * (.30 + .55 * lit))), MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 15 + 12 * lit)))
                canvas.drawString(ch, x, y, self.font, sk.Paint(AntiAlias=True, Color=sk.Color(*c, int(al))))
