"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 75
    ROWS = [('יללה', 'wailing', 'wailing', 1), ('לילה', 'night', 'night', 1)]
