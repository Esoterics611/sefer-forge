"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['כ', 'ס', 'א'], ['ל', 'ח', 'ת']]
    CUES = [[('כ ל', 2), ('ס ח', 2), ('א ת', 2)]]
