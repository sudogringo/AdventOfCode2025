"""
Very similar.
srv to out, passing through dac and fft (in any order)

Thoughts:
    - Find all paths to srv to out, recording path, and filter at the end for dac and fft
    - Find paths to dac, then dac to fft then fft to out. Then do it again for srv -> fft -> dac -> out. Im not sure if that could be a problem with there being multiple paths to 2 stop through multiple of first stop.
I think the safer bet is the first option.

First try was too slow, so need to add memoization
added. Got past the countOut, but taking too much on the expantion and filter
So finally ended up going with option 2. but the reallity of the input doesnt require both dirrections. Really big number
"""

import sys


def countOut(device: str, target: str) -> list:
    if target in lines_dict[device]:
        return [target]
    elif "out" in lines_dict[device]:
        return []
    result = list()
    for path in lines_dict[device]:
        if path in Success:
            result.append(Success[path])
        elif path in Failure:
            continue
        else:
            found = countOut(path, target)
            if found:
                found.append(path)
                Success[path] = found
                result.append(found)
            else:
                Failure[path] = found

    return result


def expandPaths(paths: list, target: str) -> list:
    """
    take in the list format, and expand to have a list of lists containing the full path.
    """
    result = []
    if target in paths:
        return ["".join(paths)]
    for path in paths[:-1]:
        temp = expandPaths(path, target)
        result += [p + paths[-1] for p in temp]
    return result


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
    Success = dict()
    Failure = dict()
    till_fft = countOut("svr", "fft")
    till_fft.append("svr")
    exp_fft = expandPaths(till_fft, "fft")
    Success = dict()
    Failure = dict()
    till_dac = countOut("fft", "dac")
    till_dac.append("fft")
    exp_dac = expandPaths(till_dac, "dac")
    Success = dict()
    Failure = dict()
    till_out = countOut("dac", "out")
    till_out.append("dac")
    exp_out = expandPaths(till_out, "out")

    print(f"Total paths: {len(exp_out) * len(exp_dac) * len(exp_fft)}")
