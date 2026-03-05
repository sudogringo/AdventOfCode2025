# Scan for id codes, seperated by commas.

# check for double digits in range.
# ID which is made only of some sequence of digits repeated twice
# NOW need to check diget count -> check based on multiples.

# Save the double digit in list

# Add list
import sys

INVALID_IDS = set()
TOTAL = 0


def getRange(ids: str) -> tuple[int, int]:
    assert "-" in ids
    idsList = ids.split("-")
    assert idsList[0].isdigit(), f"not digit: {idsList}"
    assert idsList[1].isdigit(), f"not digit: {idsList}"
    return (int(idsList[0]), int(idsList[1]))


def getDigitCount(number: int) -> int:
    return len(str(number))


def getMultiples(number: int) -> set[int]:
    digitCount = getDigitCount(number)
    multiples = set()

    for i in range(2, digitCount):
        if digitCount % i == 0:
            multiples.add(i)

    return multiples


def addIdtoInvalid(id: int) -> None:
    global INVALID_IDS

    INVALID_IDS.add(id)


def quickCheck(id: int) -> bool:
    if id < 10:
        return False
    if len(set(list(str(id)))) == 1:
        return True
    return False


def checkBy(snippet: int, multiple: int, portions: set | None) -> tuple[int, int, set]:
    if portions is None:
        portions = set()

    if getDigitCount(snippet) == multiple:
        return (snippet, multiple, portions)

    left, last = divmod(snippet, pow(10, multiple))
    portions.add(last)
    return checkBy(left, multiple, portions)


def validPortions(snippet: int, portion: set) -> bool:
    if len(portion) == 1 and snippet in portion:
        return True
    return False


def checkNumber(id: int) -> bool:
    if quickCheck(id):
        return True
    multiples = getMultiples(id)
    for multiple in multiples:
        snippet, multiple, portions = checkBy(id, multiple, None)
        if validPortions(snippet, portions):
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


def addListToTotal(list: list) -> None:
    global TOTAL

    TOTAL = TOTAL + sum(list)


# few unit tests
assert getDigitCount(123123) == 6
assert getMultiples(123123) == {2, 3}
sn, mul, por = checkBy(123123123, 3, None)
assert por == {123}
assert validPortions(123, {123})
assert checkNumber(123123)
assert checkNumber(11)
assert not checkNumber(1011)
start, end = getRange("11-22")
assert len(checkRange(start, end)) == 2

# More tests
assert checkNumber(12341234)
assert checkNumber(123123123)
assert checkNumber(1212121212)
assert checkNumber(1111111)
assert checkNumber(101101)

assert not checkNumber(3)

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
        start, end = getRange(id)
        invalids = checkRange(start, end)
        print(f"invalids: {invalids}")
        addListToInvalid(invalids)
        addListToTotal(invalids)

        print("-" * 10)
    # for id in sorted(INVALID_IDS):
    #     print(id)
    print(sum(INVALID_IDS))
    print(TOTAL)

    # my big problem once again is not checking the data. single digits ruined my code. apparently could be done with a one liner. Fancyyyy
