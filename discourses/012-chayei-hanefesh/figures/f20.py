"""The figure of part II, secret 3 (nefesh 20)."""
from nefesh_fig import Fig


def n20_orot(L):
    """The light of the sun and the light of the moon: one source by two ways (20.2)."""
    f = Fig(640, 208, L)
    f.box(8, 70, 116, 68, ("השם", "God"), 19, sub=("הנותן", "the Giver"), heavy=True)
    f.arrow(124, 104, 176, 104)
    f.circle(222, 104, 42, ("השמש", "Sun"), 17)
    f.arrow(260, 84, 470, 44)
    f.box(474, 14, 158, 54, ("אור היום", "light of the day"), 17, sub=("דרך אחד", "through one"), pale=True)
    f.arrow(260, 124, 326, 146)
    f.circle(366, 156, 36, ("הירח", "Moon"), 16)
    f.arrow(403, 160, 470, 166)
    f.box(474, 140, 158, 54, ("אור הלילה", "light of the night"), 17, sub=("דרך שניים", "through two"), pale=True)
    return f
