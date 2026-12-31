"""חיי הנפש 29.5: "שם צבאו"ת מורה על סוד צרוף בן ארבעים ושתיים תיבות" (the book's figure n29_tzvaot): each of the five letters is the head of a word, and the five words close again into the one."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

NAME = "צבאות"
WORDS = ["צרוף", "בן", "ארבעים", "ושתיים", "תיבות"]
ENG = ["a joining", "of", "forty", "and two", "words"]
assert "".join(w[0] for w in WORDS) == NAME


class Picture(Base):
    def setup(self):
        at = self.at
        self.open = at("the secret of") - .2
        self.when = [at(e) - .1 for e in ("a joining of", "of forty", "forty and", "and two words", "words", )]
        self.when[0], self.when[4] = at("a joining of"), at("words") - .1
        self.when[1:4] = [self.when[0] + (self.when[4] - self.when[0]) * k for k in (.35, .5, .75)]
        self.shut = self.length - 3.0
        self.a = self.row(NAME, W / 2, 300)
        self.b = [W / 2 + 330 * (2 - i) for i in range(5)]
        self.g = soft(W / 2, 450, 860, 360)

    def last(self, s):
        n = 1
        while True:
            try:
                self.at(s, n + 1)
                n += 1
            except ValueError:
                return n

    def draw(self, cv, t):
        a = self.whole(t, 1.1)
        k = ease((t - self.open) / 1.3) * (1 - ease((t - self.shut) / 1.4))
        self.light(self.g[:, :, None] * WARM * a * (.6 + .6 * k), t)
        for i, c in enumerate(NAME):
            x = self.a[i] + (self.b[i] - self.a[i]) * k
            y, s = 540 + (330 - 540) * k, 300 + (190 - 300) * k
            on = ease((t - self.when[i]) / .4) * k
            self.ch(cv, c, x, y, s, a, mix(GOLD, WHITE, .5 * on))
            cv.drawLine(float(x), 385, float(x), float(385 + 95 * on), self.paint(ASH, a * on, 0, 3))
            xs = self.row(WORDS[i], x, 96)
            for j, (q, xx) in enumerate(zip(WORDS[i], xs)):
                self.ch(cv, q, xx, 590 - 40 * (1 - on), 96, a * on, WHITE if j == 0 else GOLD, .3)
            self.en(cv, ENG[i], x, 680, 52, a * on)
