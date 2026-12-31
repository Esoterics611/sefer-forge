"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['', 'The natural intention', 'The divine intention'], ['The work', 'The Work of Creation', 'The Work of the Chariot'], ['What lasts always', 'The kind', 'The man who is singled out'], ['By means of', 'The uncovering of nakedness', 'The uncovering of hidden things']]
    CUES = [[(' The work', 1), ('The natural intention The Work of Creation', 1), ('The divine intention The Work of the Chariot', 1)], [(' What lasts always', 1), ('The natural intention The kind', 1), ('The divine intention The man who is singled out', 1)], [(' By means of', 1), ('The natural intention The uncovering of nakedness', 1), ('The divine intention The uncovering of hidden things', 1)]]
