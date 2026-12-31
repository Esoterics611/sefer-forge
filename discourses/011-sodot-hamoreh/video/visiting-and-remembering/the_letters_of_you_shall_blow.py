"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('תתקעו', 'you shall blow', 'you shall blow', 1), ('השם המפורש', 'the Explicit Name', 'the explicit name', 1)]
