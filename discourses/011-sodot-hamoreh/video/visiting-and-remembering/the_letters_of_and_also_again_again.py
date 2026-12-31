"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('ואף', 'and also', 'also my covenant', 1), ('ואף', 'and also', 'also my covenant', 2), ('ואף גם זאת', 'and even so, this too', 'too', 1)]
