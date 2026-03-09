"""
Initialy looks like some type of recursion or tree.

Well that was quick.....
Too quick....
"""

import sys


def countOut(device: str) -> int:
    Visited.append(device)
    if "out" in lines_dict[device]:
        return 1
    total = 0
    for path in lines_dict[device]:
        if path not in Visited or path in Success:
            found = countOut(path)
            if found:
                Success.append(path)
            total += found

    return total


try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    file_lines = file.readlines()
    lines_dict = {
        file_line.split(":")[0]: file_line.split(":")[1].strip().split()
        for file_line in file_lines
    }
    Visited = list()
    Success = list()
    count = countOut("you")
    print(f"Total paths: {count}")
