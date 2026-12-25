"""The figure of part I, secret 5 (nefesh 7)."""
from nefesh_fig import Fig


def n07_sibot(L):
    """The chain of causes in Deuteronomy 15:10 as he reads it (7.2): God, the commandment, the blessing, the deed."""
    f = Fig(640, 104, L)
    steps = [(("השם", "God"), ("שציווה", "who commanded")),
             (("המצווה", "the commandment"), None),
             (("הברכה", "the blessing"), None),
             (("המעשה", "the deed"), ("משלח ידך", "the work of your hands"))]
    for i, (name, sub) in enumerate(steps):
        x = 4 + i * 164
        f.box(x, 14, 136, 76, name, 18, sub=sub, subsize=14, pale=i == 0, heavy=i == 0)
        if i:
            f.arrow(x - 26, 52, x - 3, 52)
    return f
