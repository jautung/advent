import sys 
sys.path.append('..')

import copy
from collections import defaultdict
from helper import *

FILENAME = '3_dat.txt'
mapper = {}

def main():
    data = [[c for c in line] for line in readlines(FILENAME)]
    trees = find_trees(data)
    count = 0
    for index, tl in enumerate(trees):
        for second_index in range(index + 1, len(trees)):
            br = trees[second_index]
            if has_square(tl, br, trees):
                # print(tl, br)
                count += 1
    print(count // 2)

def find_trees(map):
    final_lst = []
    for row in range(len(map)):
        for col in range(len(map[0])):
            if map[row][col] == "#":
                final_lst.append((row, col))
    return final_lst

def has_square(top_left, bottom_right, trees):
    if top_left == bottom_right:
        return False
    row1, col1 = top_left
    row2, col2 = bottom_right
    if row1 == row2 or col1 == col2:
        return False
    if abs(row2 - row1) != abs(col2 - col1):
        return False
    return (row1, col2) in trees and (row2, col1) in trees

def main2():
    data = [[c for c in line] for line in readlines(FILENAME)]
    trees = find_trees(data)
    count = 0
    for index, tl in enumerate(trees):
        for second_index in range(index + 1, len(trees)):
            br = trees[second_index]
            if has_square_2(tl, br, trees):
                # print(tl, br)
                count += 1
    print(count // 2)

def has_square_2(top_left, bottom_right, trees):
    if top_left == bottom_right:
        return False
    row1, col1 = top_left
    row2, col2 = bottom_right
    candidate1TwiceR = ((row1 + row2) - (col2 - col1))
    candidate2TwiceR = ((row1 + row2) + (col2 - col1))
    candidate1TwiceC = ((col1 + col2) + (row2 - row1))
    candidate2TwiceC = ((col1 + col2) - (row2 - row1))
    if candidate1TwiceR % 2 != 0 or candidate2TwiceR % 2 != 0 or candidate1TwiceC % 2 != 0 or candidate2TwiceC % 2 != 0:
        return False
    candidate1 = (candidate1TwiceR // 2, candidate1TwiceC // 2)
    candidate2 = (candidate2TwiceR // 2, candidate2TwiceC // 2)
    # print(top_left, bottom_right, candidate1, candidate2)
    return candidate1 in trees and candidate2 in trees

if __name__ == '__main__':
    main()
    main2()
