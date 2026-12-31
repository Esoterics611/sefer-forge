"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 626
    ROWS = [('הצלם והדמות', 'the image and the likeness', 'the image and the likeness', 1), ('מפורש', 'explicit', 'explicit', 1)]
