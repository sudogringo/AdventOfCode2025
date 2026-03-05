import sys

JOLTAGE = 0

try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")


def findFirstLargest(bank: str) -> tuple[str, int]:
    largest = sorted(set(bank[0:-1]), reverse=True)[0]
    position = bank.find(largest)
    assert position != -1

    return (largest, position)


def findSecond(bank: str, startPos: int) -> str:
    second = sorted(set(bank[startPos + 1 :]), reverse=True)[0]

    return second


def getLargestBattery(bank: str) -> int:
    largest, pos = findFirstLargest(bank)
    second = findSecond(bank, pos)

    return int(largest + second)


# 987654321111111
# 811111111111119
# 234234234234278
# 818181911112111

assert findFirstLargest("987654321111111") == ("9", 0)
assert findSecond("987654321111111", 0) == "8"
assert findFirstLargest("811111111111119") == ("8", 0)
assert findSecond("811111111111119", 0) == "9"

assert getLargestBattery("987654321111111") == 98
assert getLargestBattery("811111111111119") == 89
assert getLargestBattery("811111111111119") != 9
assert getLargestBattery("818181911112111") == 92

with open(FILE_PATH, "r") as file:
    banks = file.readlines()

    for bank in banks:
        bank_value = getLargestBattery(bank.strip())
        JOLTAGE = JOLTAGE + bank_value
        print(bank)
        print(f"bank value: {bank_value}, JOLTAGE: {JOLTAGE}")
        print("-" * 10)
