dial = 50
hits = 0

with open("input.txt") as f:
    for line in f:
        line = line.strip()
        dir = line[0]
        steps = int(line[1:])

        if dir == "R":
            dial = (dial + steps) % 100
        else:
            dial = (dial - steps) % 100

        if dial == 0:
            hits += 1

print(hits)
