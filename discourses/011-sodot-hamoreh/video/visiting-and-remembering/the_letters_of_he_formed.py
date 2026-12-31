"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('יצר', 'He formed', 'he formed is', 1), ('ש', 'Shin: 300', 'shin three hundred', 1)]
