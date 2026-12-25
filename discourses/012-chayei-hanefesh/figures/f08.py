"""The figures of part I, secret 6 (nefesh 8)."""
from nefesh_fig import Fig


def n08_melachto(L):
    """The three times “His work” closes creation (Genesis 2:2-3), and the three parts of the world (8.2-8.3)."""
    f = Fig(640, 330, L)
    rows = [(("השכלים הנפרדים", "The separate intellects"), ("המלאכים", "the angels"),
             ("ויכל … מלאכתו אשר עשה", "“completed … His work that He made”"),
             ("שלמים בפועל; לא נזכרה שביתה", "whole in act; no rest is mentioned")),
            (("הגלגלים", "The spheres"), ("גופות שיש להם נפש", "bodies that have a soul"),
             ("וישבת … מכל מלאכתו אשר עשה", "“rested … from all His work that He made”"),
             ("שלמים בפועל; נזכרה שביתה", "whole in act; rest is mentioned")),
            (("העולם השפל", "The lower world"), ("גופות המשתנים תמיד", "bodies that always change"),
             ("שבת … אשר ברא אלהים לעשות", "“rested … which God created to make”"),
             ("מוכן ונעשה תמיד; צריך ברכה", "prepared, always being made; it needs blessing"))]
    for i, (part, what, verse, state) in enumerate(rows):
        y = 12 + i * 106
        f.box(6, y, 226, 82, part, 18, sub=what, pale=i == 2, heavy=i == 2)
        f.line(232, y + 41, 262, y + 41)
        f.box(262, y, 372, 82, verse, 17, sub=state, subsize=15, pale=i == 2, heavy=i == 2)
        if i:
            f.arrow(119, y - 24, 119, y)
    return f
