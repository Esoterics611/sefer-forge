"""What the moving pictures of Prophecy share, over those of The Life of the Soul (../../video/pictures/lib.py): letters set one by one, words under them, and soft light on the ground.
A picture is a module with a class Picture(film, said, length) and draw(canvas, t). The words of the narration stand below y = 850, so a picture lives above it."""
import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("soul_lib", HERE.parents[1] / "video/pictures/lib.py")
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)
W, H, GROUND, GOLD, IVORY, ease, noise, lay = _m.W, _m.H, _m.GROUND, _m.GOLD, _m.IVORY, _m.ease, _m.noise, _m.lay
FONTS = HERE.parents[3] / "templates/fonts"
FIRE, ASH, WHITE = (240, 150, 70), (128, 118, 102), (252, 246, 232)
WARM = np.array([9, 19, 30], np.float32)            # soft light, blue green red
_yx = np.mgrid[0:880, 0:W].astype(np.float32)
FADE = ease((880 - _yx[0]) / 280)


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * float(k) for i in range(3))


def soft(cx, cy, rx, ry, p=1.7):
    """A pool of light about a point."""
    return np.exp(-np.hypot((_yx[1] - cx) / rx, (_yx[0] - cy) / ry) ** p) * FADE


class Base:
    def __init__(self, film, said, length):
        self.film, self.length, self.at, self.sk = film, length, said.at, film.skia
        self._f, self._tf = {}, {}
        self.setup()

    def font(self, size, latin=False):
        k = (round(float(size), 1), latin)
        if k not in self._f:
            if latin not in self._tf:
                self._tf[latin] = self.sk.Typeface.MakeFromFile(str(FONTS / ("EBGaramond-Regular.ttf" if latin else "FrankRuhlLibre-Regular.ttf")))
            self._f[k] = self.sk.Font(self._tf[latin], k[0])
        return self._f[k]

    def whole(self, t, a=1.0, z=1.3):
        """In at the beginning, out at the end."""
        return float(ease(t / a) * ease((self.length - t) / z))

    def light(self, img, t):
        lay(self.film, GROUND + img, 0, int(t * 30))

    def paint(self, c, al, blur=0, stroke=0):
        sk = self.sk
        p = sk.Paint(AntiAlias=True, Color=sk.Color(*[int(max(0, min(255, v))) for v in c], int(max(0, min(255, 255 * float(al))))))
        if blur:
            p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, blur))
        if stroke:
            p.setStyle(sk.Paint.kStroke_Style)
            p.setStrokeWidth(stroke)
            p.setStrokeCap(sk.Paint.kRound_Cap)
        return p

    def row(self, text, cx, size, space=1.0, gap=0):
        """The middle of each letter, the word set from right to left about cx."""
        f = self.font(size)
        w = [f.measureText(c) * (space if c == " " else 1) + gap for c in text]
        x, out = cx + sum(w) / 2, []
        for k in w:
            out.append(x - k / 2)
            x -= k
        return out

    def ch(self, cv, c, x, y, size, al, col=GOLD, glow=.3, blur=16):
        if al <= .004 or c == " ":
            return
        f = self.font(size)
        x0 = float(x) - f.measureText(c) / 2
        if glow > 0:
            cv.drawString(c, x0, float(y), f, self.paint(col, al * glow, blur))
        cv.drawString(c, x0, float(y), f, self.paint(col, al))

    def word(self, cv, text, cx, y, size, al, col=GOLD, glow=.3):
        for c, x in zip(text, self.row(text, cx, size)):
            self.ch(cv, c, x, y, size, al, col, glow)

    def en(self, cv, s, cx, y, size, al, col=IVORY):
        if al > .004:
            f = self.font(size, True)
            cv.drawString(s, float(cx) - f.measureText(s) / 2, float(y), f, self.paint(col, al))

    def orb(self, cv, x, y, r, al, col=GOLD, halo=3.0):
        if al > .004:
            cv.drawCircle(float(x), float(y), float(r * halo), self.paint(col, al * .22, max(1, r * halo * .5)))
            cv.drawCircle(float(x), float(y), float(r * 1.5), self.paint(col, al * .45, max(.5, r * .6)))
            cv.drawCircle(float(x), float(y), float(r), self.paint(mix(col, WHITE, .5), al))
