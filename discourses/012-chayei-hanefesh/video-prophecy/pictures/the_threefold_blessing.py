"""Numbers 6:24-26, the blessing with which he closes (חיי הנפש 29.10): three words, five, and seven; each line stands as it is said, and is longer than the one over it."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

LINES = ["יברכך יהוה וישמרך", "יאר יהוה פניו אליך ויחנך", "ישא יהוה פניו אליך וישם לך שלום"]
assert [len(x.split()) for x in LINES] == [3, 5, 7]
Y, S = (250, 470, 690), 138


class Picture(Base):
    def setup(self):
        at = self.at
        self.span = [(at("The Lord bless you") - .1, at("and keep you", end=True)), (at("The Lord make") - .1, at("gracious to you", end=True)), (at("The Lord lift up") - .1, at("give you peace", end=True))]
        self.g = [soft(W / 2, y - 45, 420 + 260 * i, 130, 1.8) for i, y in enumerate(Y)]

    def draw(self, cv, t):
        a = self.whole(t, .8, 1.8)
        on = [float(ease((t - s) / 1.2)) for s, _ in self.span]
        self.light(sum(g * o for g, o in zip(self.g, on))[:, :, None] * WARM * a * 1.5, t)
        for (s, e), line, y in zip(self.span, LINES, Y):
            words, xs = line.split(), self.row(line, W / 2, S)
            for c, x in zip(line, xs):                          # there before it is said, as it was before it was heard
                self.ch(cv, c, x, y, S, a * .11 * (1 - ease((t - s) / (e - s))), GOLD, 0)
            i = 0
            for w, word in enumerate(words):
                k = ease((t - s - (e - s) * w / len(words)) / .7)
                hot = np.exp(-max(0, t - s - (e - s) * w / len(words) - .5) / 1.2)
                for c in word:
                    self.ch(cv, c, xs[i], y + 14 * (1 - k), S, a * k, mix(GOLD, WHITE, .6 * hot), .3)
                    i += 1
                i += 1
