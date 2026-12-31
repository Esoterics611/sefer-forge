"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('פלא', 'wonder', 'wonder means a', 1), ('היפלא', 'wondrous', 'wondrous for the', 1)]
