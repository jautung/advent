import sys 
sys.path.append('..')

import copy
from collections import defaultdict
import itertools
from helper import *

FILENAME = '5_dat.txt'
mapper = {}

def main():
    data = readlines(FILENAME)[0]
    items = data.split(" ")
    buttons = [parse_button(x) for x in items]
    outputs = set()
    for seq_length in range(1, 4):
        for button_seq in itertools.product(buttons, repeat=seq_length):
            final_value = compute_final_value(button_seq, 0)
            # print(button_seq, final_value)
            outputs.add(final_value)
    # print(buttons)
    print(sum(outputs))

def compute_final_value(button_seq, initial_val):
    curr = initial_val
    for button in button_seq:
        curr = compute_next_value(button, curr)
    return curr

def compute_next_value(button, curr_val):
    if button[0] == "append":
        return 10 * curr_val + button[1]
    elif button[0] == "times":
        return curr_val * button[1]
    elif button[0] == "divide":
        return curr_val // button[1]
    elif button[0] == "replace":
        return int(str(curr_val).replace(str(button[1]), str(button[2])))
    elif button[0] == "octal":
        return int(f"{curr_val:o}")
    elif button[0] == "backspace":
        return curr_val // 10
    else:
        assert False

def parse_button(raw_str):
    assert raw_str[0] == "[" and raw_str[-1] == "]"
    middle = raw_str[1:-1]
    # print(middle)
    if middle == "oct":
        return ("octal",)
    elif middle == "bksp":
        return ("backspace",)
    elif middle[0] == "*":
        return ("times", int(middle[1:]))
    elif middle[0] == "/":
        return ("divide", int(middle[1:]))
    elif "->" in middle:
        parts = middle.split("->")
        assert len(parts) == 2
        return ("replace", int(parts[0]), int(parts[1]))
    return ("append", int(middle))

def main2():
    data = readlines(FILENAME)[0]
    items = data.split(" ")
    buttons = [parse_button(x) for x in items]

    to_explore = [0]
    explored_or_exploring = set()

    while len(to_explore) > 0:
        curr_node = to_explore.pop()
        explored_or_exploring.add(curr_node)
        neighbors = [compute_next_value(button, curr_node) for button in buttons]
        for neighbor in neighbors:
            if neighbor >= 10000:
                continue
            if neighbor in explored_or_exploring:
                continue
            to_explore.append(neighbor)

    # print(explored_or_exploring)
    print(sum(explored_or_exploring))


if __name__ == '__main__':
    main()
    main2()
