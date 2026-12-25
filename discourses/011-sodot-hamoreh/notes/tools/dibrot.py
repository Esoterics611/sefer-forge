"""What סתרי תורה 9.4-9.5 says of the letters of the Ten Words, counted on their text (dibrot.json)."""
import json
import re
from pathlib import Path

d = json.loads((Path(__file__).parent / "dibrot.json").read_text(encoding="utf-8"))


def words(key):
    v = [re.sub(r"\[[^\]]*\]", "", x) for x in d[key]]
    w = [v[0], " ".join(v[1:5]), v[5], " ".join(v[6:10]), v[10]]
    return w + [x.strip() for x in re.split(r"(?= ו?לא תנאף| ו?לא תגנב| ו?לא תענה)", v[11])] + [v[12]]


one, two = words("shemot 20:2-14"), words("devarim 5:6-18")
has = lambda w, s: [i for i, x in enumerate(w, 1) if s in x]      # noqa: E731
assert len(one) == len(two) == 10
assert sum(len(re.sub("[^א-ת]", "", x)) for x in one) == 620      # תר"כ אותיות
assert has(one, "ס") == [2] and [w for w in one[1].split() if "ס" in w] == ["פסל", "חסד"]
assert has(one, "ם") == [1, 2, 3, 4]                              # the closed mem
assert has(one, "יהוה אלהיך") == [1, 2, 3, 4, 5]
assert has(one, "אנכי") == [1, 2]
assert has(one, "ט") == [] and "".join(two).count("ט") == 2       # נטויה, ייטב
print("every count of סתרי תורה 9.4-9.5 holds")
