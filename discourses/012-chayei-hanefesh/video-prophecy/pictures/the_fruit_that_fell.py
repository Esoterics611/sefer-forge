"""Guide 2.36.2: "נובלת נבואה חלום ... הנובלת הוא הפרי בעצמו אלא שנפל קודם שלמותו וקודם שיתבשל". Two fruits of one branch: one falls small and green; the other stays, and is whole, and full of light."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa: E402,F403

GREEN, RIPE, BARK = (128, 146, 92), (236, 142, 66), (196, 178, 142)


class Picture(Base):
    def setup(self):
        at = self.at
        self.dream, self.same = at("A dream is"), at("is the fruit itself")
        self.fall, self.whole_, self.ripe = at("it fell") - .1, at("it was whole") - .2, at("it was ripe") - .2
        self.g = soft(1230, 450, 520, 420)

    def limb(self, cv, pts, w0, w1, al):
        n = 60
        p = np.array(pts, float)
        prev = None
        for i in range(n + 1):
            u = i / n
            q = ((1 - u) ** 3) * p[0] + 3 * u * (1 - u) ** 2 * p[1] + 3 * u * u * (1 - u) * p[2] + u ** 3 * p[3]
            if prev is not None:
                cv.drawLine(*map(float, prev), *map(float, q), self.paint(BARK, al, 0, w0 + (w1 - w0) * u))
            prev = q

    def leaf(self, cv, x, y, r, deg, al):
        path = self.sk.Path()
        path.moveTo(0, 0)
        path.quadTo(r * .5, -r * .42, r, 0)
        path.quadTo(r * .5, r * .42, 0, 0)
        cv.save()
        cv.translate(float(x), float(y))
        cv.rotate(float(deg))
        cv.drawPath(path, self.paint((112, 128, 82), al))
        cv.restore()

    def fruit(self, cv, x, y, r, col, al, lit=0.0):
        sk = self.sk
        if lit:
            cv.drawCircle(float(x), float(y), float(r * 1.9), self.paint(col, al * .38 * lit, r * .7))
        hi, lo = mix(col, WHITE, .45 + .35 * lit), mix(col, (30, 18, 12), .62)
        c = [sk.Color(*[int(v) for v in q], int(255 * al)) for q in (hi, col, lo)]
        p = sk.Paint(AntiAlias=True, Shader=sk.GradientShader.MakeRadial((float(x - r * .32), float(y - r * .36)), float(r * 1.45), c, [0, .45, 1]))
        cv.drawCircle(float(x), float(y), float(r), p)

    def draw(self, cv, t):
        a = self.whole(t, 1.4)
        ripe = ease((t - self.fall - .3) / max(1.5, self.ripe - self.fall + .6))
        self.light(self.g[:, :, None] * WARM * a * (.35 + 1.2 * ripe), t)
        sway = 4 * np.sin(t * .8)
        cv.saveLayerAlpha(None, int(255 * a))                 # faded as one thing, so that no part shows through another
        a = 1.0
        self.limb(cv, [(140, 150), (560, 90), (980, 190), (1720, 120)], 26, 7, a)
        self.limb(cv, [(560, 122), (640, 170), (680, 190), (700 + sway * .4, 262)], 10, 5, a)
        self.limb(cv, [(1130, 146), (1190, 190), (1225, 200), (1230 + sway * .4, 262)], 11, 6, a)
        for x, y, r, d in ((470, 128, 120, 38), (610, 140, 105, -40), (860, 150, 125, 32), (1030, 152, 110, -36), (1330, 146, 125, 28), (1500, 136, 105, -30), (1660, 126, 96, 24)):
            self.leaf(cv, x, y, r, d + sway * .5, a * .9)
        # one that falls: slowly loosed, then down, and it lies there
        f = max(0.0, t - self.fall)
        y = 305 + min(480, 520 * f * f)
        hit = f - (480 / 520) ** .5
        if hit > 0:
            y = 785 - 34 * abs(np.sin(hit * 7.5)) * np.exp(-hit * 3.2)
        dull = ease((hit - .2) / 2.0) if hit > 0 else 0
        hold = .5 * ease((t - self.dream) / 1.0) * (1 - ease(f / .8))
        if y > 700:
            cv.drawOval(self.sk.Rect.MakeXYWH(640, 822, 120, 15), self.paint((8, 7, 6), a * .8 * ease((y - 700) / 85), 7))
        self.fruit(cv, 700 + (sway * .4 if f <= 0 else 0), y, 43, mix(GREEN, (92, 84, 62), dull), a, hold)
        r = 43 + 78 * ripe
        self.fruit(cv, 1230 + sway * .4, 262 + r, r, mix(GREEN, RIPE, ripe), a, max(hold, ripe))
        cv.restore()
