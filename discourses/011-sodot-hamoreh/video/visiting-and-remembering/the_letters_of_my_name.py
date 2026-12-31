"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('שמי', 'My name', 'my name with', 1), ('אני', 'I', 'i you will', 1), ('יש מאין', 'something out of nothing', 'something out of', 1)]
