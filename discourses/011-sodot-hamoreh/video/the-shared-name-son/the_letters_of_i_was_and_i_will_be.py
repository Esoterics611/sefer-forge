"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('אנכי הייתי ואהיה', 'I was and I will be', 'i was and', 1), ('הוויות', 'beings', 'beings', 1), ('בישראל חק ומשפט', 'in Israel, statute and judgment', 'in israel statute', 1)]
