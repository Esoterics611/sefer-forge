"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('גט ביד', 'a bill of divorce in the hand', 'hand in the', 1), ('אזג"י', 'one, seven, three, ten', 'four letters and', 1), ('ואט"ד', 'six, one, nine, four', 'four which are', 1)]
