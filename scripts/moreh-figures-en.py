#!/usr/bin/env python3
"""The figures of the English pamphlets (discourses/011-sodot-hamoreh/kuntresim-en), drawn by the same code as the Hebrew ones
(scripts/moreh-figures.py): the letters stay Hebrew, the words are English, and what is read in an order is read left to right.

    python scripts/moreh-figures-en.py      → discourses/011-sodot-hamoreh/kuntresim-en/figures/*.svg
"""
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("mf", ROOT / "scripts" / "moreh-figures.py")
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
OUT = ROOT / "discourses" / "011-sodot-hamoreh" / "kuntresim-en" / "figures"
INK, SOFT, PALE = F.INK, F.SOFT, F.PALE


def en(x, y, s, size=15, bold=False, fill=INK, anchor="middle", italic=False):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-family="EB Garamond, serif"'
            f'{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}{" font-style=" + chr(34) + "italic" + chr(34) if italic else ""}>{s}</text>')


def taller(svg: str, above: float, below: float, extra: list[str]) -> str:
    """The same drawing with room above and below it, and lines of English set there."""
    w, h = (float(v) for v in re.search(r'width="([\d.]+)" height="([\d.]+)"', svg).groups())
    head, body = svg.split("\n", 1)
    H = h + above + below
    head = head.replace(f'viewBox="0 0 {w:g} {h:g}"', f'viewBox="0 0 {w:g} {H:g}"').replace(f'height="{h:g}"', f'height="{H:g}"')
    return head + f'\n<g transform="translate(0 {above})">\n' + body.replace("</svg>", "</g>") .rstrip() + "\n" + "\n".join(extra) + "\n</svg>\n"


def turned(svg: str, over: str, under: str) -> str:
    """A word whose letters make another: the English of the one over it, and of the other under it."""
    w, h = (float(v) for v in re.search(r'width="([\d.]+)" height="([\d.]+)"', svg).groups())
    return taller(svg, 22, 20, [en(w / 2, 16, over, 16, italic=True), en(w / 2, h + 22 + 12, under, 16, italic=True)])


def grasps():
    """Left to right: the grasp, its name in the Torah, the joining, and how it ends (חיי הנפש 3.3)."""
    w, body = 470, []
    rows = [("intellect", "image", "intellect", "soul", "never comes apart", True), ("imagination", "likeness", "form", "matter", "comes apart", False),
            ("sense", "", "man", "wife", "comes apart", False)]
    for x, s in ((8, "The grasp"), (118, "In the Torah"), (282, "The joining"), (462, "Its end")):
        body.append(en(x, 18, s, 13.5, fill="#444", anchor="start" if x < 200 else "end" if x > 400 else "middle"))
    for i, (g, name, p, q, end, one) in enumerate(rows):
        y = 58 + i * 66
        if i < 2:
            body.append(f'<line x1="8" y1="{y + 33}" x2="{w - 8}" y2="{y + 33}" stroke="#c9c9c9" stroke-width="0.8"/>')
        body += [en(8, y + 6, g, 18, True, anchor="start"), en(118, y + 6, name or "—", 18, bool(name), anchor="start")]
        r = 32 if one else 29
        xs = (256, 307) if one else (244, 320)
        if not one:
            body.append(f'<line x1="{xs[0] + r}" y1="{y}" x2="{xs[1] - r}" y2="{y}" stroke="{INK}" stroke-width="1" stroke-dasharray="3 3"/>')
        for x in xs:
            body.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PALE if one else "white"}" fill-opacity="0.75" stroke="{INK}" stroke-width="0.9"/>')
        body += [en(xs[0] - (8 if one else 0), y + 5, p, 13 if one else 14.5), en(xs[1] + (8 if one else 0), y + 5, q, 14.5), en(462, y + 5, end, 14.5, anchor="end")]
    return F.svg(w, 232, body)


def brothers():
    """Cain, Abel and Seth by the words of חיי הנפש 4.5, left to right in the order of their birth."""
    w, body = 500, []
    cols = [(88, "Cain", "קין", ["a worker of the ground", "his powers are dead,", "but they grow"], "what grows"),
            (250, "Abel", "הבל", ["a shepherd of flocks", "his powers are alive", "with him"], "what lives"),
            (412, "Seth", "שת", ["born in the image", "in him existence", "was kept"], "the image")]
    body += [f'<rect x="184" y="6" width="132" height="30" fill="white" stroke="{INK}" stroke-width="0.9"/>', en(250, 27, "Adam and Eve", 17, True)]
    for x, name, heb, says, under in cols:
        body.append(f'<path d="M250 36 V52 H{x} V68" fill="none" stroke="{INK}" stroke-width="0.9"/>')
        body.append(f'<rect x="{x - 76}" y="68" width="152" height="98" fill="{PALE if name == "Seth" else "white"}" stroke="{INK}" stroke-width="0.9"/>')
        body += [en(x - 4, 92, name, 19, True, anchor="end"), F.text(x + 6, 92, heb, 18, True, anchor="end")]
        body += [en(x, 114 + i * 18, s, 14.5) for i, s in enumerate(says)]
        body += [f'<line x1="{x}" y1="166" x2="{x}" y2="184" stroke="{SOFT}" stroke-width="0.9" stroke-dasharray="3 3"/>', en(x, 203, under, 16, True)]
    return F.svg(w, 214, body)


