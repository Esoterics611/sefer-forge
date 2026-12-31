"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 42
    ROWS = [('יחידי', 'the sign', 'the sign', 1), ('יחי דוד', 'may David live', 'may David live', 1), ('כבודי', 'My honor', 'My honor', 1), ('כי בי', 'for … Me', 'for … Me', 1)]
