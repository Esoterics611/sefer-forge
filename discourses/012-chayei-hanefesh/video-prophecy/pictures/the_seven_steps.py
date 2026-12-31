"""חיי הנפש 40.8 (the book's figure n40_madregot): desire, learning, speech, intellect, prophecy, finding favor, life eternal; each step lights as it is named, and a light goes up them, and at the end the lowest is seen to hold up all the rest."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

STEPS = ["desire", "learning", "speech", "intellect", "prophecy", "finding favor", "life eternal"]
X0, DX, Y0, DY = 150, 232, 770, 88


class Picture(Base):
    def setup(self):
        at = self.at
        self.when = [at("Desire brings") - .1] + [at("And " + s) if self.ok("And " + s) else None for s in ("learning", "speech", "intellect", "prophecy", "finding favor")]
        self.when = [w for w in self.when if w is not None]
        self.when = self.when[:1] + [w - .1 for w in self.when[1:]] + [at("to life eternal") + .1]
        # each is named first as what the one below it brings
        self.name = [self.when[0]] + [at(s) - .1 for s in ("learn", "to speech", "to intellect", "to prophecy", "to finding favor", "to life eternal")]
        self.all = at("the end of man")
        self.g = [soft(X0 + DX * (i + .5), Y0 - DY * i - 60, 260, 210) for i in range(7)]

    def ok(self, s):
        try:
            self.at(s)
            return True
        except ValueError:
            return False

    def draw(self, cv, t):
        a = self.whole(t, 1.3, 1.6)
        lit = [float(ease((t - w) / .7)) for w in self.name]
        hold = ease((t - self.all) / 1.5)
        self.light(sum(g * v * (.25 + .11 * i) for i, (g, v) in enumerate(zip(self.g, lit)))[:, :, None] * WARM * a * (1.4 + .5 * hold), t)
        for i in range(7):
            x, y = X0 + DX * i, Y0 - DY * i
            v = lit[i]
            deep = self.sk.Rect.MakeLTRB(float(x), float(y), float(x + DX), 848.0)
            sh = self.sk.GradientShader.MakeLinear([(x, y), (x, 848)], [self.sk.Color(*[int(q) for q in GOLD], int(255 * a * (.05 + .20 * v + .10 * hold))), self.sk.Color(*[int(q) for q in GOLD], int(255 * a * .22 * hold))])
            cv.drawRect(deep, self.sk.Paint(AntiAlias=True, Shader=sh))
            c = self.paint(mix(ASH, mix(GOLD, WHITE, .3), v), a * (.4 + .6 * v), 0, 5)
            cv.drawLine(x, y, x + DX, y, c)
            if i:
                cv.drawLine(x, y, x, y + DY, c)
            self.en(cv, STEPS[i], x + DX / 2, y + 48, 40, a * v)
        # the light that goes up
        k = 0.0
        for w in self.name[1:]:
            k += float(ease((t - w + .35) / .7))
        f = k - np.floor(k)
        x = X0 + DX * (k + .5)
        y = Y0 - DY * k - 34 - 62 * np.sin(np.pi * f)
        self.orb(cv, x, y, 12 + 1.6 * k, a * lit[0], GOLD, 2.6 + .25 * k)
