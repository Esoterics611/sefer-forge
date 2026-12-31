"""חיי הנפש 29.2: "אוהבים בגימטריא נבואה ר"ל אוהבים נבואה אהובים". Lovers, 64; prophecy, 64. And one letter of אוהבים steps over the one beside it: אהובים, beloved."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

S = 250
VAL = dict(zip("אבהוינם", (1, 2, 5, 6, 10, 50, 40)))
assert sum(VAL[c] for c in "אוהבים") == sum(VAL[c] for c in "נבואה") == 64


class Picture(Base):
    def setup(self):
        at = self.at
        self.come, self.num, self.pro = at("the word lovers") - .4, at("lovers", end=True) + .1, at("the word prophecy") - .1
        self.away, self.step, self.end = at("That is to say"), at("are beloved") - .5, at("are beloved", end=True) + .5
        self.a, self.b = self.row("אוהבים", W / 2, S), self.row("אהובים", W / 2, S)
        self.p = self.row("נבואה", W / 2, S)
        self.g = soft(W / 2, 430, 760, 360)

    def sum(self, cv, word, xs, y, al, t0, t):
        """The number of each letter under it, one after another, and the whole beside them."""
        for i, (c, x) in enumerate(zip(word, xs)):
            self.en(cv, str(VAL[c]), x, y, 44, al * ease((t - t0 - i * .10) / .3) * .75)

    def draw(self, cv, t):
        a = self.whole(t)
        up = ease((t - self.num) / .9) * (1 - ease((t - self.away) / 1.0))
        k = ease((t - self.step) / (self.end - self.step))
        self.light(self.g[:, :, None] * WARM * a * (.6 + .7 * k), t)
        y = 500 - 170 * up
        on = a * ease((t - self.come) / .8)
        for i, c in enumerate("אוהבים"):
            j = {1: 2, 2: 1}.get(i, i)
            x = self.a[i] + (self.b[j] - self.a[i]) * k
            dy = -np.sin(np.pi * k) * 190 if i == 1 else 0
            self.ch(cv, c, x, y + dy, S, on, mix(GOLD, WHITE, .7 * np.sin(np.pi * k) if i == 1 else .35 * k))
        self.sum(cv, "אוהבים", self.a, y + 70, a * up, self.num, t)
        q = a * ease((t - self.pro) / .6) * (1 - ease((t - self.away) / .7))
        for c, x in zip("נבואה", self.p):
            self.ch(cv, c, x, 690, S, q)
        self.sum(cv, "נבואה", self.p, 760, q, self.pro, t)
        for yy, w, al in ((y - 45, "64", a * up * ease((t - self.num - .7) / .4)), (645, "64", q * ease((t - self.pro - .6) / .4))):
            self.en(cv, w, 420, yy, 92, al, GOLD)
        self.en(cv, "lovers", W / 2, 640, 62, on * (1 - ease((t - self.num) / .5) + ease((t - self.away - .4) / .5)) * (1 - ease(k / .4)))
        self.en(cv, "beloved", W / 2, 640, 62, a * ease((k - .6) / .4))
