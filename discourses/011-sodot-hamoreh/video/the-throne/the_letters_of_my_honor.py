"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('כבודי', 'My honor', 'honor', 1), ('ולכבודי', 'for My glory', 'glory whom i', 1)]
