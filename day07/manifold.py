import sys

# not 1593

"""
think about this:
    go line by line, 
    find 'S', this is first beam
    find '^', if beam above, check for beams in new spots
"""

COUNT = 0


def newBeams(pos: int, beams: list) -> list:
    """
    check left and right of pos, if no beam and within limits, new beam and count
    """
    left = pos - 1
    right = pos + 1
    if 0 <= left and not beams[left]:
        beams[left] = True
    if right <= len(beams) and not beams[right]:
        beams[right] = True

    return beams


def start(pos: int, beams: list) -> list:
    beams[pos] = True
    return beams


def split(pos: int, beams: list) -> list:
    global COUNT
    if beams[pos]:
        COUNT += 1
        beams[pos] = not beams[pos]
        beams = newBeams(pos, beams)
    return beams


try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    lines = file.readlines()

    beams = [False for _ in range(len(lines[0]))]

    for line in lines:
        for pos, char in enumerate(line):
            match char:
                case "S":
                    beams = start(pos, beams)
                case "^":
                    split(pos, beams)
                case _:
                    pass

    print(f"Count: {COUNT}")
