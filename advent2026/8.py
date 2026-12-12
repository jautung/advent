import sys 
sys.path.append('..')

import copy
import math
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

# original length = 5

# (inclusive indices on both sides)

# n | start    | end       | end - orig_length
# 0 | 0       -> 5         | 0
# 1 | 1  -  2 -> 6   -  7  | 1 - 2
# 2 | 2  -  4 -> 8   -  10 | 3 - 5
# 3 | 3  -  6 -> 11  -  14 | 6 - 9
# 4 | 4  -  8 -> 15  -  19 | 10 - 14

# (end - orig_length) = n(n+1) / 2     ,   (n+1)(n+2) / 2 - 1

def main2():
    OFFSET = 100000000000000
    # OFFSET = 0

    data = readlines(FILENAME)
    assert len(data) == 3
    seed_str = data[0]
    assert seed_str.startswith("Seed: ")
    seed = seed_str[len("Seed: "):]
    pw_start_str = data[1]
    assert pw_start_str.startswith("Password start: ")
    pw_start = int(pw_start_str[len("Password start: "):]) + OFFSET
    pw_len_str = data[2]
    assert pw_len_str.startswith("Password length: ")
    pw_len = int(pw_len_str[len("Password length: "):])
    # print(seed, pw_start, pw_len)

    # generation = seed
    # iter = 1
    # # print(iter, generation)
    # while True:
    #     generation = iter_next(generation, iter)
    #     iter += 1
    #     # print(iter, generation)
    #     if len(generation) >= pw_start + pw_len:
    #         break

    # # print(generation)
    # print(generation[pw_start - 1 : pw_start + pw_len - 1])

    # i = 1
    # while True:
    #     print(i, generate_range(i))
    #     if i == 10:
    #         break
    #     i += 1

    # for target in range(1, 70):
    #     print(target, find_range(target))

    orig_length = len(seed)
    known = dict()
    final = ""
    for index in range(pw_start - 1, pw_start + pw_len - 1):
        result = reverse_reference(seed, orig_length, index, known)
        final += result
        # print(index, result)
    print(final)

# inclusive range
# def generate_range(n):
#     return (n * (n + 1) // 2, (n + 1) * (n + 2) // 2 - 1)

def find_range(target):
    start = math.floor(math.sqrt(2 * target)) - 1
    # print(start)
    assert (start * (start + 1) // 2) <= target
    while True:
        if ((start + 1) * (start + 2) // 2) > target:
            return start
        start += 1

def reverse_reference(seed, orig_length, index, known):
    if index in known:
        return known[index]

    if index < orig_length:
        result = seed[index]
        known[index] = result
        return result

    index_after = index - orig_length # 7
    n = find_range(index_after) # 3

    start_of_range = n * (n + 1) // 2 # 6
    end_of_range = (n + 1) * (n + 2) // 2 - 1 # 9
    assert index_after >= start_of_range and index_after <= end_of_range

    dist_from_sor = index_after - start_of_range # 1

    recurse_back_index = 2 * n - dist_from_sor
    result = reverse_reference(seed, orig_length, recurse_back_index, known)
    known[index] = result
    return result 

if __name__ == '__main__':
    main()
    main2()
