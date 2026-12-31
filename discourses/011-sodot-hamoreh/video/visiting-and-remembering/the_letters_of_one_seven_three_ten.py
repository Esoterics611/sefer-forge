"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('אזג"י', 'one, seven, three, ten', 'the first year', 1), ('ואט"ד', 'six, one, nine, four', 'the year after', 1)]
