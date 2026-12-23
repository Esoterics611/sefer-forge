#!/usr/bin/env python3
"""The figures of a volume, for print: copies of the course's figures (scripts/name-figures.py, never changed here)
without the title and the notes drawn inside them, cropped so that their letters stand larger. The caption says
what the figure is, once; what a note said that the student needs is in the text beside it.

    python scripts/volume-figures.py       → discourses/009-chochmat-hatzeruf/chayei-haolam-haba/figures/*.svg
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "discourses" / "009-chochmat-hatzeruf" / "course" / "figures"
OUT = ROOT / "discourses" / "009-chochmat-hatzeruf" / "chayei-haolam-haba" / "figures"
# name: (the heights of the lines of text taken out, top, bottom) of the figure's own units
CROP = {
    "wheel": ([28, 280, 300], 40, 300), "twelve": ([26, 452], 40, 442), "hands42": ([28, 522], 40, 505),
    "weave": ([26, 318], 38, 305), "grid72": ([24, 398, 414], 34, 384), "corners54": ([24], 34, 348),
    "square462": ([28, 50, 651], 58, 640), "ten72": ([30, 626], 42, 614), "chiluf": ([28], 40, 420),
    "dilug": ([30, 481], 42, 466), "keter": ([28, 364], 40, 346), "reckon": ([28, 394], 44, 372),
    "ladder": ([30], 42, 516), "head": ([30, 508, 532], 44, 492), "banners": (None, 0, 0), "limbs": (None, 0, 0),
    "fiveways": (None, 0, 0), "seals": (None, 0, 0),
}
CUT = {"limbs": ([482], 464), "seals": ([444, 461], 426)}     # a line under the drawing that says the caption again
# The figure's printed height in mm where the page sets one, else the text's width decides: no letter under 8 points.
HEIGHT = {"twelve": 84, "grid72": 80, "corners54": 72, "square462": 128, "keter": 60, "head": 80, "ladder": 66, "seals": 88}
LEAST, WIDTH = 8.0, 480.0


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for name, (ys, top, bottom) in CROP.items():
        t = (SRC / f"{name}.svg").read_text(encoding="utf-8")
        _, _, w, h = map(float, re.search(r'viewBox="([^"]+)"', t).group(1).split())
        if ys is None:                                 # the title alone
            first = min((float(y) for y in re.findall(r'<text[^>]*\by="([\d.]+)"', t)))
            ys, top, bottom = [first], first + 8, h
        if name in CUT:
            ys, bottom = ys + CUT[name][0], CUT[name][1]
        scale = min(WIDTH / w, HEIGHT.get(name, 150) * 72 / 25.4 / (bottom - top), 0.75)
        t = re.sub(r'font-size="([\d.]+)"', lambda m: f'font-size="{max(float(m.group(1)), min(LEAST / scale, float(m.group(1)) * 1.5)):.1f}"', t)
        t = re.sub(r"<text([^>]*)>.*?</text>", lambda m: "" if float(re.search(r'\by="([\d.]+)"', m.group(1)).group(1)) in ys
                   else m.group(0), t, flags=re.S)
        t = re.sub(r" \(חלק [א-ת](?:'|&#x27;)\)", "", t)
        t = t.replace("נמשך", "יוצא")                  # the text's own word (פסקה 100)
        t = re.sub(r'viewBox="[^"]+"', f'viewBox="0 {top:g} {w:g} {bottom - top:g}"', t, count=1)
        t = re.sub(r'(<svg[^>]*?) height="[\d.]+"', rf'\1 height="{bottom - top:g}"', t, count=1)
        if name == "ten72":                            # the label stands under the dashed line, not on it
            t = re.sub(r'(<text[^>]*\by=")([\d.]+)("[^>]*>)(?=נארג)', lambda m: f"{m.group(1)}{float(m.group(2)) + 9:.1f}{m.group(3)}", t)
        (OUT / f"{name}.svg").write_text(t, encoding="utf-8")
    print(f"{len(CROP)} figures → {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
