"""The figures of part III, secret 2 (nefesh 32)."""
from nefesh_fig import Fig, INK, PALE


def _shin(f, cx, top, n, step=46, h=78):
    """A ש of n heads, drawn (page coordinates; the same in both editions). Returns the x of its heads, from right to left."""
    xs = [cx + (n - 1) * step / 2 - i * step for i in range(n)]
    low = top + h
    for x in xs:
        bx = cx + (x - cx) * 0.72
        f.path(f"M {x - 9} {top} L {x + 7} {top - 4} L {x + 8} {top + 11} L {x + 2} {top + 13} L {bx + 3.5} {low} L {bx - 3.5} {low} L {x - 4} {top + 13} L {x - 9} {top + 11} Z", w=0.6, fill=INK)
    a, b = cx + (xs[0] - cx) * 0.72 + 6, cx + (xs[-1] - cx) * 0.72 - 6
    f.path(f"M {b} {low - 9} Q {cx} {low + 3} {a} {low - 9} L {a} {low + 1} Q {cx} {low + 14} {b} {low + 1} Z", w=0.6, fill=INK)
    return xs


def n32_shinin(L):
    """The two shins of the head tefillin, and what each head stands for (32.5)."""
    f = Fig(640, 262, L)
    for x0, n, title, tags, low in (
            (4, 4, ("ארבעה ראשים", "Four heads"), ("א", "ה", "ו", "י"), ("הנהר היוצא מעדן, לארבעה ראשים", "the river out of Eden, in four heads")),
            (326, 3, ("שלושה ראשים", "Three heads"), (("כהן", "Priest"), ("לוי", "Levite"), ("ישראל", "Israel")), ("שלוש נפשות: טבע, חיות ודיבור", "three souls: nature, life and speech"))):
        f.box(x0, 36, 310, 188, round=4)
        f.text(x0 + 155, 22, title, 17, True)
        cx = f.x(x0 + 155)
        step = 62 if n == 4 else 74
        xs = _shin(f, cx, 100, n, step)
        for x, t in zip(xs, tags):
            f._t(x, 78, f.s(t), 18, True, "middle", INK)
        f.text(x0 + 155, 246, low, 16)
    return f


def n32_kesher(L):
    """The strap of the head tefillin: a square knot, a round strap, two ends below (32.6)."""
    f = Fig(640, 300, L)
    cx, X = 190, f.x(190)
    f.path(f"M {X - 14} 178 C {X - 150} 120 {X - 110} 14 {X} 14 C {X + 110} 14 {X + 150} 120 {X + 14} 178", w=9)
    f.path(f"M {X - 14} 178 C {X - 150} 120 {X - 110} 14 {X} 14 C {X + 110} 14 {X + 150} 120 {X + 14} 178", w=6.5)
    f.out[-1] = f.out[-1].replace(INK, "#fff")
    for s in (-1, 1):
        f.path(f"M {X + s * 16} 210 C {X + s * 26} 240 {X + s * 40} 262 {X + s * 44} 292", w=9)
        f.path(f"M {X + s * 16} 210 C {X + s * 26} 240 {X + s * 40} 262 {X + s * 44} 293", w=6.5)
        f.out[-1] = f.out[-1].replace(INK, "#fff")
    f.box(cx - 25, 164, 50, 50, "ד", 32, pale=True, round=2, heavy=True)
    for y, t, s, x1 in ((66, ("למעלה: עגולה", "Above: round"), ("שני חלקים דבוקים, סביב הראש", "two parts joined, about the head"), 305),
                        (180, ("הקשר: מרובע", "The knot: square"), ("הנקודה, במקום החיבור", "the point, where they are joined"), 222),
                        (262, ("למטה: נפרדת", "Below: parted"), ("שני חלקים נפרדים, אל הגוף", "two parts apart, toward the body"), 240)):
        f.line(x1, y - 4, 352, y - 4, dash=True)
        f.text(360, y, t, 18, True, anchor="start")
        f.text(360, y + 22, s, 15.5, anchor="start", soft=True)
    return f
