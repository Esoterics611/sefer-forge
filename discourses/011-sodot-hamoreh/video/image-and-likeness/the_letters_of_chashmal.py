"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('חשמל', 'chashmal', 'chashmal a living', 1), ('חי שמל', 'a living being that has circumcised', 'circumcised a living', 1), ('חי שממלל', 'a living being that speaks', 'speaks', 1), ('חש ומל', 'swift, and he halts', 'halts he runs', 1)]
