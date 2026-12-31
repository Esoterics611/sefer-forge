"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('שדי', 'Shaddai: 314', 'shaddai comes to', 1), ('מטטרון', 'Metatron: 314', 'metatron three hundred', 1)]
