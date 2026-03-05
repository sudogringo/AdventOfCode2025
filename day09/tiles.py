"""
i think this is like that pool problem. choose an axis, grab both ends, check, save, and gradually move in, alternating moves inward. once you find a smaller value than saved, the saved is the target
"""

# too low 666229456
# 784199604

import sys


class Point:
    def __init__(self, point: list) -> None:
        self.x = int(point[0])
        self.y = int(point[1])

    def __repr__(self) -> str:
        return f"P @ {self.x}, {self.y}"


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
            if check > area:
                area = check
    return area


try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")


with open(FILE_PATH, "r") as file:
    tiles = file.readlines()
    points = [Point(tile.strip().split(",")) for tile in tiles]

    area = findBiggy(sorted(points, key=lambda point: point.x))
    print(f"area: {area}")
