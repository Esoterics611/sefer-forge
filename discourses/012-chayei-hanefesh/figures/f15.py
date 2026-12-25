"""The figure of part I, secret 13 (nefesh 15)."""
from nefesh_fig import Fig


def n15_aravot(L):
    """The Rider over Aravot: He moves it and is apart from it; under it the spheres, and the earth lowest (15.2-15.3)."""
    f = Fig(620, 304, L)
    f.circle(190, 184, 118, heavy=True)
    f.circle(190, 184, 82, pale=True)
    f.circle(190, 184, 34, ("הארץ", "Earth"), 17)
    f.text(190, 90, ("ערבות", "Aravot"), 18, True)
    f.text(190, 128, ("הגלגלים", "the spheres"), 16)
    f.arrow(190, 30, 190, 64, w=2)
    f.text(190, 20, ("הרוכב", "The Rider"), 19, True)
    rows = [(16, ("נבדל, ואינו גוף", "apart from it, and not a body")), (86, ("הגוף העליון, מקיף את הכל", "the highest body, around all")),
            (124, ("נעים עמו", "they move with it")), (190, ("שפל העולם", "the lowest of the world"))]
    ends = [240, 246, 246, 230]
    for (y, t), e in zip(rows, ends):
        f.line(e, y - 1, 372, y - 1, dash=True, w=1)
        f.text(382, y + 4, t, 16, anchor="start", soft=True)
    return f
