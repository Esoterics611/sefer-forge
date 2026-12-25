"""The figures of part I, secret 3 (nefesh 5)."""
from nefesh_fig import Fig


def n05_sulam(L):
    """Rank grows in two opposite ways (5.6): below with composing, up to man; above with stripping, up to God."""
    f = Fig(640, 440, L)
    up = [(("השם", "God"), ("אחד לגמרי", "wholly one")), (("מה שלמעלה מן הגלגל", "What is above the sphere"), ("מופשט מחומר הגלגל", "stripped of the sphere’s matter")),
          (("הגלגל", "The sphere"), ("חומר וצורה", "matter and form"))]
    low = [(("האדם", "Man"), ("כל היסודות וכל ההרכבות", "all the elements, all the compositions")), (("החי", "The animal"), None), (("הצומח", "The plant"), None),
           (("הדומם", "The mineral"), None), (("היסודות", "The elements"), ("חומר וצורה", "matter and form"))]
    y = 8
    for i, (t, s) in enumerate(up):
        f.box(190, y, 260, 48, t, 18, sub=s, subsize=14, pale=i == 0, heavy=i == 0)
        y += 56
    y += 22
    first = y
    for i, (t, s) in enumerate(low):
        h = 48 if s else 34
        f.box(190, y, 260, h, t, 18, sub=s, subsize=14, pale=i == 0, heavy=i == 0)
        y += h + 8
    f.line(20, 187, 620, 187, dash=True)
    f.arrow(156, 166, 156, 12, w=2)
    f.arrow(156, y - 10, 156, first + 2, w=2)
    f.text(76, 76, ("העליונים", "The upper"), 17, True)
    f.text(76, 98, ("המעלה גדלה\nעם ההפשטה", "rank grows\nwith stripping"), 14.5, soft=True)
    f.text(76, first + 88, ("התחתונים", "The lower"), 17, True)
    f.text(76, first + 110, ("המעלה גדלה\nעם ההרכבה", "rank grows\nwith composition"), 14.5, soft=True)
    f.text(544, 30, ("ראש העליונים", "the height\nof the upper"), 14.5, soft=True)
    f.text(544, first + 22, ("ראש התחתונים", "the height\nof the lower"), 14.5, soft=True)
    return f


def n05_degalim(L):
    """The four banners round the Levites, a face of the living beings to each (5.7-5.8). North is up and east at the right in both editions."""
    f = Fig(600, 372, L)
    X = lambda x, w: f.w - x - w if L == "he" else x      # noqa: E731   (a compass is not turned with the language)
    w, h = 156, 84
    f.box(X(210, 180), 140, 180, 92, ("מחנה הלויים", "The Levites"), 18, sub=("קדוש, תוך המחנות", "holy, within the camps"), subsize=14, pale=True, heavy=True)
    for x, y, side, face, tribe in ((222, 8, ("צפון", "North"), ("פני אדם", "the face of a man"), ("דגל דן", "banner of Dan")),
                                    (434, 144, ("מזרח", "East"), ("פני אריה", "the face of a lion"), ("דגל יהודה", "banner of Judah")),
                                    (222, 280, ("דרום", "South"), ("פני נשר", "the face of an eagle"), ("דגל ראובן", "banner of Reuben")),
                                    (10, 144, ("מערב", "West"), ("פני שור", "the face of an ox"), ("דגל אפרים", "banner of Ephraim"))):
        f.box(X(x, w), y, w, h, tribe, 17, sub=(f"{side[0]}\n{face[0]}", f"{side[1]}\n{face[1]}"), subsize=14)
    for a, b, c, d in ((300, 92, 300, 140), (300, 232, 300, 280), (166, 186, 210, 186), (390, 186, 434, 186)):
        f.line(X(a, 0), b, X(c, 0), d)
    return f
