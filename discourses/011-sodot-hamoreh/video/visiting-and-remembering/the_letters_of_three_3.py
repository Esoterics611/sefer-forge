"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('ג', 'three: 3', 'three or', 1), ('ט', 'nine: 9', 'nine', 2), ('י', 'ten: 10', 'ten or', 1), ('ד', 'four: 4', 'four', 2)]
