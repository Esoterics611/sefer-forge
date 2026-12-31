"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 676
    ROWS = [('אנכי העשירי', 'I am the tenth', 'I am the tenth', 1), ('פו עשירי', 'eighty-six, the tenth', 'eighty-six, the tenth', 1), ('שופע בירח', 'He flows upon the moon', 'He flows upon the moon', 1), ('עושה הפרי', 'He makes the fruit', 'He makes the fruit', 1), ('שמש האל', 'the sun of God', 'the sun of God', 1), ('דמו מפורש', 'his blood is explicit', 'his blood is explicit', 1), ('ודמו הנהו נדרש', 'and his blood, see, is required', 'and his blood, see, is required', 1), ('דם שופר האיל', 'the blood of the shofar of the ram', 'the blood of the shofar of the ram', 1)]
