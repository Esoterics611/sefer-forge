"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('תלי', 'dragon', 'dragon and the', 1), ('גלגל', 'sphere', 'sphere and the', 1), ('לב', 'heart', 'heart', 1), ('כסא', 'throne', 'throne in exchanged', 1), ('לחת', 'tablets', 'tablets', 2)]
