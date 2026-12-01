import math
from time import perf_counter_ns

from collections import defaultdict

s = defaultdict(int)

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

start = perf_counter_ns()

for line in lines:
    s[line] += 1

things = sorted(list(s.items()), key=lambda x: s[x[0]], reverse=False)

c = 1

for thing in things[:3]:
    c *= int(thing[0])

print(c)
