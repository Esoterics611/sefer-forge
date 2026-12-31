#!/usr/bin/env python3
"""The figures of סודות מורה הנבוכים (discourse 011), drawn by code: black and greys, Hebrew, right to left.

    python scripts/moreh-figures.py      → discourses/011-sodot-hamoreh/volume-<N>/figures/*.svg

mitnabim     the letters of בנים אתם moved to מתנבאים (חיי הנפש 4.6)
shefa        כי לא ישא לפשעכם turned to כי מלאך שפע לאיש (סתרי תורה 8.5)
tamireni     אל תמירני בו turned to יאמתני רב לו (סתרי תורה 8.5)
brothers     קין, הבל ושת (חיי הנפש 4.5) and the three powers of the soul (the Guide II:10)
camps        the four banners and the four faces (חיי הנפש 5.7-5.8)
mazalot      the twelve signs by element, and the pairs of day and night (סתרי תורה 5.7)
sibot        the near cause and the far cause (מורה א, סט)
tekufot      the year as one day, its four turnings (חיי הנפש 6.15)
tekiot       the three sounds of the shofar (סתרי תורה 6.13)
grasps       the three grasps and the three joinings of חיי הנפש 3.3
imma         אם מה turned to מם הא (חיי הנפש 12.7)
mieleh       מי אלה turned to אלהים (חיי הנפש 12.8)
chatzi       יוד הא turned to הוא די, and the Name made of it (חיי הנפש 13.4)
shalosh      the first six of the 72, from the three verses (סתרי תורה 13.15-13.16)
zachar       זכר ונקבה turned to ברכה ונזק (סתרי תורה 16.6)
bereshit     בראשית turned to שבראתי (סתרי תורה 2.7)
moznayim     the scales of עת קץ (סתרי תורה 2.9) with the tongue between (ספר יצירה ג:א)
shevach      the three forms of שב"ח: sunk, raised and flat, the ring, the wax and the ink (סתרי תורה 19.3)
esh          one heat of the fire, six works (the Guide I:53), the likeness סתרי תורה 20.3 points to
tishrei      the first twenty-two days of the year, the letters of יהו"א (חיי הנפש 21.2)
sulam        the overflow from the Active Intellect down to the written form, and back (סתרי תורה 29.4)
lashon       לשון הקדש: the ל two letters, כ and י; the outer letters שכינה, the inner קדוש (סתרי תורה 29.14)
shinin       the two shins of the head tefillin, of three heads and of four (חיי הנפש 32.5)
zricha       where the sun rises along the east through the year, in four walks (סתרי תורה 32.6)
merkava      what Ezekiel saw, from above down, and the order of his three visions (סתרי תורה 32.9-32.10)
shirot       the two ways the songs are laid: half-brick over half-brick, or half-brick over brick (סתרי תורה 36.4)
chesek       seven steps, from desire to life eternal (חיי הנפש 40.8)
gan          the cover of the whole book: the Guide's 177 chapters round about, גן עדן, the 36 secrets in three rings, and in the
             middle עץ החיים, זיו אחד (סתרי תורה 40.17)
rayon        the eye, the sun and the book, in potential and in act (סתרי תורה 18.5)
tnuot        the three motions (סתרי תורה 11.2; the Guide II:24)
tarshish     כתרשיש turned to כתרי שש (סתרי תורה 11.3)
kanfayim     שש כנפים turned to כשש פנים (סתרי תורה 11.3)
shabtahu     שבתהו turned to השבות (סתרי תורה 11.7)
mayim        the front of the pamphlet on צלם ודמות: the word אדם over water, and what the water gives back (חיי הנפש 3.3, "בראותך אדם ...
             במים", "דומה לו אבל אינו הוא"); its letters are outlines of Frank Ruhl Libre, so the drawing needs no font
lamud        the letters of צלם ודמות moved to למוד מצות (סתרי תורה 3.4), each letter's line computed
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "discourses" / "011-sodot-hamoreh"
VAL = dict(zip("אבגדהוזחטיכלמנסעפצקרשתךםןףץ", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300,
                                               400, 20, 40, 50, 80, 90]))
PLAIN = str.maketrans("ךםןףץ", "כמנפצ")
INK, SOFT, PALE = "#111", "#777", "#e8e8e8"
HEB = [""] + "א ב ג ד ה ו ז ח ט י יא יב יג יד טו טז יז יח יט כ כא כב".split()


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


def ofanim():
    return turn("פנים ואחור", "רוח אופנים", 401)


def nifalim():
    return turn("אחרים על פני", "נפעלים אחרי", 499)


def tarshish():
    return turn("כתרשיש", "כתרי שש", 1230)


def kanfayim():
    return turn("שש כנפים", "כשש פנים", 800)


def shabtahu():
    return turn("שבתהו", "השבות", 713)


def imma():
    return turn("אם מה", "מם הא", 86)


def mieleh():
    return turn("מי אלה", "אלהים", 86)


def chatzi():
    """יו"ד ה"א: ד and א joined are ה, and the four letters are the Name (חיי הנפש 13.4)."""
    assert VAL["ד"] + VAL["א"] == VAL["ה"] and sum(VAL[c] for c in "יודהא") == 26
    w, body = 330, []
    top = [(c, 285 - 60 * i) for i, c in enumerate("יודהא")]
    low = [(c, 255 - 60 * i) for i, c in enumerate("יהוה")]
    to = {0: 0, 1: 2, 3: 1, 2: 3, 4: 3}                                 # י to י, ו to ו, ה to ה, and ד with א to the last ה
    for i, (c, x) in enumerate(top):
        hot = c in "דא"
        body.append(f'<line x1="{x}" y1="56" x2="{low[to[i]][1]}" y2="142" stroke="{INK if hot else SOFT}" stroke-width="{1.8 if hot else 1}"/>')
    for row, y, ly in ((top, 38, 14), (low, 160, 192)):
        for i, (c, x) in enumerate(row):
            hot = (row is top and c in "דא") or (row is low and i == 3)
            body.append(f'<rect x="{x - 18}" y="{y - 18}" width="36" height="36" fill="{PALE if hot else "white"}" stroke="{INK}" stroke-width="0.9"/>')
            body.append(text(x, y + 8, c, 23, True))
            body.append(text(x, ly, VAL[c], 12, fill="#444"))
    return svg(w, 200, body)


def shalosh():
    """The heads of the three verses, the middle one read from its end, and the names they give together."""
    a, b, c = ("ויסעמל", "הלילהל", "ויטמשה")
    names = [x + y + z for x, y, z in zip(a, b, c)]
    assert names == ["והו", "ילי", "סיט", "עלמ", "מהש", "ללה"], names
    w, body = 470, []
    for r, (row, says) in enumerate(((a, "ויסע, ישר"), (b, "ויבא, הפוך"), (c, "ויט, ישר"))):
        y = 34 + 48 * r
        body.append(text(462, y + 6, says, 14, anchor="start"))
        for i, ch in enumerate(row):
            x = 340 - 58 * i
            body.append(text(x, y + 8, ch, 23, True))
    for i, n in enumerate(names):
        x = 340 - 58 * i
        body.append(f'<rect x="{x - 21}" y="8" width="42" height="148" fill="none" stroke="{INK}" stroke-width="0.9"/>')
        body.append(text(x, 188, n[:-1] + n[-1].replace("מ", "ם") if n != "מהש" else n, 19, True))
    body.append(text(462, 187, "השם", 14, anchor="start"))
    return svg(w, 200, body)


def zachar():
    return turn("זכר ונקבה", "ברכה ונזק", 390)


def bereshit():
    return turn("בראשית", "שבראתי", 913)


def moznayim():
    """The two pans level and the tongue between them; the words are one number."""
    value = lambda t: sum(VAL.get(c, 0) for c in t)
    assert value("כף זכות וכף חובה") == value("עת קץ") == value("משקל נעלם") == 660
    w, mid, body = 470, 235, []
    body.append(f'<line x1="75" y1="52" x2="395" y2="52" stroke="{INK}" stroke-width="2.4"/>')
    body.append(f'<path d="M{mid - 6} 52 L{mid} 20 L{mid + 6} 52 Z" fill="{INK}"/>')
    body.append(f'<line x1="{mid}" y1="52" x2="{mid}" y2="176" stroke="{INK}" stroke-width="2.4"/>')
    body.append(f'<line x1="{mid - 48}" y1="176" x2="{mid + 48}" y2="176" stroke="{INK}" stroke-width="2.4"/>')
    for x, word in ((395, "כף זכות"), (75, "כף חובה")):
        body.append(f'<path d="M{x - 58} 118 L{x} 52 L{x + 58} 118" fill="none" stroke="{SOFT}" stroke-width="1"/>')
        body.append(f'<path d="M{x - 62} 118 H{x + 62} Q{x} 152 {x - 62} 118 Z" fill="{PALE}" stroke="{INK}" stroke-width="1"/>')
        body.append(text(x, 108, word, 19, True))
    body.append(text(mid, 13, "לשון חק", 14))
    body.append(text(mid, 200, "עת קץ", 19, True))
    return svg(w, 208, body)


def tnuot():
    """From the middle, to the middle, round the middle, and the causes of each (סתרי תורה 11.2)."""
    from math import cos, pi, sin
    w, h, y, r = 470, 176, 74, 46
    body = []
    for x, name, kind in ((400, "מן האמצע", "out"), (236, "אל האמצע", "in"), (72, "סביב האמצע", "round")):
        body.append(f'<circle cx="{x}" cy="{y}" r="3.6" fill="{INK}"/>')
        if kind == "round":
            body.append(f'<path d="M {x + r} {y} A {r} {r} 0 1 0 {x + r * cos(pi / 7):.1f} {y + r * sin(pi / 7):.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
            body.append(f'<path d="M {x + r} {y - 2} l -6 10 l 11 1 Z" fill="{INK}" transform="rotate(180 {x + r} {y + 2})"/>')
        else:
            for k in range(4):
                c, s = round(cos(k * pi / 2)), round(sin(k * pi / 2))
                a, b = (11, r - 8) if kind == "out" else (r, 19)
                body.append(f'<line x1="{x + a * c}" y1="{y + a * s}" x2="{x + b * c}" y2="{y + b * s}" stroke="{INK}" stroke-width="1.6"/>')
                tip = r if kind == "out" else 10
                body.append(f'<path d="M {x + tip * c} {y + tip * s} L {x + b * c - 5 * s} {y + b * s + 5 * c} L {x + b * c + 5 * s} {y + b * s - 5 * c} Z" fill="{INK}"/>')
        body.append(text(x, y + r + 30, name, 16, True))
        body.append(text(x, y + r + 48, "סיבובית" if kind == "round" else "ישרה", 12.5, fill="#333"))
    return svg(w, h, body)


def shefa():
    return turn("כי לא ישא לפשעכם", "כי מלאך שפע לאיש", 912)


def tamireni():
    return turn("אל תמירני בו", "יאמתני רב לו", 749)


def brothers(under=("הנפש הצומחת", "הנפש החיה", "הנפש המדברת")):
    """קין, הבל ושת by the words of חיי הנפש 4.5, over the powers of the soul in the Guide II:10 (the matching is ours; the pamphlet sets under them only his own
    words: its critic, 2026-12-30)."""
    w, body = 470, []
    cols = [(385, "קין", ["עובד אדמה", "כוחותיו מתים,", "אך הם בעלי צמיחה"], under[0]),
            (235, "הבל", ["רועה צאן", "כוחותיו חיים עמו"], under[1]),
            (85, "שת", ["נולד בצלם", "בו התקיים המציאות"], under[2])]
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


def camps():
    """The four banners round the camp of the Levites, and the faces of the living beings (חיי הנפש 5.7-5.8)."""
    w, h, c = 470, 330, (235, 165)
    body = [f'<rect x="{c[0] - 58}" y="{c[1] - 34}" width="116" height="68" fill="{PALE}" stroke="{INK}" stroke-width="0.9"/>',
            text(c[0], c[1] - 3, "מחנה הלויים", 15, True), text(c[0], c[1] + 18, "תוך המחנות", 12.5, fill="#444")]
    for x, y, side, tribe, face in ((235, 46, "צפון", "דן", "אדם"), (404, 165, "מזרח", "יהודה", "אריה"),
                                    (235, 284, "דרום", "ראובן", "נשר"), (66, 165, "מערב", "אפרים", "שור")):
        body.append(f'<rect x="{x - 58}" y="{y - 38}" width="116" height="76" fill="white" stroke="{INK}" stroke-width="0.9"/>')
        body.append(text(x, y - 18, side, 12.5, fill="#444"))
        body.append(text(x, y + 5, "פני " + face, 18, True))
        body.append(text(x, y + 27, "דגל " + tribe, 14))
        (x1, y1), (x2, y2) = ((x, y + 38), (x, c[1] - 34)) if y < 100 else ((x, y - 38), (x, c[1] + 34)) if y > 230 else \
            ((x - 58, y), (c[0] + 58, y)) if x > 235 else ((x + 58, y), (c[0] - 58, y))
        body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{SOFT}" stroke-width="1"/>')
    return svg(w, h, body)


SIGNS = ["טלה", "שור", "תאומים", "סרטן", "אריה", "בתולה", "מאזנים", "עקרב", "קשת", "גדי", "דלי", "דגים"]
ELEMENT = ["אש", "עפר", "רוח", "מים"]


def mazalot():
    """The twelve signs by the four elements, and the pairs whose day is the other's night (סתרי תורה 5.7)."""
    from math import cos, pi, sin
    for el, trio in (("אש", "טאק"), ("עפר", "שבג"), ("רוח", "תמד"), ("מים", "סעד")):          # his four words
        assert [SIGNS[i][0] for i in range(ELEMENT.index(el), 12, 4)] == list(trio), el
    # day and night change places between two signs as far on either side of the equinox that opens מאזנים, or טלה
    pairs = [(5, 6), (4, 7), (11, 0), (10, 1), (8, 3), (9, 2)]
    for a, b in pairs:
        assert abs(sin(pi / 6 * (a + 0.5)) + sin(pi / 6 * (b + 0.5))) < 1e-9
    w, r, c = 470, 128, (235, 158)
    at = lambda i, q: (c[0] + q * cos(-pi / 12 - i * pi / 6), c[1] - q * sin(-pi / 12 - i * pi / 6) * -1)      # noqa: E731
    fills = {"אש": "#cfcfcf", "עפר": "white", "רוח": "#e8e8e8", "מים": "#f6f6f6"}
    body = []
    for a, b in pairs:
        (x1, y1), (x2, y2) = at(a, r - 27), at(b, r - 27)
        body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{SOFT}" stroke-width="1"/>')
    for i, s in enumerate(SIGNS):
        x, y = at(i, r)
        el = ELEMENT[i % 4]
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="27" fill="{fills[el]}" stroke="{INK}" stroke-width="0.9"/>')
        body.append(text(x, y + 1, s, 13.5, True))
        body.append(text(x, y + 16, el, 11, fill="#333"))
    return svg(w, 316, body)


