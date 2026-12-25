"""The figures of part II, secret 12, prophecy (nefesh 29)."""
import math

from nefesh_fig import Fig, INK, RULE, SOFT


def n29_galgal(L):
    """The twelve orders of the Name, each across from its reverse (29.5): a wheel read forward and backward."""
    half = ["יהוה", "יההו", "יוהה", "היהו", "היוה", "ההיו"]
    ring = half + [w[::-1] for w in half]
    assert len(set(ring)) == 12 and all(sorted(w) == sorted("יהוה") for w in ring)
    f = Fig(620, 330, L)
    cx, cy, rx, ry = 310, 165, 262, 138
    f.path(f"M {cx - rx} {cy} A {rx} {ry} 0 1 1 {cx + rx} {cy} A {rx} {ry} 0 1 1 {cx - rx} {cy} Z", w=0.9)
    for i, w in enumerate(ring):
        a = math.radians(-90 + 30 * i)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        f.box(x - 40, y - 19, 80, 38, w, 21, heavy=i == 0, pale=i == 0)
    f.text(cx, 128, ("פנים", "forward"), 17, True)
    f.arrow(cx - 85, 143, cx + 85, 143)
    f.arrow(cx + 85, 187, cx - 85, 187)
    f.text(cx, 211, ("אחור", "backward"), 17, True)
    return f


def _open(L, word, words, english, step=104, height=150):
    """The letters of a word, and under each the word it stands for."""
    f = Fig(int(step * len(word) + 60), height, L)
    for (c, x, y), w, e in zip(f.letters(f.w / 2, 36, word, size=44, step=step, pale=True), words, english):
        assert w[0] == c
        f.out.append(f'<line x1="{x:.1f}" y1="{y + 22}" x2="{x:.1f}" y2="{y + 48}" stroke="{INK}" stroke-width="1"/>')
        f._t(x, y + 70, w, 20, True, "middle", INK)
        if L == "en":
            f._t(x, y + 93, e, 15, False, "middle", SOFT)
    return f


def n29_tzvaot(L):
    """צבאות as heads of words (29.5)."""
    return _open(L, "צבאות", ["צרוף", "בן", "ארבעים", "ושתיים", "תיבות"], ["a joining", "of", "forty", "and two", "words"], height=118 if L == "he" else 142)


def n29_shem(L):
    """The Name as heads of words: fear the fire and know God (29.6)."""
    return _open(L, "יהוה", ["ירא", "האש", "ודע", "האל"], ["fear", "the fire", "and know", "God"], height=118 if L == "he" else 142)


def n29_ktav(L):
    """The writing on the wall, its letters in another order (29.9): without the ו, as he turns them."""
    a, b, plain = "מנא מנא תקל פרסין", "פס קר תלין אמן אמן", str.maketrans("ךםןףץ", "כמנפצ")
    assert sorted(a.replace(" ", "").translate(plain)) == sorted(b.replace(" ", "").translate(plain))
    dy = 0 if L == "he" else 26
    f = Fig(640, 206 + 2 * dy, L)
    top = f.letters(320, 24 + dy, a, size=33, step=39)
    at = len(f.out)
    low = f.letters(320, 180 + dy, b, size=33, step=39, pale=True)
    used, lines = set(), []
    for c, x, y in top:
        k = next(i for i, (d, _, _) in enumerate(low) if i not in used and d.translate(plain) == c.translate(plain))
        used.add(k)
        lines.append(f'<line x1="{x:.1f}" y1="{y + 17}" x2="{low[k][1]:.1f}" y2="{low[k][2] - 17}" stroke="{RULE}" stroke-width="1.1"/>')
    f.out[at:at] = lines
    if dy:
        f.text(320, 18, "the writing on the wall", 15, soft=True)
        f.text(320, 206 + 2 * dy - 8, "a cold piece will lodge the night, amen, amen", 15, soft=True)
    return f
