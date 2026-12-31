"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('שש אחד', 'six, one', 'six one and', 1), ('גזרתי', 'My decree', 'my decree', 1)]
