import sys 
sys.path.append('..')

import copy
from collections import defaultdict
from helper import *

FILENAME = '8_dat.txt'
mapper = {}

def main():
    data = readlines(FILENAME)
    assert len(data) == 3
    seed_str = data[0]
    assert seed_str.startswith("Seed: ")
    seed = seed_str[len("Seed: "):]
    pw_start_str = data[1]
    assert pw_start_str.startswith("Password start: ")
    pw_start = int(pw_start_str[len("Password start: "):])
    pw_len_str = data[2]
    assert pw_len_str.startswith("Password length: ")
    pw_len = int(pw_len_str[len("Password length: "):])
    # print(seed, pw_start, pw_len)

    generation = seed
    iter = 1
    # print(iter, generation)
    while True:
        generation = iter_next(generation, iter)
        iter += 1
        # print(iter, generation)
        if len(generation) >= pw_start + pw_len:
            break

    # print(generation)
    print(generation[pw_start - 1 : pw_start + pw_len - 1])

def iter_next(generation, iter):
    to_append = generation[iter-1 : 2*iter-1]
    return generation + to_append[::-1]

def main2():
    data = readlines(FILENAME)
    # data = [int(dat) for dat in data]
    # print(data)

if __name__ == '__main__':
    main()
    main2()
