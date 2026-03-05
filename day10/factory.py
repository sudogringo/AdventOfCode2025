"""
Another interesting one.
Gonna requiere i think:
    - XOR binary operation
    - string to binary conversion
    - linked trees containing binary operator and value of that branch
    - (Maybe) some cache system for the linked tree.
With the data, first part is objective, following tuples are switches, list can be disregared.
"""

import sys


class Node:
    def __init__(self, switch: int, root: Node | None) -> None:
        self.switch = switch
        self.root = root
        self.children = list()

    def __str__(self) -> str:
        return f"{self.switch}"

    def __repr__(self) -> str:
        return f"{self.switch}"
        # return f"{self.switch}, {self.root}"


def newNode(switch, root) -> Node:
    node = Node(switch, root)
    return node


def insert(root: Node | None, switch) -> Node:

    if root is None:
        return newNode(switch, None)

    node = newNode(switch, root)
    root.children.append(node)

    return node


class Machine_data:
    def __init__(self, objective: str, switches: list) -> None:
        self.objective = convertSymbolToInt(objective)
        self.switches = [
            convertSwitchTupleToInt(len(objective) - 3, switch) for switch in switches
        ]

    def __getitem__(self, index):
        return self.switches[index]

    def __str__(self) -> str:
        return f"M: {self.objective}, {self.switches}"


def getDataLine(line: str) -> Machine_data:
    split_data = line.split("{", 1)[0].split()
    machine = Machine_data(split_data[0], split_data[1:])
    return machine


def convertSymbolToInt(symbols: str) -> int:
    temp = symbols.replace("#", "1").replace(".", "0")[1:-1]
    binary = int(temp, 2)
    return binary


def convertSwitchTupleToInt(width: int, switch: str) -> int:
    striped = switch.strip("()").split(",")
    oneLiner = "".join("1" if str(i) in striped else "0" for i in range(width + 1))
    binary = int(oneLiner, 2)

    return binary


def base_objective(machine: Machine_data) -> int:
    return int("{0:0b}".format(machine.objective), 2)


def getNodeHistory(parent: Node) -> dict:
    if parent.root is not None:
        parent_switches = {
            x.switch: [y.switch for y in x.children] for x in parent.root.children
        }
    else:
        parent_switches = dict()
    return parent_switches


def isPathinTree(path: set, tree: list) -> bool:
    for otherPath in tree:
        if path.issubset(otherPath):
            return True

    return False


def getPathToRoot(node: Node) -> set:
    path = {node.switch}
    current = node
    while current.root is not None:
        path.add(current.root.switch)
        current = current.root

    return path


def addNodesToTree(nodes: list, tree: list) -> None:
    for node in nodes:
        tree.append(getPathToRoot(node))


def insertSwitches(parent: Node, switches: list, tree: list, cache: dict) -> list:
    nodes = list()
    small_cache = dict()
    path = getPathToRoot(parent)
    for switch in switches:
        pathWithSwitch = path.union({switch})
        if (switch in path) or isPathinTree(pathWithSwitch, tree):
            continue
        newNode = insert(parent, switch)
        nodes.append(newNode)
        current_value = cache[newNode.root]
        cache[newNode] = current_value ^ switch
        small_cache[newNode] = cache[newNode]
        tree.append(pathWithSwitch)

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
        cache = dict()

        root = Node(0, None)
        cache[root] = 0
        depth = 0
        lowestNodes = [root]
        tree = list()
        while machineData.objective not in cache.values():
            depth += 1
            nodes = list()
            for node in lowestNodes:
                nodes += insertSwitches(node, machineData.switches, tree, cache)
                if machineData.objective in cache.values():
                    break
            lowestNodes = nodes
        count += depth
    print(count)
