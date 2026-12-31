"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 976
    ROWS = [('תתקעו', 'you shall blow', 'you shall blow', 1), ('השם המפורש', 'the Explicit Name', 'the Explicit Name', 1)]
