"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 1572
    ROWS = [('תקיעות שופר', 'the blasts of the shofar', 'the blasts of the shofar', 1), ('פירוש השם המפורש', 'the explanation of the Explicit Name', 'the explanation of the Explicit Name', 1)]
