import math
from time import perf_counter_ns

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

m = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def dist(a, b):
    an, bn = m[a], m[b]
    return bn - an if bn > an else bn - an + 6

for line in lines:
    line = "r" + line

    newline = sorted(line, key=lambda x: m[x] if m[x] > 0 else 6, reverse=True)
    line = "".join(newline)

    s = 0
    for i in range(len(line) - 1):
        s += dist(line[i], line[i + 1])
    print(s)
