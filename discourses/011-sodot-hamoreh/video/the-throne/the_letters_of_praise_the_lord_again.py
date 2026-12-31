"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('הללויה', 'praise the LORD', 'the one stands', 1), ('יה', 'one half', 'one half and', 1), ('הללוהו', 'praise Him', 'the other', 1), ('הו', 'the other half', 'the other half', 1)]
