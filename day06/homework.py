import sys, math

TOTAL = 0
# wrong: 5361732886370
try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

with open(FILE_PATH, "r") as file:
    lines = file.readlines()
    arrith = []
    for line in lines:
        arrith.append(line.strip().split())

    # for i, operation in enumerate(arrith[4]):
    #     match operation:
    #         case "*":
    #             TOTAL += math.prod(int(arrith[j][i]) for j in range(len(arrith) - 1))
    #         case "+":
    #             TOTAL += sum(int(arrith[j][i]) for j in range(len(arrith) - 1))

    print(TOTAL)
