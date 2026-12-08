import math
from time import perf_counter_ns

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

seed = lines[0].split(" ")[1]
start = int(lines[1].split(" ")[2]) + 100000000000000
length = int(lines[2].split(" ")[2])

def inv_triangle(n):
    return int(((8*n + 1)**(1/2)-1) // 2)

def lookup_iter(x):
    if x < len(seed):
        return 0

    return inv_triangle(x - len(seed)) + 1

def lookup(x):
    iteration = lookup_iter(x)

    if iteration == 0:
        return seed[x]

    # Finds distance from end by calculating length of seed after iteration.
    d = len(seed) + (iteration * (iteration + 1))//2 - x - 1

    # Finds source index, and recursively calls to find that index's source.
    return lookup(iteration - 1 + d)

print("".join(map(lookup, range(start-1, start+length-1))))