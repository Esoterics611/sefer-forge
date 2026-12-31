"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('איל', 'ram', 'ram is strength', 1), ('אילותי', 'strength', 'strength hurry to', 1), ('קרן', 'horn', 'horn is the', 1), ('רוח', 'side', 'side of the', 1)]
