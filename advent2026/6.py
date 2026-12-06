import sys 
sys.path.append('..')

import copy
from collections import defaultdict
from helper import *

FILENAME = '6_dat.txt'
mapper = {}

def main():
    data = readlines(FILENAME)
    data = [parse(dat) for dat in data]
    edges = get_edges(data)
    nodes = get_nodes(edges)
    # print(edges)
    connections_per_node = get_connections_per_node(edges, nodes)
    # print(nodes)
    # print()
    # print(connections_per_node)
    final_grid = build_grid(nodes, edges, connections_per_node)
    # print_2d(final_grid)
    size = len(final_grid)
    assert len(final_grid[0]) == size
    print(final_grid[size // 2][size // 2])

def parse(line):
    parts = line.split("-")
    assert len(parts) == 2
    first = int(parts[0])
    others = parts[1]
    others_lst = [int(x) for x in others.split(",")]
    return (first, others_lst)

def get_edges(connections):
    edges = set()
    for item in connections:
        first, others_lst = item
        for other in others_lst:
            if first > other:
                edges.add((other, first))
            else:
                edges.add((first, other))
    return edges

def get_nodes(edges):
    nodes = set()
    for edge in edges:
        nodes.add(edge[0])
        nodes.add(edge[1])
    return nodes

def get_connections_per_node(edges, nodes):
    result = dict()
    for node in nodes:
        connections = []
        for edge in edges:
            if node == edge[0]:
                connections.append(edge[1])
            elif node == edge[1]:
                connections.append(edge[0])
        result[node] = connections
    return result

def build_grid(nodes, edges, connections_per_node):
    final_grid = []
    used_nodes = set()

    first_row = find_first_row(nodes, edges, connections_per_node, used_nodes)
    # print("first_row", first_row)
    final_grid.append(first_row)

    previous_row = first_row
    while True:
        next_row = find_next_row(nodes, edges, connections_per_node, used_nodes, previous_row)
        # print("next_row", next_row, used_nodes)
        final_grid.append(next_row)
        if len(used_nodes) == len(nodes):
            break
        previous_row = next_row

    return final_grid

def find_first_row(nodes, edges, connections_per_node, used_nodes):
    first_row = []
    first_corner = find_first_corner(nodes, edges, connections_per_node)
    first_row.append(first_corner)
    used_nodes.add(first_corner)

    prev_node = first_corner
    while True:
        new_edge_node = find_edge_node_adjacent_to(nodes, edges, connections_per_node, used_nodes, prev_node)
        if new_edge_node is None:
            break
        first_row.append(new_edge_node)
        used_nodes.add(new_edge_node)
        prev_node = new_edge_node

    final_corner_node = find_corner_node_adjacent_to(nodes, edges, connections_per_node, used_nodes, prev_node)
    first_row.append(final_corner_node)
    used_nodes.add(final_corner_node)

    return first_row

def find_first_corner(nodes, edges, connections_per_node):
    for node in nodes:
        if len(connections_per_node[node]) == 2:
            return node
    assert False

def find_edge_node_adjacent_to(nodes, edges, connections_per_node, used_nodes, prev_node):
    candidates = connections_per_node[prev_node]
    for c in candidates:
        if len(connections_per_node[c]) == 3 and c not in used_nodes:
            return c
    return None

def find_corner_node_adjacent_to(nodes, edges, connections_per_node, used_nodes, prev_node):
    candidates = connections_per_node[prev_node]
    for c in candidates:
        if len(connections_per_node[c]) == 2 and c not in used_nodes:
            return c
    assert False

def find_next_row(nodes, edges, connections_per_node, used_nodes, previous_row):
    next_row = []
    for previous_row_node in previous_row:
        below_node = find_only_remaining_adjacent_to(nodes, edges, connections_per_node, used_nodes, previous_row_node)
        next_row.append(below_node)
        used_nodes.add(below_node)
    return next_row

def find_only_remaining_adjacent_to(nodes, edges, connections_per_node, used_nodes, previous_row_node):
    candidates = connections_per_node[previous_row_node]
    for c in candidates:
        if c not in used_nodes:
            return c
    # print("find_only_remaining_adjacent_to", used_nodes, previous_row_node)
    assert False

def main2():
    data = readlines(FILENAME)
    data = [parse(dat) for dat in data]
    edges = get_edges(data)
    nodes = get_nodes(edges)
    # print(edges)
    connections_per_node = get_connections_per_node(edges, nodes)
    # print(nodes)
    # print()
    # print(connections_per_node)
    final_grid = build_grid(nodes, edges, connections_per_node)
    # print_2d(final_grid)
    size = len(final_grid)
    assert len(final_grid[0]) == size

    print(transform_manually(find_coords_for(final_grid, size, 1)))
    print(transform_manually(find_coords_for(final_grid, size, 2)))
    print(transform_manually(find_coords_for(final_grid, size, 3)))
    print(transform_manually(find_coords_for(final_grid, size, 2026)))

def find_coords_for(final_grid, size, light_id):
    for row in range(size):
        for col in range(size):
            if final_grid[row][col] == light_id:
                return (row, col)
    assert False

def transform_manually(coords):
    x, y = coords
    return 60 - y, 66 - x

if __name__ == '__main__':
    main()
    main2()
