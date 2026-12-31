"""the calendar writes the Name: three.py, Calendar."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from three import Calendar as Picture  # noqa: E402,F401
