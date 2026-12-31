"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('אות', 'sign', 'sign', 1), ('אות הוא בצבא שלו', 'He is a sign in His own host', 'he is a', 1), ('צבאות', 'of hosts', 'of hosts', 1)]
