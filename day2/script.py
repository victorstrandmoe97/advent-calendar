def generate_invalids_up_to(max_n: int) -> set[int]:
    invalids = set()
    max_len = len(str(max_n))

    for base_len in range(1, max_len + 1):
        for repeat in range(2, max_len + 1):
            total_len = base_len * repeat
            if total_len > max_len:
                break

            start = 10 ** (base_len - 1)
            end = 10 ** base_len

            for base in range(start, end):
                s = str(base) * repeat
                n = int(s)
                if n > max_n:
                    break
                invalids.add(n)

    return invalids


def solve_part2(text: str) -> int:
    ranges = []
    max_n = 0

    for part in text.strip().split(","):
        a, b = map(int, part.split("-"))
        ranges.append((a, b))
        max_n = max(max_n, b)

    invalids = generate_invalids_up_to(max_n)

    total = 0
    for n in invalids:
        for a, b in ranges:
            if a <= n <= b:
                total += n
                break

    return total


if __name__ == "__main__":
    import sys
    data = sys.stdin.read()
    print(solve_part2(data))

