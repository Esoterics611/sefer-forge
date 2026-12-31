"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('תש"ת', '3', 'three and', 1), ('תשר"ת', '4', 'four and', 1), ('תר"ת', '3', 'three are ten', 1)]
