"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 207
    ROWS = [('אור', 'light', 'light', 1), ('העולם כלו', 'the whole world', 'the whole world', 1)]
