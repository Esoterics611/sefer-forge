"""the Name in full: two.py, InFull."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from two import InFull as Picture  # noqa: E402,F401
