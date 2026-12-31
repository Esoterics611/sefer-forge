"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('נח', 'Noah', 'noah he will', 1), ('ינחמנו', 'he will comfort us', 'us and', 1), ('אברהם', 'Abraham', 'abraham father of', 1), ('אב המון', 'father of a multitude', 'multitude and', 1), ('יצחק', 'Isaac', 'isaac is derived', 1), ('צחוק', 'laughter', 'laughter and', 1), ('יעקב', 'Jacob', 'jacob from', 1), ('עקב', 'heel', 'heel and from', 1), ('עקוב', 'crooked', 'crooked and', 1), ('ישראל', 'Israel', 'israel for you', 1), ('שרית', 'you have striven', 'striven with god', 1), ('ראובן', 'Reuben', 'reuben too for', 1), ('ראה', 'He has seen', 'seen', 1), ('שמעון', 'Simeon', 'simeon the lord', 1), ('שמע', 'He heard', 'heard', 1), ('לוי', 'Levi', 'levi he will', 1), ('ילוה', 'he will be joined', 'joined', 1), ('יהודה', 'Judah', 'judah you your', 1), ('יודוך', 'they shall praise you', 'you', 4)]
