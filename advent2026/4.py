import sys 
sys.path.append('..')

import copy
from collections import defaultdict
from helper import *

FILENAME = '4_dat.txt'
mapper = {}

def main():
    data = readlines(FILENAME)
    results = [solve_barcode(code) for code in data]
    # print(results)
    print(sum(results))

def solve_barcode(code):
    num_in_seq = 1
    while True:
        if solvable(code, num_in_seq):
            return num_in_seq
        # print(num_in_seq)
        num_in_seq += 1

def solvable(code, num_in_seq):
    slots = [None for _ in range(num_in_seq)]
    for index, c in enumerate(code):
        if c == "?":
            continue
        placement = index % num_in_seq
        if slots[placement] is None:
            slots[placement] = c
            continue
        if slots[placement] == c:
            continue
        return False
    return True

def main2():
    data = readlines(FILENAME)
    # print(''.join(data))
    print(solve_barcode(''.join(data)))

if __name__ == '__main__':
    main()
    main2()
