"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('פקדון', 'deposit', 'deposit and an', 1), ('הפקדה', 'appointing', 'appointing and let', 1), ('ויפקד', 'let him appoint', 'appoint', 1), ('פקידים', 'officers', 'officers', 1), ('תלי', 'dragon', 'dragon the sphere', 1)]
