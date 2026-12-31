"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('הששי', 'the sixth', 'the sixth and', 1), ('השביעי', 'the seventh', 'the seventh which', 1)]
