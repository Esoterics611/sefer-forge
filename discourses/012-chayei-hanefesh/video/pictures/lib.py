"""What the moving pictures of The Life of the Soul share. A picture is a module with a class Picture(film, said, length) whose draw(canvas, t) puts itself on the ground
at t seconds from its beginning; said.at("the words") is when words are spoken. The words of the narration stand below y = 850, so a picture lives above it."""
import numpy as np
from PIL import Image

W, H = 1920, 1080
GROUND = np.array([20, 23, 26], np.float32)          # as the film keeps it: blue, green, red
GOLD, IVORY = (230, 198, 134), (228, 221, 207)


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def noise(h, w, cells, seed, octaves=5, stretch=1.0, fall=.5):
    """Clouds of soft noise, 0 to 1, `cells` across; the same for the same seed."""
    r = np.random.default_rng(seed)
    out, amp, tot = np.zeros((h, w), np.float32), 1.0, 0.0
    for o in range(octaves):
        cx = max(2, int(cells * 2 ** o)) + 3
        cy = max(2, int(cells * stretch * 2 ** o * h / w)) + 3
        if cx > w or cy > h * 2:
            break
        g = Image.fromarray(r.random((cy, cx), np.float32))
        out += amp * np.asarray(g.resize((w, h), Image.BICUBIC), np.float32)
        tot += amp
        amp *= fall
    return out / tot


def line(n, cells, seed, octaves=6, fall=.5):
    return noise(40, n, cells, seed, octaves, 0, fall)[20]


_grain = np.random.default_rng(1).random((H + 64, W + 64, 1), np.float32)


def lay(film, img, top=0, n=0):
    """Puts a picture (rows × width × 3, blue green red, 0-255 floats) on the film's ground; a grain finer than one step of brightness keeps soft light from breaking into rings."""
    h = img.shape[0]
    a, b = (n * 37) % 64, (n * 23) % 64
    film.buf[top:top + h, :, :3] = np.clip(img + _grain[a:a + h, b:b + W], 0, 255).astype(np.uint8)
    film.buf[top:top + h, :, 3] = 255
