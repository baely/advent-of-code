import math
from time import perf_counter_ns

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

totals = 0

for line in lines:
    min_length = 0

    for i in range(1, len(line)):
        chunks = [
            line[j : j + i] for j in range(0, len(line), i)
        ]

        # Right pad with wildcard so all chunks match length
        if (d := (len(chunks[0]) - len(chunks[-1]))) > 0:
            chunks[-1] += "?" * d

        ref = chunks[0]
        def comp(x: str) -> bool:
            global ref

            for j, (m, n) in enumerate(zip(ref, x)):
                # Replace all ? in ref with chars from chunk to keep it forward-looking
                if m == "?":
                    ref = ref[:j] + n + ref[j+1:]
                    continue

                if n in ("?", m):
                    continue

                return False
            return True

        if all(
            comp(chunk) for chunk in chunks
        ):
            totals += i
            break

print(totals)
