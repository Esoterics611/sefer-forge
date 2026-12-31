"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['The perfection', 'What it is, for Abulafia', 'In the Guide, III:54'], ['Riches', 'Human', 'The first, the lowest'], ['The beauty of the body and its strength', 'Human', 'The second'], ['The traits', 'Shared', 'The third'], ['The intellect', 'Divine', 'The fourth, the true one']]
    CUES = [[('The perfection Riches', 1), ('What it is, for Abulafia Human', 1), ('In the Guide, III:54 The first, the lowest', 1)], [('The perfection The beauty of the body and its strength', 1), ('What it is, for Abulafia Human', 2), ('In the Guide, III:54 The second', 1)], [('The perfection The traits', 1), ('What it is, for Abulafia Shared', 1), ('In the Guide, III:54 The third', 1)], [('The perfection The intellect', 1), ('What it is, for Abulafia Divine', 1), ('In the Guide, III:54 The fourth, the true one', 1)]]
