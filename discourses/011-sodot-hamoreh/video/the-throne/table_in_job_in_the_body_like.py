"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['In Job', 'In the body', 'Like'], ['Bones', 'What is hard', 'The mineral'], ['Sinews', 'What is hard, with some softness', 'The plant'], ['Skin', 'What is soft, with some hardness', 'The animal'], ['Flesh', 'What is very soft', 'The one who speaks']]
    CUES = [[('In Job Bones', 1), ('In the body What is hard', 1), ('Like The mineral', 1)], [('In Job Sinews', 1), ('In the body What is hard, with some softness', 1), ('Like The plant', 1)], [('In Job Skin', 1), ('In the body What is soft, with some hardness', 1), ('Like The animal', 1)], [('In Job Flesh', 1), ('In the body What is very soft', 1), ('Like The one who speaks', 1)]]
