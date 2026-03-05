import sys

# Fucking minesweeper
# condition, fewer than 4 in 8 adjacent tiles

TOTAL = 0

try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")


def checkSpace(wh: list, x: int, y: int) -> bool:
    adjacents = []
    for i, row in enumerate(wh[max(x - 1, 0) : min(x + 2, len(wh))], max(x - 1, 0)):
        # print(f"row {i}, {row}")
        for j, space in enumerate(wh[i][max(y - 1, 0) : min(y + 2, len(wh[i]))]):
            # print(f"space {j}, {space}")
            adjacents.append(space)

    adjacents.remove(wh[x][y])
    # print(f"checking {x} {y}, value: {wh[x][y]}")
    # print(adjacents)
    return adjacents.count("@") < 4 and wh[x][y] == "@"


def addToTotal() -> None:
    global TOTAL

    TOTAL = TOTAL + 1


def iterateOver(wh: list) -> list:
    results = []
    for i, row in enumerate(wh):
        rowAfter = []
        print(row)
        for j, space in enumerate(row):
            if checkSpace(wh, i, j):
                addToTotal()
                rowAfter.append("x")
            else:
                rowAfter.append(space)
        results.append(rowAfter)

    for i, row in enumerate(results):
        results[i] = "".join(row)

    return results


with open(FILE_PATH, "r") as file:
    warehouse = file.readlines()

    # fix n/
    for pos, line in enumerate(warehouse):
        warehouse[pos] = line.strip()

    # assert not checkSpace(warehouse, 0, 0)  # not roll
    # assert not checkSpace(warehouse, 1, 1)
    # assert checkSpace(warehouse, 0, 3)
    # assert checkSpace(warehouse, 9, 8)

    prior = warehouse
    iteration = iterateOver(warehouse)
    while prior != iteration:
        prior = iteration
        iteration = iterateOver(iteration)

    print("-" * 10)

    print(TOTAL)
