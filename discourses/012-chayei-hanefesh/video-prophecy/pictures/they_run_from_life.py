"""חיי הנפש 29.3: "לא יבחרו בחיים אבל יברחו מהם ... עד שובם אל החשך אשר ממנו נבראו". A great light, and the small ones run from it; each is dimmer the farther it has come, and one after another they are out."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

SX, SY = 250, 420


class Picture(Base):
    def setup(self):
        at = self.at
        self.run, self.busy, self.last = at("They run from it") - .2, at("They are very busy"), at("until they go back")
        r, n = np.random.default_rng(12), 420
        self.n = n
        self.a = r.uniform(-1.05, 1.05, n)                          # the way each one goes
        self.d0 = r.uniform(30, 190, n)
        self.go = self.run + r.uniform(0, 1, n) ** 1.6 * max(4, self.last - self.run - 3)
        self.v, self.end = r.uniform(120, 260, n), r.uniform(700, 1650, n)
        self.p, self.w, self.r = r.uniform(0, 6.3, n), r.uniform(1.5, 4.5, n), r.uniform(3, 6, n)
        self.g, self.g2 = soft(SX, SY, 200, 190, 1.3), soft(SX, SY, 760, 480, 1.4)

    def draw(self, cv, t):
        a = self.whole(t, 1.4, 1.8)
        self.light((self.g[:, :, None] * np.array([95, 150, 190], np.float32) + self.g2[:, :, None] * np.array([24, 48, 72], np.float32)) * a * (1 + .03 * np.sin(t * 1.3)), t)
        haste = 1 + .5 * ease((t - self.busy) / 2)
        for i in range(self.n):
            u = max(0.0, t - self.go[i])
            d = self.d0[i] + self.v[i] * haste * u * min(1, u)
            k = d / self.end[i]
            if k >= 1.15:
                continue
            th = self.a[i]
            x = SX + d * np.cos(th) + 26 * np.sin(t * self.w[i] * .5 + self.p[i]) * min(1, u + .3)
            y = SY + d * np.sin(th) * .62 + 20 * np.sin(t * self.w[i] * .7 + self.p[i] * 2)
            al = float(np.clip(1.15 - k, 0, 1)) ** 1.5
            if y < 850:
                c = mix((120, 96, 78), GOLD, al)
                cv.drawCircle(float(x), float(y), float(self.r[i] * 2.4), self.paint(c, a * al * .22, 5))
                cv.drawCircle(float(x), float(y), float(self.r[i]), self.paint(c, a * al * min(1, (850 - y) / 60)))
