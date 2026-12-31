"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('לע"ז', 'the tongue of the Latins', 'latins they call', 1), ('אוגי', 'oggi', 'oggi and the', 1), ('יורינו', 'jorno', 'jorno or', 1), ('דיאה', 'dia', 'dia in that', 1)]
