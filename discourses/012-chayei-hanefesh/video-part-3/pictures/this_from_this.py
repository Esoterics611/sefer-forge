"""this from this: letters.py, Mezuzah."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from letters import Mezuzah as Picture  # noqa: E402,F401
