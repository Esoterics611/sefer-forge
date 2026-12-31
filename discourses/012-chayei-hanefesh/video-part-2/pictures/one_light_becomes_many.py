"""one light becomes many: two.py, Many."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from two import Many as Picture  # noqa: E402,F401
