"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 543
    ROWS = [('בנים אתם', 'you are sons', 'you are sons', 1), ('מתנבאים', 'prophesying', 'prophesying', 1), ('אהיה אשר אהיה', 'I will be what I will be', 'I will be what I will be', 1), ('אנכי הייתי ואהיה', 'I was and I will be', 'I was and I will be', 1), ('בישראל', 'in Israel', 'in Israel', 1), ('חק ומשפט', 'statute and judgment', 'statute and judgment', 1), ('בראשם', 'at their head', 'at their head', 1)]
