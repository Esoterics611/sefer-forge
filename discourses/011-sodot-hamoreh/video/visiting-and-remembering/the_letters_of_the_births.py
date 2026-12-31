"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('מולדות', 'the births', 'moon from tishrei', 1), ('תקופות', 'the turnings', 'sun from nisan', 1)]
