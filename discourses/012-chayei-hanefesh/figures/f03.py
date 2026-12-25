"""The figures of part I, secret 1 (nefesh 3)."""
from nefesh_fig import Fig


def shalosh_hasagot(L):
    """Three ways of grasping, three joinings, and the word the Torah gives the last two (3.3)."""
    f = Fig(640, 268, L)
    cols = [(("הרגש", "Sense"), ("איש ואשתו", "man and wife"), None),
            (("דמיון", "Imagination"), ("צורה וחומר", "form and matter"), ("דמות", "likeness")),
            (("שכל", "Intellect"), ("שכל ונפש", "intellect and soul"), ("צלם", "image"))]
    f.text(8, 44, ("ההשגה", "The grasp"), 15, anchor="start", soft=True)
    f.text(8, 134, ("החיבור", "The joining"), 15, anchor="start", soft=True)
    f.text(8, 224, ("לשון התורה", "The Torah’s word"), 15, anchor="start", soft=True)
    for i, (grasp, join, word) in enumerate(cols):
        x = 132 + i * 170
        f.box(x, 14, 156, 50, grasp, 19)
        f.box(x, 102, 156, 56, join, 17, sub=("נפרד", "comes apart") if i < 2 else ("אינו נפרד לעולם", "never parts"))
        f.line(x + 78, 64, x + 78, 102)
        if word:
            f.line(x + 78, 158, x + 78, 194)
            f.box(x, 194, 156, 50, word, 19, pale=True, heavy=i == 2)
    return f
