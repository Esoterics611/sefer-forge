"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('פקידה', 'visiting', 'visiting and', 1), ('זכירה', 'remembering', 'remembering point to', 1), ('פקידה', 'visiting, counting', 'word visiting is', 1)]
