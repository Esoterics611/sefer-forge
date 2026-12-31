"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('שם בן כך וכך אותיות', 'a name, a son of so many letters', 'a name a', 1), ('שם', 'name', 'name is from', 1), ('שממה', 'desolation', 'desolation and ruin', 1), ('בן', 'son', 'son is from', 1), ('בינה', 'understanding', 'understanding and', 1), ('בניין', 'building', 'building', 1)]