def sibot():
    """The chain of movers of the Guide 1.69: ה moves ד, ד moves ג, ג moves ב, ב moves א."""
    w, h, y = 470, 120, 58
    body, xs = [], [410, 322, 234, 146, 58]
    for x, letter in zip(xs, "הדגבא"):
        first = letter == "ה"
        body.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{PALE if first else "white"}" stroke="{INK}" stroke-width="{1.8 if first else 0.9}"/>')
        body.append(text(x, y + 7, letter, 20, True))
    for a, b in zip(xs, xs[1:]):
        body.append(f'<line x1="{a - 24}" y1="{y}" x2="{b + 32}" y2="{y}" stroke="{INK}" stroke-width="1.3"/>')
        body.append(f'<path d="M {b + 25} {y} l 9 -5 l 0 10 Z" fill="{INK}"/>')
        body.append(text((a + b) / 2, y - 9, "מניע", 11.5, fill="#444"))
    body.append(text(xs[0], y + 44, "הסיבה הרחוקה", 13, True))
    body.append(text(xs[3], y + 44, "הסיבה הקרובה", 13, True))
    return svg(w, h, body)


def tekufot():
    """The year as one day: the four turnings at its four quarters (חיי הנפש 6.15)."""
    w, h, c, q = 470, 270, (235, 135), 92
    body = [f'<path d="M {c[0] - q} {c[1]} A {q} {q} 0 0 1 {c[0] + q} {c[1]} Z" fill="white" stroke="{INK}" stroke-width="1"/>',
            f'<path d="M {c[0] - q} {c[1]} A {q} {q} 0 0 0 {c[0] + q} {c[1]} Z" fill="#cfcfcf" stroke="{INK}" stroke-width="1"/>',
            text(c[0], c[1] - 34, "יום", 20, True), text(c[0], c[1] + 48, "לילה", 20, True)]
    for x, y, month, hour in ((c[0] + q + 52, c[1], "ניסן", "ראש היום"), (c[0], 20, "תמוז", "חצי היום"),
                              (c[0] - q - 52, c[1], "תשרי", "ראש הלילה"), (c[0], h - 20, "טבת", "חצי הלילה")):
        body.append(text(x, y - 1, month, 16, True))
        body.append(text(x, y + 15, hour, 12, fill="#333"))
    for x, y in ((c[0] + q, c[1]), (c[0], c[1] - q), (c[0] - q, c[1]), (c[0], c[1] + q)):
        body.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>')
    return svg(w, h, body)


