"""
So gonna follow the guidance of https://old.reddit.com/r/adventofcode/comments/1pk87hl/2025_day_10_part_2_bifurcate_your_way_to_victory/

simply:
    using some of part 1. Find all of the posible solutions where the binary number is the parity of the tail.
    for each set, subtract from target one press of each button.
    that result divided by 2 -> recursion of that.
    the formula: nro of buttons pressed + 2 * f(target)
    where min(f(target)) >= 0 and end of recursion at 0

Not very fast, took like 10min.
"""

import sys, itertools


class Combination:
    def __init__(self, switches, value) -> None:
        self.switches: set = switches
        self.value: int = value

    def __str__(self) -> str:
        return f"{self.switches}[{self.value}]"

    def __repr__(self) -> str:
        return f"{self.switches}[{self.value}]"


class Node:
    def __init__(self, switch: Switch, root: Node | None) -> None:
        self.switch = switch
        self.root = root
        self.children = list()

    def __str__(self) -> str:
        return f"{self.switch}"

    def __repr__(self) -> str:
        return f"{self.switch}"


def newNode(switch, root) -> Node:
    node = Node(switch, root)
    return node


def insert(root: Node | None, switch) -> Node:

    if root is None:
        return newNode(switch, None)

    node = newNode(switch, root)
    root.children.append(node)

    return node


class Switch:
    def __init__(self, name, binary) -> None:
        self.name: str = name
        self.value: int = binary

    def __repr__(self) -> str:
        return f"{self.name}[{self.value}]"


class Machine_data:
    def __init__(self, objective: list, switches: list) -> None:
        self.objective = objective
        self.binaryObjective = getObjectiveAsBinary(self.objective)
        self.switches = switches

    def __getitem__(self, index):
        return self.switches[index]

    def __str__(self) -> str:
        return f"M: {self.objective}[{self.binaryObjective}], {self.switches}"


def getDataLine(line: str) -> Machine_data:
    split_data = line.strip().split("]", 1)[1].split()
    objective = convertTailToList(split_data[-1])
    switches = [
        convertSwitchTupleToSwitch(len(objective) - 1, switch)
        for switch in split_data[:-1]
    ]
    machine = Machine_data(objective, switches)

    return machine


def getObjectiveAsBinary(objective: list) -> int:
    binary = "".join("1" if integer % 2 == 1 else "0" for integer in objective)
    return int(binary, 2)


def convertTailToList(symbols: str) -> list:
    listOfStrings = symbols.strip("{}").split(",")
    objective = [int(value) for value in listOfStrings]

    return objective


def convertSwitchTupleToSwitch(width: int, switch: str) -> Switch:
    striped = switch.strip("()").split(",")
    oneLiner = "".join("1" if str(i) in striped else "0" for i in range(width + 1))
    binary = int(oneLiner, 2)

    return Switch(switch, binary)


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
        path.add(current.switch)
        current = current.root

    return path


def addNodesToTree(nodes: list, tree: list) -> None:
    for node in nodes:
        tree.append(getPathToRoot(node))


def insertSwitches(parent: Node, switches: list, tree: list, cache: dict) -> list:
    nodes = list()
    path = getPathToRoot(parent)
    for switch in switches:
        pathWithSwitch = path.union({switch})
        if (switch in path) or isPathinTree(pathWithSwitch, tree):
            continue
        newNode = insert(parent, switch)
        nodes.append(newNode)
        current_value = cache[newNode.root]
        cache[newNode] = current_value ^ switch.value
        tree.append(pathWithSwitch)

    return nodes


def getBitsFromSet(switches: list) -> int:
    bits = 0
    for switch in switches:
        bits = bits ^ switch.value
    return bits


def getBitsFromCombination(combination: Combination) -> int:
    bits = 0
    for switch in combination.switches:
        bits = bits ^ switch.value
    combination.value = bits
    return bits


def checkSwitches(machineData: Machine_data) -> dict:
    cache = dict()
    iters = list()
    for length in range(len(machineData.switches)):
        iters += list(itertools.combinations(machineData.switches, length + 1))
    for combination in iters:
        combo = Combination(set(combination), 0)
        cache[combo] = getBitsFromCombination(combo)

    # Adding zero press
    cache[Combination({Switch("()", 0)}, 0)] = 0
    return cache


def mapMachine(machine: Machine_data):
    cache = dict()
    root = Node(Switch("(0)", 0), None)
    cache[root] = 0
    depth = 0
    lowestNodes = [root]
    tree = list()
    while len(lowestNodes) > 0:
        depth += 1
        nodes = list()
        for node in lowestNodes:
            nodes += insertSwitches(node, machine.switches, tree, cache)
        lowestNodes = nodes
    return cache


def getMatchingFromCache(machineData: Machine_data, cache: dict) -> list:
    possibles = list()
    for combination in cache:
        if cache[combination] == machineData.binaryObjective:
            possibles.append(combination)
    return possibles


def getPosibles(cache: dict, machine: Machine_data) -> list:
    posibles = list()
    for node in cache:
        if cache[node] == machine.binaryObjective:
            posibles.append(getPathToRoot(node))
    return posibles


def subtractObjective(prior: list, switches: list) -> list:
    return [
        k - sum(s.name.count(str(i)) for s in switches) for i, k in enumerate(prior)
    ]


def divideObjectiveByTwo(objective: list) -> list:
    return [k // 2 for k in objective]


def getNumberOfButtonPresses(possible: Combination) -> int:
    size = len(possible.switches)
    if size == 1 and possible.switches.pop().value == 0:
        return 0
    return size


def getMin(machineData) -> int:
    """
    recursion returns 0 when {0,0,0,0} or really high number like 100k when negative
    """
    if machineData.binaryObjective in machine_cache:
        return machine_cache[machineData.binaryObjective]
    elif machineData.objective.count(0) == len(machineData.objective):
        return 0
    elif min(machineData.objective) < 0:
        return 100000

    mapping = checkSwitches(machineData)
    possibles = getMatchingFromCache(machineData, mapping)
    # print(machineData)
    # print(possibles)
    if len(possibles) == 0:
        return 100000

    some = min(
        [
            (
                getNumberOfButtonPresses(possible)
                + 2
                * getMin(
                    Machine_data(
                        divideObjectiveByTwo(
                            subtractObjective(machineData.objective, possible.switches)
                        ),
                        machineData.switches,
                    )
                )
            )
            for possible in possibles
        ]
    )
    return some


try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    machine_files = file.readlines()

    count = 0
    for machine in machine_files:
        machine_cache = dict()
        machineData = getDataLine(machine)
        # print(machineData)
        # [print(x) for x in checkSwitches(machineData)]
        # print("possible")
        # [
        #     print(y)
        #     for y in getMatchingFromCache(machineData, checkSwitches(machineData))
        # ]
        minium = getMin(machineData)
        print(minium)
        count += minium
    print(f"Count: {count}")

    # TODO: Currently slow. I think i need to cache f({machine}) = min value
