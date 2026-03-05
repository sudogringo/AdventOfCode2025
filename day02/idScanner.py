# Scan for id codes, seperated by commas.

# check for double digits in range.
# ID which is made only of some sequence of digits repeated twice
# only ids with even digit counts
# using // to get first half and % to get second half
# divmod -> returns touple of both // and %
# find digit count by converting to str and using len

# Save the double digit in list

# Add list
import sys

INVALID_IDS = []


def getRange(ids: str) -> tuple[int, int]:
    assert "-" in ids
    idsList = ids.split("-")
    assert idsList[0].isdigit(), f"not digit: {idsList}"
    assert idsList[1].isdigit(), f"not digit: {idsList}"
    return (int(idsList[0]), int(idsList[1]))


def getDigitCount(number: int) -> int:
    return len(str(number))


def isNumberValid(number: int) -> bool:
    if getDigitCount(number) % 2 == 0:
        return True
    return False


def addIdtoInvalid(id: int) -> None:
    global INVALID_IDS

    INVALID_IDS.append(id)


def checkNumber(id: int) -> bool:
    # assert isNumberValid(id)
    if not isNumberValid(id):
        return False

    first, last = divmod(id, pow(10, int(getDigitCount(id) / 2)))
    # print(f'{id} first: {first}, last: {last}');
    if first == last:
        return True
    return False


def checkRange(start: int, end: int) -> list[int]:
    ids = []
    for number in range(start, end + 1):
        if checkNumber(number):
            ids.append(number)
    return ids


def addListToInvalid(list: list) -> None:
    for id in list:
        addIdtoInvalid(id)


# few unit tests
assert isNumberValid(123123)
assert not isNumberValid(12312)
assert getDigitCount(123123) == 6
assert checkNumber(123123)
assert checkNumber(11)
assert not checkNumber(1011)
start, end = getRange("11-22")
assert len(checkRange(start, end)) == 2
assert not isNumberValid(3)

s, e = getRange("3-16")
print(f"s: {s}, e:{e}")
print(checkRange(s, e))

try:
    FILE_PATH = sys.argv[1]
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")


with open(FILE_PATH, "r") as file:
    ids = file.readlines()
    assert len(ids) > 0
    assert len(ids[0]) > 0
    ids = ids[0].strip().split(",")

    for id in ids:
        print(id.strip())
        # print(getRange(id));
        start, end = getRange(id)
        invalids = checkRange(start, end)
        print(f"invalids: {invalids}")
        addListToInvalid(invalids)

        print("-" * 10)

    print(sum(INVALID_IDS))
