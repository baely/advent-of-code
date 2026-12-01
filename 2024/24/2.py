import math
from time import perf_counter_ns

with open("input.txt") as f:
    lines: list[str] = [line.strip() for line in f.read().strip().split("\n")]
    # nums: list[int] = list(map(int, lines))

start = perf_counter_ns()


def count_bits(n: int) -> int:
    b = 0
    while n > 0:
        b += n & 1
        n >>= 1
    return b


NEIGHBOURS = [
    (-1, 0), (0, 1), (1, 0), (0, -1)
]

wire_values: dict[str, bool] = {}


for i, line in enumerate(lines):
    if line == "":
        break

    wire, value = line.split(": ")
    value = int(value)

    wire_values[wire] = value == 1

x = 0
for i, wire in enumerate([x for x in sorted(wire_values.keys()) if x.startswith("x")]):
    x |= wire_values[wire] << i

y = 0
for i, wire in enumerate([x for x in sorted(wire_values.keys()) if x.startswith("y")]):
    y |= wire_values[wire] << i

target = x + y


ops: dict[str, tuple[str, str, str]] = {}
dewire: dict[tuple[str, str, str], str] = {}

found = False
for line in lines:
    if line == "":
        found = True
        continue

    if not found:
        continue

    i, o = line.split(" -> ")
    ia, op, ib = i.split(" ")

    ia, ib = min(ia, ib), max(ia, ib)

    k = (op, ia, ib)
    ops[o] = k
    dewire[k] = o


def run():
    def eval_wire(wire: str) -> None:
        op, ia, ib = ops[wire]

        if ia not in wire_values:
            eval_wire(ia)

        if ib not in wire_values:
            eval_wire(ib)

        out = None
        if op == "AND":
            out = wire_values[ia] and wire_values[ib]
        if op == "OR":
            out = wire_values[ia] or wire_values[ib]
        if op == "XOR":
            out = wire_values[ia] ^ wire_values[ib]

        wire_values[wire] = out

    for wire in sorted(ops.keys()):
        eval_wire(wire)

    k = 0
    for i, wire in enumerate([x for x in sorted(ops.keys()) if x.startswith("z")]):
        k |= wire_values[wire] << i

    return k ^ target


# print(ops["z05"])
# ops["z05"], ops["z00"] = ops["z00"], ops["z05"]
# ops["z02"], ops["z01"] = ops["z01"], ops["z02"]
# print(ops["z05"])

k = run()

def find_dependents(op: str) -> list[str]:
    if op not in ops:
        return []

    _, a, b = ops[op]
    deps = []
    if a.startswith("x") or a.startswith("y"):
        deps.append(a)
    else:
        deps += find_dependents(a)

    if b.startswith("x") or b.startswith("y"):
        deps.append(b)
    else:
        deps += find_dependents(b)

    return list(set(deps))


# print(len([c for c in ops.keys() if c.startswith("z")]))
# print(len([c for c in ops.keys() if not c.startswith("z")]))


def dw(op: str, a: str, b: str) -> str:
    if (op, a, b) in dewire:
        return dewire[op, a, b]

    if (op, b, a) in dewire:
        return dewire[op, b, a]

    print(op, a, b, "not found")
    return ""

swapped = []


def swap(w1: str, w2: str):
    global swapped

    # print("SWAP", w1, w2)
    # print(w1, ops[w1])
    # print(w2, ops[w2])

    # print(dewire[ops[w1]], dewire[ops[w2]])
    ops[w1], ops[w2] = ops[w2], ops[w1]
    # print(ops[w1], ops[w2])
    dewire[ops[w1]] = w1
    dewire[ops[w2]] = w2
    # print(dewire[ops[w1]], dewire[ops[w2]])
    #
    # print("CLEAN??")
    # print(w1, ops[w1], dewire[ops[w1]])
    # print(w2, ops[w2], dewire[ops[w2]])

    swapped += [w1, w2]


def find_wire(op: str, wire: str) -> str:
    for opv in ops.values():
        if op == opv[0] and wire in opv[1:]:
            return dw(opv[0], opv[1], opv[2])
    return ""

carries: list[str] = []

swap("z13", "vcv")
swap("z19", "vwp")
swap("z25", "mps")
swap("cqm", "vjv")

for wire in sorted(ops.keys(), reverse=False):
    if not wire.startswith("z"):
        continue

    d = find_dependents(wire)
    n = int(wire[1:])
    x, y = ("x" + wire[1:]), ("y" + wire[1:])

    print(">>>", n, carries)

    if n == 0:
        carry = dw("AND", x, y)
        carries.append(carry)
    elif n == 45:
        lc = carries[-1]
        print("Z", lc)
    else:
        lc = carries[-1] # khb, snc -> hgj
        g1 = dw("XOR", x, y) # X33, Y33 -> vjv
        g2 = dw("AND", x, y) # X33, Y33 -> cqm
        g3 = dw("XOR", lc, g1) # cqm, hgj -> Z33
        g4 = dw("AND", lc, g1) # cqm, hgj -> djh
        g5 = dw("OR", g2, g4) # vjv, djh -> qnw
        carry = g5
        carries.append(carry)

print(swapped)

print(",".join(sorted(swapped)))

end = perf_counter_ns()
t = end - start
precision = min(3 * math.floor(math.log(t) / math.log(10) / 3), 9)
unit = ["ns", "μs", "ms", "s"][precision//3]
print(f"duration: {t/10**precision:.3f}{unit}")
