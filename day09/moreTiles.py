"""

Gotta do the same thing but verify that the area is contained in the major area defined by the points.

Gonna try a raycast approach
ray from infinity into to point. even out, odd in.
Probably gott to do twice

GUESS WHAT DOESNT WORK???
Ran for hours, and apparently overshot

"""

import sys

EDGES = list()
CACHE = dict()

class Point:
    def __init__(self, point: list) -> None:
        self.x = int(point[0])
        self.y = int(point[1])

    def __repr__(self) -> str:
        return f"P @ {self.x}, {self.y}"

    def __eq__(self, other):
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))


def checkArea(p: Point, q: Point) -> int:
    area = (abs(p.x - q.x) + 1) * (abs(p.y - q.y) + 1)
    return area


# BUG: doesnt work.
def movein(right: int, left: int, points: list, comparison: dict):
    '''
    comparison: dictionary, of areas, (p, q): area
    '''
    match right + left:
        case -1: # centered
            # check right
            newright = right
            newleft = left + 1
            print("r")
        case 0: # right checked
            # check left
            newleft = left - 1
            newright = right - 1
            print("l")
        case _: # left checked
            newright = right 
            newleft = left + 1
            print("c")
    print(f"r:{newright}, l:{newleft}")
    area = checkArea(points[newleft], points[newright])

    print(comparison)
    checks = sorted(comparison, reverse=True)[0:1]
    if len(comparison) < 6 or (area > checks[0] and area > checks[1]):
        comparison[area] = (points[newleft], points[newright])
        return movein(newright, newleft, points, comparison)
    r, l = comparison[sorted(comparison, reverse=True)[0]]
    return  (r, l)


def findBiggy(points: list) -> int:
    area = 0
    for point in points:
        for q in points:
            check = checkArea(point, q)
            if check > area and isAreaInShape(getEdgePoints(point, q)):
                area = check
                print(f"new area: {area}")
    return area

def getEdgePoints(p: Point, q: Point) -> set[Point]:
    '''
    Get all points on edge of area
    '''
    points = set()
    points.update([Point([i, p.y]) for i in range(min(p.x, q.x), max(p.x, q.x))])
    points.update([Point([p.x, i]) for i in range(min(p.y, q.y), max(p.y, q.y) + 1)])
    points.update([Point([i, q.y]) for i in range(min(p.x, q.x), max(p.x, q.x))])
    points.update([Point([q.x, i]) for i in range(min(p.y, q.y), max(p.y, q.y) + 1)])

    return points

def isAreaInShape(border: set[Point]) -> bool:
    for point in border:
        result = CACHE.get(point, checkInside(point))
        if not result:
            return False
    
    return True

def getEdges(shape: list[Point]) -> list[tuple[Point, Point]]:
    '''
    make a list of edges
    '''
    edges = []

    for i, point in enumerate(shape):
        second = shape[i-1]
        edges.append((second, point))

    return edges

def pruneEdges(edges: list[tuple[Point, Point]]) -> list[tuple[Point, Point]]:
    new_edges = []
    for edge in edges:
        p1, p2 = edge
        if p1.x == p2.x:
            new_edges.append(edge)

    return sorted(new_edges, key=lambda i: i[0].x)

            

def getRelevantEdges(point: Point) -> list:
    '''
    returns list of edges that interect raycast from left to right 
    '''
    rel_edges = []
    edges = EDGES
    for edge in edges:
        p1, p2 = edge
        # to the left of the point, point intersects on the y, and the line is not horizontal
        if (point.x >= p1.x or point.x >= p2.x):
            if (p2.y >= point.y >= p1.y or p1.y >= point.y >= p2.y) and (p1.y != p2.y):
                if len(rel_edges) == 0 or sameSide(edge, rel_edges[0], point):
                    rel_edges.append(edge)
        else:
            break

    return rel_edges

def sameSide(edge: tuple, first: tuple, point) -> bool:
    p1, p2 = edge
    q1, q2 = first
    average_y_p = (p1.y + p2.y) / 2
    average_y_q = (q1.y + q2.y) / 2
    if (average_y_p - point.y * average_y_q - point.y ) > 0:
        return True
    return False


def checkInside(point: Point) -> bool:
    '''
    check point inside shape
    only need to check the border of rectangle
    '''
    global CACHE
    edges_crossed = getRelevantEdges(point)
    if len(edges_crossed) % 2 == 0:
        CACHE[point] = False
        return False
    else:
        CACHE[point] = True
        return True

def getLimits(shape: list[Point]) -> dict:
    limits = dict()
    x_min = shape[0].x
    x_max = shape[0].x
    y_min = shape[0].y
    y_max = shape[0].y
    for point in shape:
        x_min = min(x_min, point.x)
        y_min = min(y_min, point.y)

        x_max = max(x_max, point.x)
        y_max = max(y_max, point.y)

    limits["x"] = {"minimum": x_min, "maximum": x_max}
    limits["y"] = {"minimum": y_min, "maximum": y_max}

    return limits

try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")


with open(FILE_PATH, "r") as file:
    tiles = file.readlines()
    points = [Point(tile.strip().split(",")) for tile in tiles]
    EDGES = pruneEdges(getEdges(points))

    # print(sorted(list(getEdgePoints(Point([2,3]), Point([9,5]))), key=lambda point: (point.x, point.y)))
    # print(getRelevantEdges(Point([9,3])))
    # print(checkInside(Point([3,4])))
    # print(isAreaInShape(getEdgePoints(Point([2,3]), Point([9,5]))))
    area = findBiggy(sorted(points, key=lambda point: point.x))
    print(f"area: {area}")
