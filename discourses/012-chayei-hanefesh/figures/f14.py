"""The figure of part I, secret 12 (nefesh 14)."""
from nefesh_fig import Fig


def n14_anochi(L):
    """The first word of the tablets: its first letter one, its last ten, and between them כן (14.2)."""
    f = Fig(560, 190, L)
    out = f.letters(280, 62, "אנכי", size=72, step=112)
    xs = [x if L == "en" else f.w - x for _, x, _ in out]          # places on the page, as f.text measures them
    f.text(xs[0], 126, ("1", "1"), 17, True)
    f.text(xs[0], 152, ("ראשית", "beginning"), 16, soft=True)
    f.text(xs[3], 126, ("10", "10"), 17, True)
    f.text(xs[3], 152, ("תכלית", "end"), 16, soft=True)
    f.text((xs[1] + xs[2]) / 2, 142, "כן", 17, True)
    if L == "en":
        f.text((xs[1] + xs[2]) / 2, 164, "so", 16, soft=True)
    f.line(xs[1], 118, xs[2], 118)
    return f
