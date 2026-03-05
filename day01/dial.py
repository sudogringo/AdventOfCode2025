DIAL_START = 50;
FILE_PATH = "real.txt";
# FILE_PATH = "example.txt";

dialPos = DIAL_START;
password = 0;

def rotateDial(command: str) -> None:
    global dialPos;

    dirrecion = command[0];
    value = int(command[1:])
    # print("{} dirrecion, {} value", dirrecion, value);

    match dirrecion:
        case 'L':
            dialPos = dialPos - value;
        case 'R':
            dialPos = dialPos + value;

def realignment() -> None:
    global dialPos;

    dialPos = dialPos % 100;

def checkPosition() -> None:
    global password;

    if dialPos == 0:
        password = password + 1;
        print("Clicked");
    else: return; 

with open(FILE_PATH, "r") as file:
    indications = file.readlines();
    
    for line in indications:
        rotateDial(line);
        realignment();
        checkPosition()

    print(password);


