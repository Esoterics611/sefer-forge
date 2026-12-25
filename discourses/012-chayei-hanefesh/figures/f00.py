"""The front page: the 36 secrets round about, in the author's three days, and in the middle what the life of the soul is
(nefesh 10.11: "חיי הנפש באמת הם השכל והמדע והחסד והצדק"; the days, 1.17)."""
import math

from nefesh_fig import INK, PALE, RULE, SOFT, Fig, width

DAYS = [(("יום מועד", "The Day of the Festival"), [
            ("צלם ודמות", "Image and Likeness"), ("שם בן", "The Name “Son”"), ("הכסא", "The Throne"), ("פקידה וזכירה", "Visiting, Remembering"),
            ("התחלה וסבה", "Beginning and Cause"), ("מלאך ושכל", "Angel and Intellect"), ("פנים ואחור", "Face and Back"),
            ("חיי הנפש", "The Life of the Soul"), ("כנפיים", "Wings"), ("שם התואר", "The Describing Name"), ("שם העצם", "The Name Itself"),
            ("דיבור", "Speech"), ("ממשלת הרוכב", "The Rider’s Rule"), ("בלבול הדתות", "Confusion of Faiths")]),
        (("יום שבת", "The Day of Shabbat"), [
            ("כח ופועל", "Potential and Act"), ("השבח האמיתי", "The True Praise"), ("שפע", "The Overflow"), ("חידוש העולם", "The World Made New"),
            ("מעשה בראשית", "Work of Creation"), ("שמים וארץ", "Heaven and Earth"), ("קריאת שם", "The Giving of Names"), ("אבני שיש טהור", "Stones of Marble"),
            ("מים עליונים", "The Upper Waters"), ("גן עדן ועציו", "The Garden of Eden"), ("מועד שבת וכיפור", "The Three Days"), ("הנבואה", "Prophecy")]),
        (("יום כפור", "The Day of Atonement"), [
            ("סתרי תורה", "Secrets of the Torah"), ("מעשה מרכבה", "Work of the Chariot"), ("חומר וצורה", "Matter and Form"), ("הרעות והטובות", "Evils and Goods"),
            ("תכלית היצירה", "Purpose of Creation"), ("ידיעה והשגחה", "His Providence"), ("הניסיון", "The Trial"), ("טעמי המצוות", "The Commandments"),
            ("סיפורי התורה", "Stories of the Torah"), ("עבודת השם מאהבה", "Serving from Love")])]


def shaar(L):
    f = Fig(720, 720, L)
    c, s = 360, 1 if L == "en" else -1                      # the round runs from the top, the way each language is read
    assert [len(d[1]) for d in DAYS] == [14, 12, 10]
    f.out.append(f'<circle cx="{c}" cy="{c}" r="352" fill="white" stroke="{INK}" stroke-width="2"/>')
    f.out.append(f'<circle cx="{c}" cy="{c}" r="205" fill="none" stroke="{INK}" stroke-width="1"/>')
    f.out.append(f'<circle cx="{c}" cy="{c}" r="166" fill="{PALE}" stroke="{INK}" stroke-width="1"/>')
    f.out.append(f'<circle cx="{c}" cy="{c}" r="78" fill="white" stroke="{INK}" stroke-width="1.6"/>')

    def put(r, deg, t, size, bold=False, turn=0.0, fill=INK):
        a = math.radians(deg)
        x, y = c + r * math.sin(a), c - r * math.cos(a)
        f.out.append(f'<text transform="translate({x:.1f} {y:.1f}) rotate({turn:.1f})" font-size="{size}" text-anchor="middle" dy="0.33em"'
                     f'{" direction=" + chr(34) + "rtl" + chr(34) if L == "he" else ""} fill="{fill}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{t}</text>')
    k = 0
    for name, secrets in DAYS:
        first = k
        for t in secrets:
            deg = s * (k + 0.5) * 10
            size = 15.5 if L == "he" else 13.4
            if width(f.s(t), size) > 136:
                raise ValueError(f"{f.s(t)}: too long for the ring")
            side = deg % 360 < 180
            put(278, deg, f.s(t), size, turn=deg - 90 if side else deg + 90)
            a = math.radians(s * k * 10)
            r1, w = (166, 1.8) if k == first else (205, 0.5)
            f.out.append(f'<line x1="{c + r1 * math.sin(a):.1f}" y1="{c - r1 * math.cos(a):.1f}" x2="{c + 352 * math.sin(a):.1f}" y2="{c - 352 * math.cos(a):.1f}" '
                         f'stroke="{INK if k == first else RULE}" stroke-width="{w}"/>')
            k += 1
        mid = s * (first + len(secrets) / 2) * 10 % 360        # the day's name along its arc
        low = 90 < mid < 270
        size, text = 18, f.s(name)
        r = 185.5
        total = width(text, size, True)
        pos = -total / 2
        for ch in (text if L == "en" else text[::-1]):           # letter by letter along the arc, left to right on the page
            n = width(ch, size, True) if ch != " " else size * 0.26
            step = math.degrees((pos + n / 2) / r)
            deg = mid - step if low else mid + step
            if ch != " ":
                put(r, deg, ch, size, True, turn=deg + 180 if low else deg)
            pos += n
    four = [("השכל", "Intellect"), ("המדע", "Knowledge"), ("החסד", "Kindness"), ("הצדק", "Righteousness")]
    for i, t in enumerate(four):
        put(124, s * (i * 90 + 45), f.s(t), 22 if L == "he" else (16.5 if len(t[1]) > 10 else 19.5), True)
        a = math.radians(i * 90)
        f.out.append(f'<line x1="{c + 78 * math.sin(a):.1f}" y1="{c - 78 * math.cos(a):.1f}" x2="{c + 166 * math.sin(a):.1f}" y2="{c - 166 * math.cos(a):.1f}" stroke="{INK}" stroke-width="1"/>')
    for i, row in enumerate(["חיי", "הנפש"] if L == "he" else ["The Life", "of the Soul"]):
        put(0, 0, "", 1)
        f.out.append(f'<text x="{c}" y="{c - 4 + i * (36 if L == "he" else 28)}" font-size="{36 if L == "he" else 25}" text-anchor="middle"{" direction=" + chr(34) + "rtl" + chr(34) if L == "he" else ""} font-weight="bold" fill="{INK}">{row}</text>')
    return f
