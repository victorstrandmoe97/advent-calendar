import sys
import bisect

data = sys.stdin.read().strip().splitlines()

ranges = []
i = 0
while i < len(data) and "-" in data[i]:
    a, b = map(int, data[i].split("-"))
    ranges.append((a, b))
    i += 1

values = list(map(int, data[i+1:]))

# Merge overlapping ranges
ranges.sort()
merged = []
for a, b in ranges:
    if not merged or a > merged[-1][1] + 1:
        merged.append([a, b])
    else:
        merged[-1][1] = max(merged[-1][1], b)

# Binary search helper
starts = [r[0] for r in merged]

count = 0
for v in values:
    idx = bisect.bisect_right(starts, v) - 1
    if idx >= 0 and merged[idx][0] <= v <= merged[idx][1]:
        count += 1

print(count)
