"""The figures of part I, secret 2 (nefesh 4)."""
from nefesh_fig import Fig, turn


def n04_achim(L):
    """Three born of Eve (4.5): what each name says, the powers he is, and what became of him."""
    f = Fig(640, 340, L)
    f.box(262, 10, 230, 42, ("אדם וחוה", "Adam and Eve"), 18)
    cols = [(("קין", "Cain"), ("קניין", "acquiring"), ("כוחות צומחים", "powers that grow"), ("הרג את אחיו, ונמחל לו", "killed his brother, and was forgiven")),
            (("הבל", "Abel"), ("הבל פה", "breath"), ("כוחות חיים", "powers that live"), ("נהרג בשדה", "was killed in the field")),
            (("שת", "Seth"), ("יסוד", "foundation"), ("צלם אביו", "his father’s image"), ("בו התקיים המציאות", "in him existence was kept"))]
    for y, t in ((104, ("השם", "The name")), (194, ("מה יש בו", "What is in him")), (281, ("סופו", "His end"))):
        f.text(6, y + 6, t, 15, anchor="start", soft=True)
    for i, (who, name, power, end) in enumerate(cols):
        x, last = 122 + i * 174, i == 2
        f.line(377, 52, x + 81, 78)
        f.box(x, 78, 162, 60, who, 20, sub=name, subsize=14.5, pale=last, heavy=last)
        f.line(x + 81, 138, x + 81, 168)
        f.box(x, 168, 162, 52, power, 16, pale=last, heavy=last)
        f.line(x + 81, 220, x + 81, 250)
        f.box(x, 250, 162, 62, end, 15, bold=False, pale=last, heavy=last)
    return f


def n04_mitnabim(L):
    """You are sons, prophesying: the same letters (4.6)."""
    return turn(L, "בנים אתם", "מתנבאים", 543, "you are sons", "prophesying")
