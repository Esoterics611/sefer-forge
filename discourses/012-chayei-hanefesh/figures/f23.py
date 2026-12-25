"""The figures of part II, secret 6 (nefesh 23): what is called heaven, and what is called earth."""
from nefesh_fig import Fig


def n23_shamayim(L):
    """The things called heaven and the things called earth, from high to low; air stands in both (23.2)."""
    f = Fig(640, 372, L)
    f.text(190, 22, ("נקרא “שמים”", "Called “heaven”"), 18, bold=True)
    f.text(490, 22, ("נקרא “ארץ”", "Called “earth”"), 18, bold=True)
    rows = [(("השם", "God"), ("“יראת שמים”", "“the fear of Heaven”")),
            (("ערבות", "Aravot"), ("“שמי השמים”", "“the heaven of heavens”")),
            (("כל הגלגלים יחד", "all the spheres together"), ("“את השמים”", "“the heavens”")),
            (("האויר", "the air"), ("“ועוף יעופף … על פני רקיע השמים”", "“and let birds fly … across the firmament of heaven”"))]
    ys = [38, 98, 158, 244]
    for (a, b), y in zip(rows, ys):
        f.box(60, y, 260, 50, a, 17, sub=b, subsize=14, pale=y == 244)
    f.line(10, 226, 630, 226, dash=True, w=1.5)
    f.text(632, 214, ("העליונים חיים", "the upper live"), 15.5, anchor="end", soft=True)
    f.text(632, 366, ("התחתונים מתים", "the lower are dead"), 15.5, anchor="end", soft=True)
    f.box(360, 244, 260, 50, ("ארבעת היסודות", "the four elements"), 17, sub=("אש, אויר, מים, ארץ", "fire, air, water, earth"), subsize=14, pale=True)
    f.box(360, 302, 260, 46, ("היבשה", "the dry land"), 17)
    f.line(320, 269, 360, 269)
    return f
