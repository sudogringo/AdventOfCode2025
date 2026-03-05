import sys
from IntervalNode import *

COUNT = 0


def getSplit(lines: list) -> int:
    # return int of split point, or -1
    for i, line in enumerate(lines):
        if line == "":
            return i
    return -1


def getRange(ids: str) -> tuple[int, int]:
    # From day02
    assert "-" in ids
    idsList = ids.split("-")
    assert idsList[0].isdigit(), f"not digit: {idsList}"
    assert idsList[1].isdigit(), f"not digit: {idsList}"
    return (int(idsList[0]), int(idsList[1]))


def numericalSearch(root: Node | None, i: int) -> Node | None:
    # check if i in node, else check i lower than left max, else check right
    if root is None:
        return None

    if i in root.interval:
        return root

    if root.left is not None and root.left.max >= i:
        return numericalSearch(root.left, i)

    if root.right is not None:
        return numericalSearch(root.right, i)

    return None


try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    lines = file.readlines()

    for i, line in enumerate(lines):
        lines[i] = line.strip()

    splitpoint = getSplit(lines)

    intervals = lines[:splitpoint]

    ids = lines[(splitpoint + 1) :]

    print(intervals)
    print("---")
    print(ids)

    root = None
    for interval in intervals:
        start, end = getRange(interval)
        root = insert(root, Interval(start, end))

    for i in ids:
        if numericalSearch(root, int(i)) is not None:
            COUNT = COUNT + 1
            print(i)

    print("---")
    print(COUNT)
