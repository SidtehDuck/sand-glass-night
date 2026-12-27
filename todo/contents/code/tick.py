"""tick.py FILE NUMBER LINE: tick or untick the task LINE. NUMBER is where it was; the file may have changed since, so the text decides."""
import fcntl, os, shutil, sys

path, number, line = os.path.realpath(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
lock = os.open(os.path.dirname(path), os.O_RDONLY)
fcntl.flock(lock, fcntl.LOCK_EX)  # two quick clicks: one after the other, or the second undoes the first
with open(path, encoding="utf-8", newline="") as f:
    lines = f.read().split("\n")
found = [i for i, l in enumerate(lines) if l.rstrip("\r") == line]
if not found:
    sys.exit("the task is not in the file any more")
i = min(found, key=lambda i: abs(i - number))
at = lines[i].index("[")
lines[i] = lines[i][:at] + ("[x]" if lines[i][at + 1] == " " else "[ ]") + lines[i][at + 3:]
new = f"{path}.{os.getpid()}.tmp"  # replaced in one step, so that nobody reads half a file
with open(new, "w", encoding="utf-8", newline="") as f:
    f.write("\n".join(lines))
shutil.copymode(path, new)
os.replace(new, path)
