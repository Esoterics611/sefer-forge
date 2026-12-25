"""The figures of part II, secret 1 (nefesh 18)."""
from nefesh_fig import Fig, INK


def _face(f, cx, cy, r, fill, heavy=False, faint=False):
    """A plain human face, seen through what is before it: a square of water, glass or light with the face in it."""
    x, ink, w = f.x(cx), "#8c8c8c" if faint else INK, 1.1 if faint else 1.3
    f.out.append(f'<rect x="{x - r:.1f}" y="{cy - r}" width="{2 * r}" height="{2 * r}" rx="4" fill="{fill}" stroke="{INK}" stroke-width="{1.8 if heavy else 0.9}"/>')
    f.out.append(f'<ellipse cx="{x:.1f}" cy="{cy}" rx="{r * .5:.1f}" ry="{r * .72:.1f}" fill="none" stroke="{ink}" stroke-width="{w}"/>')
    for d in (-1, 1):
        a = x + d * r * .21
        f.out.append(f'<path d="M {a - r * .12:.1f} {cy - r * .1:.1f} Q {a:.1f} {cy - r * .2:.1f} {a + r * .12:.1f} {cy - r * .1:.1f}" fill="none" stroke="{ink}" stroke-width="{w}"/>')
    f.out.append(f'<path d="M {x:.1f} {cy - r * .06:.1f} L {x - r * .07:.1f} {cy + r * .2:.1f} L {x + r * .05:.1f} {cy + r * .2:.1f}" fill="none" stroke="{ink}" stroke-width="{w}"/>')
    f.out.append(f'<path d="M {x - r * .15:.1f} {cy + r * .4:.1f} L {x + r * .15:.1f} {cy + r * .4:.1f}" fill="none" stroke="{ink}" stroke-width="{w}"/>')


def n18_panim(L):
    """One face, seen in water and mirrors and by the lights of night and day (18.4)."""
    f = Fig(640, 298, L)
    f.text(8, 24, ("הגוף שבו רואים", "The body in which it is seen"), 16, bold=True, anchor="start")
    for i, (t, dark) in enumerate([(("מים זכים", "clear water"), 0), (("מים עבים", "thick water"), 1),
                                   (("מראה זכה", "clear mirror"), 0), (("מראה עכורה", "cloudy mirror"), 1)]):
        cx = 86 + i * 156
        _face(f, cx, 74, 32, "#b9b9b9" if dark else "white", faint=bool(dark))
        f.text(cx, 128, t, 15)
    f.text(8, 170, ("האור שלפיו רואים", "The light by which it is seen"), 16, bold=True, anchor="start")
    lights = [(("נר", "lamp"), "#cfcfcf"), (("כוכבים", "stars"), "#cfcfcf"), (("ירח", "moon"), "#cfcfcf"), (("ברק", "lightning"), "#cfcfcf"),
              (("אבן מאירה", "shining stone"), "#cfcfcf"), (("שמש ביום ענן", "sun in cloud"), "#e6e6e6"), (("שמש בחצי היום", "sun at midday"), "white")]
    for i, (t, fill) in enumerate(lights):
        cx = 48 + i * 90.5
        _face(f, cx, 218, 30, fill, heavy=i == 6)
        f.text(cx, 268, t, 14, width=84, bold=i == 6)
    f.text(48 + 6 * 90.5, 288, ("משה", "Moses"), 15, bold=True)
    return f


def n18_olamot(L):
    """Three worlds, what in man is from each, and who stays in it (18.5-18.7); the crossing while alive (18.8)."""
    f = Fig(640, 330, L)
    for x, t in ((8, ("העולם", "The world")), (232, ("מה באדם ממנו", "What in man is from it")), (414, ("מי נשאר בו", "Who remains in it"))):
        f.text(x + {8: 98, 232: 72, 414: 90}[x], 20, t, 15, soft=True)
    rows = [(("עולם השכלים", "World of the intellects"), ("העולם הבא", "the World to Come"), ("השכל", "the intellect"), ("צדיקים גמורים", "the wholly righteous")),
            (("עולם הגלגלים", "World of the spheres"), ("גן עדן", "the Garden of Eden"), ("הנפש", "the soul"), ("בינונים", "those in between")),
            (("עולם היסודות", "World of the elements"), ("משוט בארץ", "going about on the earth"), ("הגוף", "the body"), ("רשעים גמורים", "the wholly wicked"))]
    for i, (world, sub, part, who) in enumerate(rows):
        y = 34 + i * 100
        f.box(8, y, 196, 64, world, 16.5, sub=sub, heavy=i == 0)
        f.box(232, y, 144, 64, part, 17)
        f.box(414, y, 180, 64, who, 16.5, pale=True)
        f.line(204, y + 32, 232, y + 32)
        f.line(376, y + 32, 414, y + 32)
        if i < 2:
            f.arrow(478, y + 98, 478, y + 67)
            f.arrow(530, y + 67, 530, y + 98)
    return f