def tekiot():
    """The sounds of the shofar as he draws them: a long line, three short ones, a wave (סתרי תורה 6.13)."""
    w, rows = 470, (("תש" + '"' + "ת", "תשת"), ("תשר" + '"' + "ת", "תשרת"), ("תר" + '"' + "ת", "תרת"))
    body, y = [], 34
    for name, order in rows:
        body.append(text(430, y + 5, name, 17, True))
        x = 385
        for s in order:
            if s == "ת":
                body.append(f'<line x1="{x}" y1="{y}" x2="{x - 72}" y2="{y}" stroke="{INK}" stroke-width="2.6"/>')
                body.append(text(x - 36, y + 22, "תקיעה", 11.5, fill="#333"))
            elif s == "ש":
                for k in range(3):
                    body.append(f'<line x1="{x - 26 * k}" y1="{y}" x2="{x - 26 * k - 20}" y2="{y}" stroke="{INK}" stroke-width="2.6"/>')
                body.append(text(x - 36, y + 22, "שברים", 11.5, fill="#333"))
            else:
                d = f"M {x} {y}" + "".join(f" q -4 {-9 if k % 2 == 0 else 9} -8 0" for k in range(9))
                body.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
                body.append(text(x - 36, y + 22, "תרועה", 11.5, fill="#333"))
            x -= 94
        y += 62
    assert sum(len(o) for _, o in rows) == 10                       # his count: 6, 2 and 2
    return svg(w, 190, body)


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


def rayon():
    """The eye, the sun and the book: three things in potential; the bar taken away, one act in the three."""
    w, body = 470, []
    def eye(x, y):
        return (f'<path d="M{x - 30} {y} Q{x} {y - 26} {x + 30} {y} Q{x} {y + 26} {x - 30} {y} Z" fill="white" stroke="{INK}" stroke-width="1.2"/>'
                f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}"/>')
    def sun(x, y, shining):
        rays = "".join(f'<line x1="{x + 17 * c}" y1="{y + 17 * d}" x2="{x + 25 * c}" y2="{y + 25 * d}" stroke="{INK}" stroke-width="1.1"/>'
                       for c, d in ((1, 0), (0, -1), (-1, 0), (.7, .7), (.7, -.7), (-.7, .7), (-.7, -.7), (0, 1)))
        return f'<circle cx="{x}" cy="{y}" r="13" fill="{"white" if shining else PALE}" stroke="{INK}" stroke-width="1.2"/>' + rays
    def book(x, y):
        return (f'<path d="M{x} {y - 16} Q{x - 16} {y - 24} {x - 32} {y - 16} V{y + 16} Q{x - 16} {y + 8} {x} {y + 16} Q{x + 16} {y + 8} {x + 32} {y + 16} V{y - 16} '
                f'Q{x + 16} {y - 24} {x} {y - 16} V{y + 16}" fill="white" stroke="{INK}" stroke-width="1.2"/>')
    for row, (cx, head, tags) in enumerate(((352, "בכח", ("רואה בכח", "נראה בכח")), (118, "בפועל", ("רואה", "נראה")))):
        acts = row == 1
        body.append(text(cx, 18, head, 17, True))
        sx, sy, ex, bx, y = cx, 62, cx + 66, cx - 66, 168
        dash = "" if acts else ' stroke-dasharray="3 4"'
        tone = INK if acts else "#aaa"
        body.append(f'<line x1="{sx + 14}" y1="{sy + 24}" x2="{ex - 8}" y2="{y - 20}" stroke="{tone}" stroke-width="1.2"{dash}/>')
        body.append(f'<line x1="{sx - 14}" y1="{sy + 24}" x2="{bx + 8}" y2="{y - 26}" stroke="{tone}" stroke-width="1.2"{dash}/>')
        body.append(f'<line x1="{ex - 33}" y1="{y}" x2="{bx + 36}" y2="{y}" stroke="{tone}" stroke-width="1.2"{dash}/>')
        body += [sun(sx, sy, acts), eye(ex, y), book(bx, y)]
        if not acts:
            body.append(f'<rect x="{sx - 52}" y="{sy + 34}" width="104" height="20" fill="{INK}"/>')
            body.append(text(sx, sy + 49, "המונע", 14, True, "white"))
        body.append(text(ex, y + 40, tags[0], 14))
        body.append(text(bx, y + 40, tags[1], 14))
    body.append(f'<line x1="235" y1="10" x2="235" y2="212" stroke="#c9c9c9" stroke-width="0.8"/>')
    return svg(w, 218, body)


