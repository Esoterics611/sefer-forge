"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('א"ב', 'the Lion and the Virgin', 'the lion and', 1), ('מ"ע', 'the Scales and the Scorpion', 'the scales and', 1)]
