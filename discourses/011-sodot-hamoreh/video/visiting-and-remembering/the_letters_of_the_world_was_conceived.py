"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('הרת עולם', 'the world was conceived', 'the world was', 1), ('השמות', 'the Names', 'the names and', 1), ('עולה תמר', 'a burnt offering, exchanged', 'a burnt offering', 1), ('תמר', 'exchanged', 'exchanged is', 1), ('שמש', 'the sun', 'the sun and', 1), ('שליש', 'a third', 'a third', 1), ('השלשה', 'the three', 'the three for', 1)]
