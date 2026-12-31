"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 812
    ROWS = [('היום הרת עולם', 'today the world was conceived', 'today the world was conceived', 1), ('הויה עלת מרום', 'being, the cause of the height', 'being, the cause of the height', 1), ('עולם המהירות', 'the world of swiftness, the same letters', 'the world of swiftness, the same letters', 1)]
