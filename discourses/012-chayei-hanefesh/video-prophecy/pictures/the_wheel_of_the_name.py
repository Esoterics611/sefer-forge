"""חיי הנפש 29.5: "והסתכל בכל צרופיו, והניעהו וגלגלהו בגלגל חוזר חלילה פנים ואחור כמגלה". The Name in its twelve orders (the book's figure n29_galgal): they come out of the one, stand in a ring, each across from itself read backward, and the ring turns forward, and back."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

HALF = ["יהוה", "יההו", "יוהה", "היהו", "היוה", "ההיו"]
RING = HALF + [w[::-1] for w in HALF]
assert len(set(RING)) == 12 and all(sorted(w) == sorted("יהוה") for w in RING)
CX, CY, RX, RY = W / 2, 448, 730, 320


class Picture(Base):
    def setup(self):
        at = self.at
        self.out = at("all its joinings") - .3
        self.fwd, self.back = at("round and round") - .5, at("backward") - .1
        self.cross = at("Each stands") if self.has("Each stands") else None
        self.strong, self.fear = at("too strong"), at("roll away")
        self.home, self.tell = at("come back to it"), at("a word of wisdom") - .1
        self.g = soft(CX, CY, 820, 400)
        self.core = soft(CX, CY, 330, 210)
        # how far the ring has turned, in twelfths, at each moment: laid out once
        n = int(self.length * 30) + 60
        self.turn = np.cumsum([self.speed(i / 30) / 30 for i in range(n)])
        k = int(self.home * 30)                              # and on "come back" it comes round to where it began
        now = self.turn[min(k, n - 1)]
        goal = round(now / 12) * 12
        for i in range(k, n):
            self.turn[i] = now + (goal - now) * ease((i / 30 - self.home) / 2.4)

    def has(self, s):
        try:
            self.at(s)
            return True
        except ValueError:
            return False

    def speed(self, t):
        v = 1.15 * ease((t - self.fwd) / 1.0) * (1 - 2 * ease((t - self.back + .3) / .9))       # forward, then back
        if t > self.back + 2.6:
            v = -1.15 + 1.6 * ease((t - self.back - 2.6) / 1.4)
        if t > self.strong - 1.5:                             # too strong from so much motion
            v = .45 + 4.2 * ease((t - self.strong + 1.5) / 2.2) * (1 - ease((t - self.fear) / 1.4))
        return float(v)

    def draw(self, cv, t):
        a = self.whole(t, 1.2)
        i = min(len(self.turn) - 1, int(t * 30))
        s = float(self.turn[i])
        v = abs(self.speed(t)) if t < self.home else 0
        wild = ease((v - 1.5) / 2.5)
        w = ease((t - self.tell) / 1.6)
        self.light(self.g[:, :, None] * WARM * a * (.45 + .5 * wild) + self.core[:, :, None] * WARM * a * 2.4 * w, t)
        o = ease((t - self.out) / 1.6)
        ring = self.sk.Path()
        ring.addOval(self.sk.Rect.MakeLTRB(CX - RX, CY - RY - 26, CX + RX, CY + RY - 26))
        cv.drawPath(ring, self.paint(ASH, a * o * .35, 0, 2))
        for n, name in enumerate(RING):
            q = ease((t - self.out - n * .13) / 1.1)
            if q <= 0 and n:
                continue
            copies = 1 if v < 1.6 else 5
            for m in range(copies):
                th = np.radians(-90 + 30 * (n - s + (m * v / 30 * .8 / copies * (1 if s >= 0 else -1))))
                x, y = CX + RX * np.cos(th) * q, CY + 26 + RY * np.sin(th) * q
                top = max(0.0, float(-np.sin(th)))
                size = 240 + (122 - 240) * q if n == 0 else 50 + 72 * q
                al = (1.0 if n == 0 else float(q)) * (.62 + .38 * top) / copies * (1.5 if copies > 1 else 1) * (1 - .45 * w * (n != 0))
                col = mix(GOLD, WHITE, .55 * top * (1 - wild) + (.3 * w if n == 0 else 0))
                self.word(cv, name, x, y + size * .06, size, a * min(1, al), col, .25)
        # the Name itself in the middle again, when a word has come from it
        if w > 0:
            self.word(cv, "יהוה", CX, CY + 84, 260, a * w, mix(GOLD, WHITE, .35), .5)
        # and the two ways it turns
        for k0, k1, sgn in ((self.fwd, self.back - .2, 1), (self.back - .2, self.back + 2.6, -1)):
            al = a * ease((t - k0) / .4) * (1 - ease((t - k1) / .4)) * .8
            if al > 0:
                p = self.sk.Path()
                y = CY - 4
                p.moveTo(CX - 120 * sgn, y); p.lineTo(CX + 120 * sgn, y)  # noqa: E702
                p.moveTo(CX + 92 * sgn, y - 20); p.lineTo(CX + 120 * sgn, y); p.lineTo(CX + 92 * sgn, y + 20)  # noqa: E702
                cv.drawPath(p, self.paint(IVORY, al, 0, 4))
