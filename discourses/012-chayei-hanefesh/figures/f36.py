"""The figures of part III, secret 6 (nefesh 36)."""
from nefesh_fig import Fig


def n36_shlosha_kayamim(L):
    """What creation is for: the kind kept always, each man for a time, the soul of the one who succeeds always (36.3)."""
    f = Fig(640, 262, L)
    x0 = 190
    rows = [(46, ("המין", "The kind"), ("תמיד", "always")),
            (130, ("כל איש ואיש", "Each man"), ("זמן אחד", "for a time")),
            (214, ("המצליח", "The one who\nsucceeds"), ("נפשו, תמיד", "his soul, always"))]
    for y, name, how in rows:
        f.text(8, y + (0 if L == "he" or "\n" not in name[1] else -6), name, 18, True, anchor="start")
    f.arrow(x0, 40, 620, 40, w=5)
    f.text(405, 72, ("תמיד", "always"), 15, soft=True)
    for i in range(8):
        a = x0 + i * 53
        f.box(a, 116, 40, 16, round=3, pale=True)
    f.text(405, 158, ("זה אחר זה, כל אחד זמן אחד", "one after another, each for a time"), 15, soft=True)
    f.box(x0 + 53, 200, 40, 16, round=3, pale=True)
    f.arrow(x0 + 93, 208, 620, 208, w=5)
    f.text(x0 + 73, 240, ("חייו", "his life"), 15, soft=True)
    f.text(455, 240, ("נפשו, תמיד", "his soul, always"), 15, soft=True)
    return f


def n36_shtei_yetziot(L):
    """The child leaves the womb and the afterbirth is buried; man leaves this world, and what is kept is soul and intellect (36.4)."""
    f = Fig(660, 268, L)
    f.box(6, 66, 170, 66, ("בטן האם", "The womb"), 18)
    f.box(245, 66, 170, 66, ("העולם הזה", "This world"), 18, pale=True)
    f.box(484, 66, 170, 66, ("חיי העולם הבא", "The life of the\nWorld to Come"), 18, heavy=True)
    for x, keep in ((176, ("הילד", "the child")), (415, ("הנפש והשכל", "soul and\nintellect"))):
        f.arrow(x + 2, 99, x + 67, 99)
        two = L == "en" and "\n" in keep[1]
        f.text(x + 34, 30 if two else 48, keep, 15.5, True)
    for x, left in ((211, ("השליה נקברת", "the afterbirth\nis buried")), (449, ("הגוף אינו נשאר", "the body does\nnot remain"))):
        f.line(x, 104, x, 190, dash=True)
        f.box(x - 72, 190, 144, 56, left, 15, bold=False)
    return f
