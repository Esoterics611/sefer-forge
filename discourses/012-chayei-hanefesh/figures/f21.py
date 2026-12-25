"""The figures of part II, secret 4 (nefesh 21): the twenty-two days from Rosh Hashanah to Simchat Torah."""
from nefesh_fig import Fig

HEB = "א ב ג ד ה ו ז ח ט י יא יב יג יד טו טז יז יח יט כ כא כב".split()


def n21_tishrei(L):
    """Ten days, five, six and one: the letters יהו, and א (21.2)."""
    f = Fig(640, 150, L)
    step, x0, y = 28, 12, 50
    marks = {1: ("ראש השנה", "Rosh Hashanah"), 10: ("יום הכיפורים", "Day of Atonement"), 15: ("סוכות", "Sukkot"),
             21: ("יום ערבה", "Willow Day"), 22: ("שמחת תורה", "Simchat Torah")}
    for d in range(1, 23):
        x = x0 + step * (d - 1)
        f.box(x, y, step, 32, (HEB[d - 1], str(d)), 14.5, bold=d in marks, pale=d in marks, round=0)
    mid = lambda d: x0 + step * (d - 0.5)                                                              # noqa: E731
    f.text(x0, 40, marks[1], 14.5, anchor="start", soft=True)
    f.text(mid(10), 40, marks[10], 14.5, soft=True)
    f.text(mid(15), 40, marks[15], 14.5, soft=True)
    f.text(mid(21) + 11, 40, marks[21], 14.5, anchor="end", soft=True)
    f.text(x0 + step * 22, 16, marks[22], 14.5, anchor="end", soft=True)
    f.line(mid(22), 22, mid(22), 48)
    low = 92
    for a, b, c, n in ((1, 10, "י", ("עשרה ימים", "ten days")), (11, 15, "ה", ("חמישה", "five")), (16, 21, "ו", ("ששה", "six")), (22, 22, "א", ("אחד", "one"))):
        r, l = x0 + step * (a - 1) + 3, x0 + step * b - 3
        f.line(r, low, l, low)
        f.line(r, low - 5, r, low)
        f.line(l, low - 5, l, low)
        f.text((r + l) / 2, low + 26, c, 25, bold=True)
        f.text((r + l) / 2, low + 46, n, 14.5, soft=True)
    return f
