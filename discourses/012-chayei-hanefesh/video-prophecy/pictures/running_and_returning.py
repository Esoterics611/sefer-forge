"""חיי הנפש 29.6: "אם רץ לבך שוב למקומך ... רצוא ושוב". A small light has a place, and runs toward the great one, to the boundary; and turns, and comes home; and again."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

HOME, SUN = np.array([330.0, 660.0]), np.array([1690.0, 170.0])
REACH = 470                                             # how near the great light one may come


class Picture(Base):
    def setup(self):
        at = self.at
        self.runs = [(at("if your heart runs"), at("return to your place") + .1), (at("Running and"), at("and returning") + .1), (at("run and return"), at("and return like") + .1 if self.ok("and return like") else at("run and return", end=True)), (at("explores the road"), at("receive with joy"))]
        u = (HOME - SUN) / np.hypot(*(HOME - SUN))
        self.edge = SUN + u * REACH
        yy, xx = np.mgrid[0:880, 0:W].astype(np.float32)
        d = np.hypot(xx - SUN[0], yy - SUN[1])
        self.sun = (np.exp(-(d / 210) ** 1.1) * 1.0 + np.exp(-(d / 620) ** 1.3) * .34) * FADE ** .6
        self.g = soft(HOME[0], HOME[1], 330, 230)

    def ok(self, s):
        try:
            self.at(s)
            return True
        except ValueError:
            return False

    def far(self, t):
        """0 at home, 1 at the boundary; and how many times it has come home."""
        k, n = 0.0, 0.0
        for a, b in self.runs:
            top = max(a + .8, b)
            out = ease((t - a) / (top - a)) ** 1.5
            back = ease((t - top) / 2.0)
            k = max(k, float(out * (1 - back)))
            n += float(back)
        return k, n

    def way(self, k):
        p = HOME + (self.edge - HOME) * k
        return p[0], p[1] - 120 * np.sin(np.pi * k * .5) * (1 - k) * 2

    def draw(self, cv, t):
        a = self.whole(t, 1.3)
        k, n = self.far(t)
        pulse = 1 + .04 * np.sin(t * 1.4)
        self.light(self.sun[:, :, None] * np.array([112, 158, 192], np.float32) * a * pulse, t)
        r = self.sk.Rect.MakeLTRB(*[float(v) for v in (SUN[0] - REACH, SUN[1] - REACH, SUN[0] + REACH, SUN[1] + REACH)])
        near = ease((k - .72) / .28)
        cv.drawArc(r, 82, 116, False, self.paint(IVORY, a * (.22 + .7 * near), 0, 3))
        cv.drawArc(r, 82, 116, False, self.paint(GOLD, a * .5 * near, 12, 9))
        cv.drawOval(self.sk.Rect.MakeLTRB(float(HOME[0] - 80), float(HOME[1] - 24 + 52), float(HOME[0] + 80), float(HOME[1] + 24 + 52)), self.paint(IVORY, a * .5, 0, 3))
        for i in range(60):                                   # the light it leaves on its way
            kk, _ = self.far(t - i * .014)
            x, y = self.way(kk)
            if abs(kk - k) > .004:
                cv.drawCircle(float(x), float(y), 12 * (1 - i / 64), self.paint(GOLD, a * .10 * (1 - i / 60), 6))
        x, y = self.way(k)
        self.orb(cv, x, y + 5 * np.sin(t * 1.7) * (1 - k), 15, a, GOLD, 3.2)
