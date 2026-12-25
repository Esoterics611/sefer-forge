"""The figure of the opening of part III (nefesh 30)."""
from nefesh_fig import Fig


def n30_or(L):
    """The poem of the soul (30.4): the light comes down step after step, and the soul goes back to it."""
    f = Fig(620, 452, L)
    f.box(170, 8, 280, 44, ("אור האל", "The light of God"), 19, pale=True, heavy=True)
    down = [("נפש החכמה", "the wise soul"), ("הנפש החיה", "the living soul"), ("הנפש הצומחת", "the growing soul"),
            ("שחקים, כוכבים, ירח וחמה", "skies, stars, moon and sun"), ("אש, רוח, מים ואדמה", "fire, wind, water and earth")]
    up = [("רואה את אור ההדר", "sees the light of splendor"), ("באה אל אור מחצבתה", "comes to the light she was hewn from"), ("גן עדן לפניה", "Eden is before her"),
          ("שבה אל קונה", "returns to her Maker"), ("מתחנכת ועושה טוב", "is trained, and does good")]
    f.text(136, 78, ("האור יורד", "the light comes down"), 15, soft=True)
    f.text(484, 78, ("הנפש עולה", "the soul goes up"), 15, soft=True)
    for i, (a, b) in enumerate(zip(down, up)):
        y = 90 + i * 58
        f.box(10, y, 276, 40, a, 16)
        f.box(334, y, 276, 40, b, 16)
        if i:
            f.arrow(148, y - 18, 148, y)
            f.arrow(472, y, 472, y - 18)
    f.arrow(252, 52, 252, 90)
    f.arrow(368, 90, 368, 52)
    f.box(170, 396, 280, 48, ("האדם", "Man"), 18, sub=("נולד ערום מדעת", "born naked of knowledge"), pale=True)
    f.arrow(148, 362, 200, 396)
    f.arrow(420, 396, 472, 362)
    return f
