"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('היום הרת עולם', 'today the world was conceived', 'today the world', 1), ('הויה עלת מרום', 'being, the cause of the height', 'being the cause', 1), ('עולם המהירות', 'the world of swiftness', 'the world of', 1)]
