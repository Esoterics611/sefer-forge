"""The figures of part III, secret 10 (nefesh 40)."""
from nefesh_fig import Fig


def n40_kochot(L):
    """The five powers and speech, the vessel of the intellect: what acts by nature, and how the commandment comes down to the deed (40.5-40.8)."""
    f = Fig(660, 452, L)
    rows = [(("השכל", "Intellect"), ("מצדו ההשגחה, השכר והעונש", "providence, reward and punishment go by it"), 1),
            (("הדיבור", "Speech"), ("הכלי של השכל", "the vessel of the intellect"), 0),
            (("המתעורר", "The stirring power"), ("מצד עצמו פועל בטבע; הבחירה מסורה לו, כשהשכל מעורר אותו", "of itself acts by nature; the choice is given to it, when the intellect stirs it"), 0),
            (("המדמה", "The imagining power"), ("פועל בטבע", "acts by nature"), 0),
            (("המרגיש", "The sensing power"), ("פועל בטבע", "acts by nature"), 0)]
    y = 10
    for k, (name, note, top) in enumerate(rows):
        f.box(10, y, 200, 44, name, 18, heavy=bool(top), pale=bool(top))
        two = len(f.wrap(f.s(note), 15, False, 410)) > 1
        f.text(232, y + (17 if two else 27), note, 15, anchor="start", width=410)
        f.arrow(110, y + 44, 110, y + 64)
        y += 66
    f.box(10, y, 200, 40, ("המעשה", "The deed"), 18, pale=True)
    f.text(232, y + 25, ("מצוות השכל נעשית", "the commandment of the intellect is done"), 15, anchor="start")
    f.line(10, y + 54, 650, y + 54, dash=True)
    f.box(10, y + 66, 200, 40, ("הצומח", "The growing power"), 18)
    f.text(232, y + 91, ("פועל בטבע, ואינו ברשות הדעת כלל", "acts by nature, not under the mind’s authority at all"), 15, anchor="start")
    return f


def n40_madregot(L):
    """Seven steps, each brought by the one before it (40.8)."""
    names = [("חשק", "desire"), ("לימוד", "learning"), ("דיבור", "speech"), ("שכל", "intellect"), ("נבואה", "prophecy"),
             ("מציאת חן", "finding favor"), ("חיי עד", "life eternal")]
    f = Fig(660, 270, L)
    dx, dy, base, x0 = 93, 32, 262, 4
    pts = [(x0, base)]
    for k, n in enumerate(names):
        x, y = x0 + dx * k, base - 36 - dy * k
        pts += [(x, y), (x + dx, y)]
    pts.append((x0 + dx * len(names), base))
    f.path("M" + " L".join(f"{f.x(x):.1f} {y}" for x, y in pts) + " Z", 1.3, "#e8e8e8")
    for k, n in enumerate(names):
        f.text(x0 + dx * (k + .5), base - 36 - dy * k - 8, n, 15.5, k in (0, 6))
    return f
