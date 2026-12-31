"""חיי הנפש 29.6: "השם היוצא בנקודו שהוא השרש ירא האש ודע האל" (the book's figure n29_shem): the four letters of the Name are the heads of four words. And "ירד ויעל באש": the fire comes down, and goes up."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

NAME, WORDS, ENG = "יהוה", ["ירא", "האש", "ודע", "האל"], ["Fear", "the fire", "and know", "God"]
assert "".join(w[0] for w in WORDS) == NAME


class Picture(Base):
    def setup(self):
        at = self.at
        self.open = at("Fear the fire") - 1.2
        self.when = [at("Fear the fire"), at("the fire"), at("and know God"), at("God", 1)]
        self.when[3] = at("and know God", end=True) - .45
        self.burn, self.down, self.up = at("consuming fire"), at("came down", 2) if self.two() else at("came down"), at("went up")
        self.first = at("came down")
        self.a = self.row(NAME, W / 2, 320, gap=10)
        self.b = [W / 2 + 400 * (1.5 - i) for i in range(4)]
        self.n1, self.n2 = noise(1760, W, 15, 5, 3, .30, .42), noise(1760, W, 34, 6, 3, .34, .42)

    def two(self):
        try:
            self.at("came down", 2)
            return True
        except ValueError:
            return False

    def flames(self, t, tall):
        """Fire along the foot of the picture, `tall` rows high at the most."""
        y = np.arange(880)
        r = lambda v: np.abs((y + int(t * v)) % 3518 - 1759)                   # noqa: E731
        n = self.n1[r(250)] * .62 + self.n2[r(410)] * .38
        u = np.clip((880 - y) / max(1.0, tall), 0, 3)[:, None]
        f = ease((n - .16 - .52 * u ** .8) * 2.6) * FADE ** .35
        return np.stack([f ** 4 * 95, f ** 2.1 * 165, f ** 1.1 * 215], -1)

    def draw(self, cv, t):
        a = self.whole(t, 1.2, 1.5)
        k = ease((t - self.open) / 1.2)
        tall = 90 + 160 * ease((t - self.when[1]) / 1.2) + 190 * ease((t - self.burn + .2) / 1.5)
        rise = ease((t - self.up) / .9)
        tall += 420 * rise * np.exp(-max(0, t - self.up - 1.2) / 1.6)
        img = self.flames(t, tall) * a * ease((t - self.when[0]) / 1.2)
        for s in {self.first, self.down}:                              # it comes down
            q = (t - s) / 1.5
            if 0 < q < 2.2:
                y0 = -200 + 1000 * ease(q)
                img += (np.exp(-((_yx_(0) - y0) / 170) ** 2) * np.exp(-((_yx_(1) - W / 2) / 420) ** 2) * FADE ** .5 * ease((2.2 - q) / .9))[:, :, None] * np.array([34, 90, 170], np.float32) * a
        self.light(img, t)
        for i, c in enumerate(NAME):
            x = self.a[i] + (self.b[i] - self.a[i]) * k
            y, s = 520 + (270 - 520) * k, 320 + (200 - 320) * k
            on = ease((t - self.when[i]) / .35)
            self.ch(cv, c, x, y, s, a, mix(GOLD, WHITE, .5 * on), .4)
            cv.drawLine(float(x), 318, float(x), float(318 + 70 * on), self.paint(IVORY, a * on * .6, 0, 3))
            for j, (q, xx) in enumerate(zip(WORDS[i], self.row(WORDS[i], x, 124))):
                self.ch(cv, q, xx, 500, 124, a * on, WHITE if j == 0 else GOLD, .4)
            self.en(cv, ENG[i], x, 585, 56, a * on)


def _yx_(i):
    import lib
    return lib._yx[i]
