"""חיי הנפש 29.3: "והיית בורח מעיר לעיר. ולו יכולת לפרוח באויר היית פורח כדי לבקש מזונך מכל צד ומכל פנה". One small light runs from town to town; and then it rises, and goes round over the country."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

TOWNS = [(260, 735, 1.0), (640, 690, .8), (980, 742, 1.05), (1330, 698, .8), (1690, 732, .95)]


class Picture(Base):
    def setup(self):
        at = self.at
        self.cry, self.run, self.fly = at("You would cry out"), at("You would run") - .4, at("And if you could fly") + .2
        self.on = at("on every side")
        r = np.random.default_rng(4)
        self.houses = []
        for x, y, s in TOWNS:
            hs = []
            for k in range(9):
                w, h = r.uniform(38, 60) * s, r.uniform(44, 132) * s
                hs.append((x + (k - 4) * 33 * s, y, w, h, [(r.uniform(.2, .7), r.uniform(.2, .75)) for _ in range(r.integers(1, 3))]))
            self.houses.append(hs)
        self.stars = np.stack([r.uniform(0, W, 170), r.uniform(20, 520, 170), r.uniform(.7, 1.9, 170), r.uniform(0, 6.3, 170)], 1)
        self.g = soft(W / 2, 760, 1100, 170, 2)
        yy = np.mgrid[0:880, 0:W][0]
        n = noise(40, W, 5, 8, 4, 0, .5)[20]
        self.hill = 690 + 70 * n
        self.land = (yy > self.hill[None, :]).astype(np.float32)

    def way(self, t):
        x0, y0 = TOWNS[0][0], TOWNS[0][1] - 14
        if t < self.run:
            return x0, y0 - 5 * abs(np.sin(t * 2.4))
        n = len(TOWNS) - 1
        u = min(n, (t - self.run) / max(1.5, self.fly - self.run) * n)
        i = min(n - 1, int(u))
        k = ease(u - i)
        x = TOWNS[i][0] + (TOWNS[i + 1][0] - TOWNS[i][0]) * k
        y = TOWNS[i][1] + (TOWNS[i + 1][1] - TOWNS[i][1]) * k - 14 - 26 * abs(np.sin(np.pi * k * 3))
        f = t - self.fly
        if f > 0:                                             # up, and round and round
            q = ease(f / 2.6)
            th = f * .95
            xx, yy = 960 + 660 * np.cos(th), 330 + 150 * np.sin(th * 1.6)
            x, y = x + (xx - x) * q, y + (yy - y) * q
        return x, y

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.5)
        img = self.g[:, :, None] * np.array([46, 42, 36], np.float32) - (self.land * FADE)[:, :, None] * np.array([7, 8, 9], np.float32)
        self.light(img * a, t)
        for x, y, r, p in self.stars:
            cv.drawCircle(float(x), float(y), float(r), self.paint(IVORY, a * (.35 + .15 * np.sin(t * 1.1 + p))))
        x, y = self.way(t)
        for (tx, ty, s), hs in zip(TOWNS, self.houses):
            near = np.exp(-((x - tx) / 150) ** 2) * (y > 560)
            for hx, hy, w, h, wins in hs:
                cv.drawRect(self.sk.Rect.MakeXYWH(float(hx - w / 2), float(hy - h), float(w), float(h + 6)), self.paint((66, 60, 54), a))
                for wx, wy in wins:                           # every window is dark to him when he comes
                    cv.drawRect(self.sk.Rect.MakeXYWH(float(hx - w / 2 + wx * w), float(hy - h + wy * h), 8, 11), self.paint((214, 170, 96), a * .75 * (1 - .92 * near)))
        for i in range(44):
            xx, yy = self.way(t - i * .02)
            cv.drawCircle(float(xx), float(yy), 7 * (1 - i / 48), self.paint(GOLD, a * .10 * (1 - i / 44), 4))
        self.orb(cv, x, y, 12, a, GOLD, 4.2)
