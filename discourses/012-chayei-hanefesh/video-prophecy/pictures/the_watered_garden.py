"""Isaiah 58:11 in חיי הנפש 29.10: "והיית כגן רוה וכמוצא מים אשר לא יכזבו מימיו". A spring opens in dry ground; as far as its water comes, the ground is alive; and it does not stop."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

SX, SY = W / 2, 640
GREEN, BLOOM = (122, 158, 92), (240, 190, 110)


class Picture(Base):
    def setup(self):
        at = self.at
        self.open, self.grow = at("if you understand") - .3, at("watered garden") - 1.6
        self.spring = at("like a spring") - .1
        r = np.random.default_rng(9)
        pts = []
        while len(pts) < 230:
            x, y = r.uniform(60, W - 60), r.uniform(560, 830)
            if ((x - SX) / 150) ** 2 + ((y - SY) / 34) ** 2 > 1:
                pts.append((x, y))
        pts.sort(key=lambda p: p[1])
        self.p = [(x, y, r.uniform(44, 130) * (.55 + (y - 560) / 380), r.uniform(-.35, .35), r.random() < .34, r.uniform(0, 6.3), np.hypot((x - SX) / 960, (y - SY) / 260)) for x, y in pts]
        yy, xx = np.mgrid[0:880, 0:W].astype(np.float32)
        self.d = np.hypot((xx - SX) / 960, (yy - SY) / 260)
        self.ground = np.clip((yy - 540) / 70, 0, 1) * np.clip((880 - yy) / 90, 0, 1)
        n = noise(880, W, 34, 15, 6, 2.2, .6)
        self.dry = (n - n.mean()) * self.ground
        self.sky = soft(SX, 560, 900, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.4, 2.4)
        w = 1.25 * ease((t - self.open) / max(5.0, self.length - self.open - 3.5))       # how far the water has come
        wet = ease((w - self.d) / .10) * self.ground
        img = (self.dry * 62 + self.ground * 13)[:, :, None] * np.array([.62, .8, 1.0], np.float32) * (1 - .55 * wet[:, :, None])
        img += wet[:, :, None] * np.array([17, 21, 12], np.float32) + self.sky[:, :, None] * WARM * 1.5 * ease(w)
        self.light(img * a, t)
        for i in range(5):                                      # the water goes out in rings, and does not stop
            k = ((t - self.open) * .28 + i / 5) % 1
            if t > self.open + i * .7:
                rx, ry = 150 * k + 12, 34 * k + 3
                cv.drawOval(self.sk.Rect.MakeLTRB(float(SX - rx), float(SY - ry), float(SX + rx), float(SY + ry)), self.paint((176, 206, 222), a * (1 - k) * .8, 0, 3))
        up = ease((t - self.open) / 1.5)
        for i in range(34):
            k = (t * .9 + i / 34) % 1
            s = np.sin(i * 12.9898) * 43758.5
            s -= np.floor(s)
            h = (90 + 90 * ease((t - self.spring) / 1.0)) * (.6 + .4 * s)
            cv.drawCircle(float(SX + (s - .5) * 120 * k), float(SY - h * 4 * k * (1 - k)), float(2.2 + 2 * s), self.paint((206, 226, 236), a * up * .85 * (1 - k * .6)))
        for x, y, h, lean, flower, ph, d in self.p:
            k = ease((w - d) / .22)
            if k <= 0:
                continue
            hh = h * k
            bend = lean * hh + 3 * np.sin(t * 1.1 + ph) * k
            q = self.sk.Path()
            q.moveTo(float(x), float(y))
            q.quadTo(float(x), float(y - hh * .6), float(x + bend), float(y - hh))
            cv.drawPath(q, self.paint(GREEN, a * .95, 0, 3))
            for s, at_ in ((-1, .30), (1, .48), (-1, .66)):               # blades that go up, never straight across
                lx, ly, ln = x + bend * at_ * at_, y - hh * at_, hh * (.46 - .22 * at_) * ease((k - at_ * .6) / .4)
                q = self.sk.Path()
                q.moveTo(float(lx), float(ly))
                q.quadTo(float(lx + s * ln * .42), float(ly - ln * .30), float(lx + s * ln * .62), float(ly - ln * .95))
                q.quadTo(float(lx + s * ln * .12), float(ly - ln * .55), float(lx), float(ly))
                cv.drawPath(q, self.paint(GREEN, a * .9))
            if flower:
                b = ease((k - .65) / .35)
                self.orb(cv, x + bend, y - hh, 5.5 * b + .1, a * b, BLOOM, 2.6)
