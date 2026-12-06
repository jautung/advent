import sys 
sys.path.append('..')

import copy
from collections import defaultdict
from helper import *

FILENAME = '2_dat.txt'
mapper = {}

def main():
    data = readlines(FILENAME)[0]
    current_pos = 0
    for c in data:
        current_pos = move_pos(current_pos, c)
    print(current_pos)

def move_pos(current_pos, target):
    if target == "r":
        modulo = 0
    elif target == "o":
        modulo = 1
    elif target == "y":
        modulo = 2
    elif target == "g":
        modulo = 3
    elif target == "b":
        modulo = 4
    elif target == "v":
        modulo = 5
    candidate = (current_pos // 6) * 6 + modulo
    if candidate > current_pos:
        return candidate
    else:
        return candidate + 6

def main2():
    data = readlines(FILENAME)[0]
    c = Counter(data)
    rearranged = ""
    rearranged += "r" * c.get("r", 0)
    rearranged += "v" * c.get("v", 0)
    rearranged += "b" * c.get("b", 0)
    rearranged += "g" * c.get("g", 0)
    rearranged += "y" * c.get("y", 0)
    rearranged += "o" * c.get("o", 0)
    current_pos = 0
    for c in rearranged:
        current_pos = move_pos(current_pos, c)
    print(current_pos)

if __name__ == '__main__':
    main()
    main2()
