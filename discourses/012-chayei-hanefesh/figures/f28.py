"""The figure of part II, secret 11 (nefesh 28): the three holy days, their food, and the three ranks of being."""
from nefesh_fig import Fig


def n28_yamim(L):
    """Three days as three steps: what is eaten on each, the rank of being, and the part of the book (28.2)."""
    f = Fig(640, 276, L)
    rows = [(("מועד", "Festival"), ("מכינים בו מאכל", "food is prepared on it"), ("העולם הזה", "this world"), ("החלק הראשון", "the first part")),
            (("שבת", "Shabbat"), ("אוכלים רק מה שכבר הוכן", "only what was prepared before is eaten"), ("גן עדן", "the Garden of Eden"), ("החלק השני", "the second part")),
            (("יום כפור", "Day of Atonement"), ("אין מאכל לגוף, אלא לנפש", "food for the soul, and none for the body"), ("חיי העולם הבא", "the life of the World to Come"), ("החלק השלישי", "the third part"))]
    for i, (day, food, rank, part) in enumerate(rows):
        x, y = 5 + i * 213, 108 - i * 42
        f.text(x + 102, y - 8, part, 14.5, soft=True)
        f.box(x, y, 204, 84, day, 20, sub=food, subsize=15, round=0, heavy=i == 2)
        f.box(x, y + 84, 204, 272 - y - 84, rank, 17, pale=True, round=0, heavy=i == 2)
    return f
