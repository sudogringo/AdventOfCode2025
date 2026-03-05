class Interval:
    def __init__(self, start: int, end: int):
        self.start = start
        self.end = end

    def __contains__(self, value: int):
        if self.start <= value and value <= self.end:
            return True
        return False

    def __str__(self):
        return f"{self.start} - {self.end}"


class Node:
    def __init__(self, interval: Interval):
        self.interval = interval
        self.max = interval.end
        self.left: Node | None = None
        self.right: Node | None = None

    def __str__(self):
        return f"{self.interval}, left: {self.left} right: {self.right}"


def newNode(interval) -> Node:  # sounds kinda stupid
    node = Node(interval)
    return node


def insert(root: Node | None, interval: Interval) -> Node:
    # inserts new node without overlapping checks nor containing checks

    if root is None:
        return newNode(interval)

    if interval.start < root.interval.start:
        root.left = insert(root.left, interval)
    else:
        root.right = insert(root.right, interval)

    if root.max < interval.end:
        root.max = interval.end

    return root


def isOverlapping(i1: Interval, i2: Interval) -> bool:
    if i1.end >= i2.start and i2.end >= i1.start:
        return True
    return False


def overlapSearch(root, i):

    if root is None:
        return None

    if isOverlapping(root.interval, i):
        return root.interval

    if root.left is not None and root.left.end >= i.start:
        return overlapSearch(root.left, i)

    return overlapSearch(root.right, i)


def isContained(checking: Interval, papa: Interval) -> bool:
    if checking.start in papa and checking.end in papa:
        return True
    return False


def biggerInterval(i1: Interval, i2: Interval) -> Interval:
    newInterval = Interval(min(i1.start, i2.start), max(i1.end, i2.end))
    return newInterval


def insertCheck(root: Node | None, interval: Interval) -> Node:
    # Insert normal but check for containment, or overlap with no children
    if root is None:
        return newNode(interval)

    if isContained(interval, root.interval):
        return root

    if (
        isOverlapping(interval, root.interval)
        and root.left is None
        and root.right is None
    ):
        root.interval = biggerInterval(interval, root.interval)
        return root

    if interval.start < root.interval.start:
        root.left = insert(root.left, interval)
    else:
        root.right = insert(root.right, interval)

    if root.max < interval.end:
        root.max = interval.end

    return root
