# Balanced brackets checker: byte scan, closer stack, LF ends each line.
import os
name = os.listdir("/input")[0]
data = open("/input/" + name, "rb").read()
close = {40: 41, 91: 93, 123: 125}
out = []
stack = []
ok = True
for b in data:
    if b == 10:
        out.append(b"true\n" if ok and not stack else b"false\n")
        stack = []
        ok = True
    elif ok:
        c = close.get(b)
        if c is not None:
            stack.append(c)
        elif b in (41, 93, 125):
            if not stack or stack.pop() != b:
                ok = False
os.makedirs("/output", exist_ok=True)
open("/output/" + name[:-3] + ".out", "wb").write(b"".join(out))
