"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('ב', 'in', 'in', 2), ('כף', 'palm', 'palm and', 1), ('אלהים', 'God', 'god which are', 1)]
