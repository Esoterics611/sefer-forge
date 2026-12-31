"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('תריעו', 'you shall sound the trembling blast', 'you shall sound', 1), ('י', 'ten: 10', 'ten', 1), ('אנכי העשירי', 'I am the tenth', 'i am the', 1), ('פו עשירי', 'eighty-six, the tenth', 'eightysix the tenth', 1), ('שופע בירח', 'He flows upon the moon', 'he flows upon', 1), ('עושה הפרי', 'He makes the fruit', 'he makes the', 1), ('שמש האל', 'the sun of God', 'the sun of', 1), ('דמו מפורש', 'his blood is explicit', 'explicit', 1), ('ודמו הנהו נדרש', 'and his blood too, see, is required', 'and his blood', 1), ('דם שופר האיל', 'the blood of the shofar of the ram', 'the blood of', 1)]
