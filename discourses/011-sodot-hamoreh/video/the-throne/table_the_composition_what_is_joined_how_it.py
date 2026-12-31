"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['The composition', 'What is joined', 'How it is grasped'], ['The first', 'Matter and form', 'By the intellect'], ['The blend', 'The four elements', 'By the intellect'], ['Dwelling together', 'Composed things, living side by side', 'By the senses']]
    CUES = [[('The composition The first', 1), ('What is joined Matter and form', 1), ('How it is grasped By the intellect', 1)], [('The composition The blend', 1), ('What is joined The four elements', 1), ('How it is grasped By the intellect', 2)], [('The composition Dwelling together', 1), ('What is joined Composed things, living side by side', 1), ('How it is grasped By the senses', 1)]]
