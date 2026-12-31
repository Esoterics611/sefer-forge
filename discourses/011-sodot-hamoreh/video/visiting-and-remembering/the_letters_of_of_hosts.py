"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('צבאות', 'of hosts', 'the name of', 1), ('צבא', 'host', 'host and', 1), ('אות', 'sign', 'sign', 1)]
