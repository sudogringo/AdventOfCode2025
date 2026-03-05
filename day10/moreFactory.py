"""
little bit different.
buttons are +1 counters for their position. objective is now last portion.
storing data in array for the counters
the button pushes will be another tree

Okay, so this didnt work. the amount of nodes as went deeper became too much.
I understood more the graph issue but not sure how they calculate the minimum with that way. But after reading it a couple of times, the bifuricate way seems like the reasonable way to go.
"""

import sys


class Node:
    def __init__(self, switch: list, parent: Node | None, value: list | None) -> None:
        self.switch: list[int] = switch
        self.parent: Node | None = parent
        self.children = list()
        self.value: list = value if value is not None else self.subValues()

    def __str__(self) -> str:
        return f"{self.switch}"

    def __repr__(self) -> str:
        return f"{self.switch}"

    def __getitem__(self, index):
        return self.switch[index]

    def subValues(self) -> list:
        assert self.parent is not None
        values = self.parent.value.copy()
        for i in range(len(values)):
            values[i] -= self.switch[i]
        return values


def newNode(switch, parent, value) -> Node:
    node = Node(switch, parent, value)
    return node


def insert(root: Node, switch) -> Node | None:
    node = newNode(switch, root, None)
    if min(node.value) >= 0:
        root.children.append(node)
        return node
    else:
        return None


class Machine_data:
    def __init__(self, objective: str, switches: list) -> None:
        self.objective = convertTailToList(objective)
        self.switches = [
            convertSwitchTupleToList(len(self.objective), switch) for switch in switches
        ]

    def __getitem__(self, index):
        return self.switches[index]

    def __str__(self) -> str:
        return f"M: {self.objective}, {self.switches}"


def getDataLine(line: str) -> Machine_data:
    split_data = line.strip().split("]", 1)[1].split()
    machine = Machine_data(split_data[-1], split_data[:-1])

    return machine


def convertTailToList(symbols: str) -> list:
    listOfStrings = symbols.strip("{}").split(",")
    objective = [int(value) for value in listOfStrings]

    return objective


def convertSwitchTupleToList(width: int, switch: str) -> list:
    striped = switch.strip("()").split(",")
    oneLiner = [1 if str(i) in striped else 0 for i in range(width)]

    return oneLiner


def insertSwitches(parent: Node, switches: list, cache: dict) -> list:
    nodes = list()
    for switch in switches:
        newNode = insert(parent, switch)
        if newNode is not None:
            nodes.append(newNode)
            cache[newNode] = sum(newNode.value)

    return nodes


# Main...
try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    machine_files = file.readlines()

    count = 0
    for machine in machine_files:
        machineData = getDataLine(machine)
        print(machineData)
        cache = dict()

        allZeros = [0 for i in machineData.objective]
        root = Node(allZeros, None, machineData.objective)
        depth = 0
        lowestNodes = [root]
        while 0 not in cache.values() and len(lowestNodes):
            depth += 1
            nodes = list()
            for node in lowestNodes:
                cache = dict()
                nodes += insertSwitches(node, machineData.switches, cache)
                if 0 in cache.values():
                    break
            print(depth)
            lowestNodes = nodes
        count += depth
    print(count)
