"""חיי הנפש 1.17: "a fruit in act, and a root in potential". One fruit; it opens, and in it stands a whole tree of thirty-six fruits; the eye goes in to one of them, and it opens, and in it is the tree.
It does not end: the picture inside is the picture itself, made small, and the way in is the same way again."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from lib import GROUND, H, W, ease, lay  # noqa: E402

INSIDE = 1.46                                          # the height of the tree in a fruit whose half-width is one


class Picture:
    def __init__(self, film, said, length):
        self.film, self.length = film, length
        at = said.at
        self.open = at("The tree that can")
        self.enter = at("is not yet") - .3
        self.grow()
        sk = film.skia
        self.sk = sk
        self.eye = min(self.fruit, key=lambda f: abs(f[0] - .06) + abs(f[1] + .70))        # the one the eye goes in to
        x, y, r = self.eye
        s = self.s = r * INSIDE                          # the tree in it: smaller by this
        self.to = (x, y + r * .70)                       # and its foot stands here
        self.mid = (self.to[0] / (1 - s), self.to[1] / (1 - s))                              # the one point that stays where it is, all the way in
        y0, x0 = np.mgrid[0:880, 0:W].astype(np.float32)
        self.glow = np.exp(-np.hypot((x0 - W / 2) / 640, (y0 - 440) / 400) ** 1.7) * ease((880 - y0) / 260)

    def grow(self):
        """The tree, its foot at (0, 0), its height one: limbs by their thickness, thirty-six fruits, leaves."""
        r = np.random.default_rng(36)
        self.limbs, tips = [], []

        def limb(x, y, way, long, wide, deep):
            bend = r.normal(0, .10)
            x1, y1 = x + np.sin(way) * long, y - np.cos(way) * long
            cx, cy = x + np.sin(way + bend * 2) * long * .5, y - np.cos(way + bend * 2) * long * .5
            self.limbs.append((x, y, cx, cy, x1, y1, wide))
            if deep == 0:
                tips.append((x1, y1, way))
                return
            for side in ((-1, 1) if deep > 1 or r.random() < .9 else (-1, 0, 1)):
                limb(x1, y1, way + side * r.uniform(.30, .52) + r.normal(0, .05), long * r.uniform(.70, .84), wide * .66, deep - 1)
        limb(0, 0, 0, .245, .034, 6)
        top = -min(t[1] for t in tips)
        k = 1 / top
        self.limbs = [tuple(v * k for v in l[:6]) + (l[6] * k,) for l in self.limbs]
        tips = [(x * k, y * k, w) for x, y, w in tips]
        self.leaves = [(x + r.normal(0, .012), y + r.normal(0, .012), w + r.normal(0, .7)) for x, y, w in tips for _ in range(5)]
        # they hang all through the crown, from the twigs at its edge and from those inside it
        inner = [(l[4], l[5], 0.0) for l in self.limbs if .004 < l[6] < .013]
        picked, tries = [], sorted(tips + inner, key=lambda q: r.random())
        room = .150
        while len(picked) < 36:                          # thirty-six, and none on top of another
            for x, y, w in tries:
                if len(picked) < 36 and all(np.hypot(x - q[0], y + .032 - q[1]) > room for q in picked):
                    picked.append((x, y + .032, .030))
            room *= .96
        self.fruit = picked

    def ball(self, canvas, x, y, r, opened, a):
        """One fruit: whole and shut when it is small; as it opens only its skin is left."""
        sk = self.sk
        if r < .7:
            return
        shut = 1 - opened
        skin = sk.GradientShader.MakeRadial((x - r * .32, y - r * .36), r * 1.35, [sk.Color(250, 206, 130, int(255 * a)), sk.Color(214, 118, 62, int(255 * a)), sk.Color(116, 44, 34, int(255 * a))], [0, .5, 1])
        if shut > .01:
            canvas.drawCircle(x, y, r, sk.Paint(AntiAlias=True, Shader=skin, Alphaf=float(shut)))
        if opened > .01:
            rim = sk.GradientShader.MakeRadial((x, y), r, [sk.Color(214, 118, 62, 0), sk.Color(222, 130, 70, int(30 * a * opened)), sk.Color(240, 168, 96, int(150 * a * opened))], [.55, .88, 1])
            canvas.drawCircle(x, y, r, sk.Paint(AntiAlias=True, Color=sk.Color(40, 31, 24, int(225 * a * opened))))
            canvas.drawCircle(x, y, r, sk.Paint(AntiAlias=True, Shader=rim))
            canvas.drawCircle(x, y, r, sk.Paint(AntiAlias=True, Style=sk.Paint.kStroke_Style, StrokeWidth=max(1.0, min(5.0, r * .012)), Color=sk.Color(246, 190, 118, int(190 * a * opened))))
        w = max(1.0, r * .07)                             # its stalk and its crown
        if shut > .01 or r < 900:
            p = sk.Paint(AntiAlias=True, Style=sk.Paint.kStroke_Style, StrokeWidth=float(w), StrokeCap=sk.Paint.kRound_Cap, Color=sk.Color(196, 172, 120, int(235 * a)))
            canvas.drawLine(x, y - r, x + r * .10, y - r * 1.26, p)

    def tree(self, canvas, x, y, z, a, deep):
        """The tree with its foot at (x, y), z tall, and in each fruit that is large enough to be looked into, the tree again."""
        sk = self.sk
        # the fruit the eye goes in to: as it opens, all that is round it gives way
        ex, ey, er = self.eye
        R0 = er * z
        away = a * (1 - float(ease((R0 - 150) / 330)) * .93) if deep else a
        if a < .01 or z < 6 or x - z > W + 60 or x + z < -60 or y - z * 1.1 > 960 or y < -60:
            return
        for x0, y0, cx, cy, x1, y1, w in self.limbs:
            px = w * z
            if px < .12:
                continue
            X0, X1 = x + x0 * z, x + x1 * z
            if max(X0, X1) < -80 or min(X0, X1) > W + 80 or max(y + y0 * z, y + y1 * z) < -80 or min(y + y0 * z, y + y1 * z) > 1000:
                continue
            path = sk.Path()
            path.moveTo(X0, y + y0 * z)
            path.quadTo(x + cx * z, y + cy * z, X1, y + y1 * z)
            canvas.drawPath(path, sk.Paint(AntiAlias=True, Style=sk.Paint.kStroke_Style, StrokeWidth=max(.8, px), StrokeCap=sk.Paint.kRound_Cap,
                                           Color=sk.Color(226, 206, 160, int(235 * away * min(1, .35 + px / 2.2)))))
        if z > 200:
            for lx, ly, w in self.leaves:
                X, Yy, q = x + lx * z, y + ly * z, z * .017
                if -30 < X < W + 30 and -30 < Yy < 960 and .8 < q < 46:
                    canvas.save()
                    canvas.translate(X, Yy)
                    canvas.rotate(np.degrees(w))
                    canvas.drawOval(sk.Rect.MakeLTRB(-q * .36, -q, q * .36, q * .6), sk.Paint(AntiAlias=True, Color=sk.Color(150, 162, 112, int(135 * away * max(0.0, 1 - q / 46)))))
                    canvas.restore()
        for fx, fy, fr in self.fruit:
            X, Yy, R = x + fx * z, y + fy * z, fr * z
            if X + R < 0 or X - R > W or Yy + R < 0 or Yy - R > 980:
                continue
            chosen = (fx, fy, fr) == self.eye
            seen = float(ease((R - 60) / 150)) if deep and chosen else 0.0
            self.ball(canvas, X, Yy, R, seen, a if chosen else away)
            if seen > .02:
                self.tree(canvas, X, Yy + R * .70, R * INSIDE, a * seen, deep - 1)

    def draw(self, canvas, t):
        a = ease(t / 1.2) * ease((self.length - t) / 1.5)
        lay(self.film, GROUND + self.glow[:, :, None] * a * np.array([10, 22, 36], np.float32), 0, int(t * 30))
        go = max(0.0, t - self.enter)
        run = self.length - self.enter
        speed = 2.55 / (run - 2.0)                         # how many times over the way in is gone, to the end
        deep = speed * (go - 2.0 * (1 - np.exp(-go / 2.0)))
        first = 300.0                                       # the half-width of the first fruit
        z = first * INSIDE * (1 / self.s) ** deep
        look = ease(deep / .55)                             # at first the fruit stands in the middle; then the point that does not move does
        cx = W / 2 - (self.mid[0] * z) * look
        cy = (430 + first * .70) * (1 - look) + (440 - self.mid[1] * z) * look
        canvas.save()
        canvas.clipRect(self.sk.Rect.MakeWH(W, 880))
        R = z / INSIDE
        seen = float(ease((t - self.open) / 2.4))
        self.ball(canvas, cx, cy - R * .70, R, seen, a)
        self.tree(canvas, cx, cy, z, a * seen, 3)
        canvas.restore()
        if deep > .2:                                        # what the eye passes goes softly into the dark above the words
            sk = self.sk
            canvas.drawRect(sk.Rect.MakeLTRB(0, 700, W, H - 200), sk.Paint(Shader=sk.GradientShader.MakeLinear([(0, 700), (0, 878)], [sk.Color(26, 23, 20, 0), sk.Color(26, 23, 20, 255)])))
