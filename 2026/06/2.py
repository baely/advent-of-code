import math
import sys
from os import name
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

corners = {
    k for k, v in m.items() if len(v) == 2
}

grid = [[]]

candidates = {
    k for k, v in m.items() if len(v) in (2, 3)
}

last = list(corners)[0] # Pick corner at random

while candidates:
    grid[0].append(last)
    candidates.remove(last)

    next_candidates = list(m[last] & candidates)

    last = next_candidates[0]

    if last in corners:
        grid[0].append(last)
        break

seen = set(grid[0])

while True:
    new_row = []

    for c in grid[-1]:
        ks = (m[c] - seen)
        if not ks:
            break
        k = ks.pop()
        new_row.append(k)
        seen.add(k)

    if not new_row:
        break

    grid.append(new_row)

h, w = len(grid), len(grid[0])

pos = {
    m: (i, j) for j, r in enumerate(grid) for i, m in enumerate(r)
}

FIXED_LOCS: dict[str, tuple[int, int]] = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

def translate(p):
    x, y = p
    for m, (i, j) in pos.items():
        pos[m] = (
            i + x, j + y
        )

def rotate_grid(p):
    x, y = p
    for m, (i, j) in pos.items():
        i, j = i - x, j - y  # Translate p to origin
        i, j = j, -i         # Rotate around origin
        i, j = i + x, j + y  # Translate origin back to p
        pos[m] = (i, j)

def flip_grid(p):
    x, y = p
    for m, (i, j) in pos.items():
        i, j = i - x, j  # Translate just X, p to origin
        i, j = -i, j     # Flip across the Y axis
        i, j = i + x, j  # Translate just X, origin back to p
        pos[m] = (i, j)

def check():
    if all(
        p == pos[m] for m, p in FIXED_LOCS.items()
    ):
        x, y = pos["2026"]
        print(f"{x},{y}")
        sys.exit()

fixed_point = list(FIXED_LOCS.items())[0]  # Pick random known to act as pivot
fixed_point_m, fixed_point_p = fixed_point
current_p = pos[fixed_point_m]
delta = (
    fixed_point_p[0] - current_p[0],
    fixed_point_p[1] - current_p[1],
)

translate(delta)  # Translate grid so fixed_point is in location

# Check all rotations, flip, and check all rotations again
check()
rotate_grid(fixed_point_p)
check()
rotate_grid(fixed_point_p)
check()
rotate_grid(fixed_point_p)
check()
rotate_grid(fixed_point_p)
flip_grid(fixed_point_p)
check()
rotate_grid(fixed_point_p)
check()
rotate_grid(fixed_point_p)
check()
rotate_grid(fixed_point_p)
check()