"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('שנת העיבור', 'a leap year', 'year this conceiving', 1), ('עיבור', 'carrying', 'carrying is in', 1)]
