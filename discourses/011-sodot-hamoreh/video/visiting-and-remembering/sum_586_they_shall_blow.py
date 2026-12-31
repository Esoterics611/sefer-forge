"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 586
    ROWS = [('יתקעו', 'they shall blow', 'they shall blow', 1), ('פורש', 'He makes explicit', 'He makes explicit', 1), ('שופר', 'shofar', 'shofar', 1)]
