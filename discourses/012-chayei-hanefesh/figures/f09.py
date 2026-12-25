"""The figures of part I, secret 7 (nefesh 9)."""
from nefesh_fig import Fig, RULE


def n09_chevel(L):
    """חבל turned into בחל (Zechariah 11:7-8; Guide II:43): one name's letters in another order (9.3)."""
    f = Fig(620, 196, L)
    top = f.letters(310, 32, "חבל", size=44, step=70)
    low = f.letters(310, 164, "בחל", size=44, step=70, pale=True)
    for c, x, y in top:
        k = next(q for q in low if q[0] == c)
        f.out.append(f'<line x1="{x:.1f}" y1="{y + 22}" x2="{k[1]:.1f}" y2="{k[2] - 22}" stroke="{RULE}" stroke-width="1.3"/>')
    f.text(105, 26, ("שם המקל", "the staff’s name"), 16, soft=True)
    f.text(105, 50, ("חובלים", "חובלים (Injurers)"), 18, True)
    f.text(515, 158, ("ובאותן אותיות", "in the same letters"), 16, soft=True)
    f.text(515, 182, ("וגם נפשם בחלה בי", "בחלה (loathed)"), 18, True)
    return f
