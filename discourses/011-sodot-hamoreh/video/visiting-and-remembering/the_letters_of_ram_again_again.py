"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('איל', 'ram', 'ram is to', 1), ('לאל ידו', 'the power of his hand', 'hand of the', 1), ('ה', 'Hey', 'hey in the', 1)]
