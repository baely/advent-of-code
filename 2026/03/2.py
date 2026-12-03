import math
from time import perf_counter_ns

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

locs = []
loc_set = set()

for i, line in enumerate(lines):
    for j, char in enumerate(line):
        if char == "#":
            loc = (i, j)
            locs.append(loc)
            loc_set.add(loc)

squares = 0

for i, loc_a in enumerate(locs):
    for loc_b in locs[i+1:]:
        d_i = loc_b[0] - loc_a[0]
        d_j = loc_b[1] - loc_a[1]

        # Edge must be strictly to the right to make sure each is counted twice
        if d_j <= 0:
            continue

        # Project a->b to find expected c
        loc_c = (
            loc_b[0] + d_j,
            loc_b[1] - d_i
        )

        # Project a->b again to find expected d
        loc_d = (
            loc_c[0] - d_i,
            loc_c[1] - d_j
        )

        # Since a and b come from locs, check remaining c and d are valid corners
        if loc_c in loc_set and loc_d in loc_set:
            squares += 1

print(squares)