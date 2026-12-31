"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 812
    ROWS = [('היום הרת עולם', 'today the world was conceived', 'today the world was conceived', 1), ('היום מציר יש מאין', 'today He forms something out of nothing', 'today He forms something out of nothing', 1)]
