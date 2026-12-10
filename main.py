from bisect import bisect_left
from pathlib import Path
p = next(Path("/input").glob("*.in"))
d = p.read_text().split()
t, i, o = int(d[0]), 1, []
for _ in range(t):
    n = int(d[i]); i += 1
    a = []
    for x in map(int, d[i:i + n]):
        j = bisect_left(a, x)
        if j == len(a):
            a.append(x)
        else:
            a[j] = x
    i += n
    o.append(str(len(a)))
Path("/output").mkdir(exist_ok=True)
Path("/output", p.stem + ".out").write_text("\n".join(o) + "\n")
