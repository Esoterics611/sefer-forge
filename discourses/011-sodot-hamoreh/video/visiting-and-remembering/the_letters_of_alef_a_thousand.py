"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('א', 'alef, a thousand', 'alef is called', 1), ('פ', '80', 'pei is eighty', 1), ('אף', 'too, anger', 'af is the', 1)]
