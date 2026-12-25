"""The figures of part I, secret 10 (nefesh 12)."""
from nefesh_fig import Fig


def n12_maasim(L):
    """One heat and six works (Guide I:53); one God and His deeds (12.3)."""
    f = Fig(660, 262, L)
    sides = [(8, ("חום", "Heat"),
              [("מלבין", "whitens"), ("משחיר", "blackens"), ("שורף", "burns"), ("מבשל", "cooks"), ("מתיך", "melts"), ("מקפיא", "hardens")]),
             (342, ("הבורא", "God"),
              [("חנון", "gracious"), ("רחום", "compassionate"), ("סולח", "forgives"), ("נוצר חסד", "keeps kindness"), ("נושא עוון", "bears iniquity"),
               ("פוקד עוון", "visits iniquity")])]
    for x, name, acts in sides:
        for i, a in enumerate(acts):
            f.line(x + 46, 131, x + 150, 25 + i * 42.4)
            f.box(x + 150, 8 + i * 42.4, 150, 34, a, 16)
        f.circle(x + 46, 131, 42, name, 19, sub=("אחד", "one"), pale=True, heavy=True)
    return f


def n12_el(L):
    """The name אל: the one, and after it three tens, the three parts of being (12.5)."""
    f = Fig(640, 232, L)
    X = (lambda x: x) if L == "he" else (lambda x: 640 - x)      # letters are read right to left in both editions
    f.letters(X(64), 64, "א", size=72)
    f.text(X(64), 128, ("אחד", "one"), 17, True)
    f.text(X(64), 152, ("קודם לכל", "before all"), 15, soft=True)
    f.arrow(X(118), 64, X(176), 64)
    parts = [("השכלים\nהנפרדים", "the separate\nintellects"), ("גופות\nהגלגלים", "the bodies of\nthe spheres"),
             ("הגופים\nהמשתנים", "the changing\nbodies")]
    for i, p in enumerate(parts):
        x = X(256 + i * 136)
        f.letters(x, 64, "י", size=72, pale=True)
        f.text(x, 124, "10", 17, True)
        f.text(x, 150, p, 15, soft=True)
    f.line(X(200), 188, X(584), 188)
    f.text(X(392), 216, ("שלוש יודי״ן הן ל, שלושים", "three yods are one lamed, thirty"), 17, True)
    return f