def shevach():
    """Cross-sections: the ring's raised form sinks in the wax, its sunk form rises in it, and ink lies flat on parchment."""
    w, body = 560, []
    def block(cx, top, h, bump, fill, down):
        """a block whose lower (`down`) or upper edge carries a form: bump > 0 stands out of it, < 0 goes into it"""
        l, r, b, y = cx - 70, cx + 70, 24, top + h if down else top
        e = y + bump if down else y - bump
        edge = f'L{r if down else l} {y} L{cx + (b if down else -b)} {y} L{cx + (b if down else -b)} {e} L{cx - (b if down else -b)} {e} L{cx - (b if down else -b)} {y} L{l if down else r} {y}'
        far = top if down else top + h
        return f'<path d="M{r if down else l} {far} {edge} L{l if down else r} {far} Z" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>'
    for cx, head, up, bump in ((472, "שוקעת", "הטבעת בולטת", 14), (280, "בולטת", "הטבעת שוקעת", -14)):
        body += [text(cx, 18, up, 13, fill=SOFT), block(cx, 28, 30, bump, "#cfcfcf", True), block(cx, 92, 34, -bump, PALE, False),
                 text(cx, 150, head, 17, True), text(cx, 168, "בשעווה", 13, fill=SOFT)]
    cx = 88
    body += [text(cx, 74, "דיו", 13, fill=SOFT), f'<rect x="{cx - 24}" y="88" width="48" height="4" fill="{INK}"/>',
             f'<rect x="{cx - 70}" y="92" width="140" height="8" fill="white" stroke="{INK}" stroke-width="1.2"/>',
             text(cx, 150, "חלקה", 17, True), text(cx, 168, "על הקלף", 13, fill=SOFT)]
    return svg(w, 176, body)


def esh():
    """One quality, the heat, and the six different works the things that receive it show."""
    w, h, cx, cy = 480, 196, 240, 98
    body = []
    for x, y, s, anchor in ((400, 34, "מתיך", "start"), (430, 98, "מקפיא", "start"), (400, 162, "מבשל", "start"),
                            (80, 34, "שורף", "end"), (50, 98, "מלבין", "end"), (80, 162, "משחיר", "end")):
        d = 1 if x > cx else -1
        ex, ey = x - d * 34, y
        dx, dy = ex - cx, ey - cy
        n = (dx * dx + dy * dy) ** .5
        sx, sy = cx + dx / n * 34, cy + dy / n * 34
        body.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex - d * 6:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="1.2"/>')
        ux, uy = dx / n, dy / n
        tx, ty = ex - d * 6, ey
        body.append(f'<path d="M{tx:.1f} {ty:.1f} L{tx - 10 * ux - 5 * uy:.1f} {ty - 10 * uy + 5 * ux:.1f} L{tx - 10 * ux + 5 * uy:.1f} {ty - 10 * uy - 5 * ux:.1f} Z" fill="{INK}"/>')
        body.append(text(x, y + 6, s, 17))
    body += [f'<circle cx="{cx}" cy="{cy}" r="32" fill="{PALE}" stroke="{INK}" stroke-width="1.4"/>', text(cx, cy + 7, "החום", 19, True)]
    return svg(w, h, body)


def tishrei():
    """From the first of Tishrei to the twenty-second: ten days, five, six and one, the letters יהו and א."""
    step, x0, y = 24, 596, 52
    body = []
    marks = {1: "ראש השנה", 10: "כיפור", 15: "סוכות", 21: "ערבה", 22: "שמחת תורה"}
    for d in range(1, 23):
        x = x0 - step * d
        body.append(f'<rect x="{x}" y="{y}" width="{step}" height="26" fill="{PALE if d in marks else "white"}" stroke="{INK}" stroke-width="1"/>')
        body.append(text(x + step / 2, y + 18, HEB[d], 12, d in marks))
    at = {1: (x0 - 30, 40), 10: (x0 - step * 9.5, 40), 15: (x0 - step * 14.5, 40), 21: (x0 - step * 20.2, 24), 22: (x0 - step * 21.5 - 24, 40)}
    for d, s in marks.items():
        body.append(text(*at[d], s, 12, fill=SOFT))
    body.append(f'<line x1="{x0 - step * 20.5}" y1="28" x2="{x0 - step * 20.5}" y2="50" stroke="{SOFT}" stroke-width="0.8"/>')
    for a, b, letter in ((1, 10, "י"), (11, 15, "ה"), (16, 21, "ו"), (22, 22, "א")):
        r, l = x0 - step * (a - 1) - 2, x0 - step * b + 2
        body.append(f'<path d="M{r} 84 V92 H{l} V84" fill="none" stroke="{INK}" stroke-width="1.1"/>')
        body.append(text((r + l) / 2, 116, letter, 22, True))
    return svg(602, 130, body)


