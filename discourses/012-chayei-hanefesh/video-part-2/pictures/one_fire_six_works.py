"""one fire, six works: two.py, SixWorks."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from two import SixWorks as Picture  # noqa: E402,F401
