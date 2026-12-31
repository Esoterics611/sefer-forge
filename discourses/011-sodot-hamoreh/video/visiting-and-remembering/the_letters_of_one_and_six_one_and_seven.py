"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('אוא"ז', 'one and six, one and seven', 'four letters tishrei', 1), ('תק"ם', '540', 'five hundred and', 1), ('שמר שמר', 'he kept, he kept', 'he kept he', 1), ('אף', 'too', 'too', 1)]
