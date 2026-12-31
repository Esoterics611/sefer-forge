"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('א', 'one: 1', 'one the night', 1), ('ליל ד', 'the night of the fourth day', 'day the start', 1), ('א', 'one: 1', 'one year', 1), ('ב', 'two: 2', 'two the night', 1), ('ליל ה', 'the night of the fifth day', 'day the end', 1), ('ו', 'six: 6', 'six', 1)]
