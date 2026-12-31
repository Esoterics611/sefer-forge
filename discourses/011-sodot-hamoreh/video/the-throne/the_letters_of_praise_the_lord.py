"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('הללויה', 'praise the LORD', 'praise the lord', 1), ('הללוהו', 'praise Him', 'praise him', 1), ('יהו', 'three letters', 'three letters is', 1), ('שדי', 'Shaddai', 'shaddai', 1)]
