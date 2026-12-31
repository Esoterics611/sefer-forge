"""Guide 2.38.6: a man had a thousand living things in the house; all went out but one, and he thought it had come in to him just now. It was among them from the first: its way through the house is shown at the end."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

L, R, T, B = 460, 1460, 300, 790                       # the house
DOOR = (R, 705)
BLUE = (150, 184, 208)


class Picture(Base):
    def setup(self):
        at = self.at
        self.go, self.gone = at("And all that were"), at("but for one", end=True) + .5
        self.alone, self.think, self.true = at("the man was left"), at("he thought") - .1, at("And it was not so")
        self.those, r = at("It was one of those") + .1, np.random.default_rng(7)
        n = self.n = 999
        self.c = np.stack([r.uniform(L + 40, R - 40, n), r.uniform(T + 40, B - 25, n)], 1)
        self.w, self.f, self.p = r.uniform(18, 60, (n, 2)), r.uniform(.35, 1.1, (n, 2)), r.uniform(0, 6.3, (n, 2))
        far = np.hypot(self.c[:, 0] - DOOR[0], self.c[:, 1] - DOOR[1])
        self.leave = self.go + (.75 * far / far.max() + .25 * r.random(n)) * (self.gone - self.go - 1.0)
        self.vy, self.r = r.uniform(-260, 120, n), r.uniform(2.2, 4.2, n)
        self.g = soft((L + R) / 2, 560, 620, 330)

    def one(self, t):
        """The way of the one that stays."""
        k = ease((t - self.alone) / 2.2)
        return (960 + 330 * np.sin(t * .37 + 1.0) * (1 - k) - 90 * k + 26 * np.sin(t * .9) * k, 560 + 150 * np.sin(t * .53 + .4) * (1 - k) + 60 * k + 12 * np.sin(t * 1.3))

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.5)
        left = float(np.mean(self.leave > t))
        self.light(self.g[:, :, None] * WARM * a * (.25 + 1.0 * left), t)
        ink = self.paint(mix(ASH, IVORY, .5), a * .9, 0, 5)
        pa = self.sk.Path()
        pa.moveTo(R, 610); pa.lineTo(R, T); pa.lineTo(960, 130); pa.lineTo(L, T); pa.lineTo(L, B + 8); pa.lineTo(R, B + 8)  # noqa: E702
        pa.moveTo(L - 60, T + 20); pa.lineTo(960, 128); pa.lineTo(R + 60, T + 20)  # noqa: E702
        cv.drawPath(pa, ink)
        q = self.c + self.w * np.sin(self.f * t + self.p)
        u = (t - self.leave) / 1.0
        for i in range(self.n):
            x, y = q[i]
            al = .9
            if u[i] > 0:
                k = min(1.0, u[i])
                k = k * k * (3 - 2 * k)
                x, y = x + (DOOR[0] - x) * k, y + (DOOR[1] + (i % 7 - 3) * 9 - y) * k
                if u[i] > 1:
                    v = u[i] - 1
                    x, y, al = x + 330 * v, y + self.vy[i] * v, .9 * max(0, 1 - v / 1.3)
            if al > 0:
                cv.drawCircle(float(x), float(y), float(self.r[i]), self.paint(GOLD, a * al * .85))
        # the man: a light of another kind, still, at the left
        for r, al in ((46, .16), (20, .5), (12, 1)):
            cv.drawCircle(610, 690, r, self.paint(BLUE, a * al, 0 if r == 12 else r * .5))
        th = ease((t - self.think) / .8) * (1 - ease((t - self.true) / .7))
        if th > 0:                                       # what he thinks: that it came in by the door
            x, y = self.one(t)
            for i in range(22):
                k = i / 21
                xx, yy = DOOR[0] + 170 + (x - DOOR[0] - 170) * k, DOOR[1] + (y - DOOR[1]) * k - 60 * np.sin(np.pi * k)
                cv.drawCircle(float(xx), float(yy), 4, self.paint(BLUE, a * th * .75 * ease((t - self.think - k * 1.4) / .3)))
        tr = ease((t - self.those) / 1.0)
        if tr > 0:                                       # and the way it had really gone, in the house, from the first
            pa = self.sk.Path()
            for i in range(240):
                x, y = self.one(self.alone * i / 239)
                pa.moveTo(float(x), float(y)) if i == 0 else pa.lineTo(float(x), float(y))
            cv.drawPath(pa, self.paint(GOLD, a * tr * .5, 0, 3))
        x, y = self.one(t)
        near = ease((t - self.gone + 1) / 1.0)
        self.orb(cv, x, y, 4 + 8 * near, a * (.9 + .1 * near), GOLD, 2 + 2 * near)
