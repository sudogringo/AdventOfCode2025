import sys, math

TOTAL = 0


def grabOperation(input: list, depth: int) -> str | None:
    if input[-1][depth].isspace():
        return None
    else:
        return input[-1][depth]


try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    lines = file.readlines()
    arrith = []
    operation = None
    numbers = []
    for i in range(len(lines[-1])):
        operation = grabOperation(lines, i) or operation

        number = ""
        for j in range(len(lines) - 1):
            number += lines[j][i]
        if not number.isspace():
            numbers.append(int(number))
        else:
            match operation:
                case "*":
                    TOTAL += math.prod(numbers)
                case "+":
                    TOTAL += sum(numbers)
                case None:
                    pass
            numbers = []

    print(TOTAL)
