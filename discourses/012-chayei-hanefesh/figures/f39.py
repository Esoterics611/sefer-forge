"""The figure of part III, secret 9 (nefesh 39)."""
import sys
from pathlib import Path

from nefesh_fig import Fig

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import tanakh  # noqa: E402


def _verse(c, v):
    """The letters of a verse as the library has it, the written words only."""
    import re
    return re.sub("[^א-ת]", "", re.sub(r"\[[^\]]*\]", "", tanakh.at("Exodus", c, v)))


def n39_shemot(L):
    """The first six Names out of the three verses (Exodus 14:19-21), and their letters joined to one sentence (39.2)."""
    f = Fig(660, 372, L)
    names = ["והו", "ילי", "סיט", "עלם", "מהש", "ללה"]
    rows = [_verse(14, 19), _verse(14, 20)[::-1], _verse(14, 21)]
    plain = str.maketrans("ךםןףץ", "כמנפצ")
    assert ["".join(r[i] for r in rows) for i in range(6)] == [n.translate(plain) for n in names]
    right, step = (490, 80) if L == "he" else (652, 80)             # the names run right to left in both editions
    at = lambda i: right - step / 2 - i * step                      # noqa: E731
    cx = lambda i: f.w - at(i) if L == "he" else at(i)              # noqa: E731
    labels = [(("שמות יד, יט", "Exodus 14:19"), ("כסדרו", "in its order")), (("שמות יד, כ", "Exodus 14:20"), ("מסופו לתחילתו", "from its end back")),
              (("שמות יד, כא", "Exodus 14:21"), ("כסדרו", "in its order"))]
    for k, (row, (a, b)) in enumerate(zip(rows, labels)):
        y = 34 + k * 56
        f.text(8, y - 3, a, 15, True, anchor="start")
        f.text(8, y + 15, b, 13, anchor="start", soft=True)
        for i in range(6):
            f.letters(cx(i), y, row[i], 36)
    f.text(8, 215, ("ששת השמות", "The six Names"), 15, True, anchor="start")
    for i, n in enumerate(names):
        f.arrow(cx(i), 168, cx(i), 188)
        f.box(cx(i) - 33, 190, 66, 38, n, 20, pale=True)
    f.text(8, 264, ("וצירופם", "Joined"), 15, True, anchor="start")
    f.letters(330, 300, "שסה יום ולילה מעלה טל", 28, step=33)
    f.text(330, 346, ("שלוש מאות שישים וחמישה יום ולילה, מעלה טל", "three hundred sixty-five days and nights, raising dew"), 15, soft=True)
    return f
