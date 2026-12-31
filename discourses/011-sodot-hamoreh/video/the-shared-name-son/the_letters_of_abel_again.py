"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('הבל', 'Abel', 'abel is from', 1), ('הבל', 'breath', 'breath for his', 1)]
