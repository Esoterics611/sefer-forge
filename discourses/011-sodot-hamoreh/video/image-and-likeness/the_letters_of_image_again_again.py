"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('צלם', 'image', 'image is the', 1), ('דמות', 'likeness', 'likeness is the', 1), ('דמיון דעת', 'the imagining of knowledge', 'knowledge', 1)]
