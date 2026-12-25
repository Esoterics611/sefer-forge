"""The figure of part I, secret 13 (nefesh 15)."""
from nefesh_fig import Fig


def n15_aravot(L):
    """The Rider over Aravot: He moves it and is apart from it; under it the spheres, and the earth lowest (15.2-15.3)."""
    f = Fig(620, 380, L)
    f.circle(190, 226, 146, heavy=True)
    f.circle(190, 226, 100, pale=True)
    f.circle(190, 226, 42, ("הארץ", "Earth"), 18)
    f.text(190, 106, ("ערבות", "Aravot"), 19, True)
    f.text(190, 158, ("הגלגלים", "the spheres"), 16)
    f.arrow(190, 36, 190, 78, w=2)
    f.text(190, 26, ("הרוכב", "The Rider"), 20, True)
    rows = [(22, ("נבדל, ואינו גוף", "apart from it, and not a body")), (102, ("הגוף העליון, מקיף את הכל", "the highest body, around all")),
            (154, ("נעים עמו", "they move with it")), (232, ("שפל העולם", "the lowest of the world"))]
    ends = [240, 254, 254, 236]
    for (y, t), e in zip(rows, ends):
        f.line(e, y - 1, 372, y - 1, dash=True, w=1)
        f.text(382, y + 4, t, 16, anchor="start", soft=True)
    return f
