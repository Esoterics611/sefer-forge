"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('או אז', 'or then', 'or then', 1), ('א"ו', 'one and six', 'one and six', 1), ('א"ז', 'one and seven', 'one and seven', 1), ('או אז', 'or then', 'or then', 2)]
