"""tick.py FILE NUMBER LINE: tick or untick the task LINE. NUMBER is where it was; the file may have changed since, so the text decides."""
import sys

path, number, line = sys.argv[1], int(sys.argv[2]), sys.argv[3]
with open(path, encoding="utf-8", newline="") as f:
    lines = f.read().split("\n")
found = [i for i, l in enumerate(lines) if l.rstrip("\r") == line]
if not found:
    sys.exit("the task is not in the file any more")
i = min(found, key=lambda i: abs(i - number))
done = "[ ]" not in lines[i].split("]")[0] + "]"
lines[i] = lines[i].replace("[x]" if "[x]" in lines[i] else "[X]", "[ ]", 1) if done else lines[i].replace("[ ]", "[x]", 1)
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("\n".join(lines))
