"""Jeremiah 20:9 in the Guide 2.37.6: "והיה בלבי כאש בוערת עצר בעצמתי ונלאיתי כלכל ולא אוכל". A fire shut in behind ribs: kept down, and growing, until the ribs are only lines in its light."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

CX, CY = W / 2, 470


class Picture(Base):
    def setup(self):
        at = self.at
        self.no, self.burn, self.shut, self.weary, self.cannot = at("I will not speak"), at("a burning fire") - .3, at("shut up"), at("weary"), at("I cannot", end=True) - .5
        self.n1, self.n2 = noise(1760, 900, 8, 5, 4, .5, .45), noise(1760, 900, 18, 6, 3, .5, .45)
        yy, xx = np.mgrid[0:880, 0:W].astype(np.float32)
        self.u = (770 - yy[:, 510:1410]) / 560                 # 0 at the foot of the fire
        self.x = np.abs(xx[:, 510:1410] - CX)
        self.g, self.wide = soft(CX, CY, 330, 330, 1.6), soft(CX, CY, 980, 560, 1.5)

    def power(self, t):
        p = .20 * ease(t / 1.5) - .12 * ease((t - self.no) / 1.0) * (1 - ease((t - self.burn) / .8))
        p += .38 * ease((t - self.burn) / 1.4) + .16 * ease((t - self.shut) / 2) + .10 * ease((t - self.weary) / 1.2) + .45 * ease((t - self.cannot) / 1.0)
        return float(p)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.7)
        p = self.power(t)
        y = np.arange(880)
        r = lambda v: np.abs((y + int(t * v)) % 3518 - 1759)                # noqa: E731
        n = self.n1[r(230)] * .6 + self.n2[r(380)] * .4
        half = (120 + 190 * p) * np.clip(np.sin(np.pi * np.clip(self.u / (.35 + 1.0 * p), 0, 1) ** .62), 0, 1)
        f = ease((half * (.35 + 1.3 * n) - self.x) / 80) * (self.u > 0)
        core = ease((half * (.10 + .75 * n) - self.x) / 70) * (self.u > 0)
        img = (self.g * p * 1.5)[:, :, None] * np.array([20, 52, 96], np.float32) + (self.wide * max(0, p - .55) * 2.2)[:, :, None] * np.array([24, 60, 104], np.float32)
        img[:, 510:1410] += f[:, :, None] * np.array([22, 86, 196], np.float32) + core[:, :, None] * np.array([62, 78, 34], np.float32)
        self.light(img * a, t)
        over = ease((t - self.cannot) / 1.0)
        c = mix((30, 27, 24), (120, 70, 36), .5 * over)
        for i in range(6):                                       # the ribs, and what they are held by
            yy = 235 + i * 92
            wd = 330 + 60 * np.sin(np.pi * (i + 1.2) / 7)
            for s in (-1, 1):
                q = self.sk.Path()
                q.moveTo(CX + s * 14, yy - 26)
                q.cubicTo(CX + s * wd * .62, yy - 78, CX + s * wd * 1.04, yy - 10, CX + s * wd * .82, yy + 66)
                cv.drawPath(q, self.paint(mix(c, IVORY, .10), a, 0, 25 - 8 * over))
                cv.drawPath(q, self.paint((232, 150, 78), a * min(.7, p * .7), 3, 3))
        cv.drawLine(CX, 175, CX, 760, self.paint(mix(c, IVORY, .10), a, 0, 32 - 10 * over))
