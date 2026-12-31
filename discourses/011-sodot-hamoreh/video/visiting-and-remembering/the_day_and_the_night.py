"""the day and the night. Written by scripts/pamphlet-narration.py from visiting-and-remembering.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hand import DayNight as Picture  # noqa: E402,F401
