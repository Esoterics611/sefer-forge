#!/usr/bin/env python3
"""The figures of סודות מורה הנבוכים (discourse 011), drawn by code: black and greys, Hebrew, right to left.

    python scripts/moreh-figures.py      → discourses/011-sodot-hamoreh/volume-1/figures/*.svg

mitnabim     the letters of בנים אתם moved to מתנבאים (חיי הנפש 4.6)
brothers     קין, הבל ושת (חיי הנפש 4.5) and the three powers of the soul (the Guide II:10)
grasps       the three grasps and the three joinings of חיי הנפש 3.3
lamud        the letters of צלם ודמות moved to למוד מצות (סתרי תורה 3.4), each letter's line computed
"""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "discourses" / "011-sodot-hamoreh" / "volume-1" / "figures"
VAL = dict(zip("אבגדהוזחטיכלמנסעפצקרשתךםןףץ", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300,
                                               400, 20, 40, 50, 80, 90]))
PLAIN = str.maketrans("ךםןףץ", "כמנפצ")
INK, SOFT, PALE = "#111", "#777", "#e8e8e8"


def text(x, y, s, size=15, bold=False, fill=INK, anchor="middle"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" direction="rtl" fill="{fill}"'
            f'{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="Frank Ruhl Libre, David Libre, serif">\n' + "\n".join(body) + "\n</svg>\n")


def turn(a, b, total, w=None):
    """The letters of a moved to b, a line for each letter."""
    assert sorted(a.replace(" ", "").translate(PLAIN)) == sorted(b.replace(" ", "").translate(PLAIN))
    assert sum(VAL.get(c, 0) for c in a) == sum(VAL.get(c, 0) for c in b) == total
    w, step, size = w or 38 * 2 + 48 * (len(a.replace(" ", "")) - 1) + 22 * max(a.count(" "), b.count(" ")), 48, 36
    def places(s, y):
        x, out = w - 38, []
        for c in s:
            if c == " ":
                x -= 22
                continue
            out.append((c, x, y))
            x -= step
        return out
    top, low = places(a, 44), places(b, 190)
    body, used = [], set()
    for c, x, y in top:
        k = next(i for i, (d, _, _) in enumerate(low) if i not in used and d.translate(PLAIN) == c.translate(PLAIN))
        used.add(k)
        body.append(f'<line x1="{x}" y1="{y + size / 2}" x2="{low[k][1]}" y2="{low[k][2] - size / 2}" stroke="{SOFT}" stroke-width="1.1"/>')
    for row, fill, ly in ((top, "white", -26), (low, PALE, 34)):
        for c, x, y in row:
            body.append(f'<rect x="{x - size / 2}" y="{y - size / 2}" width="{size}" height="{size}" fill="{fill}" stroke="{INK}" stroke-width="0.9"/>')
            body.append(text(x, y + 8, c, 23, True))
            body.append(text(x, y + ly, VAL[c], 12, fill="#444"))
    return svg(w, 236, body)


def lamud():
    return turn("צלם ודמות", "למוד מצות", 616, 470)


def mitnabim():
    return turn("בנים אתם", "מתנבאים", 543)


def brothers():
    """קין, הבל ושת by the words of חיי הנפש 4.5, over the powers of the soul in the Guide II:10."""
    w, body = 470, []
    cols = [(385, "קין", ["עובד אדמה", "כוחותיו מתים,", "אך הם בעלי צמיחה"], "הנפש הצומחת"),
            (235, "הבל", ["רועה צאן", "כוחותיו חיים עמו"], "הנפש החיה"),
            (85, "שת", ["נולד בצלם", "בו התקיים המציאות"], "הנפש המדברת")]
    body.append(f'<rect x="175" y="6" width="120" height="30" fill="white" stroke="{INK}" stroke-width="0.9"/>')
    body.append(text(235, 27, "אדם וחוה", 17, True))
    for x, name, says, power in cols:
        strong = name == "שת"
        body.append(f'<path d="M235 36 V52 H{x} V68" fill="none" stroke="{INK}" stroke-width="0.9"/>')
        body.append(f'<rect x="{x - 66}" y="68" width="132" height="98" fill="{PALE if strong else "white"}" stroke="{INK}" stroke-width="0.9"/>')
        body.append(text(x, 92, name, 20, True))
        for i, t in enumerate(says):
            body.append(text(x, 114 + i * 18, t, 13))
        body.append(f'<line x1="{x}" y1="166" x2="{x}" y2="184" stroke="{SOFT}" stroke-width="0.9" stroke-dasharray="3 3"/>')
        body.append(text(x, 202, power, 14.5, True))
    return svg(w, 214, body)


def grasps():
    w, body = 470, []
    rows = [("שכל", "צלם", "שכל", "נפש", "לא ייפרד", True), ("דמיון", "דמות", "צורה", "חומר", "ייפרד", False),
            ("הרגש", "", "איש", "אשתו", "ייפרד", False)]
    heads = [(405, "ההשגה"), (330, "שמה בתורה"), (190, "החיבור"), (52, "וסופו")]
    body += [text(x, 18, s, 13, fill="#444") for x, s in heads]
    for i, (g, name, p, q, end, one) in enumerate(rows):
        y = 58 + i * 66
        body.append(f'<line x1="8" y1="{y + 33}" x2="{w - 8}" y2="{y + 33}" stroke="#c9c9c9" stroke-width="0.8"/>' if i < 2 else "")
        body.append(text(405, y + 6, g, 19, True))
        body.append(text(330, y + 6, name or "—", 19, bool(name)))
        r = 27
        xs = (208, 172) if one else (226, 154)
        if not one:
            body.append(f'<line x1="{xs[1] + r}" y1="{y}" x2="{xs[0] - r}" y2="{y}" stroke="{INK}" stroke-width="1" stroke-dasharray="3 3"/>')
        for x in xs:
            body.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PALE if one else "white"}" fill-opacity="0.75" stroke="{INK}" stroke-width="0.9"/>')
        body.append(text(xs[0] + (9 if one else 0), y + 5, p, 14))
        body.append(text(xs[1] - (9 if one else 0), y + 5, q, 14))
        body.append(text(52, y + 5, end, 14))
    return svg(w, 232, body)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    FIGURES = (lamud, grasps, mitnabim, brothers)
    for f in FIGURES:
        (OUT / f"{f.__name__}.svg").write_text(f(), encoding="utf-8")
    print(len(FIGURES), "figures →", OUT)
