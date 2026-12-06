import importlib.util
import sys
from pathlib import Path

skill_dir = Path(__file__).resolve().parent
util_path = skill_dir / "advent" / "util.py"
spec = importlib.util.spec_from_file_location("advent.util", util_path)
if spec is not None and spec.loader is not None:
    util = importlib.util.module_from_spec(spec)
    sys.modules["advent.util"] = util
    spec.loader.exec_module(util)
else:
    raise ImportError(f"Could not load module from {util_path}")

util.logReset()
input = util.readInput()
