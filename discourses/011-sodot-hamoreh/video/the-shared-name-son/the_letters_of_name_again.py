"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('שם', 'name', 'name is derived', 1), ('שממה', 'desolation', 'desolation and ruin', 1), ('בן', 'son', 'son to it', 1), ('בנין', 'building', 'building of the', 1)]
