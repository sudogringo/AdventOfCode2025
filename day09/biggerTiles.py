"""

1. Coordinate compression
2. add polygon edges to dictionary
3. select point, check 4 corners of point-in-polygon, on inside-point, add to dictionary and dfs by checking x and y neighbors adding to stack for adding to dictionary.
4. then do areas.

Took me a while but finally got it. Learned a bunch with this one.
"""

import sys

EDGES = list()
CACHE = dict()
LIMITS = dict()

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

# INFO: New compression & decompression of coordinates
def createUniqueMapping(points: list[Point]) -> tuple[list[int], list[int]]:
    unique_x = sorted(list(set([point.x for point in points])))
    unique_y = sorted(list(set([point.y for point in points])))
    return (unique_x, unique_y)

def compressCoordinates(unique_mapping: tuple) -> list[Point]:
    '''
    compresses unique mapping based on position in array
    '''
    unique_x, unique_y = unique_mapping
    x_map = {x: i for i, x in enumerate(sorted(unique_x))}
    y_map = {y: i for i, y in enumerate(sorted(unique_y))}
    compressed = []
    for point in points:
        compressed.append(Point([x_map[point.x], y_map[point.y]]))
    return compressed
def decompressCoordinate(point: Point, unique_mapping: tuple) -> Point:
    '''
    returns real Coordinate from compressed Coordinate
    '''
    unique_x, unique_y = unique_mapping
    return Point([unique_x[point.x], unique_y[point.y]])

# INFO: New point based filling of Cache for polygon
def addPointsOfEdge(edge: tuple[Point, Point]) -> None:
    global CACHE
    for point in getPointsOfEdge(edge):
        CACHE[point] = True
    

def getPointsOfEdge(edge: tuple[Point, Point]) -> list[Point]:
    '''
    return list of points for a given edge
    '''
    p, q = edge
    if p.x == q.x:
        points = [Point([p.x, i]) for i in range(min(p.y, q.y), max(p.y, q.y) + 1)]
    else:
        points = [Point([i, p.y]) for i in range(min(p.x, q.x), max(p.x, q.x) + 1)]

    return points

def addEdgesOfPolygon(polygon: list[Point]) -> None:
    '''
    adds all edges of polygon to CACHE
    '''
    for i, point in enumerate(polygon):
        second = polygon[i-1]
        addPointsOfEdge((second, point))

# INFO: new system to find inside of polygon and add to CACHE
def findInsideCorner(polygon: list[Point]) -> Point:
    for point in polygon:
        corners = get4Corners(point)
        for corner in corners:
            if corner not in CACHE and checkInside(corner):
                return corner
    return Point([-1,-1])

def fillInPolygon(point: Point) -> None:
    '''
    dfs to fill in.
    '''
    global CACHE
    stack = get4sides(point)
    while len(stack) > 0:
        cur_point = stack.pop()
        CACHE[cur_point] = True
        for point in get4sides(cur_point):
            stack.append(point)


def get4sides(point: Point) -> list[Point]:
    sides = []
    possibles = [Point([point.x-1, point.y]), Point([point.x+1, point.y]), Point([point.x, point.y-1]), Point([point.x, point.y+1])]
    for point in possibles:
        if point not in CACHE:
            sides.append(point)

    return sides

def get4Corners(point: Point) -> list[Point]:
    corners = []
    if (point.x != LIMITS["x"]["minimum"]) and (point.y != LIMITS["y"]["minimum"]):
        corners.append(Point([point.x-1, point.y-1]))
    if (point.x != LIMITS["x"]["maximum"]) and (point.y != LIMITS["y"]["minimum"]):
        corners.append(Point([point.x+1, point.y-1]))
    if (point.x != LIMITS["x"]["minimum"]) and (point.y != LIMITS["y"]["maximum"]):
        corners.append(Point([point.x-1, point.y+1]))
    if (point.x != LIMITS["x"]["maximum"]) and (point.y != LIMITS["y"]["maximum"]):
        corners.append(Point([point.x+1, point.y+1]))

    return corners

def checkArea(p: Point, q: Point) -> int:
    area = (abs(p.x - q.x) + 1) * (abs(p.y - q.y) + 1)
    return area


def findBiggy(points: list) -> tuple[Point, Point] | tuple[None, None]:
    area = 0
    big_p = None
    big_q = None
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            p, q = points[i], points[j]
            check = checkArea(decompressCoordinate(p, unique), decompressCoordinate(q, unique))
            if check > area and isBorderInPolygon(getEdgePoints(p, q)):
                area = check
                big_p = p
                big_q = q
                print(f"new area: {area}")
    return (big_p, big_q)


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

def isBorderInPolygon(border: set[Point]) -> bool:
    for point in border:
        # if point not in CACHE or not CACHE[point]:
        if not CACHE.get(point, False):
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
    requiers sorted array on x axis
    returns list of edges that interect raycast from left to right 
    '''
    rel_edges = []
    edges = EDGES
    for edge in edges:
        p1, p2 = edge
        # to the left of the point, point intersects on the y, and the line is not horizontal
        if (point.x >= p1.x):
            if (p2.y >= point.y >= p1.y or p1.y >= point.y >= p2.y):
                if len(rel_edges) == 0 or sameSide(edge, rel_edges[-1]):
                    rel_edges.append(edge)
        else:
            break

    return rel_edges

def sameSide(edge: tuple, previous: tuple) -> bool:
    p1, p2 = edge
    q1, q2 = previous
    if min(p1.y, p2.y) != max(q1.y, q2.y) or max(p1.y, p2.y) != min(q1.y, q2.y):
        return False
    else:
        return True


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
    '''
    returns dictionary of x and y minimum and maximum values
    '''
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
    unique = createUniqueMapping(sorted(points, key=lambda point: point.x))
    compressedPoints = compressCoordinates(unique)
    LIMITS = getLimits(compressedPoints)
    EDGES = pruneEdges(getEdges(compressedPoints))
    addEdgesOfPolygon(compressedPoints)
    possible_point = findInsideCorner(compressedPoints)
    print(possible_point)
    if possible_point != Point([-1,-1]):
        fillInPolygon(possible_point)
    else:
        print("failed to find inside corner")
        exit()
    for line in range(LIMITS["y"]["minimum"], LIMITS["y"]["maximum"] + 1):
        for point in range(LIMITS["x"]["minimum"], LIMITS["x"]["maximum"] + 1):
            if Point([point, line]) == possible_point:
                print("0", end="")
            elif CACHE.get(Point([point, line])):
                print("#", end="")
            else:
                print(".", end="")
        print("")

    area = findBiggy(compressedPoints)
    p1, p2 = area
    if p1 is not None and p2 is not None:
        d_p1 = decompressCoordinate(p1, unique)
        d_p2 = decompressCoordinate(p2, unique)
        print(f"smallCoords: {p1}, {p2}")
        print(f"bigCoords: {d_p1}, {d_p2}")
        print(f"area: {checkArea(d_p1, d_p2)}")
