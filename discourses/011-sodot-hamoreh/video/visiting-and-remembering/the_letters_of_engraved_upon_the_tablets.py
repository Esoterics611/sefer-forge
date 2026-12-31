"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('חרות על הלוחת', 'engraved upon the tablets', 'engraved upon the', 1), ('עלול תחת הרוח', 'an effect beneath the spirit', 'an effect beneath', 1)]
