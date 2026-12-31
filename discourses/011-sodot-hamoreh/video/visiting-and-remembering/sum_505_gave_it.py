"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 505
    ROWS = [('נתנה', 'gave it', 'gave it', 1), ('גמול עונש', 'recompense, punishment', 'recompense, punishment', 1)]
