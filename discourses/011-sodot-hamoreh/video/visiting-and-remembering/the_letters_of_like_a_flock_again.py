"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('כבני מרון', 'like a flock', 'flock in aramaic', 1), ('בני אמרנא', 'sheep', 'sheep', 1)]