def sulam():
    """The stations of the inner speech, down from the Active Intellect to the letters written in a book, and up again."""
    names = ["השכל הפועל", "הנבואי", "הדיבור הפנימי", "המדמה", "המתעורר", "ההרגשי", "הציורי, הכתוב בספר"]
    w, step, body = 400, 40, []
    for k, n in enumerate(names):
        y = 12 + step * k
        body.append(f'<rect x="100" y="{y}" width="200" height="28" fill="{PALE if k in (0, len(names) - 1) else "white"}" stroke="{INK}" stroke-width="1.1"/>')
        body.append(text(200, y + 20, n, 16, k in (0, len(names) - 1)))
    top, end = 20, 12 + step * (len(names) - 1) + 20
    for x, a, b, s in ((340, top, end, "יורד"), (60, end, top, "ועולה")):
        d = 1 if b > a else -1
        body.append(f'<line x1="{x}" y1="{a}" x2="{x}" y2="{b - 8 * d}" stroke="{INK}" stroke-width="1.4"/>')
        body.append(f'<path d="M{x} {b} L{x - 6} {b - 12 * d} L{x + 6} {b - 12 * d} Z" fill="{INK}"/>')
        body.append(text(x + (26 if x > 200 else -28), (a + b) / 2 + 5, s, 15))
    return svg(w, 12 + step * len(names), body)


def lashon():
    """The nine letters after the ל is opened to כ and י: the outer five make שכינה, the inner four קדוש."""
    row, w, size, step = "כישוןהקדש", 524, 38, 50
    outer = {0: 1, 1: 2, 4: 3, 5: 4, 8: 0}          # place in the row → place in שכינה
    inner = {2: 3, 3: 2, 6: 0, 7: 1}                 # → place in קדוש
    x = lambda k: w - 30 - step * k - size                                                       # noqa: E731
    def cell(px, y, c, dark):
        return (f'<rect x="{px}" y="{y}" width="{size}" height="{size}" fill="{PALE if dark else "white"}" stroke="{INK}" stroke-width="1.1"/>'
                + text(px + size / 2, y + 27, c, 22, True))
    body = [text((x(0) + x(1) + size) / 2, 26, "ל", 22, True)]
    body.append(f'<path d="M{x(0) + size} 42 V34 H{x(1)} V42" fill="none" stroke="{INK}" stroke-width="1"/>')
    for k, c in enumerate(row):
        body.append(cell(x(k), 46, c, k in outer))
    a = lambda j: w - 30 - step * j - size                                                       # noqa: E731
    b = lambda j: 30 + step * (3 - j)                                                            # noqa: E731
    lines = [(k, a(j)) for k, j in outer.items()] + [(k, b(j)) for k, j in inner.items()]
    for k, px in lines:
        body.append(f'<line x1="{x(k) + size / 2}" y1="{46 + size}" x2="{px + size / 2}" y2="154" stroke="{SOFT if k in inner else INK}" stroke-width="1"/>')
    for j, c in enumerate("שכינה"):
        body.append(cell(a(j), 154, c, True))
    for j, c in enumerate("קדוש"):
        body.append(cell(b(j), 154, c, False))
    assert sorted("שכינהקדוש") == sorted(row.replace("ן", "נ"))
    return svg(w, 198, body)


def shinin():
    """The letter ש with three heads and with four."""
    def shin(x0, n):
        step, top, base = 34, 16, 92
        w = step * (n - 1)
        out = [f'<path d="M{x0} {top} V{base - 14} Q{x0} {base} {x0 + 14} {base} H{x0 + w - 14} Q{x0 + w} {base} {x0 + w} {base - 14} V{top}" fill="none" stroke="{INK}" stroke-width="6"/>']
        out += [f'<line x1="{x0 + step * k}" y1="{top}" x2="{x0 + step * k}" y2="{base}" stroke="{INK}" stroke-width="6"/>' for k in range(1, n - 1)]
        out += [f'<rect x="{x0 + step * k - 9}" y="{top - 8}" width="18" height="14" fill="{INK}"/>' for k in range(n)]
        return "".join(out) + text(x0 + w / 2, base + 26, {3: "שלושה ראשים", 4: "ארבעה ראשים"}[n], 15)
    return svg(330, 124, [shin(200, 4), shin(40, 3)])


def zricha():
    """The horizon of the east, the north on the left of one who faces it: the sun's rising goes to its end and returns, twice in the year."""
    w, y, left, mid, right = 560, 92, 60, 280, 500
    body = [f'<line x1="{left - 40}" y1="{y}" x2="{right + 40}" y2="{y}" stroke="{INK}" stroke-width="1.4"/>',
            text(left - 40, y - 8, "צפון", 14, anchor="end"), text(right + 40, y - 8, "דרום", 14, anchor="start")]
    for x, name, day in ((left, "תמוז", "היום ארוך"), (mid, "ניסן, תשרי", "היום והלילה שווים"), (right, "טבת", "הלילה ארוך")):
        body.append(f'<path d="M{x - 15} {y} A15 15 0 0 1 {x + 15} {y} Z" fill="{PALE}" stroke="{INK}" stroke-width="1.2"/>')
        body.append(text(x, y + 22, name, 15, True) + text(x, y + 42, day, 13))
    def walk(a, b, up, label):
        d = 1 if b > a else -1
        h = 34 if up else 62
        x1, x2 = a + 22 * d, b - 22 * d
        return (f'<line x1="{x1}" y1="{h}" x2="{x2 - 8 * d}" y2="{h}" stroke="{INK}" stroke-width="1.2"/>'
                f'<path d="M{x2} {h} L{x2 - 11 * d} {h - 5} L{x2 - 11 * d} {h + 5} Z" fill="{INK}"/>' + text((a + b) / 2, h - 7, label, 13))
    body += [walk(mid, left, True, "מניסן עד תמוז"), walk(left, mid, False, "מתמוז עד תשרי"), walk(mid, right, True, "מתשרי עד טבת"), walk(right, mid, False, "מטבת עד ניסן")]
    return svg(w, 142, body)


