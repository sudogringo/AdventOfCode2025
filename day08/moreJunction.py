"""
WAY TOO MANY PRINTS
connect and count how many circuits or check length of modified circuit

this needs cleaned up.
"""

import sys, math

try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")


class Position:
    def __init__(self, xyz: list[str]) -> None:
        self.x: int = int(xyz[0])
        self.y: int = int(xyz[1])
        self.z: int = int(xyz[2])

    def __str__(self) -> str:
        return f"{self.x} {self.y} {self.z}"


class Box:
    def __init__(self, position: Position) -> None:
        self.position = position
        self.circuit = Circuit(self)

    def connectTo(self, box):
        merged = self.circuit.union(box.circuit)
        for c in merged.boxes:
            c.circuit = merged

    def __str__(self) -> str:
        return f"Box @ {self.position}"

    def __repr__(self) -> str:
        return self.__str__()


class Circuit:
    def __init__(self, box: Box) -> None:
        self.boxes = {box}

    def union(self, circuit):
        self.boxes.update(circuit.boxes)
        return self

    def __repr__(self) -> str:
        return f"circuit: {self.boxes}"
        # return f"circuit: {len(self.boxes)}"


def distance(box1, box2) -> float:
    return math.sqrt(
        pow((box1.position.x - box2.position.x), 2)
        + pow((box1.position.y - box2.position.y), 2)
        + pow((box1.position.z - box2.position.z), 2)
    )


def getDistances(boxes: list) -> dict:
    box_distances = {}
    for i, box in enumerate(boxes):
        for otherBox in boxes[i + 1 :]:
            box_distances[(box, otherBox)] = distance(box, otherBox)
    return box_distances


def getCircuits(boxes: list) -> set:
    return set(box.circuit for box in boxes)


def creatConns(sortedDisctances: list, length_of_boxes: int) -> tuple[Box, Box]:
    boxes, _ = sortedDisctances[0]
    box1, box2 = boxes
    i = 0
    while len(box1.circuit.boxes) != length_of_boxes:
        i += 1
        boxes, _ = sortedDisctances[i]
        box1, box2 = boxes
        box1.connectTo(box2)
        print(f"current len{len(box1.circuit.boxes)}")
    return boxes


with open(FILE_PATH, "r") as file:
    boxes = file.readlines()

    boxes = [Box(Position(box.strip().split(","))) for box in boxes]

    [print(box) for box in boxes]

    distances = getDistances(boxes)

    sortedDisctances = list(sorted(distances.items(), key=lambda distance: distance[1]))
    last_boxes = creatConns(sortedDisctances, len(boxes))

    circuits = list(
        sorted(getCircuits(boxes), key=lambda c: len(c.boxes), reverse=True)
    )

    print(len(circuits))
    [print(circuit.boxes) for circuit in circuits]
    print([len(circuit.boxes) for circuit in circuits])

    print("---")
    b1, b2 = last_boxes
    print(b1.position.x * b2.position.x)
    # print(math.prod([len(circuit.boxes) for circuit in circuits][0:3]))
