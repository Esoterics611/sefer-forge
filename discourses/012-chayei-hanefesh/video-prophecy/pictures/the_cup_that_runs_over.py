"""Guide 2.37.1, .5: enough to make him whole, and no more; or so much that it overflows from his wholeness to make another whole; and so from one to the next, until one whom it cannot pass, but makes whole alone."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403


class Picture(Base):
    def setup(self):
        at = self.at
        a1, a2 = at("enough to make him whole"), at("so much may come")
        b, c = at("make another whole"), at("another who receives after")
        z = at("receives after him", end=True)
        # x, y of the rim, half its width, depth, when it begins to fill, when it is full
        self.cups = [(400, 470, 120, 190, a1 - .6, a1 + 2.0), (900, 270, 120, 190, a2 - .4, b - 1.4), (1190, 440, 115, 180, b - .9, c + .2), (1470, 600, 105, 165, c + .7, z + 1.5)]
        self.over = [(1, 2, b - 1.4), (2, 3, c + .2)]
        self.g = [soft(x, y + 80, 260, 240) for x, y, *_ in self.cups]

    def bowl(self, x, y, w, d, k=1.0):
        """The inside of the cup up to k of its depth."""
        s = w * (.42 + .58 * k ** .6)
        p = self.sk.Path()
        yy = y + d * (1 - k)
        p.moveTo(x - s, yy)
        p.cubicTo(x - s * .94, yy + d * k * .72, x - w * .40, y + d, x, y + d)
        p.cubicTo(x + w * .40, y + d, x + s * .94, yy + d * k * .72, x + s, yy)
        return p

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        full = [float(ease((t - c[4]) / max(.8, c[5] - c[4]))) for c in self.cups]
        self.light(sum(g * f for g, f in zip(self.g, full))[:, :, None] * WARM * a * 1.5, t)
        for n, ((x, y, w, d, *_), k) in enumerate(zip(self.cups, full)):
            come = a * (.45 + .55 * k)
            if k > .02:                                     # what it holds
                cv.save()
                cv.clipPath(self.bowl(x, y, w - 7, d - 7), True)
                top = y + (d - 7) * (1 - .97 * k)
                sk = self.sk
                sh = sk.GradientShader.MakeLinear([(x, top), (x, y + d)], [sk.Color(255, 238, 190, int(245 * a)), sk.Color(214, 140, 62, int(235 * a))])
                p = sk.Path()
                p.moveTo(x - w, y + d)
                for i in range(41):
                    xx = x - w + 2 * w * i / 40
                    p.lineTo(float(xx), float(top + 3 * np.sin(xx * .05 + t * 3.1) * (1 - .6 * k)))
                p.lineTo(x + w, y + d)
                cv.drawPath(p, sk.Paint(AntiAlias=True, Shader=sh))
                cv.restore()
            cv.drawPath(self.bowl(x, y, w, d), self.paint(mix(ASH, IVORY, .6), come, 0, 5))
            cv.drawLine(x, y + d, x, y + d + 46, self.paint(mix(ASH, IVORY, .6), come, 0, 5))
            cv.drawLine(x - 46, y + d + 48, x + 46, y + d + 48, self.paint(mix(ASH, IVORY, .6), come, 0, 5))
        # what comes down into the first ones, and what runs over
        for n in (0, 1):
            x, y, w, d, s, e = self.cups[n]
            end = e if n == 0 else self.length
            al = a * ease((t - s + .5) / .5) * (1 - ease((t - end) / .6))
            if al > 0:
                bot = y + d - 12 - (d - 16) * full[n]
                cv.drawLine(x, 0, x, bot, self.paint(GOLD, al * .35, 12, 22))
                cv.drawLine(x, 0, x, bot, self.paint(mix(GOLD, WHITE, .5), al, 0, 7))
        for i, j, s in self.over:
            al = a * ease((t - s) / .5)
            if al <= 0:
                continue
            x, y, w, d, *_ = self.cups[i]
            x2, y2, w2, d2, *_ = self.cups[j]
            x0, y1 = x + w - 4, y2 + d2 - 12 - (d2 - 16) * full[j]
            run = ease((t - s) / .8)
            p = self.sk.Path()
            p.moveTo(x0 - 20, y + 3)
            for m in range(31):
                u = m / 30 * run
                p.lineTo(float(x0 + (x2 - 40 - x0) * min(1, u ** .55)), float(y + 3 + (y1 - y) * u ** 1.5))
            cv.drawPath(p, self.paint(GOLD, al * .35, 12, 22))
            cv.drawPath(p, self.paint(mix(GOLD, WHITE, .5), al, 0, 7))
