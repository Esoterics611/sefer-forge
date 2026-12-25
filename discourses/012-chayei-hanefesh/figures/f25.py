"""The figures of part II, secret 8 (nefesh 25): the word turned face and back; light and darkness in God, the heavens and the earth."""
import math

from nefesh_fig import Fig, INK


def n25_oneg(L):
    """One wheel of three letters: begun at ע it is ענג, begun at נ it is נגע (25.2, ספר יצירה 2.4)."""
    f = Fig(560, 192, L)
    cx, cy, r = 280, 113, 74
    f.circle(cx, cy, r, fill="none")
    at = {"ע": (0, -1), "נ": (-0.87, 0.5), "ג": (0.87, 0.5)}
    for c, (dx, dy) in at.items():
        x = (dx if L == "he" else -dx)
        f.circle(cx + (-dx if L == "he" else dx) * r, cy + dy * r, 25, c, 25, pale=c == "נ")
    for deg in (-150, 90, -30):                                        # the way the letters are read: ע, נ, ג, on one circle
        t = math.radians(deg)
        x, y, dx, dy = cx + r * math.cos(t), cy + r * math.sin(t), math.sin(t), -math.cos(t)
        f.out.append(f'<path d="M{x + 9 * dx:.1f} {y + 9 * dy:.1f} L{x - 7 * dx - 7 * dy:.1f} {y - 7 * dy + 7 * dx:.1f} L{x - 7 * dx + 7 * dy:.1f} {y - 7 * dy - 7 * dx:.1f} Z" fill="{INK}"/>')
    right, left = ("start", 8), ("end", 552)
    if L == "en":
        right, left = ("end", 552), ("start", 8)
    f.text(right[1], 60, ("מתחילים בע׳", "begun at ע"), 16, anchor=right[0], soft=True)
    f.text(right[1], 88, ("ענג", "ענג, delight"), 24, bold=True, anchor=right[0])
    f.text(left[1], 146, ("מתחילים בנ׳", "begun at נ"), 16, anchor=left[0], soft=True)
    f.text(left[1], 174, ("נגע", "נגע, plague"), 24, bold=True, anchor=left[0])
    return f


def n25_or(L):
    """God is all light; the garment's light, from which the heavens are, is light and darkness; the snow, from which the earth is, is darkness (25.3-25.4)."""
    f = Fig(640, 196 if L == "he" else 232, L)
    cols = [(("השם", "God"), ("כולו אור", "all light")),
            (("השמים", "The heavens"), ("מאור לבושו: אור וחשך", "from the light of His garment: light and darkness")),
            (("הארץ", "The earth"), ("מן השלג: חשך לבד", "from the snow: darkness alone"))]
    for i, (name, sub) in enumerate(cols):
        x = 110 + i * 210
        f.circle(x, 74, 56, fill="#555" if i == 2 else "white")
        if i == 1:
            c, s = f.x(x), 1 if L == "he" else 0
            f.out.append(f'<path d="M{c:.1f} 18 A56 56 0 0 {0 if L == "he" else 1} {c:.1f} 130 Z" fill="#555" stroke="{INK}" stroke-width="0.9"/>')
        f.text(x, 160, name, 19, bold=True)
        f.text(x, 184, sub, 15.5, soft=True, width=190)
    return f
