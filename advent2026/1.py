import sys 
sys.path.append('..')

import copy
from collections import defaultdict
from helper import *

FILENAME = '1_dat.txt'
mapper = {}

def main():
    data = readlines_split_by_newlines(FILENAME)
    data = [int(dat) for dat in data[0]]
    res = Counter(data)
    top3 = [x[0] for x in res.most_common(3)]
    print(product(top3))

def main2():
    data = readlines_split_by_newlines(FILENAME)
    data = [int(dat) for dat in data[0]]
    res = Counter(data)
    top3 = [x[0] for x in res.most_common()[-3:]]
    print(product(top3))

if __name__ == '__main__':
    main()
    main2()
