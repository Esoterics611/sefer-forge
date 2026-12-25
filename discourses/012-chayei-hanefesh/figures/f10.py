"""The figures of part I, secret 8 (nefesh 10): the four questions, and the three witnesses."""
from nefesh_fig import Fig


def n10_sheelot(L):
    """Four questions, all of them directed to the last (10.5)."""
    f = Fig(640, 146, L)
    rows = [(("יש", "Is it?"), ("אני נמצא", "that I am")),
            (("מה", "What?"), ("מה גופי, נפשי ושכלי", "what my body, soul and intellect are")),
            (("איך", "How?"), ("איך הם מורכבים יחד", "how they are put together")),
            (("למה", "Why?"), ("למה נבראתי", "why I was created"))]
    where = [("הראשית", "the beginning"), ("בינונית", "in between"), ("בינונית", "in between"), ("התכלית", "the end")]
    for i, (q, sub) in enumerate(rows):
        x = 5 + i * 162
        f.text(x + 72, 20, where[i], 15, soft=True)
        f.box(x, 34, 144, 100, q, 25, sub=sub, subsize=15.5, pale=i == 3, heavy=i == 3)
        if i < 3:
            f.arrow(x + 144, 84, x + 162, 84)
    return f


def n10_edim(L):
    """The three witnesses, their instruments, where each one's knowledge comes from and how each can err; imagination beside them (10.6-10.9)."""
    f = Fig(640, 306, L)
    cols = [(("המורגש", "What is sensed"), ("חמשת החושים", "the five senses"), ("סוסו של רוכב רחוק נראה כחמור", "a far rider’s horse is taken for a donkey")),
            (("המושכל", "What is understood"), ("המוח והלב, באור השכל הפועל", "brain and heart, lit by the Active Intellect"),
             ("נדמה לאדם בלילה ששד מכה אותו", "one supposes at night that a demon strikes him")),
            (("המקובל", "What is received"), ("עין, שמיעה מרב ושכל, יחד", "eye, a teacher’s word and intellect, together"),
             ("נדמה לאדם שכך מקובל בפסוק", "one supposes that this is the tradition on a verse"))]
    for y, t in ((34, ("העד", "The witness")), (88, ("הכלי", "Its instrument")), (144, ("נודע מתוך", "Known from")), (200, ("איך הוא טועה", "How it errs"))):
        f.text(4, y, t, 14.5, anchor="start", soft=True)
    for i, (name, tool, err) in enumerate(cols):
        x = 124 + i * 173
        f.box(x, 8, 165, 40, name, 18, heavy=True)
        f.box(x, 57, 165, 52, tool, 15.5, bold=False)
        f.box(x, 169, 165, 52, err, 15.5, bold=False)
    f.box(124, 118, 338, 42, ("עיון הנמצאים", "looking into the things that are"), 17)
    f.box(470, 118, 165, 42, ("מניין האותיות", "count of the letters"), 17)
    f.box(124, 238, 511, 60, ("הדמיון", "Imagination"), 18, sub=("נאמן רק כשאחד מן העדים מעיד עמו; לבדו הוא עד שקר", "believed only when one of the witnesses testifies with it; alone, a false witness"),
          subsize=15.5, pale=True)
    return f
