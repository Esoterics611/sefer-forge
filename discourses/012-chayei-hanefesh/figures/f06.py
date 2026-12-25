"""The figures of part I, secret 4 (nefesh 6)."""
from nefesh_fig import Fig, INK, PALE


def n06_shana_yom(L):
    """The year as one day (6.6, 6.7, 6.15): Nisan its morning, Tammuz noon, Tishrei evening, Tevet midnight."""
    f = Fig(640, 400, L)
    cx, cy, r = 320, 200, 104
    f.out.append(f'<path d="M {cx - r} {cy} A {r} {r} 0 0 1 {cx + r} {cy} Z" fill="white" stroke="{INK}" stroke-width="1.4"/>')
    f.out.append(f'<path d="M {cx - r} {cy} A {r} {r} 0 0 0 {cx + r} {cy} Z" fill="{PALE}" stroke="{INK}" stroke-width="1.4"/>')
    f.text(cx, 160, ("הכול יום", "all is day"), 20, True)
    f.text(cx, 250, ("הכול לילה", "all is night"), 20, True)
    f.text(108, 180, ("ניסן", "Nisan"), 21, True)
    f.text(108, 206, ("ראש היום", "the head of the day"), 16)
    f.text(108, 229, ("היום והלילה שווים", "day and night equal"), 14, soft=True)
    f.text(532, 180, ("תשרי", "Tishrei"), 21, True)
    f.text(532, 206, ("ראש הלילה", "the head of the night"), 16)
    f.text(532, 229, ("היום והלילה שווים", "day and night equal"), 14, soft=True)
    f.text(cx, 28, ("תמוז", "Tammuz"), 21, True)
    f.text(cx, 52, ("חצי היום", "the middle of the day"), 16)
    f.text(cx, 74, ("היום הארוך ביותר", "the longest day"), 14, soft=True)
    f.text(cx, 336, ("טבת", "Tevet"), 21, True)
    f.text(cx, 360, ("חצי הלילה", "the middle of the night"), 16)
    f.text(cx, 382, ("הלילה הארוך ביותר", "the longest night"), 14, soft=True)
    # the course of the year: from Nisan over Tammuz to Tishrei, and back through Tevet
    f.arrow(204, 104, 232, 84)
    f.arrow(408, 84, 436, 104)
    f.arrow(436, 296, 408, 316)
    f.arrow(232, 316, 204, 296)
    return f


def n06_moznayim(L):
    """The scales of 6.17: two pans level, and the tongue between them."""
    f = Fig(600, 268, L)
    f.line(120, 74, 480, 74, w=2.4)
    f.line(300, 74, 300, 244, w=2.4)
    f.line(250, 244, 350, 244, w=2.4)
    f.path("M 300 30 L 307 74 L 293 74 Z", 1.2, "white")
    f.text(300, 20, ("לשון חוק מכרעת", "the tongue of statute decides"), 16, True)
    for x, name, sub in ((120, ("כף זכות", "the pan of merit"), ("מידת הרחמים", "the attribute of mercy")),
                         (480, ("כף חובה", "the pan of guilt"), ("מידת הדין", "the attribute of justice"))):
        f.line(x, 74, x - 62, 160)
        f.line(x, 74, x + 62, 160)
        X = f.x(x)
        f.path(f"M {X - 74} 160 L {X + 74} 160 Q {X} 212 {X - 74} 160 Z", 1.4, PALE)
        f.text(x, 222, name, 18, True)
        f.text(x, 245, sub, 14.5, soft=True)
    return f
