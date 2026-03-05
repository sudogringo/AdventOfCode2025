import sys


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


def grabInput() -> list[str]:
    try:
        FILE_PATH = sys.argv[1]
    except IndexError:
        raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

    with open(FILE_PATH, "r") as file:
        lines = file.readlines()
        return lines
