"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['The story', 'The way to take it'], ['It goes by the custom of nature', 'The plain sense first, and the hidden with it'], ['It is against nature, and the verse did not say that it is a wonder', 'One seeks its hidden side'], ['It is against nature, and the Torah testifies that it is a wonder', 'One denies nothing of it']]
    CUES = [[('The story It goes by the custom of nature', 1), ('The way to take it The plain sense first, and the hidden with it', 1)], [('The story It is against nature, and the verse did not say that it is a wonder', 1), ('The way to take it One seeks its hidden side', 1)], [('The story It is against nature, and the Torah testifies that it is a wonder', 1), ('The way to take it One denies nothing of it', 1)]]
