"""
well, this one is interesting. Sounds hard, and the second part can only get harder.
Looking at my input, i got a few thoughts.
- Some shapes can be reduced into simple shapes (without voids)
- edge case would be if the area is not big enough for most inefficient positioning.

combining that, I can also take the trivial shapes, subtract their volume from the total to determine feasability of the rest i guess.

Kinda feeling like cheating by hard coding the presents' geometry
"""

import sys

START_OF_DIMENSIONS = 30


class Tree:
    def __init__(self, info: str) -> None:
        spl = info.split(":")
        dim = spl[0].split("x")

        self.x: int = int(dim[0])
        self.y: int = int(dim[1])
        self.volume = self.x * self.y
        self.presents: list = [int(x) for x in spl[1].strip().split()]


class Present:
    def __init__(self, number, volume) -> None:
        self.number = number
        self.volume = volume

    pass


try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    file_lines = file.readlines()
    shapes = []
    for i, line in enumerate(file_lines[:START_OF_DIMENSIONS]):
        if line[0].isnumeric():
            total = sum([x.count("#") for x in file_lines[i + 1 : i + 4]])
            shapes.append(Present(int(line[0]), total))

    possible = 0
    impossible = 0
    unknown = 0
    for tree in file_lines[START_OF_DIMENSIONS:]:
        treeObject = Tree(tree)
        smaller = sum([i[0] * i[1].volume for i in zip(treeObject.presents, shapes)])
        bigger = sum([i * 9 for i in treeObject.presents])
        if smaller > treeObject.volume:
            impossible += 1
        elif bigger <= treeObject.volume:
            possible += 1
        else:
            unknown += 1

    print(f"unknown: {unknown}, possible: {possible}, impossible: {impossible}")
