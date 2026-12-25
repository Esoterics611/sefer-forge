"""The figure of part III, secret 8 (nefesh 38)."""
from nefesh_fig import Fig


def n38_lev(L):
    """The heart, a king at war; the one who knows his Maker and the one who does not; what the Torah gives each (38.3)."""
    f = Fig(640, 330, L)
    f.box(220, 12, 200, 60, ("הלב", "The heart"), 19, sub=("כמלך במלחמה", "like a king at war"), pale=True)
    f.arrow(262, 72, 160, 116)
    f.arrow(378, 72, 480, 116)
    f.box(30, 116, 260, 72, ("השכל", "The intellect"), 19, sub=("מכיר את קונו ועובד מאהבה", "knows its Maker and serves from love"), heavy=True)
    f.box(350, 116, 260, 72, ("היצר", "The inclination"), 19, sub=("אינו מכיר, ועובד זולתו", "does not know Him, serves another"))
    f.arrow(160, 252, 160, 192)
    f.arrow(480, 252, 480, 192)
    f.box(30, 252, 260, 62, ("עזרה תמיד", "Help, always"), 16, sub=("כפי היכולת", "as far as one is able"), pale=True)
    f.box(350, 252, 260, 62, ("חוקו וחלקו", "Its due and its share"), 16, sub=("במקומו ובעתו", "in its place and at its time"), pale=True)
    f.text(320, 226, ("התורה נותנת", "The Torah gives"), 15, soft=True)
    return f
