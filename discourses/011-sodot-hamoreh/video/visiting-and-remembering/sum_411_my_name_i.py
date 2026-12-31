"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 411
    ROWS = [('שמי אני', 'My name, I', 'My name, I', 1), ('יש מאין', 'something out of nothing', 'something out of nothing', 1)]
