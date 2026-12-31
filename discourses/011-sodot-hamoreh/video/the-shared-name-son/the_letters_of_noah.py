"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('נח', 'Noah', 'noah he will', 1), ('ינחמנו', 'us', 'us', 1), ('אברהם', 'Abraham', 'abraham father of', 1), ('אב המון', 'multitude', 'multitude', 1), ('יצחק', 'Isaac', 'isaac is derived', 1), ('צחוק', 'laughter', 'laughter', 1), ('יעקב', 'Jacob', 'jacob from', 1), ('עקב', 'heel', 'heel and from', 1), ('עקוב', 'crooked', 'crooked', 1), ('ישראל', 'Israel', 'israel for you', 1), ('שרית', 'striven', 'striven with god', 1), ('ראובן', 'Reuben', 'reuben too for', 1), ('ראה', 'seen', 'seen', 1), ('שמעון', 'Simeon', 'simeon the lord', 1), ('שמע', 'heard', 'heard', 1), ('לוי', 'Levi', 'levi he will', 1), ('ילוה', 'joined', 'joined', 1), ('יהודה', 'Judah', 'judah you your', 1), ('יודוך', 'you', 'you', 4)]
