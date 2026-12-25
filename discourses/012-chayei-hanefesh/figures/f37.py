"""The figures of part III, secret 7 (nefesh 37)."""
from nefesh_fig import Fig


def n37_mehatziur_lamaase(L):
    """Where a word or a deed comes from, and what it is by its source (37.2)."""
    f = Fig(640, 366, L)
    xs = (8, 224, 440)
    src = [(("ציור השכל", "The intellect’s picture"), None), (("ציור הדמיון", "The imagination’s picture"), None),
           (("הרגל", "Habit"), ("בלי ציור", "with no picture"))]
    end = [("אלהיים", "divine"), ("שדיים", "of the demons"), ("אנושיים לבד", "only human")]
    for i, x in enumerate(xs):
        f.box(x, 10, 192, 56, src[i][0], 16.5, sub=src[i][1])
        f.box(x, 304, 192, 50, end[i], 18, pale=True, heavy=i == 0)
        f.arrow(x + 96, 254, x + 96, 304)
        f.arrow(x + 96, 66, x + 96, 104 if i < 2 else 206)
    f.box(8, 104, 408, 50, ("תשוקה, רצון ובחירה", "Longing, will and choice"), 17.5)
    f.arrow(104, 154, 104, 206)
    f.arrow(320, 154, 320, 206)
    f.box(8, 206, 624, 48, ("הדיבור והמעשה", "Speech and deed"), 19)
    return f


def n37_rishon_veacharon(L):
    """One ladder of causes told from above and from below: He is first, and He is last (37.3)."""
    f = Fig(640, 396, L)
    rows = [("השם יתברך", "God, blessed be He"), ("השכלים הנפרדים והשכל הפועל", "The separate intellects and the Active Intellect"),
            ("נפשות השמים וכוחותיהם", "The souls of the heavens and their powers"), ("החומר והצורה", "Matter and form"),
            ("ארבעת היסודות וארבעת מיני המורכבים", "The four elements and the four compounds")]
    for i, t in enumerate(rows):
        y = 50 + i * 60
        f.box(150, y, 340, 44, t, 16.5 if L == "he" else 15.5, pale=i == 0, heavy=i == 0)
        if i:
            f.line(320, y - 16, 320, y)
    f.text(75, 26, ("הוא ראשון", "He is the first"), 17, True)
    f.arrow(75, 50, 75, 334)
    f.text(75, 362, ("מלמעלה למטה", "From above down"), 15, soft=True)
    f.text(565, 26, ("הוא אחרון", "He is the last"), 17, True)
    f.arrow(565, 334, 565, 50)
    f.text(565, 362, ("מלמטה למעלה", "From below up"), 15, soft=True)
    return f
