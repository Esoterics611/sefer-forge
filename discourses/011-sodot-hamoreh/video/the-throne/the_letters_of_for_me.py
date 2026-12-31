"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('כי בי', 'for… Me', 'me and i', 1), ('כי בי', 'for… Me', 'me your days', 1)]
