"""ספר יצירה, in חיי הנפש 29.7: "אין בטובה למעלה מענג ... אין ברע למטה מנגע". ענג, delight, stands high; its first letter goes to the end, and the word goes down, and is נגע, plague."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

S, HI, LO = 250, 330, 720
assert "ענג"[1:] + "ע" == "נגע"


class Picture(Base):
    def setup(self):
        at = self.at
        self.come, self.go, self.end = at("higher than delight") - .6, at("you do not go down") - .1, at("lower than plague", end=True)
        self.same = at("the same three")
        self.one = at("One of them") if self.ok("One of them") else self.same + 1.5
        self.a = self.b = self.row("ענג", W / 2, S, gap=30)
        self.b = self.row("נגע", W / 2, S, gap=30)
        self.gh, self.gl = soft(W / 2, HI - 80, 620, 260), soft(W / 2, LO - 90, 520, 200)

    def ok(self, s):
        try:
            self.at(s)
            return True
        except ValueError:
            return False

    def draw(self, cv, t):
        a = self.whole(t, 1.0)
        k = ease((t - self.go) / max(1.6, self.end - self.go))
        s = ease((t - self.same) / 1.0)                      # both at once, to be seen together
        self.light(self.gh[:, :, None] * WARM * a * 1.7 * (1 - k + s * .8 * k) + self.gl[:, :, None] * np.array([14, 6, 20], np.float32) * a * k, t)
        dim = (112, 92, 104)
        if s > 0:
            for i, c in enumerate("ענג"):
                self.ch(cv, c, self.a[i], HI, S, a * s, mix(GOLD, WHITE, .5 * (i == 0)))
        for i, c in enumerate("ענג"):
            j = (i - 1) % 3
            x = self.a[i] + (self.b[j] - self.a[i]) * k
            y = HI + (LO - HI) * k + (-130 * np.sin(np.pi * k) if i == 0 else 0)
            col = mix(mix(GOLD, dim, k), WHITE, .55 * np.sin(np.pi * k) if i == 0 else 0)
            if i == 0 and s > 0:
                col = mix(col, WHITE, .5 * s)
            self.ch(cv, c, x, y, S, a, col, .3 * (1 - .6 * k))
        w = ease((t - self.one) / 1.6)
        if w > 0:                                             # the way of the one letter
            p = self.sk.Path()
            x0, y0, x1, y1 = self.a[0] + 88, HI - 70, self.b[2] - 6, LO - 190
            for i in range(61):
                u = i / 60 * w
                x = (1 - u) ** 2 * x0 + 2 * u * (1 - u) * (W / 2 + 60) + u * u * x1
                y = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * (HI + 200) + u * u * y1
                p.moveTo(float(x), float(y)) if i == 0 else p.lineTo(float(x), float(y))
            cv.drawPath(p, self.paint(GOLD, a * .6, 0, 4))
        self.en(cv, "delight", W / 2 - 520, HI - 60, 62, a * ease((t - self.come) / .7) * (1 - ease(k / .4) + s * ease(k / .4)))
        self.en(cv, "plague", W / 2 - 520, LO - 60, 62, a * ease((k - .7) / .3))