def merkava():
    """From above: the man on the throne, parted at the loins; the throne; the firmament; the living beings; the wheels."""
    rows = [("ממתניו ולמעלה", "כעין החשמל", True), ("ממתניו ולמטה", "כמראה אש ונוגה", True), ("דמות כסא", "כמראה אבן ספיר", False),
            ("רקיע", "כעין הקרח הנורא", False), ("ארבע חיות", "כעין נחושת קלל", True), ("ארבעה אופנים", "כעין תרשיש", True)]
    step, x, bw, body = 38, 150, 270, []
    for k, (name, like, shade) in enumerate(rows):
        y = 6 + step * k + (10 if k >= 4 else 0) + (10 if k >= 5 else 0)
        body.append(f'<rect x="{x}" y="{y}" width="{bw}" height="30" fill="{PALE if shade else "white"}" stroke="{INK}" stroke-width="1.1"/>')
        body.append(text(x + bw - 10, y + 21, name, 16, True, anchor="start") + text(x + 10, y + 21, like, 14, anchor="end"))
    for a, b, name in ((6, 6 + step * 3 + 30, "השלישית"), (6 + step * 4 + 10, 6 + step * 4 + 40, "הראשונה"), (6 + step * 5 + 20, 6 + step * 5 + 50, "השנייה")):
        body.append(f'<path d="M{x - 10} {a} H{x - 18} V{b} H{x - 10}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
        body.append(text(x - 26, (a + b) / 2 + 5, "ההשגה " + name, 14, anchor="start"))
    return svg(440, 6 + step * 6 + 20, body)


def shirot():
    """The two ways of laying a song: like over like, and each over the other."""
    body, cw, ch = [], 62, 24
    for x0, turned in ((236, False), (8, True)):
        for r in range(4):
            for c in range(3):
                half = (c + (r if turned else 0)) % 2 == 0
                x, y = x0 + cw * (2 - c), 6 + ch * r
                body.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{PALE if half else "white"}" stroke="{INK}" stroke-width="1"/>')
                body.append(text(x + cw / 2, y + 17, "אריח" if half else "לבנה", 13))
    return svg(430, 108, body)


def chesek():
    """Seven steps, each brought by the one before it."""
    names = ["חשק", "לימוד", "דיבור", "שכל", "נבואה", "מציאת חן", "חיי עד"]
    w, dx, dy, right, base = 480, 66, 26, 474, 208
    pts, body = [(right, base)], []
    for k in range(len(names)):
        x, y = right - dx * k, base - 24 - dy * k
        pts += [(x, y), (x - dx, y)]
        body.append(text(x - dx / 2, y - 7, names[k], 15, k in (0, len(names) - 1)))
    pts.append((right - dx * len(names), base))
    path = "M" + " L".join(f"{x} {y}" for x, y in pts) + " Z"
    return svg(w, base + 6, [f'<path d="{path}" fill="{PALE}" stroke="{INK}" stroke-width="1.3"/>'] + body)


def titles(v):
    """The secrets of a volume by their chapters' own headings, a name broken into two lines where it is long."""
    names = [f.read_text(encoding="utf-8").split("\n", 1)[0].lstrip("# ").strip() for f in sorted((OUT / f"volume-{v}").glob("[0-9][0-9]-*.md"))[1:]]
    def two(t):
        w = t.split()
        cut = min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(" ".join(w[k:]))), default=0) if len(t) > 7 and len(w) > 1 else 0
        return [" ".join(w[:cut]), " ".join(w[cut:])] if cut else [t]
    return [two(t) for t in names]


def gan():
    """The Guide a garden of 177 leaves in its three parts (75, 48, 54, as he counts them); in it the 36 secrets, part by part inward; the tree in the middle."""
    c, body = 320.0, []
    val = lambda t: sum(VAL.get(x, 0) for x in t)                                                                        # noqa: E731
    parts, rings = (75, 48, 54), [titles(v) for v in (1, 2, 3)]
    assert sum(parts) == val("גן עדן") == 177 and sum(map(len, rings)) == val("זיו אחד") == val("אלה") == 36
    place = lambda a, r: (c + r * math.sin(math.radians(-a)), c - r * math.cos(math.radians(a)))      # from the top, to the left        # noqa: E731
    gap, n = 2.4, 0
    leaf = (360 - 3 * gap) / 177
    a = gap / 2
    for k in parts:                                    # a leaf for each chapter, the parts a little apart
        for _ in range(k):
            x, y = place(a + leaf / 2, 306)
            body.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.9" ry="10" fill="{"#fff" if n % 2 else PALE}" stroke="{INK}" stroke-width="0.7" '
                        f'transform="rotate({-(a + leaf / 2):.2f} {x:.1f} {y:.1f})"/>')
            a, n = a + leaf, n + 1
        a += gap
    edges = (288, 222, 156, 92)
    for r in edges:
        body.append(f'<circle cx="{c}" cy="{c}" r="{r}" fill="{PALE if r == 92 else "none"}" stroke="{INK}" stroke-width="{1.4 if r in (288, 92) else 0.8}"/>')
    for names, r1, r0, size in zip(rings, edges, edges[1:], (15.5, 14, 12.5)):
        step = 360 / len(names)
        for i, lines in enumerate(names):
            (x1, y1), (x0, y0) = place(i * step, r1), place(i * step, r0)
            body.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{SOFT}" stroke-width="0.6"/>')
            mid = (i + 0.5) * step
            up = mid <= 90 or mid >= 270
            x, y = place(mid, (r0 + r1) / 2)
            turn_ = -mid if up else 180 - mid
            for j, t in enumerate(lines):
                dy = (j - (len(lines) - 1) / 2) * size * 1.15 + size * 0.33
                body.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn_:.2f})">{text(0, dy, t, size, True)}</g>')
    body += [text(c, c - 4, "עץ החיים", 34, True), text(c, c + 32, "זיו אחד", 21)]
    return svg(640, 640, body)


def outline(word, size, cx, base):
    """The word's letters as closed lines of points, right to left, centred on cx, standing on y = base."""
    import subprocess
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from fontTools.ttLib import TTFont
    f = TTFont(subprocess.run(["fc-match", "-f", "%{file}", "Frank Ruhl Libre:bold"], capture_output=True, text=True, check=True).stdout)
    if "wght" in {a.axisTag for a in getattr(f.get("fvar"), "axes", [])}:
        from fontTools.varLib.instancer import instantiateVariableFont
        f = instantiateVariableFont(f, {"wght": 700})
    gs, cmap, k = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
    wide = sum(gs[cmap[ord(c)]].width for c in word) * k
    x, out = cx + wide / 2, []
    for c in word:
        x -= gs[cmap[ord(c)]].width * k
        pen = DecomposingRecordingPen(gs)
        gs[cmap[ord(c)]].draw(pen)
        at, line = None, []
        def curve(pts):                                # any Bézier, by de Casteljau, in short steps
            for i in range(1, 25):
                p, t = [at, *pts], i / 24
                while len(p) > 1:
                    p = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(p, p[1:])]
                line.append(p[0])
        for op, args in pen.value:
            if op == "moveTo":
                line = [args[0]]
            elif op == "qCurveTo":
                off = list(args)
                for i, p in enumerate(off[:-1]):
                    on = off[-1] if i == len(off) - 2 else ((p[0] + off[i + 1][0]) / 2, (p[1] + off[i + 1][1]) / 2)
                    curve([p, on])
                    at = on
                if len(off) == 1:
                    curve(off)
            elif args:
                curve(list(args))
            if op in ("closePath", "endPath"):
                at = line[-1]
                curve([line[0]])
                out.append([(x + a * k, base - b * k) for a, b in line])
            else:
                at = args[-1]
    return out


