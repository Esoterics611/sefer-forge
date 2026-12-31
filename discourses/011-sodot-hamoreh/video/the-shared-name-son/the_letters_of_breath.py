"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('הבל', 'breath', 'breath of the', 1), ('הבל', 'Abel', 'abel is', 1), ('אבל', 'mourning', 'mourning for he', 1)]
