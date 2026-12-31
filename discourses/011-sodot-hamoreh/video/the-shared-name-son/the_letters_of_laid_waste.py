"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('משתומם', 'laid waste', 'waste and is', 1), ('מובן', 'understood', 'understood and is', 1), ('נבנה', 'built', 'built to stand', 1)]
