import importlib.util
import sys
from pathlib import Path

skill_dir = Path(__file__).resolve().parent.parent.parent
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

column1 = []
column2 = []

for i in input:
    stringSplit = i.split()
    column1.append(stringSplit[0])
    column2.append(stringSplit[1])

column1.sort()
column2.sort()
answerArray = []

columnLength = len(column1)
line = 0

while line < columnLength:
    answerArray.append(abs(int(column1[line]) - int(column2[line])))
    line = line + 1

answerSum = 0

for i in answerArray:
    answerSum = answerSum + i


print(answerSum)
