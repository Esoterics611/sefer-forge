"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('בהבראם', 'when they were created', 'when they were', 1), ('באברהם', 'by Abraham', 'by abraham', 1)]
