"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('תשובה', 'return', 'return are for', 1), ('י', 'ten: 10', 'ten points to', 1), ('אדנ"י', 'the Lord', 'adonai is complete', 1)]
