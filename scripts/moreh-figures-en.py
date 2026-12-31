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
        r = 29
        xs = (263, 301) if one else (244, 320)
        if not one:
            body.append(f'<line x1="{xs[0] + r}" y1="{y}" x2="{xs[1] - r}" y2="{y}" stroke="{INK}" stroke-width="1" stroke-dasharray="3 3"/>')
        for x in xs:
            body.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PALE if one else "white"}" fill-opacity="0.75" stroke="{INK}" stroke-width="0.9"/>')
        body += [en(xs[0] - (5 if one else 0), y + 5, p, 13.5 if one else 14.5), en(xs[1] + (9 if one else 0), y + 5, q, 14.5), en(462, y + 5, end, 14.5, anchor="end")]
    return F.svg(w, 232, body)


FIGURES = {
    "lamud": lambda: turned(F.lamud(), "image and likeness", "the study of the commandments"),
    "grasps": grasps,
    "shaar-01": F.mayim,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in FIGURES.items():
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8")
    print(len(FIGURES), "figures →", OUT.relative_to(ROOT))
