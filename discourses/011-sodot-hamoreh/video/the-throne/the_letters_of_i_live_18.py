"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('חי', 'I live: 18', 'i live is', 1), ('ידי', 'My hand: 24', 'my hand is', 1), ('יחידי', 'the sign: 42', 'the sign is', 1)]
