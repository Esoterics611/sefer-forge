"""חיי הנפש 3.3: אדם, a man, stands over still water, and under him is one like him. A drop falls on the word "water"; the one below breaks; the letters above have not moved.
On "and yet it is in his likeness" it begins to come together again."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from lib import GOLD, GROUND, W, ease, lay, noise  # noqa: E402

LINE, DEEP, TALL = 452, 420, 880                       # where the water begins; how far down it is seen; the rows of the picture


class Picture:
    def __init__(self, film, said, length):
        self.film, self.length = film, length
        at = said.at
        self.drop = at("in the water") + .30             # it falls, and strikes on "water"
        self.hit = at("in the water", end=True) - .18
        self.worst = at("It is not he")
        self.heal = at("and yet it is")
        sk = film.skia
        face = sk.Typeface.MakeFromFile(str(Path(__file__).resolve().parents[4] / "templates/fonts/FrankRuhlLibre-Regular.ttf"))
        font = sk.Font(face, 372)
        s = sk.Surface(W, LINE + 40)
        c = s.getCanvas()
        c.clear(sk.ColorTRANSPARENT)
        text = "\u05dd\u05d3\u05d0"                      # אדם, its letters laid from left to right
        c.drawString(text, (W - font.measureText(text)) / 2, LINE - 5, font, sk.Paint(AntiAlias=True, Color=sk.ColorWHITE))
        self.man = s.makeImageSnapshot().toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)[:, :, 3].astype(np.float32) / 255
        halo = s.makeImageSnapshot()
        g = sk.Surface(W, TALL)
        g.getCanvas().clear(sk.ColorTRANSPARENT)
        g.getCanvas().drawImage(halo, 0, 0, sk.SamplingOptions(), sk.Paint(ImageFilter=sk.ImageFilters.Blur(58, 58)))
        self.halo = g.makeImageSnapshot().toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)[:, :, 3].astype(np.float32) / 255
        self.gold = np.array(GOLD[::-1], np.float32)
        y, x = np.mgrid[0:DEEP, 0:W].astype(np.float32)
        self.x, self.y = x, y
        self.low = np.pad(self.man[:LINE][::-1], ((0, 80), (0, 0)))         # the one below: turned over
        self.dx, self.dz = x - (W / 2 - 128), (y - 150) * 3.4                # from where the drop falls, on the water as it lies
        self.r = np.hypot(self.dx, self.dz) + 1e-3
        self.wind = [noise(DEEP, W, 9, 11 + i, 5, 5.5, .55) - .5 for i in range(3)]
        self.far = (1 - .72 * ease(y / 330)) * ease((DEEP - y) / 90)          # it is dimmer the deeper it goes

    def draw(self, canvas, t):
        sk = self.film.skia
        a = ease(t / 1.6) * ease((self.length - t) / 1.5)
        since = t - self.hit
        calm = .8 + .5 * np.sin(t * .7)
        # the water: a breath always, rings after the drop, and the breaking
        sx = calm * 1.0 * np.sin(self.y * .16 - t * 1.7) * (.3 + self.y / 260)
        sy = np.zeros_like(sx)
        shine = np.zeros_like(sx)
        if since > 0:
            front = 300 * since ** .86
            ring = np.exp(-((self.r - front * .62) / (150 + 55 * since)) ** 2) * np.exp(-since / 5.5)
            wave = np.sin(self.r * .062 - since * 8.4)
            slope = np.cos(self.r * .062 - since * 8.4)
            sx += 34 * ring * slope * self.dx / self.r
            sy += 22 * ring * slope * self.dz / self.r
            shine = np.clip(wave, 0, 1) ** 5 * ring * ease(since / .25)
            broke = ease(since / max(.6, self.worst - self.hit)) * (1 - .86 * ease((t - self.heal) / 4.2))
            k = t * .55
            w = self.wind[0] * np.cos(k) + self.wind[1] * np.sin(k) + self.wind[2] * np.sin(k * 1.7 + 1)
            tear = np.sin(self.y * .42 + 7 * self.wind[1] + t * 2.6)
            sx += broke * (150 * w + 34 * tear * (.35 + self.y / 200))
            sy += broke * (46 * w * np.sin(self.x * .013 + t))
        qx, qy = np.clip(self.x + sx, 0, W - 2), np.clip(self.y * 1.10 + sy, 0, self.low.shape[0] - 2)
        i, j = qx.astype(int), qy.astype(int)
        fx, fy = qx - i, qy - j
        L = self.low
        like = (L[j, i] * (1 - fx) + L[j, i + 1] * fx) * (1 - fy) + (L[j + 1, i] * (1 - fx) + L[j + 1, i + 1] * fx) * fy
        img = np.zeros((TALL, W, 3), np.float32)
        img += self.halo[:, :, None] * self.gold * .17
        img[LINE:LINE + DEEP] += (like * self.far * .56)[:, :, None] * self.gold * np.array([1.12, .98, .88], np.float32)
        img[LINE:LINE + DEEP] += (shine * self.far * 62)[:, :, None] * np.array([1.0, .95, .88], np.float32)
        x = self.x[0]
        edge = np.exp(-((x - W / 2) / 520) ** 2) * 44
        for q in range(-1, 2):
            img[LINE + q] += (edge * (1 - .45 * abs(q)))[:, None] * np.array([.8, .92, 1.0], np.float32)
        m = self.man[:LINE + 40, :, None]
        img[:LINE + 40] = img[:LINE + 40] * (1 - m) + m * self.gold
        base = GROUND + img * a * (1 - GROUND / 255)
        lay(self.film, base, 0, int(t * 30))
        if self.drop - .1 < t < self.hit:                                      # the drop
            k = (t - self.drop + .1) / (self.hit - self.drop + .1)
            y = -30 + (LINE + 150 + 30) * k ** 2
            canvas.drawOval(sk.Rect.MakeXYWH(W / 2 - 128 - 4, y - 14, 8, 26), sk.Paint(AntiAlias=True, Color=sk.Color(236, 226, 205, int(225 * a))))
