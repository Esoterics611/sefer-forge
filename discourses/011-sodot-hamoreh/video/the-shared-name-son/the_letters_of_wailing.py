"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('יללה', 'wailing', 'wailing and from', 1), ('לילה', 'night', 'night', 1), ('נפש האדם', 'the soul of man', 'the soul of', 1)]
