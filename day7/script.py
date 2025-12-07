import sys

def count_splits(grid):
    if not grid:
        return 0
    H, W = len(grid), len(grid[0])

    # Find starting position S
    S_r = S_c = None
    for r, row in enumerate(grid):
        c = row.find('S')
        if c != -1:
            S_r, S_c = r, c
            break
    if S_r is None:
        return 0

    stack = [(S_r + 1, S_c)]  # beam starts just below S, moving downward
    visited = set()
    splits = 0

    while stack:
        r, c = stack.pop()

        # Out of bounds -> beam exits manifold
        if r < 0 or r >= H or c < 0 or c >= W:
            continue

        # If we've already had a beam at this cell, further beams behave identically
        if (r, c) in visited:
            continue
        visited.add((r, c))

        ch = grid[r][c]

        if ch == '^':
            # Beam is split here
            splits += 1
            # New beams start from immediate left and right, still moving downward
            stack.append((r, c - 1))
            stack.append((r, c + 1))
        else:
            # Empty space (or S if ever encountered from below): keep going downward
            stack.append((r + 1, c))

    return splits


def main():
    grid = [line.rstrip("\n") for line in sys.stdin if line.rstrip("\n")]
    result = count_splits(grid)
    print(result)


if __name__ == "__main__":
    main()
