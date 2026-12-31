"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('יהוה', 'the Name: 26 times 26', 'the name is', 1), ('תריעו', 'you shall sound: 686', 'you shall sound', 1)]