FACES = {"אדם": "man", "אריה": "lion", "נשר": "eagle", "שור": "ox"}
SIGN = {"טלה": "Ram", "שור": "Bull", "תאומים": "Twins", "סרטן": "Crab", "אריה": "Lion", "בתולה": "Virgin", "מאזנים": "Scales", "עקרב": "Scorpion", "קשת": "Archer",
        "גדי": "Goat", "דלי": "Water Bearer", "דגים": "Fish"}


def english(svg: str, words: dict[str, str], keep: tuple = ()) -> str:
    """The same drawing with its words in English: every word must be in the list."""
    def one(m):
        s = m[4]
        if s in keep or re.fullmatch(r"[\d\s]+", s):
            return m[0]
        size = float(m[2])
        return f'<text x="{m[1]}" y="{m[3]}" font-size="{size + 0.6:g}" text-anchor="middle" font-family="EB Garamond, serif"{m[5]}>{words[s]}</text>'
    return re.sub(r'<text x="([\d.]+)" y="(?P<y>[\d.]+)" font-size="([\d.]+)" text-anchor="middle" direction="rtl"([^>]*)>([^<]*)</text>',
                  lambda m: one({1: m[1], 2: m[3], 3: m["y"], 4: m[5], 5: m[4], 0: m[0]}), svg)


def camps():
    w = {"מחנה הלויים": "the Levites", "תוך המחנות": "within the camps", "צפון": "north", "דרום": "south", "מזרח": "east", "מערב": "west",
         "דגל דן": "banner of Dan", "דגל יהודה": "banner of Judah", "דגל ראובן": "banner of Reuben", "דגל אפרים": "banner of Ephraim"}
    svg = english(F.camps(), {**w, **{"פני " + k: "face of " + ("an " if v in ("eagle", "ox") else "a ") + v for k, v in FACES.items()}})
    return svg.replace('font-size="18.6"', 'font-size="16.2"')         # “face of an eagle” is wider than the Hebrew: room in its box


def mazalot():
    drawn = english(F.mazalot(), {**SIGN, "אש": "fire", "עפר": "earth", "רוח": "air", "מים": "water"})
    drawn = re.sub(r'(<text x="[\d.]+" y=")([\d.]+)(" font-size=")[\d.]+("[^>]*>)Water Bearer</text>',
                   lambda m: f"{m[1]}{float(m[2]) - 8:.1f}{m[3]}12{m[4]}Water</text>\n{m[1]}{float(m[2]) + 3:.1f}{m[3]}12{m[4]}Bearer</text>", drawn)
    return re.sub(r'font-size="[\d.]+"([^>]*>Scorpion<)', r'font-size="12.6"\1', drawn)


def tekufot():
    return english(F.tekufot(), {"יום": "day", "לילה": "night", "ניסן": "Nisan", "ראש היום": "start of the day", "תמוז": "Tammuz", "חצי היום": "midday",
                                 "תשרי": "Tishrei", "ראש הלילה": "start of the night", "טבת": "Tevet", "חצי הלילה": "midnight"})


def tekiot():
    """The sounds as he draws them, left to right."""
    w, rows = 470, (("תש" + '"' + "ת", "תשת"), ("תשר" + '"' + "ת", "תשרת"), ("תר" + '"' + "ת", "תרת"))
    body, y = [], 34
    for name, order in rows:
        body.append(F.text(40, y + 5, name, 17, True))
        x = 85
        for s in order:
            if s == "ת":
                body.append(f'<line x1="{x}" y1="{y}" x2="{x + 72}" y2="{y}" stroke="{INK}" stroke-width="2.6"/>')
            elif s == "ש":
                body += [f'<line x1="{x + 26 * k}" y1="{y}" x2="{x + 26 * k + 20}" y2="{y}" stroke="{INK}" stroke-width="2.6"/>' for k in range(3)]
            else:
                body.append(f'<path d="M {x} {y}' + "".join(f" q 4 {-9 if k % 2 == 0 else 9} 8 0" for k in range(9)) + f'" fill="none" stroke="{INK}" stroke-width="2.2"/>')
            body.append(en(x + 36, y + 23, {"ת": "tekiah", "ש": "shevarim", "ר": "teruah"}[s], 13, fill="#333"))
            x += 94
        y += 62
    return F.svg(w, 190, body)


FIGURES = {
    "camps": camps,
    "mazalot": mazalot,
    "tekufot": tekufot,
    "tekiot": tekiot,
    "shaar-03": F.kise,
    "shaar-04": F.zachor,
    "brothers": brothers,
    "mitnabim": lambda: turned(F.mitnabim(), "you are sons", "prophesying"),
    "shaar-02": F.migdal,
    "lamud": lambda: turned(F.lamud(), "image and likeness", "the study of the commandments"),
    "grasps": grasps,
    "shaar-01": F.mayim,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in FIGURES.items():
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8")
    print(len(FIGURES), "figures →", OUT.relative_to(ROOT))
