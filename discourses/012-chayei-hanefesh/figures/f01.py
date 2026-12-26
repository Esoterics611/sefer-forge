"""The figure of the author's introduction (nefesh 1.17): each secret is a fruit, one part in act and the whole tree in potential."""
from nefesh_fig import INK, PALE, Fig


def _tree(f, cx, base, k, dash=False, mark=None):
    """A tree of six branches with six fruits on each (36), standing on `base`, k its measure. Returns the marked fruit's place."""
    ln = lambda a, b, c, d, w: f.line(cx + a * k, base + b * k, cx + c * k, base + d * k, dash=dash, w=w)      # noqa: E731
    ln(0, 0, 0, -232, 1.2 if dash else 3)
    for dx in (-34, -13, 13, 34):
        ln(0, 0, dx, 22, 1.2)
    n, place = 0, None
    for row, (y, reach) in enumerate(((-66, 142), (-126, 128), (-186, 112))):
        for side in (-1, 1):
            ln(0, y, side * reach, y - 30, 1.2 if dash else 1.6)
            for j in range(6):
                t = 0.24 + j * 0.152
                x, yy = side * reach * t, y - 30 * t + (10 if j % 2 else -10)
                n += 1
                on = mark == n
                f.circle(cx + x * k, round(base + yy * k, 1), round(8.2 * k, 1), fill=INK if on else PALE if not dash else "white")
                if on:
                    place = (cx + x * k, base + yy * k)
    assert n == 36
    return place


def n01_pri(L):
    f = Fig(660, 300, L)
    x, y = _tree(f, 160, 236, 0.84, mark=24)
    f.circle(500, 126, 118, heavy=True)
    f.arrow(x + 12, y, 377, y)
    _tree(f, 500, 206, 0.69, dash=True)
    f.text(160, 280, ("השורש ושלושים וששה פירותיו", "The root and its thirty-six fruits"), 16, bold=True)
    f.text(500, 266, ("בפועל: פרי אחד", "In act: one fruit"), 16, bold=True)
    f.text(500, 288, ("בכח: שורש, אילן וכל הפירות", "In potential: root, tree and all the fruit"), 15, soft=True)
    return f
