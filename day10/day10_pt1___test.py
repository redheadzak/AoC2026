from collections import deque
from math import prod
import time
from structures.tree import TreeNode, DIRECTIONS
from printing.pp_grid import pretty_grid

data = [
("""
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
""", 28),
("""
#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################
""", 36),
("""
#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
""", 48)
]
all_paths = []
for test, answer in data:
    grid = []
    shelters = []
    for r, line in enumerate(test.strip().split("\n")):
        row = []
        for c, char in enumerate(line):
            row.append(char)
            if char == "S":
                shelters.append((r, c))
        grid.append(row)

    traverse_options = deque()
    seen = set()
    for shelter in shelters:
        traverse_options.append(shelter)

    tree_nodes = {shelter: TreeNode(shelter) for shelter in shelters}
    final_nodes = []

    while traverse_options:
        current = traverse_options.popleft()
        pretty_grid(grid, highlight=current, update=True)
        time.sleep(0.005)
        r, c = current
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) \
                                and (grid[nr][nc] == "." or grid[nr][nc] == "@"):
                if (nr, nc) not in seen:
                    traverse_options.append((nr, nc))
                    seen.add((nr, nc))
                    if (nr, nc) not in tree_nodes:
                        tree_nodes[(nr, nc)] = TreeNode((nr, nc))
                    tree_nodes[current].add_direction((dr, dc), tree_nodes[(nr, nc)])
                    if (nr, nc) not in final_nodes and grid[nr][nc] == "@":
                        final_nodes.append((nr, nc))

    paths = []
    for final_node in final_nodes:
        path = TreeNode.traverse_back(tree_nodes[final_node])
        paths.append((final_node, path))
        #print(f"Path to {final_node}: {''.join(path)}")
    all_paths.append((sum(len(path) for _, path in paths), answer))
for p, a in all_paths:
    print("Total steps for all paths:", p, end=' ')
    print(f"Expected: {a}")

print(f'Multiplied path values = {prod(p for p, _ in all_paths)}')