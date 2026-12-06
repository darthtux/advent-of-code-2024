import importlib.util
import sys

spec = importlib.util.spec_from_file_location(
    "advent.util", "/Users/emunsell/git/advent-of-code-2024/advent/util.py"
)
util = importlib.util.module_from_spec(spec)
sys.modules["advent.util"] = util
spec.loader.exec_module(util)


def is_safe_levels(levels):
    """Check if a list of levels is safe (all increasing or all decreasing, diff 1-3)"""
    if len(levels) < 2:
        return True

    is_increasing = True
    is_decreasing = True

    for i in range(len(levels) - 1):
        diff = abs(levels[i] - levels[i + 1])
        if diff < 1 or diff > 3:
            return False
        if levels[i + 1] <= levels[i]:
            is_increasing = False
        if levels[i + 1] >= levels[i]:
            is_decreasing = False

    return is_increasing or is_decreasing


def is_safe_with_dampener(levels):
    """Check if report is safe either as-is or by removing one level"""
    # Check if already safe
    if is_safe_levels(levels):
        return True

    # Try removing each level one at a time
    for i in range(len(levels)):
        modified = levels[:i] + levels[i + 1 :]
        if is_safe_levels(modified):
            return True

    return False


util.logReset()
input = util.readInput()

safe_reports = 0

for line in input:
    levels = [int(x) for x in line.split()]
    util.logWrite(f"Report: {line.strip()}")

    if is_safe_with_dampener(levels):
        util.logWrite("SAFE")
        safe_reports += 1
    else:
        util.logWrite("UNSAFE")

print(safe_reports)
