import sys 
sys.path.append('..')

import copy
from collections import defaultdict
from helper import *

FILENAME = '7_dat.txt'
mapper = {}

def main():
    data = readlines(FILENAME)
    data = [parse_line(dat, index) for index, dat in enumerate(data)]
    # print_2d(data)
    find_item = dict()
    for parsed in data:
        find_item[parsed[0]] = parsed[1]
    # print(find_item)
    result = fully_resolve(find_item, data, "SHOVEL")
    print(result)

def parse_line(line, index):
    parts = line.split(" is ")
    assert len(parts) == 2
    id = parts[0]
    suffix = parts[1]
    if suffix.startswith("at "):
        coords = suffix[3:].split(",")
        assert len(coords) == 2
        x_coord = coords[0]
        y_coord = coords[1]
        return id, ("coord", int(x_coord), int(y_coord), index)
    elif " from " in suffix:
        more_parts = suffix.split(" from ")
        assert len(more_parts) == 2
        coords = more_parts[0].split(",")
        id_2 = more_parts[1]
        assert len(coords) == 2
        x_coord = coords[0]
        y_coord = coords[1]
        return id, ("relative", id_2, int(x_coord), int(y_coord), index)
    elif suffix.startswith("between ") and " and " in suffix:
        neighbors = suffix[8:].split(" and ")
        assert len(neighbors) == 2
        n1 = neighbors[0]
        n2 = neighbors[1]
        return id, ("between", n1, n2, index)

def fully_resolve(find_item, full_data, name, used_rules=set()):
    # print("fully_resolve", name, used_rules)
    for thingy in full_data:
        # print("loop", key)
        key, recipe = thingy
        if key != name:
            continue
        # if name not in find_item:
        #     # print(name)
        #     return reverse_find(find_item, full_data, name, used_rules)
        #     # assert False
        # print("doing forwards", name, used_rules)
        # recipe = find_item[name]
        # print("rule in forwards", recipe)
        if recipe[0] == "coord" and recipe[-1] not in used_rules:
            used_rules.add(recipe[-1])
            # print(name, recipe[1], recipe[2])
            return recipe[1], recipe[2]
        elif recipe[0] == "relative" and recipe[-1] not in used_rules:
            used_rules.add(recipe[-1])
            relative_coord = fully_resolve(find_item, full_data, recipe[1], used_rules)
            x, y = relative_coord
            # print(name, x + recipe[2], y + recipe[3])
            return x + recipe[2], y + recipe[3]
        elif recipe[0] == "between" and recipe[-1] not in used_rules:
            used_rules.add(recipe[-1])
            n1 = fully_resolve(find_item, full_data, recipe[1], used_rules)
            x1, y1 = n1
            n2 = fully_resolve(find_item, full_data, recipe[2], used_rules)
            x2, y2 = n2
            assert (x1 + x2) % 2 == 0
            assert (y1 + y2) % 2 == 0
            # print(name, (x1 + x2) // 2, (y1 + y2) // 2)
            return (x1 + x2) // 2, (y1 + y2) // 2
    # print("failed forwards", name, used_rules)
    return reverse_find(find_item, full_data, name, used_rules)
    # assert False

