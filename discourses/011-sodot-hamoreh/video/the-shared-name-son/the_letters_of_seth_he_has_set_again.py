"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('שת', 'Seth, He has set', 'seth for god', 1), ('שת', 'Seth, He has set', 'set for me', 1), ('בצלם ודמות', 'in image and likeness', 'likeness', 1)]
