"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('ל', 'thirty: 30', 'thirty three times', 1), ('ייי', 'three Yuds: 30', 'yud which are', 1)]
