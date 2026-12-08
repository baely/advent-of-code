import math
from time import perf_counter_ns

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

seed = lines[0].split(" ")[1]
start = int(lines[1].split(" ")[2])
length = int(lines[2].split(" ")[2])

i = 0
while len(seed) < start + length:
    seed += "".join(reversed(
        seed[i:i+i+1
        ]
    ))

    i += 1

print(seed[start-1:start+length-1])
