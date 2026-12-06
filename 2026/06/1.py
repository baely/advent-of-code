import math
from time import perf_counter_ns

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

m: dict[str, set[str]] = {}

for line in lines:
    a, b = line.split("-")
    bs = b.split(",")

    for ob in bs:
        if a not in m:
            m[a] = set()

        if ob not in m:
            m[ob] = set()

        m[a].add(ob)
        m[ob].add(a)

to_remove = {
    k for k, v in m.items() if len(v) == 2
}

while len(m) > 1:
    next_remove = set()

    for r in to_remove:
        if r not in m:
            continue

        next_remove |= m[r]
        del m[r]

    to_remove = next_remove

f = list(m.keys())[0]
print(f)
