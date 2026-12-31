"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 640
    ROWS = [('תמר', 'exchanged', 'exchanged', 1), ('שמש', 'the sun', 'the sun', 1), ('שליש', 'a third', 'a third', 1), ('השלשה', 'the three', 'the three', 1)]
