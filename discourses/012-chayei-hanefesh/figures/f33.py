"""The figures of part III, secret 3 (nefesh 33)."""
from nefesh_fig import Fig


def n33_bekoach_bepoal(L):
    """One matter before its form comes and after it (33.2): wood and chair, virgin and wife, the closed mem and the open one."""
    f = Fig(640, 284, L)
    f.text(150, 26, ("בכוח", "In potential"), 18, True)
    f.text(490, 26, ("בפועל", "In act"), 18, True)
    for y in (92, 216):
        f.arrow(255, y, 385, y)
        f.text(320, y - 12, ("באה צורה", "a form comes"), 14.5, soft=True)
    # the wood: three planks
    for i in range(3):
        f.box(85, 58 + i * 22, 130, 16, round=2, pale=True)
    f.text(150, 154, ("העץ", "the wood"), 16)
    # the chair
    f.box(460, 90, 62, 9, round=1, pale=True)
    f.box(460, 42, 9, 48, round=1, pale=True)
    f.box(460, 99, 7, 34, round=1, pale=True)
    f.box(515, 99, 7, 34, round=1, pale=True)
    f.text(490, 154, ("הכיסא", "the chair"), 16)
    f.letters(150, 216, "ם", size=62)
    f.letters(490, 216, "מ", size=62, pale=True)
    f.text(150, 272, ("סתומה: הבתולה", "closed: the virgin"), 16)
    f.text(490, 272, ("פתוחה: הבעולה", "open: the wife"), 16)
    return f
