"""The letters of the Names and of the verses the pictures use, each computed or asserted once."""
from itertools import permutations

from .engine import PLAIN, VAL, num  # noqa: F401

NAME = "יהוה"
TWELVE = "יהוה הוהי והיה היהו יההו הויה וההי היוה יוהה ההיו ויהה ההוי".split()       # as they stand round the cover (Gross p. יא, column by column)
assert sorted(TWELVE) == sorted({"".join(p) for p in permutations(NAME)}) and "".join(w[0] for w in TWELVE) == NAME * 3
VERSE = "בראשיתבראאלהימאתהשמימואתהארצוהארצהיתהתהווב"
N42 = "אבגיתצקרעשטננגדיכשבטרצתגחקבטנעיגלפזקשקוצית"
assert len(VERSE) == len(N42) == 42
V1 = "ויסע מלאך האלהים ההלך לפני מחנה ישראל וילך מאחריהם ויסע עמוד הענן מפניהם ויעמד מאחריהם"
V2 = "ויבא בין מחנה מצרים ובין מחנה ישראל ויהי הענן והחשך ויאר את הלילה ולא קרב זה אל זה כל הלילה"
V3 = "ויט משה את ידו על הים ויולך יהוה את הים ברוח קדים עזה כל הלילה וישם את הים לחרבה ויבקעו המים"
A1, A2, A3 = (v.replace(" ", "").translate(PLAIN) for v in (V1, V2, V3))
assert len(A1) == len(A2) == len(A3) == 72
N72 = ["".join(x) for x in zip(A1, A2[::-1], A3)]
assert N72[0] == "והו" and N72[1] == "ילי" and N72[71] == "מומ" and sum(map(len, N72)) == 216

ALEFBET = "אבגדהוזחטיכלמנסעפצקרשת"


def table(kind: str) -> list[str]:
    """A table of exchange as rows, one over another; letters in one column belong together. near אבג"ד, half אלב"ם, seven אח"ס בט"ע, digit אי"ק בכ"ר, ends א"ת ב"ש."""
    A = ALEFBET
    return {"near": [A[0::2], A[1::2]], "half": [A[:11], A[11:]], "seven": [A[:7], A[7:14], A[14:21]], "digit": [A[:9], A[9:18], A[18:]], "ends": [A[:11], A[11:][::-1]]}[kind]


def exchanged(kind: str, a: str, b: str) -> bool:
    return any(a in c and b in c for c in zip(*[r.ljust(11) for r in table(kind)]))
