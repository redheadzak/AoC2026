# %%
from structures.grid import create_item, propagate_forced_pieces, calculate_print_time
from structures.loop import solve_single_loop

data = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""".strip()

grid = [[create_item(char) for char in line] for line in data.splitlines()]

solved_grid = solve_single_loop(grid)

for row in solved_grid:
    print("".join(str(cell) for cell in row))

print("Total print time:", calculate_print_time(solved_grid))