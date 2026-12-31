"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('עם', 'a people', 'am a people', 1), ('לק', 'lak', 'lak', 2), ('קל', 'of no weight', 'kal of no', 1)]
