"""The figures of part III, secret 1 (nefesh 31)."""
from nefesh_fig import Fig


def n31_habayit(L):
    """Jacob's house inside one man: who is which power (31.5-31.6)."""
    f = Fig(640, 332, L)
    f.box(3, 3, 634, 326, round=10)
    f.text(320, 26, ("באדם אחד", "Within one man"), 17, True)
    f.box(18, 38, 424, 54, ("יעקב, האח הקטן: השכל", "Jacob, the younger: the intellect"), 19,
          sub=("פנימי, יושב אהלים", "inward, dwelling in tents"), subsize=14.5, heavy=True)
    f.box(456, 38, 166, 54, ("עשו: הדמיון", "Esau: imagination"), 18, sub=("הבכור, איש שדה", "the firstborn, outward"), subsize=14.5, pale=True)
    f.text(18, 131, ("הנשים", "The wives"), 15, anchor="start", soft=True)
    f.text(18, 193, ("השפחות", "The maids"), 15, anchor="start", soft=True)
    for y, a, b in ((100, ("רוח יהוה", "the spirit\nof the LORD"), ("רוח דעת ויראת יהוה", "knowledge and the\nfear of the LORD")),
                    (162, ("רוח חכמה ובינה", "wisdom and\nunderstanding"), ("רוח עצה וגבורה", "counsel\nand might"))):
        f.box(96, y, 168, 52, a, 16)
        f.box(274, y, 168, 52, b, 16)
    f.line(269, 214, 269, 232)
    f.box(18, 232, 270, 86, ("שנים עשר הבנים", "The twelve sons"), 18, sub=("שנים עשר החלקים המעולים של מחשבותיו", "the twelve excellent parts of his thoughts"), subsize=15)
    f.box(302, 232, 140, 86, ("דינה", "Dinah"), 18, sub=("מחשבת יום הדין, המבלבלת", "the thought of the Day of Judgment, which confuses"), subsize=14)
    f.line(539, 92, 539, 138, dash=True)
    f.text(539, 160, ("סופו למות", "his end is to die"), 15, soft=True)
    return f


def n31_chamisha(L):
    """The five parts of the Torah, each found in each of the five books (31.8)."""
    f = Fig(640, 300, L)
    books = [("בראשית", "Genesis"), ("שמות", "Exodus"), ("ויקרא", "Leviticus"), ("במדבר", "Numbers"), ("דברים", "Deut.")]
    rows = [("סיפור היצירה", "the forming of the world"), ("היצירה בהשגחה", "the forming, watched over"), ("העצה: מצוות ועבירות", "counsel: the commandments"),
            ("ההפחדה בגמול ובעונש", "the fear of recompense"), ("מהות הגמול והעונש", "what recompense is")]
    for i, r in enumerate(rows):
        y = 48 + i * 50
        f.box(4, y, 218, 40, r, 16, bold=False)
        f.line(222, y + 20, 628, y + 20)
    for j, b in enumerate(books):
        x = 264 + j * 82
        f.text(x, 26, b, 16, True)
        f.line(x, 36, x, 290)
        for i in range(5):
            f.circle(x, 68 + i * 50, 6, fill="#111")
    return f
