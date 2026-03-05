import sys

COUNT = 0

# First tried some stupid interval tree shenanigan. Waste of time.


def getSplit(lines: list) -> int:
    # return int of split point, or -1
    for i, line in enumerate(lines):
        if line == "":
            return i
    return -1


def getRange(ids: str) -> list[int]:
    # From day02 modified
    assert "-" in ids
    idsList = ids.split("-")
    assert idsList[0].isdigit(), f"not digit: {idsList}"
    assert idsList[1].isdigit(), f"not digit: {idsList}"
    return [int(idsList[0]), int(idsList[1])]


try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    lines = file.readlines()

    for i, line in enumerate(lines):
        lines[i] = line.strip()

    splitpoint = getSplit(lines)

    ranges = []
    intervals = lines[:splitpoint]
    for interval in intervals:
        ranges.append(getRange(interval))

    intervalsSorted = sorted(ranges)

    print(f"started with {len(intervalsSorted)} id ranges")

    reference = intervalsSorted[0]
    for inter in intervalsSorted[1:]:
        print(f"ref: {reference} r{inter}")
        if inter[1] <= reference[1]:
            continue
        if inter[0] > reference[1]:
            # add the range to answers
            print(
                f"adding numbers from {reference} to COUNT {COUNT}. total to be addes: {reference[1] - reference[0] + 1}"
            )
            COUNT += (reference[1] - reference[0]) + 1
            reference = inter
        if inter[0] <= reference[1]:
            # new reference but bigger
            reference = [reference[0], inter[1]]
    print(reference)
    COUNT += (reference[1] - reference[0]) + 1

    print("---")
    print(COUNT)
