"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('הרת עולם', 'the world was conceived', 'the world was', 1), ('עולה תמר', 'a burnt offering, exchanged', 'these words the', 1)]
