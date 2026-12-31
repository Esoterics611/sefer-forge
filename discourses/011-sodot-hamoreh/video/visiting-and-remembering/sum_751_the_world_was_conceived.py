"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 751
    ROWS = [('הרת עולם', 'the world was conceived', 'the world was conceived', 1), ('השמות', 'the Names', 'the Names', 1), ('עולה תמר', 'a burnt offering, exchanged', 'a burnt offering, exchanged', 1)]
