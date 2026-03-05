import sys

JOLTAGE = 0

try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")


def findFirstLargest(bank: str) -> tuple[str, int]:
    largest = sorted(set(bank[0:-11]), reverse=True)[0]
    position = bank.find(largest)
    assert position != -1

    return (largest, position)


def findNext(bank: str, startPos: int, digit: int) -> tuple[str, int]:
    nextBattery = sorted(set(bank[startPos + 1 : -11 + digit or None]), reverse=True)[0]
    position = bank.find(nextBattery, startPos + 1, -11 + digit or None)

    return (nextBattery, position)


def getLargestBattery(bank: str) -> int:
    battery_size = ""
    largest, pos = findFirstLargest(bank)
    battery_size = battery_size + largest
    for i in range(11):
        nextBat, pos = findNext(bank, pos, i + 1)
        battery_size = battery_size + nextBat

    return int(battery_size)


# sorted(set("811111111111119"[11 + 1 : -11 + 11]), reverse=True)[0]
# 987654321111111
# 811111111111119
# 234234234234278
# 818181911112111

assert findFirstLargest("987654321111111") == ("9", 0)
assert findFirstLargest("811111111111119") == ("8", 0)
assert findNext("811111111111119", 0, 2) == ("1", 1)
assert findNext("811111111111119", 1, 3) == ("1", 2)
# print(findNext("811111111111119", 11, 11))
assert findNext("811111111111119", 11, 11) == ("9", 14)

# assert getLargestBattery("987654321111111") == 98
# assert getLargestBattery("811111111111119") == 89
# assert getLargestBattery("811111111111119") != 9
assert getLargestBattery("818181911112111") == 888911112111

with open(FILE_PATH, "r") as file:
    banks = file.readlines()

    for bank in banks:
        bank_value = getLargestBattery(bank.strip())
        JOLTAGE = JOLTAGE + bank_value
        print(bank)
        print(f"bank value: {bank_value}, JOLTAGE: {JOLTAGE}")
        print("-" * 10)
