import math
from time import perf_counter_ns

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

squares = 0

for i, line in enumerate(lines):
    for j, char in enumerate(line):
        if char != "#":
            continue

        min_d = min(len(lines) - i, len(line) - j)
        for d in range(1, min_d):

            if all([
                lines[i][j+d] == "#",
                lines[i+d][j] == "#",
                lines[i+d][j+d] == "#",
            ]):
                squares += 1


print(squares)

