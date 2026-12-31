"""a building for all time. Written by scripts/pamphlet-narration.py from the-shared-name-son.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hand import Tower as Picture  # noqa: E402,F401
