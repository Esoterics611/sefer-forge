"""חיי הנפש 29.2: "בלתי תבן בלתי תבונה". תבן, straw; two letters more, ו and ה, and it is תבונה, understanding. The slave has neither: both are gone at the end."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

Y, S = 520, 300


class Picture(Base):
    def setup(self):
        self.straw, self.und = self.at("without straw"), self.at("without understanding")
        self.more, self.to = self.at("two letters more"), self.at("into understanding", end=True)
        self.none = self.at("has neither")
        self.a, self.b = self.row("תבן", W / 2, S), self.row("תבונה", W / 2, S)
        self.g = soft(W / 2, Y - 100, 700, 320)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        k = ease((t - self.more) / max(.8, self.to - self.more - .3))
        off = ease((t - self.none) / 1.6)
        live = .55 + .45 * k
        self.light(self.g[:, :, None] * WARM * a * (.35 + .9 * k) * (1 - off), t)
        col = mix(ASH, GOLD, max(k, .35))
        for c, i, j in (("ת", 0, 0), ("ב", 1, 1)):
            self.ch(cv, c, self.a[i] + (self.b[j] - self.a[i]) * k, Y, S, a * live * (1 - .8 * off), col)
        x = self.a[2] + (self.b[3] - self.a[2]) * k
        s = ease((k - .35) / .3)
        self.ch(cv, "ן", x, Y, S, a * live * (1 - s) * (1 - .8 * off), col)
        self.ch(cv, "נ", x, Y, S, a * live * s * (1 - .8 * off), col)
        for c, j, d in (("ו", 2, 0), ("ה", 4, .18)):
            m = ease((k - d) / .8)
            self.ch(cv, c, self.b[j], Y - 330 * (1 - m), S, a * m * (1 - off), mix(WHITE, GOLD, k), .5)
        self.en(cv, "straw", W / 2, Y + 125, 60, a * (1 - ease(k / .4)) * ease((t - self.straw + .2) / .5))
        self.en(cv, "understanding", W / 2, Y + 125, 60, a * ease((k - .6) / .4) * (1 - off))
