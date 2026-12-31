"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('כל יצורי עולם', 'all that was formed in the world', 'all that was', 1), ('כל מכתב', 'all writing', 'all writing contains', 1), ('בראשית', 'in the beginning', 'in the beginning', 1), ('מרכבה', 'the Chariot', 'the chariot', 1), ('ראש מכתב בריה', 'creature', 'creature by the', 1)]
