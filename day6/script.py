import sys

lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]

# Last line = operators
ops = lines[-1].split()
rows = [list(map(int, r.split())) for r in lines[:-1]]

col_count = len(ops)

# Sanity check
for r in rows:
    if len(r) != col_count:
        raise RuntimeError(f"Row length {len(r)} != operator count {col_count}")

total = 0

for i, op in enumerate(ops):
    values = [row[i] for row in rows]

    if op == "+":
        total += sum(values)
    elif op == "*":
        prod = 1
        for v in values:
            prod *= v
        total += prod
    else:
        raise RuntimeError(f"Invalid operator: {op}")

print(total)
