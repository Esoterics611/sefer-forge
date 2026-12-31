"""חיי הנפש 29.4: "וחוקקהו בלבך חקיקה אשר אין לה מחיקה". The Name is cut into the dark, letter by letter; dust is driven over it, and it stands, and light rises in what was cut."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

NAME, Y, S = "יהוה", 600, 440


class Picture(Base):
    def setup(self):
        at = self.at
        self.cut, self.end = at("to know the honored"), at("no erasing") - .1
        self.wind, self.lit = at("no erasing"), at("are not erased") - .1
        self.xs = self.row(NAME, W / 2, S, gap=14)
        n = noise(880, W, 30, 21, 6, 1, .72)
        self.stone = (n - n.mean()) * FADE
        r = np.random.default_rng(3)
        self.d = np.stack([r.uniform(0, 1, 2600), r.uniform(90, 830, 2600), r.uniform(.6, 1.6, 2600), r.uniform(.8, 2.2, 2600), r.uniform(0, 6.3, 2600)], 1)
        self.g = soft(W / 2, 460, 800, 330)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        lit = ease((t - self.lit) / 1.8)
        self.light((self.stone * 74 * a * (1 - .4 * lit))[:, :, None] * np.array([.8, .9, 1], np.float32) + self.g[:, :, None] * WARM * a * (.25 + 1.5 * lit), t)
        k = (t - self.cut) / max(1.5, self.end - self.cut)                 # from right to left, the edge of the cut runs on
        x0, x1 = self.xs[0] + 190, self.xs[-1] - 190
        edge = x0 + (x1 - x0) * float(np.clip(k, 0, 1))
        if k > 0:
            cv.save()
            cv.clipRect(self.sk.Rect.MakeLTRB(edge, 0, W, 880), True)
            for c, x in zip(NAME, self.xs):
                f = self.font(S)
                xx = x - f.measureText(c) / 2
                cv.drawString(c, xx + 4, Y + 5, f, self.paint((150, 138, 118), a * .55))       # the lower edge catches light
                cv.drawString(c, xx - 3, Y - 4, f, self.paint((2, 2, 2), a * .9))              # the upper is in shadow
                cv.drawString(c, xx, Y, f, self.paint((9, 8, 7), a))
                if lit > 0:
                    cv.drawString(c, xx, Y, f, self.paint(FIRE, a * min(1, lit * 2) * .55, 26))
                    cv.drawString(c, xx, Y, f, self.paint(mix(FIRE, mix(GOLD, WHITE, .35), lit), a * min(1, lit * 2.4)))
            cv.restore()
            if k < 1:
                for i in range(14):
                    s = np.sin(i * 12.9 + int(t * 24) * 78.2) * 43758.5
                    s -= np.floor(s)
                    cv.drawCircle(float(edge + 24 * (s - .5)), float(290 + 330 * ((s * 7.3) % 1)), 2.5, self.paint(WHITE, a * .8))
        w = t - self.wind
        if 0 < w < 5.5:                                                      # the dust
            for u, y, v, r, p in self.d:
                x = (u * 1.6 - 1.6) * W + w * v * 900
                if -20 < x < W + 20:
                    cv.drawLine(float(x), float(y + 14 * np.sin(w * 2 + p)), float(x - 11 * v), float(y + 14 * np.sin(w * 2 + p) + 2), self.paint((178, 160, 128), a * .5 * ease(w / .4) * ease((5.5 - w) / 1.2), 0, r))
