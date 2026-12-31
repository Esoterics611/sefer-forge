"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('תקיעות שופר', 'the blasts of the shofar', 'the blasts of', 1), ('פירוש השם המפורש', 'the explanation of the Explicit Name', 'the explanation of', 1)]
