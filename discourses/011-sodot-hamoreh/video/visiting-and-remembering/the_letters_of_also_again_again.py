"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('ואף', 'also', 'also my covenant', 1), ('ואף', 'also', 'also my covenant', 2), ('ואף גם זאת', 'too', 'too', 1)]
