"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('ג', 'three', 'three or', 1), ('ט', 'nine', 'nine', 1), ('י', 'ten', 'ten or', 1), ('ד', 'four', 'four', 1)]
