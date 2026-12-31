"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('יללה', 'wailing', 'wailing and from', 1), ('לילה', 'night', 'night and the', 1), ('יום', 'day', 'day', 1)]