def mayim():
    """The man, and the man in the water: like him, and not he."""
    c, r, horizon = 320, 300, 330
    d = lambda ps: "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z" for p in ps)      # noqa: E731
    word = outline("אדם", 262, c, horizon - 7)
    sway = lambda y: (1.2 + (y - horizon) * 0.055) * math.sin((y - horizon) / (6.5 + (y - horizon) * 0.028))      # noqa: E731
    below = [[(x + sway(2 * horizon - y), 2 * horizon - y) for x, y in p] for p in word]
    half = lambda y: math.sqrt(max(r * r - (y - c) ** 2, 0))      # noqa: E731
    def wave(y, a, b, high):
        n = max(int((b - a) / 6), 2)
        pts = [(a + (b - a) * i / n, y + high * math.sin((a + (b - a) * i / n) / 31 + y)) for i in range(n + 1)]
        return "M" + "L".join(f"{x:.1f} {q:.1f}" for x, q in pts)
    body = [f'<path d="{d(word)}" fill="{INK}"/>']
    y, i, dark, light = horizon + 10.0, 0, [], []
    while y < c + r - 6:                               # the water: lines a little further apart as they come nearer
        w, deep = half(y) - 5, (y - horizon) / r
        dark.append(f'<path d="{wave(y, c - w * (0.99 - 0.13 * (i % 3)), c + w * (0.99 - 0.13 * ((i + 1) % 3)), 1 + 2 * deep)}" fill="none" stroke="{SOFT}" stroke-width="{0.6 + 0.9 * deep:.2f}"/>')
        light.append(f'<path d="{wave(y + 5 + 5 * deep, c - w, c + w, 1 + 2.6 * deep)}" fill="none" stroke="#fff" stroke-width="{0.8 + 6.5 * deep:.2f}"/>')
        y, i = y + 9 + 11 * deep, i + 1
    body += [f'<path d="M{c - half(horizon):.1f} {horizon}H{c + half(horizon):.1f}" stroke="{INK}" stroke-width="1.2"/>', *dark,
             f'<path d="{d(below)}" fill="{INK}"/>', *light,
             f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.6"/>',
             f'<circle cx="{c}" cy="{c}" r="{r + 8}" fill="none" stroke="{SOFT}" stroke-width="0.7"/>']
    return svg(640, 640, body)


def migdal():
    """שם, broken stones on the ground; בן, a building that rises from them ("בנין השמם וקיום החרב", חיי הנפש 4.6)."""
    import random
    rnd = random.Random(4)
    c, r, ground = 320, 300, 368
    d = lambda ps: "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z" for p in ps)      # noqa: E731
    half = lambda y: math.sqrt(max(r * r - (y - c) ** 2, 0))      # noqa: E731
    ben, shem = outline("בן", 392, c, ground), outline("שם", 176, c, ground + 176)
    body = ['<defs>', f'<clipPath id="ben"><path d="{d(ben)}" clip-rule="evenodd"/></clipPath>', f'<clipPath id="all"><circle cx="{c}" cy="{c}" r="{r - 3}"/></clipPath>']
    # the ruin: the word cut by crossing cracks into pieces, each a little fallen
    xs = [p[0] for q in shem for p in q]
    ys = [p[1] for q in shem for p in q]
    x0, x1, y0, y1 = min(xs) - 4, max(xs) + 4, min(ys) - 4, max(ys) + 4
    nx, ny = 6, 3
    node = [[(x0 + (x1 - x0) * i / nx + (rnd.uniform(-13, 13) if 0 < i < nx else 0), y0 + (y1 - y0) * j / ny + (rnd.uniform(-11, 11) if 0 < j < ny else 0)) for i in range(nx + 1)] for j in range(ny + 1)]
    cells = [(node[j][i], node[j][i + 1], node[j + 1][i + 1], node[j + 1][i]) for j in range(ny) for i in range(nx)]
    for k, q in enumerate(cells):
        body.append(f'<clipPath id="s{k}"><path d="{d([q])}"/></clipPath>')
    body += ['</defs>', '<g clip-path="url(#all)">']
    # the building: dark courses, light mortar, all of one size
    body.append(f'<path d="{d(ben)}" fill="{INK}" fill-rule="evenodd"/><g clip-path="url(#ben)" stroke="#fff" fill="none">')
    top, y, row = min(p[1] for q in ben for p in q), ground + 76.0, 0
    while y > top - 20:
        h = 19.0
        body.append(f'<path d="M20 {y:.1f}H620" stroke-width="2.4"/>')
        x = 20 + (row % 2) * 19
        while x < 620:
            body.append(f'<path d="M{x:.1f} {y:.1f}V{y - h:.1f}" stroke-width="2.2"/>')
            x += 38
        y, row = y - h, row + 1
    body.append("</g>")
    body.append(f'<path d="M{c - half(ground):.1f} {ground}H{c + half(ground):.1f}" stroke="{INK}" stroke-width="1.4"/>')      # the last letter goes down under it: a foundation
    for k, q in enumerate(cells):
        mx, my = sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4
        fall = (my - y0) / (y1 - y0)
        dx, dy, a = rnd.uniform(-5, 5) + (mx - c) * 0.10, 4 + 9 * fall + rnd.uniform(-3, 4), rnd.uniform(-15, 15)
        body.append(f'<g transform="translate({dx:.1f} {dy:.1f}) rotate({a:.1f} {mx:.1f} {my:.1f})"><g clip-path="url(#s{k})"><path d="{d(shem)}" fill="#777" fill-rule="evenodd"/></g></g>')
    body += ["</g>", f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.6"/>',
             f'<circle cx="{c}" cy="{c}" r="{r + 8}" fill="none" stroke="{SOFT}" stroke-width="0.7"/>']
    return svg(640, 640, body)


def kise():
    """כסא above and לחת under it, each letter over the one that takes its place in א"ת ב"ש; the tablets are cut into the stone (סתרי תורה 5.10)."""
    c, r, line = 320, 300, 320
    d = lambda ps: "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z" for p in ps)      # noqa: E731
    body = [f'<path d="M{c - r} {line}A{r} {r} 0 0 0 {c + r} {line}Z" fill="{INK}"/>']
    for a, b, x in (("כ", "ל", c + 150), ("ס", "ח", c), ("א", "ת", c - 150)):
        body.append(f'<path d="{d(outline(a, 218, x, line - 46))}" fill="{INK}" fill-rule="evenodd"/>')
        body.append(f'<path d="{d(outline(b, 218, x, line + 190))}" fill="#fff" fill-rule="evenodd"/>')
        body.append(f'<path d="M{x} {line - 30}V{line}" stroke="{INK}" stroke-width="2.4"/><path d="M{x} {line}V{line + (4 if b == "ל" else 38)}" stroke="#fff" stroke-width="2.4"/>')
    body += [f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.6"/>',
             f'<circle cx="{c}" cy="{c}" r="{r + 8}" fill="none" stroke="{SOFT}" stroke-width="0.7"/>']
    return svg(640, 640, body)


