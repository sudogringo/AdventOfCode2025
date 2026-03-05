import sys

"""
think about this:
    go line by line, 
    find 'S', this is first beam track down till hit
    find '^', collect possibles, cache the info

    return clause : any spot at y = len(lines)

    collect posibles : track down left and right of pos (if within bondaries) and add possition of splitter

    f(something) : splitter(x, y)
"""

GOAL = (-1, -1)


def findStart(lines: list[str]) -> tuple[int, int]:
    pos = lines[0].find("S")
    trackDown = [row[pos + 1] for row in lines]
    return (pos, trackDown.index("^"))


def findSplitters(pos: tuple[int, int]) -> list[tuple[int, int]]:
    x, y = pos
    splitters = []

    trackRight = [row[x + 1] for row in lines[y:] if x + 1 <= len(lines[y])]
    trackLeft = [row[x - 1] for row in lines[y:] if x - 1 >= 0]
    if "^" in trackLeft:
        newY = trackLeft.index("^") + y
        splitters.append((x - 1, newY))
    elif trackLeft.count(".") == len(trackLeft):
        splitters.append(GOAL)

    if "^" in trackRight:
        newY = trackRight.index("^") + y
        splitters.append((x + 1, newY))
    elif trackRight.count(".") == len(trackRight):
        splitters.append(GOAL)

    return splitters


def countTimelines(pos: tuple[int, int], splitters: list[tuple[int, int]]):
    return countTimelinesCached(pos, splitters, {})


def countTimelinesCached(
    pos: tuple[int, int], splitters: list[tuple[int, int]], cache: dict
) -> int:
    if pos == GOAL:
        return 1

    if pos in cache:
        return cache[pos]

    total = sum(
        countTimelinesCached(splitter, findSplitters(splitter), cache)
        for splitter in splitters
    )
    cache[pos] = total
    return total


try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    lines = file.readlines()
    start = findStart(lines)
    print(countTimelines(start, findSplitters(start)))
