"""The figure of part I, secret 14 (nefesh 16)."""
from nefesh_fig import Fig


def n16_minhag(L):
    """How custom makes two nations of one (16.3)."""
    f = Fig(640, 388, L)
    f.box(220, 8, 200, 42, ("אומה אחת", "one nation"), 19, heavy=True)
    rows = [(("דעה אחת", "one view"), ("הפכה", "its opposite")), (("הורגל", "it becomes a habit"),) * 2,
            (("נראה כטבע", "it feels like nature"),) * 2, (("נראה אלהי", "it seems divine"),) * 2]
    for j, x in enumerate((40, 400)):
        f.line(320 + (-60 if j == 0 else 60), 50, x + 100, 82)
        for i, r in enumerate(rows):
            y = 82 + i * 62
            f.box(x, y, 200, 40, r[j], 17, pale=i == 3)
            if i:
                f.arrow(x + 100, y - 22, x + 100, y)
    f.arrow(240, 288, 398, 288)
    f.arrow(400, 288, 242, 288)
    f.text(320, 274, ("“מין ואפיקורוס”", "“heretic”"), 16, True)
    f.text(320, 314, ("שנאה", "hatred"), 16, soft=True)
    for x in (40, 400):
        f.arrow(x + 100, 308, x + 100, 340)
        f.box(x, 340, 200, 40, ("אומה", "a nation"), 18, heavy=True)
    return f
