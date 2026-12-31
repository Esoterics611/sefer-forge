"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('א', 'one', 'one the night', 1), ('ליל ד', 'day', 'day the start', 1), ('א', 'one', 'one', 2), ('ב', 'two', 'two the night', 1), ('ליל ה', 'day', 'day the end', 1), ('ו', 'six', 'six', 1)]
