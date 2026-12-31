"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('בכפו', 'in his palm', 'in his palm', 1), ('ב', 'in', 'in', 3), ('כף', 'palm', 'palm and the', 1), ('כ"ו', '26', 'twentysix and', 1), ('פ"ו', '86', 'eightysix the number', 1), ('יהוה', 'the Name: 26', 'the name and', 1), ('אלהים', 'God, 86', 'god which are', 1)]