def reverse_find(find_item, full_data, name, used_rules=set()):
    # print("reverse_find", name, used_rules)
    for thingy in full_data:
        # print("loop", key)
        key, recipe = thingy
        # recipe = find_item[key]
        if recipe[0] == "coord" and recipe[-1] not in used_rules:
            continue
        elif recipe[0] == "relative" and recipe[-1] not in used_rules:
            # print("relative", recipe[0], recipe[1])
            if recipe[1] != name:
                continue
            used_rules.add(recipe[-1])
            rev_relative_coord = fully_resolve(find_item, full_data, key, used_rules)
            x, y = rev_relative_coord
            return x - recipe[2], y - recipe[3]
        elif recipe[0] == "between" and recipe[-1] not in used_rules:
            if recipe[1] == name:
                used_rules.add(recipe[-1])
                n1 = fully_resolve(find_item, full_data, key, used_rules)
                x1, y1 = n1
                n2 = fully_resolve(find_item, full_data, recipe[2], used_rules)
                x2, y2 = n2
                assert (2 * x1 - x2) % 2 == 0
                assert (2 * y1 - y2) % 2 == 0
                # print(name, (x1 + x2) // 2, (y1 + y2) // 2)
                return (2 * x1 - x2) // 2, (2 * y1 - y2) // 2
            elif recipe[2] == name:
                used_rules.add(recipe[-1])
                n1 = fully_resolve(find_item, full_data, key, used_rules)
                x1, y1 = n1
                n2 = fully_resolve(find_item, full_data, recipe[1], used_rules)
                x2, y2 = n2
                assert (2 * x1 - x2) % 2 == 0
                assert (2 * y1 - y2) % 2 == 0
                # print(name, (x1 + x2) // 2, (y1 + y2) // 2)
                return (2 * x1 - x2) // 2, (2 * y1 - y2) // 2
            else:
                continue
    # print(name, "not found even in reverse find", used_rules)
    assert False

def main2():
    data = readlines(FILENAME)
    data = [parse_line(dat, index) for index, dat in enumerate(data)]
    # ok we need a brand new approach
    settled = dict()
    prev_size = len(settled)
    while True:
        print("previous", len(settled))
        discover_more(settled, data)
        print("after", len(settled))
        new_size = len(settled)
        if new_size == prev_size:
            break
        prev_size = new_size
    # print(settled)
    print(settled.keys())

    # print("UNSETTLED")
    # for thingy in data:
    #     key, recipe = thingy
    #     if recipe[0] == "coord" and key not in settled:
    #         if key not in settled:
    #             print(key, recipe)
    #     elif recipe[0] == "relative":
    #         if key not in settled or recipe[1] not in settled:
    #             print(key, recipe)
    #     elif recipe[0] == "between":
    #         if key not in settled or recipe[1] not in settled or recipe[2] not in settled:
    #             print(key, recipe)

def discover_more(settled, rules):
    for thingy in rules:
        key, recipe = thingy

        if recipe[0] == "coord" and key not in settled:
            # print("settling", key, "coord")
            settled[key] = recipe[1], recipe[2]

        elif recipe[0] == "relative":
            if recipe[1] in settled and key not in settled:
                # print("settling", key, "relative")
                relative_coord = settled[recipe[1]]
                x, y = relative_coord
                settled[key] = x + recipe[2], y + recipe[3]
            elif key in settled and recipe[1] not in settled:
                # print("settling", recipe[1], "relative")
                rev_relative_coord = settled[key]
                x, y = rev_relative_coord
                settled[recipe[1]] = x - recipe[2], y - recipe[3]

        elif recipe[0] == "between":
            if recipe[1] in settled and recipe[2] in settled and key not in settled:
                # print("settling", key, "between")
                n1 = settled[recipe[1]]
                x1, y1 = n1
                n2 = settled[recipe[2]]
                x2, y2 = n2
                assert (x1 + x2) % 2 == 0
                assert (y1 + y2) % 2 == 0
                settled[key] = (x1 + x2) // 2, (y1 + y2) // 2
            elif key in settled and recipe[1] in settled and recipe[2] not in settled:
                # print("settling", recipe[2], "between")
                n1 = settled[key]
                x1, y1 = n1
                n2 = settled[recipe[1]]
                x2, y2 = n2
                settled[recipe[2]] = (2 * x1 - x2), (2 * y1 - y2)
            elif key in settled and recipe[2] in settled and recipe[1] not in settled:
                # print("settling", recipe[1], "between")
                n1 = settled[key]
                x1, y1 = n1
                n2 = settled[recipe[2]]
                x2, y2 = n2
                settled[recipe[1]] = (2 * x1 - x2), (2 * y1 - y2)

if __name__ == '__main__':
    main()
    main2()