def zachor():
    """זכור, whole and dark, over נשכח, which thins out line by line as it sinks: "לזכור את נשכח" (סתרי תורה 6.15)."""
    c, r, line = 320, 300, 322
    d = lambda ps: "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z" for p in ps)      # noqa: E731
    half = lambda y: math.sqrt(max(r * r - (y - c) ** 2, 0))      # noqa: E731
    up, down = outline("זכור", 236, c, line - 34), outline("נשכח", 214, c, line + 196)
    ys = [q[1] for q in (p for g in down for p in g)]
    top, bottom = min(ys), max(ys)
    body = [f'<defs><clipPath id="down"><path d="{d(down)}"/></clipPath></defs>', f'<path d="{d(up)}" fill="{INK}"/>',
            f'<path d="M{c - half(line):.1f} {line}H{c + half(line):.1f}" stroke="{INK}" stroke-width="1.4"/>', '<g clip-path="url(#down)">']
    y = top
    while y < bottom:                                  # dark at the line, a thread at the bottom
        deep = (y - top) / (bottom - top)
        body.append(f'<path d="M40 {y + 4.5:.1f}H600" stroke="{INK}" stroke-width="{7.2 * (1 - deep) ** 1.15 + 0.7:.2f}"/>')
        y += 9
    body += ['</g>', f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.6"/>',
             f'<circle cx="{c}" cy="{c}" r="{r + 8}" fill="none" stroke="{SOFT}" stroke-width="0.7"/>']
    return svg(640, 640, body)


def tenuah():
    """The five letters of the Rambam's parable (מורה א, סט): ה moves ד, ד moves ג, to א. The first mover stands, great and dark; each one it moves leans on the next, smaller and lighter."""
    c, r, line, wide = 320, 300, 438, 520
    half = math.sqrt(r * r - (line - c) ** 2)
    d = lambda ps: "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z" for p in ps)      # noqa: E731
    placed, x = [], 0.0
    for ch, size, angle, shade, gap in (("ה", 400, 0, INK, 16), ("ד", 285, 9, "#3c3c3c", -6), ("ג", 215, 14, "#666", 2), ("ב", 160, 19, "#8c8c8c", 2), ("א", 122, 24, "#adadad", 0)):
        ps = outline(ch, size, 0, 0)
        xs, ys = [q[0] for p in ps for q in p], [q[1] for p in ps for q in p]
        px, py, a = max(xs), max(ys), math.radians(angle)                       # turned about its lower right corner: it falls toward א
        ps = [[((u - px) * math.cos(a) - (v - py) * math.sin(a), (u - px) * math.sin(a) + (v - py) * math.cos(a)) for u, v in p] for p in ps]
        lo, base = min(q[0] for p in ps for q in p), max(q[1] for p in ps for q in p)
        ps = [[(u - lo + x, v - base) for u, v in p] for p in ps]
        placed.append((ps, shade))
        x = max(q[0] for p in ps for q in p) + gap
    k = wide / max(q[0] for ps, _ in placed for p in ps for q in p)
    body = [f'<path d="{d([[(c - wide / 2 + u * k, line + v * k) for u, v in p] for p in ps])}" fill="{shade}" fill-rule="nonzero"/>' for ps, shade in placed]
    body += [f'<path d="M{c - half:.1f} {line + 1}H{c + half:.1f}" stroke="{INK}" stroke-width="1.6"/>',
             f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.6"/>',
             f'<circle cx="{c}" cy="{c}" r="{r + 8}" fill="none" stroke="{SOFT}" stroke-width="0.7"/>']
    return svg(640, 640, body)


def shmi():
    """ "כי שמי בקרבו" (שמות כג, כא; סתרי תורה 8.5): the word מלאך, and in the midst of it, between its two halves, a small bright round with שמי."""
    c, r, base, size, small, gap = 320, 300, 374, 206, 62, 8
    d = lambda ps: "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z" for p in ps)      # noqa: E731

    def word(letters, size, space):
        """The letters from right to left, their right edge at 0: polygons, and the width."""
        ps, x = [], 0.0
        for ch in letters:
            o = outline(ch, size, 0, 0)
            xs = [q[0] for p in o for q in p]
            ps += [[(u - max(xs) - x, v) for u, v in p] for p in o]
            x += max(xs) - min(xs) + space
        return ps, x - space
    mal, wm = word("מל", size, gap)
    ach, wa = word("אך", size, gap)
    shem, ws = word("שמי", small, 4)
    disc = ws / 2 + 24
    total = wm + wa + 2 * disc + 2 * 16
    right = c + total / 2
    cx = right - wm - 16 - disc
    top, low = min(q[1] for p in mal[:1] for q in p), max(q[1] for p in mal[:1] for q in p)
    cy = base + (top + low) / 2                                                     # the middle of the letters' height
    h = [q[1] for p in shem for q in p]
    at = lambda ps, x, y: [[(u + x, v + y) for u, v in p] for p in ps]                # noqa: E731
    body = [f'<circle cx="{c}" cy="{c}" r="{r}" fill="{INK}"/>',
            f'<path d="{d(at(mal, right, base))}{d(at(ach, cx - disc - 16, base))}" fill="#fff" fill-rule="nonzero"/>',
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{disc:.1f}" fill="#fff"/>',
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{disc + 7:.1f}" fill="none" stroke="#fff" stroke-width="1.4"/>',
            f'<path d="{d(at(shem, cx + ws / 2, cy - (min(h) + max(h)) / 2))}" fill="{INK}" fill-rule="nonzero"/>',
            f'<circle cx="{c}" cy="{c}" r="{r + 8}" fill="none" stroke="{SOFT}" stroke-width="0.7"/>']
    return svg(640, 640, body)


if __name__ == "__main__":
    (OUT / "kuntresim" / "figures" / "shaar-06.svg").write_text(shmi(), encoding="utf-8")
    (OUT / "kuntresim" / "figures" / "shaar-05.svg").write_text(tenuah(), encoding="utf-8")
    (OUT / "kuntresim" / "figures" / "shaar-04.svg").write_text(zachor(), encoding="utf-8")
    (OUT / "kuntresim" / "figures" / "shaar-03.svg").write_text(kise(), encoding="utf-8")
    (OUT / "kuntresim" / "figures" / "shaar-01.svg").write_text(mayim(), encoding="utf-8")
    (OUT / "kuntresim" / "figures" / "shaar-02.svg").write_text(migdal(), encoding="utf-8")
    (OUT / "kuntresim" / "figures" / "brothers.svg").write_text(brothers(("צומח", "חי", "צלם")), encoding="utf-8")
    VOLUMES = {1: (lamud, grasps, mitnabim, brothers, camps, mazalot, tekufot, tekiot, sibot, shefa, tamireni, ofanim, nifalim, tnuot, tarshish, kanfayim, shabtahu, imma, mieleh, chatzi, shalosh, zachar, bereshit, moznayim),
               2: (rayon, shevach, esh, tishrei, sulam, lashon),
               3: (shinin, zricha, merkava, shirot, chesek)}
    (OUT / "whole" / "figures").mkdir(parents=True, exist_ok=True)
    (OUT / "whole" / "figures" / "gan.svg").write_text(gan(), encoding="utf-8")
    for n, figures in VOLUMES.items():
        out = OUT / f"volume-{n}" / "figures"
        out.mkdir(parents=True, exist_ok=True)
        for f in figures:
            (out / f"{f.__name__}.svg").write_text(f(), encoding="utf-8")
        print(len(figures), "figures →", out)
