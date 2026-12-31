"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('בן', 'son', 'son it is', 1), ('בינה, הבנה', 'understanding', 'understanding and', 1), ('הבן', 'understand', 'understand this', 1)]
