"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['“Throne”', 'Its verse', ''], ['That points to Himself', '“upon the throne of the LORD”', 'It encompasses, and is not encompassed'], ['That points to the rank of Him who brought it into being', '“The heavens are My throne”', 'It is encompassed by His knowledge, and receives His light']]
    CUES = [[('“Throne” That points to Himself', 1), ('Its verse “upon the throne of the LORD”', 1), (' It encompasses, and is not encompassed', 1)], [('“Throne” That points to the rank of Him who brought it into being', 1), ('Its verse “The heavens are My throne”', 1), (' It is encompassed by His knowledge, and receives His light', 1)]]
