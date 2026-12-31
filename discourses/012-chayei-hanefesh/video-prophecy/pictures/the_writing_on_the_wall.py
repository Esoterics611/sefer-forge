"""חיי הנפש 29.9 (the book's figure n29_ktav): מנא מנא תקל ופרסין is written on the wall, letter by letter; the last letter of מנא goes to the head and it is אמן; and all the letters (but the ו, which is "and") stand in another order: פס קר תלין אמן אמן."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

FIRST, THEN = "מנא מנא תקל ופרסין", "פס קר תלין אמן אמן"
PLAIN = str.maketrans("ךםןףץ", "כמנפצ")
assert sorted(FIRST.replace(" ", "").replace("ו", "", 1).translate(PLAIN)) == sorted(THEN.replace(" ", "").translate(PLAIN))
VAL = dict(zip("אבגדהוזחטיכלמנסעפצקרשת", (*range(1, 11), *range(20, 100, 10), *range(100, 500, 100))))
assert sum(VAL[c] for c in "פסקר") == sum(VAL[c] for c in "מת") == 440
S, Y = 168, 420


class Picture(Base):
    def setup(self):
        at = self.at
        self.w0, self.w1 = at("Mene mene tekel") - .5, at("upharsin", end=True) + .6
        self.mean = [at("God has counted") - .2, at("you have been weighed") - .2, at("your kingdom is broken") - .2]
        self.read = at("the Persians", end=True) + .6
        self.turn, self.t1 = at("The last letter of mene") - .1, at("the word is amen", end=True)
        self.move = at("And all the letters together") - .1
        self.piece, self.dead = at("A cold piece", 2) - .1, at("dead") - .1
        self.a, self.b = self.row(FIRST, W / 2, S, .8), self.row(THEN, W / 2, S, .8)
        mid = "אמן אמן"                                                       # the first turning, in its place
        self.m = {0: 1, 1: 2, 2: 0, 4: 5, 5: 6, 6: 4}
        assert "".join(sorted(mid)) and all((FIRST[i].translate(PLAIN) == mid[j].translate(PLAIN)) for i, j in self.m.items())
        # the two mene are the two amen; every other letter has one place to go
        self.go = {0: 12, 1: 13, 2: 11, 4: 16, 5: 17, 6: 15, 8: 6, 9: 3, 10: 7, 13: 0, 14: 4, 15: 1, 16: 8, 17: 9}
        assert all(FIRST[i].translate(PLAIN) == THEN[j].translate(PLAIN) for i, j in self.go.items()) and len(set(self.go.values())) == 14
        n = noise(880, W, 7, 11, 7, 1.5, .66)
        yy, xx = np.mgrid[0:880, 0:W].astype(np.float32)
        joints = np.minimum(np.abs((yy + 40) % 190 - 95), 95)
        row = ((yy + 40) // 190).astype(int)
        up = np.abs((xx + 170 * (row % 2) + 120) % 340 - 170)
        j = np.maximum(np.exp(-((95 - joints) / 3.5) ** 2), np.exp(-((170 - up) / 3.5) ** 2))
        lamp = np.exp(-np.hypot((xx - W / 2) / 1050, (yy - 400) / 430) ** 2)
        self.wall = ((n - n.min()) / np.ptp(n) * 46 + 8 - 16 * j) * lamp * FADE

    def draw(self, cv, t):
        a = self.whole(t, 1.6, 1.8)
        out = ease((t - self.dead - .3) / 2.4)                                # and the lamp of the king's hall goes down
        lamp = (1 + .05 * np.sin(t * 9.1) * np.sin(t * 3.3)) * (1 - .80 * out)
        self.light(self.wall[:, :, None] * np.array([.55, .78, 1.0], np.float32) * a * lamp, t)
        letters = [i for i, c in enumerate(FIRST) if c != " "]
        k1 = ease((t - self.turn) / max(1.4, self.t1 - self.turn))
        for n, i in enumerate(letters):
            born = self.w0 + (self.w1 - self.w0) * n / len(letters)
            on = ease((t - born) / .35)
            if on <= 0:
                continue
            c, x, y = FIRST[i], self.a[i], Y
            hot = np.exp(-max(0, t - born) / .7)
            for w, (lo, hi) in enumerate(((0, 6), (8, 10), (12, 17))):
                if lo <= i <= hi:
                    nxt = self.mean[w + 1] if w < 2 else self.read
                    hot = max(hot, float(ease((t - self.mean[w]) / .5) * (1 - ease((t - nxt) / .5))))
            col = mix(GOLD, WHITE, hot)
            if c == "ו" and i == 12:
                self.ch(cv, c, x, y, S, a * on * (1 - ease((t - self.move) / .8)), col)
                continue
            shape = c
            if i in self.m:
                x2 = self.a[self.m[i]]
                last = i in (2, 6)
                x = x + (x2 - x) * k1
                y -= (120 if last else 0) * np.sin(np.pi * k1)
                if k1 > .5 and self.m[i] in (2, 6):
                    shape = "ן"
                col = mix(col, WHITE, .5 * np.sin(np.pi * k1) if last else 0)
            j = self.go[i]
            m = ease((t - self.move - .05 * (n % 5)) / 2.6)
            if m > 0:
                x0 = x
                x = x0 + (self.b[j] - x0) * m
                y -= np.sin(np.pi * m) * (60 + .20 * abs(self.b[j] - x0)) * (1 if n % 2 else -1)
                if m > .5:
                    shape = THEN[j]
            piece = j < 5 and t > self.piece
            keep = 1 - ease((t - self.piece) / .8) * (0 if piece else .55)
            self.ch(cv, shape, x, y, S, a * on * keep, mix(col, WHITE, .5 * ease((t - self.piece) / .6) if piece else 0), .35)
        for w, (s, lo, hi) in enumerate((("counted", 0, 6), ("weighed", 8, 10), ("broken", 13, 17))):
            nxt = self.mean[w + 1] if w < 2 else self.read
            self.en(cv, s, (self.a[lo] + self.a[hi]) / 2, Y + 105, 56, a * ease((t - self.mean[w]) / .5) * (1 - ease((t - self.read) / .8)))
        q = ease((t - self.dead) / .6)
        px = (self.b[0] + self.b[4]) / 2
        self.en(cv, "440", px, Y + 100, 60, a * ease((t - self.piece - .5) / .6), GOLD)
        self.word(cv, "מת", px, Y + 290, S, a * q, WHITE, .4)
        self.en(cv, "440", px - 215, Y + 270, 60, a * q, GOLD)
        self.en(cv, "dead", px + 230, Y + 270, 60, a * q)
