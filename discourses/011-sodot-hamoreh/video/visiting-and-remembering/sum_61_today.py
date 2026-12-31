"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 61
    ROWS = [('היום', 'today', 'today', 1), ('אין', 'nothing', 'nothing', 1), ('אני', 'I', 'I', 1)]
