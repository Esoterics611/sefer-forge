"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['', 'Nisan', 'Tammuz', 'Tishrei', 'Tevet'], ['אזג"י', 'א, 1', 'ז, 7½', 'ג, 3', 'י, 10½'], ['ואט"ד', 'ו, 6', 'א, 1½', 'ט, 9', 'ד, 4½']]
    CUES = [[(' אזג"י', 2), ('Nisan א, 1', 1), ('Tammuz ז, 7½', 1), ('Tishrei ג, 3', 1), ('Tevet י, 10½', 1)], [(' ואט"ד', 10), ('Nisan ו, 6', 1), ('Tammuz א, 1½', 1), ('Tishrei ט, 9', 1), ('Tevet ד, 4½', 1)]]
