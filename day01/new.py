# take in file path variable

# Declare variables

# loop

# Right or left

# auto count more than 100, and do insitue check and adjustment

# INFO: Final answer was 5937 this worked, other didnt.

import sys

try:
    FILE_PATH = sys.argv[1];
except IndexError:
    raise SystemExit(f"Usage: {sys.argv[0]} <file.txt>")

DIAL_START = 50;

dialPos = DIAL_START;
password = 0;

def rotateDial(command: str) -> None:
    global dialPos;
    global password;

    dirrecion = command[0];
    value = int(command[1:])

    overflow = (value // 100);
    password = password + overflow;
    value = value % 100;

    match dirrecion:
        case 'L':
            print(f"{dialPos} moved by {command[1:].rstrip()} LEFT to {dialPos - value}");
            dialPos = dialPos - value;
            if dialPos <= 0 and (dialPos + value > 0):
                password = password + 1;
                print(f"Clicked {1 + overflow}");
        case 'R':
            print(f"{dialPos} moved by {command[1:].rstrip()} Right to {dialPos + value}");
            dialPos = dialPos + value;
            if dialPos >= 100:
                password = password + 1;
                print(f"Clicked {1 + overflow}");


with open(FILE_PATH, "r") as file:
    indications = file.readlines();
    
    for line in indications:
        rotateDial(line);
        dialPos = dialPos % 100;
        print("-" * 10);

    print(password);
