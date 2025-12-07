import sys

def max_bank_joltage(line: str) -> int:
    best_prefix = -1
    best_value = -1

    for ch in line.strip():
        d = ord(ch) - 48
        if best_prefix != -1:
            best_value = max(best_value, best_prefix * 10 + d)
        best_prefix = max(best_prefix, d)

    return best_value

total = 0
for line in sys.stdin:
    line = line.strip()
    if line:
        total += max_bank_joltage(line)

print(total)

