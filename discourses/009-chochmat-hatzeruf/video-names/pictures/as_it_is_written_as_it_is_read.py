"""as it is written, as it is read: a.py, Written."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from a import Written as Picture  # noqa: E402,F401
