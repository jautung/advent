import sys 
sys.path.append('..')

import copy
from collections import defaultdict
from helper import *

FILENAME = '9_dat.txt'
mapper = {}

def main():
    data = readlines(FILENAME)
    data = [[c for c in dat] for dat in data]
    # print_2d(data)

    grid = data
    hash = hashed_grid(grid)

    while True:
        grid = run_deduce(grid)
        # print_2d(grid)
        new_hash = hashed_grid(grid)
        if new_hash == hash:
            break
        hash = new_hash

    # print_2d(grid)
    cost = get_cost(grid)
    print(cost)

def hashed_grid(grid):
    return ''.join([''.join(x) for x in grid])

def run_deduce(grid):
    new_grid = [[None for _ in range(len(grid[0]))] for _ in range(len(grid))]

    def get_from_grid(r, c):
        if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]):
            return None
        return grid[r][c]

    for row in range(len(grid)):
        for col in range(len(grid[0])):
            # if col == 1:
            #     exit(1)
            if grid[row][col] in ["#", "|", "-", "F", "7", "L", "J"]:
                # already known
                new_grid[row][col] = grid[row][col]
                continue
            assert grid[row][col] == "."

            top_neighbor = get_from_grid(row - 1, col)
            bot_neighbor = get_from_grid(row + 1, col)
            lef_neighbor = get_from_grid(row, col - 1)
            rig_neighbor = get_from_grid(row, col + 1)
            # print(top_neighbor)
            # print(bot_neighbor)
            # print(lef_neighbor)
            # print(rig_neighbor)

            # 1 for known connection; 0 for known no connection; None otherwise
            top_status = 1 if has_bot(top_neighbor) else (0 if blocked_bot(top_neighbor) else None)
            bot_status = 1 if has_top(bot_neighbor) else (0 if blocked_top(bot_neighbor) else None)
            rig_status = 1 if has_lef(rig_neighbor) else (0 if blocked_lef(rig_neighbor) else None)
            lef_status = 1 if has_rig(lef_neighbor) else (0 if blocked_rig(lef_neighbor) else None)
            statuses = [top_status, bot_status, lef_status, rig_status]
            # print(row, col, statuses)

            num_blocked = statuses.count(0)
            num_connect = statuses.count(1)
            assert num_blocked <= 2 and num_connect <= 2

            if num_blocked == 2:
                if top_status == 0 and bot_status == 0:
                    new_grid[row][col] = "-"
                    continue
                elif top_status == 0 and lef_status == 0:
                    new_grid[row][col] = "F"
                    continue
                elif top_status == 0 and rig_status == 0:
                    new_grid[row][col] = "7"
                    continue
                elif bot_status == 0 and lef_status == 0:
                    new_grid[row][col] = "L"
                    continue
                elif bot_status == 0 and rig_status == 0:
                    new_grid[row][col] = "J"
                    continue
                elif lef_status == 0 and rig_status == 0:
                    new_grid[row][col] = "|"
                    continue
            elif num_connect == 2:
                if top_status == 1 and bot_status == 1:
                    new_grid[row][col] = "|"
                    continue
                elif top_status == 1 and lef_status == 1:
                    new_grid[row][col] = "J"
                    continue
                elif top_status == 1 and rig_status == 1:
                    new_grid[row][col] = "L"
                    continue
                elif bot_status == 1 and lef_status == 1:
                    new_grid[row][col] = "7"
                    continue
                elif bot_status == 1 and rig_status == 1:
                    new_grid[row][col] = "F"
                    continue
                elif lef_status == 1 and rig_status == 1:
                    new_grid[row][col] = "-"
                    continue
            else:
                # still cannot deduce
                new_grid[row][col] = "."
                continue

    return new_grid

def has_bot(c):
    return c in ["|", "F", "7"]

def has_top(c):
    return c in ["|", "L", "J"]

def has_lef(c):
    return c in ["-", "7", "J"]

def has_rig(c):
    return c in ["-", "F", "L"]

def blocked_top(c):
    return c in [None, "#", "-", "F", "7"]

def blocked_bot(c):
    return c in [None, "#", "-", "L", "J"]

def blocked_rig(c):
    return c in [None, "#", "|", "7", "J"]

def blocked_lef(c):
    return c in [None, "#", "|", "F", "L"]

def get_cost(grid):
    cost = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            pos_factor = 1 + row + (1000 * col)
            if grid[row][col] == "|":
                cost += pos_factor * 2
            elif grid[row][col] == "-":
                cost += pos_factor * 3
            elif grid[row][col] == "F":
                cost += pos_factor * 5
            elif grid[row][col] == "7":
                cost += pos_factor * 7
            elif grid[row][col] == "L":
                cost += pos_factor * 11
            elif grid[row][col] == "J":
                cost += pos_factor * 13
    return cost


def main2():
    data = readlines(FILENAME)
    # data = [int(dat) for dat in data]
    # print(data)

if __name__ == '__main__':
    main()
    main2()
