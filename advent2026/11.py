import sys 
sys.path.append('..')

import copy
from collections import defaultdict
from helper import *

FILENAME = '11_dat.txt'
mapper = {}

def main():
    data = readlines(FILENAME)
    data = [parse(dat) for dat in data]
    result = run_sim(data, 2026)
    print(result)

def parse(dat):
    assert dat.startswith("acc = ")
    rhs = dat[len("acc = "):]
    if " if " in rhs:
        parts = rhs.split(" if ")
        assert len(parts) == 2
        exp = parse_exp(parts[0])
        cond = parse_cond(parts[1])
    else:
        exp = parse_exp(rhs)
        cond = None
    return exp, cond

def parse_exp(exp):
    if exp.startswith("acc + "):
        return ("add", int(exp[len("acc + "):]))
    elif exp.endswith(" - acc"):
        return ("sub", int(exp[:-len(" - acc")]))
    else:
        assert False

def parse_cond(cond):
    if cond.startswith("acc < "):
        return ("lt", int(cond[len("acc < "):]))
    elif cond.startswith("acc > "):
        return ("gt", int(cond[len("acc > "):]))
    else:
        assert False

def run_sim(rules, acc):
    for rule in rules:
        acc = run_rule(rule, acc)
    return acc

def run_rule(rule, acc):
    if rule[1] is not None:
        if rule[1][0] == "lt" and acc >= rule[1][1]:
            return acc
        elif rule[1][0] == "gt" and acc <= rule[1][1]:
            return acc
    if rule[0][0] == "add":
        return acc + rule[0][1]
    elif rule[0][0] == "sub":
        return rule[0][1] - acc

def main2():
    data = readlines(FILENAME)
    data = [parse(dat) for dat in data]
    # for start in [412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447, \
    #     448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477, \
    #     478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507]:
    #     result = run_sim(data, start)
    #     print(result)
    # upper, lower = run_bifurcation(data, 0)
    # print(upper, lower, "for 0")
    # upper, lower = run_bifurcation(data, 100)
    # print(upper, lower, "for 100")
    # upper, lower = run_bifurcation(data, 500)
    # print(upper, lower, "for 500")
    # upper, lower = run_bifurcation(data, -100)
    # print(upper, lower, "for -100")
    # upper, lower = run_bifurcation(data, -1000)
    # print(upper, lower, "for -1000")
    # CHECK_BOUND_LOWER = -7409238 - 10000000 # yes this side still expanding
    # CHECK_BOUND_UPPER = -7409238 + 50000 # this sides looks terminal
    # CHECK_BOUND_LOWER = -7409238 - 10000000 - 100000 # yes this side still expanding
    # CHECK_BOUND_LOWER = -7409238 - 1000000000 # no more here
    # CHECK_BOUND_LOWER = -7409238 - 100000000 # still works here
    # CHECK_BOUND_LOWER = -7409238 - 927000000
    # CHECK_BOUND_UPPER = -7409238 - 926000000 # 492003 confirmed in the range [-927000000, -926000000)
    # CHECK_BOUND_LOWER = -7409238 - 0 # from [-926000000, 0), is all valid
    # CHECK_BOUND_UPPER = -7409238 + 500000 # from [0, 500000), is 2027 confirmed
    # print(492003 + 926000000 + 2027) # jk we are still missing another line somewhere probably sad
    # count = 0
    # for i in range(CHECK_BOUND_LOWER, CHECK_BOUND_UPPER):
    #     result = run_sim(data, i)
    #     # print(i, result)
    #     if result == 2026:
    #         count += 1
    # print(count)
    # result = run_sim(data, -7409238)
    # print(result)
    # https://docs.google.com/spreadsheets/d/1n1qQx8Dp61aA8FPawWlm8HRXDpMk4P2V6F4lk6XNxgU/edit?gid=2059787910#gid=2059787910
    CHECK_BOUND_LOWER = -107000007409238 # ok I'm quite confident of these bounds, but this is huge, and there are randomly ones inside not 2026
    CHECK_BOUND_UPPER = 60999992590762   # 
    STEP = (CHECK_BOUND_UPPER - CHECK_BOUND_LOWER) // 10000
    for i in range(CHECK_BOUND_LOWER, CHECK_BOUND_UPPER, STEP):
        result = run_sim(data, i)
        print(i, ",", result)

def run_bifurcation(rules, start):
    upper, lower = start, start
    for rule in rules:
        upper, lower = run_bifuc_rule(rule, upper, lower)
    return upper, lower

def run_bifuc_rule(rule, upper, lower):
    cands = []
    if rule[1] is not None:
        cands.append(upper)
        cands.append(lower)
    if rule[0][0] == "add":
        cands.append(upper + rule[0][1])
        cands.append(lower + rule[0][1])
    elif rule[0][0] == "sub":
        cands.append(rule[0][1] - upper)
        cands.append(rule[0][1] - lower)
    return (max(cands), min(cands))

if __name__ == '__main__':
    # main()
    main2()
