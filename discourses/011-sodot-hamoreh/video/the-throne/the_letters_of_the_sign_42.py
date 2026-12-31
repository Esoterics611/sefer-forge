"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('יחידי', 'the sign: 42', 'one word and', 1), ('ידי', 'My hand', 'hand to heaven', 1), ('חי', 'I live', 'live for ever', 1)]
