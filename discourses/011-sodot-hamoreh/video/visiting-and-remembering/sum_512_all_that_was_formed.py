"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 512
    ROWS = [('כל יצורי עולם', 'all that was formed in the world', 'all that was formed in the world', 1), ('כל מכתב', 'all writing', 'all writing', 1)]
