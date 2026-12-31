"""חיי הנפש 1.16: one says of God איננו, "He is not"; and he passes away, "and look: he is not", איננו. One word. It goes out from a small flame, turns round, comes back, and the flame is out.
The flame is the man, alive today. The word leaves it on "He is not", stands by it while he lives, turns on "passes away", and is upon him on "he is not"."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from lib import GOLD, GROUND, W, ease, lay, noise  # noqa: E402

FX, FY = 960, 560                                    # the foot of the flame


class Picture:
    def __init__(self, film, said, length):
        self.film, self.length = film, length
        at = said.at
        self.out = at("He is not")
        self.stand = at("He is not", end=True) + 1.6
        self.fall = at("bury him")
        self.gone, self.fire = at("leaves him"), at("a spirit of fire")
        self.turn = at("passes away") - .1
        self.back = at("look") + .1
        self.hit = at("he is not", 2, end=True) - .12
        self.word = at("The word he said")
        self.field = noise(720, 512, 5, 3, 4, 1, .5) - .5
        self.fine = noise(720, 512, 13, 4, 3, 1, .5) - .5
        y, x = np.mgrid[0:880, 0:W].astype(np.float32)
        fade = ease((880 - y) / 330)
        self.far = np.exp(-np.hypot((x - FX) / 640, (y - FY + 90) / 430) ** 1.5) * fade
        self.near = np.exp(-np.hypot((x - FX) / 150, (y - FY + 95) / 170) ** 1.6) * fade
        sk = film.skia
        self.face = sk.Typeface.MakeFromFile(str(Path(__file__).resolve().parents[4] / "templates/fonts/FrankRuhlLibre-Regular.ttf"))

    def flame(self, t, size, lean):
        """A flame by itself, drawn from its shape and the wind in it: its foot at the middle of the lowest row."""
        h, w = 430, 420
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        u = (h - y) / 340                                                      # 0 at the foot, 1 at the top
        fold = lambda k: np.abs(k.astype(int) % 1438 - 719)                # the wind goes on without a seam        # noqa: E731
        blow = self.field[fold(y + t * 235), x.astype(int)] * 74 * u ** 1.15 + self.fine[fold(y + t * 330), (x + 60).astype(int)] * 26 * u
        cx = w / 2 + lean * 90 * u ** 1.6
        d = np.abs(x - cx + blow)
        tall = size * (1 + .05 * np.sin(t * 7.1) + .03 * np.sin(t * 12.7))
        k = np.clip(u / max(tall, .02), 0, 1)
        half = 34 * size ** .5 * np.clip(np.sin(np.pi * np.clip(k, 0, 1) ** .50), 0, 1) ** .85
        body = np.clip((half - d) / (4 + 13 * k), 0, 1) * (k < 1)
        core = np.clip((half * .52 - d) / (6 + 12 * k), 0, 1) * np.clip(1.15 - k * 1.25, 0, 1)
        rgb = body[:, :, None] * np.array([48, 138, 236], np.float32) + core[:, :, None] * np.array([120, 88, 18], np.float32)
        rgb *= (1 - .55 * np.exp(-(k / .10) ** 2))[:, :, None]
        return rgb

    def draw(self, canvas, t):
        sk = self.film.skia
        alive = ease(t / 1.4)
        size = .60 + .05 * np.sin(t * 1.3)
        size -= .10 * ease((t - self.fall) / .8) * (1 - ease((t - self.fire) / .4))
        size -= .22 * ease((t - self.gone) / .6) * (1 - ease((t - self.fire) / .35))
        size += .36 * ease((t - self.fire) / .5) * (1 - ease((t - self.turn) / 1.4))
        size *= 1 - ease((t - self.hit + .10) / .34)
        size *= alive
        lean = .25 * np.sin(t * .9) - .55 * ease((t - self.back) / max(.3, self.hit - self.back)) * (t < self.hit + .4)
        end = ease((self.length - t) / 1.4)
        lit = max(0.0, float(size)) / .6
        if lit > .01:                                                      # its light on the dark round it
            g = (self.far * 24 + self.near * 34) * lit * alive * end
            base = GROUND + g[:, :, None] * np.array([.28, .60, 1.0], np.float32)
            f = self.flame(t, float(size), float(lean)) * end
            y0, x0 = FY - f.shape[0], FX - f.shape[1] // 2
            base[y0:y0 + f.shape[0], x0:x0 + f.shape[1]] += f
            lay(self.film, base, 0, int(t * 30))
        since = t - self.hit
        if since > 0:                                                      # a thread of smoke
            a = np.exp(-since / 1.5) * ease(since / .3) * 90
            path = sk.Path()
            for i in range(60):
                k = i / 59
                yy = FY - 40 - k * (120 + 95 * since)
                xx = FX + 17 * np.sin(k * 5 + since * 1.8) * k + 7 * np.sin(k * 11 - since * 2.6) * k
                path.moveTo(xx, yy) if i == 0 else path.lineTo(xx, yy)
            canvas.drawPath(path, sk.Paint(AntiAlias=True, Style=sk.Paint.kStroke_Style, StrokeWidth=5, Color=sk.Color(200, 190, 175, int(a * end)),
                                           MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 4)))
        # the word: from the flame, up and to the left (as Hebrew goes), where it stands; then it turns and comes
        if t < self.out:
            return
        go = ease((t - self.out) / (self.stand - self.out))
        sx, sy = FX - 430, 330
        x, y = FX + (sx - FX) * go, FY - 150 + (sy - FY + 150) * go
        y += 9 * np.sin(t * .8) * go
        big = 40 + 130 * go
        face = 1.0
        if t > self.turn:
            spin = ease((t - self.turn) / max(.5, self.back - self.turn))
            face = np.cos(np.pi * 2 * spin)
            come = ease((t - self.back) / max(.3, self.hit - self.back)) ** 1.4
            x, y, big = x + (FX - x) * come, y + (FY - 150 - y) * come, big + 60 * come
        rest = ease((t - self.word + .3) / 1.6)
        y -= 70 * rest * (t > self.hit)
        big += 45 * rest * (t > self.hit)
        a = ease((t - self.out) / .7) * end
        font = sk.Font(self.face, float(big))
        text = "\u05d5\u05e0\u05e0\u05d9\u05d0"                            # איננו, its letters laid from left to right
        w = font.measureText(text)
        canvas.save()
        canvas.translate(float(x), float(y))
        canvas.scale(float(face) if abs(face) > .02 else .02, 1)
        c = GOLD if t < self.hit else tuple(int(GOLD[i] + (214 - GOLD[i]) * .35) for i in range(3))
        canvas.drawString(text, -w / 2, big * .33, font, sk.Paint(AntiAlias=True, Color=sk.Color(*c, int(70 * a)), MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 14)))
        canvas.drawString(text, -w / 2, big * .33, font, sk.Paint(AntiAlias=True, Color=sk.Color(*c, int(255 * a * (.55 + .45 * abs(face))))))
        canvas.restore()
