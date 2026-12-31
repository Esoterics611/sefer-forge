"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('דמות', 'likeness', 'likeness and', 1), ('דמיון', 'imagination', 'imagination are both', 1), ('דמה', 'to be like', 'to be like', 1)]
