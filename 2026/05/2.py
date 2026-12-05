import math
from time import perf_counter_ns

from typing import Callable

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

line = lines[0]

def btn_fn(btn: str) -> Callable[[int], int]:
    btn = btn[1:-1]

    if btn[0] == "*":
        num = int(btn[1:])
        return lambda x: x * num

    if btn[0] == "/":
        num = int(btn[1:])
        return lambda x: x // num

    if "->" in btn:
        a, b = btn.split("->")
        return lambda x: int(str(x).replace(a, b))

    if btn == "oct":
        return lambda x: int(oct(x)[2:])

    if btn == "bksp":
        return lambda x: x//10

    num = int(btn)
    return lambda x: x * 10 + num

buttons = list(map(btn_fn, line.split(" ")))

vals = {0}

while True:
    next_vals = set()

    for val in vals:
        for button in buttons:
            new_val = button(val)

            if new_val >= 10000:
                continue

            next_vals.add(new_val)

    if vals == next_vals:
        break

    vals = next_vals

print(sum(vals))
