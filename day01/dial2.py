DIAL_START = 50;
FILE_PATH = "real.txt";
# FILE_PATH = "example.txt";
# FILE_PATH = "example2.txt";

dialPos = DIAL_START;
password = 0;

def rotateDial(command: str) -> None:
    global dialPos;

    dirrecion = command[0];
    value = int(command[1:])

    match dirrecion:
        case 'L':
            print(f"{dialPos} moved by {value} LEFT to {dialPos - value}");
            checkLeft(value);
            dialPos = dialPos - value;
        case 'R':
            print(f"{dialPos} moved by {value} RIGHT to {dialPos + value}");
            checkRight(value);
            dialPos = dialPos + value;

def realignment() -> None:
    global dialPos;
    print(f"realignment from {dialPos} to {dialPos % 100}");
    dialPos = dialPos % 100;

def checkPosition() -> None:
    global password;

    if dialPos == 0:
        password = password + 1;
        print("Clicked");
    else: return; 

def addToPassword(amount: int) -> None:
    global password;
    password = password + amount;
    print(f"added {amount} to password. Total: {password}");

def checkPassing() -> None:
    global password;
    pass

def checkRight(value: int) -> None:
    if value >= (100 - dialPos):
        print("Clicked");
        countRight(value);

def checkLeft(value: int) -> None:
    if value >= dialPos and (dialPos != 0 or value >= 100):
        print("Clicked");
        countRight(value);
        # countLeft(value);

def countRight(value: int) -> None:
    addToPassword(1 + abs(value-(100-dialPos)) // 100);

def countLeft(value: int) -> None:
    addToPassword(1 + (value-dialPos) // 100) ;

with open(FILE_PATH, "r") as file:
    indications = file.readlines();
    
    for line in indications:
        rotateDial(line);
        realignment();
        print("-" * 10);

    print(password);


