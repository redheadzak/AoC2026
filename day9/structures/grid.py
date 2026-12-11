from abc import ABC, abstractmethod


# Direction offsets: (delta_row, delta_col)
NORTH = (-1, 0)
SOUTH = (1, 0)
EAST  = (0, 1)
WEST  = (0, -1)

class GridItem(ABC):
    @abstractmethod
    def __init__(self):
        self.value = '?'

    def connections(self):
        return []  # Obstructions and empty '.' tiles connect to nothing

    def __str__(self):
        return str(self.value)
    
    def __repr__(self):
        return str(self)

class GridObstruction(GridItem):
    def __init__(self):
        self.value = '#'

class GridTrace(GridItem):
    def __init__(self):
        self.value = '.'

class GridVertical(GridTrace):
    def __init__(self):
        self.value = '|'
    def connections(self):
        return [NORTH, SOUTH]

class GridHorizontal(GridTrace):
    def __init__(self):
        self.value = '-'
    def connections(self):
        return [EAST, WEST]

class GridCornerF(GridTrace):
    def __init__(self):
        self.value = 'F'
    def connections(self):
        return [SOUTH, EAST]

class GridCornerL(GridTrace):
    def __init__(self):
        self.value = 'L'
    def connections(self):
        return [NORTH, EAST]

class GridCorner7(GridTrace):
    def __init__(self):
        self.value = '7'
    def connections(self):
        return [SOUTH, WEST]

class GridCornerJ(GridTrace):
    def __init__(self):
        self.value = 'J'
    def connections(self):
        return [NORTH, WEST]

TILE_MAP = {
    '#': GridObstruction,
    '.': GridTrace,
    '|': GridVertical,
    '-': GridHorizontal,
    'F': GridCornerF,
    'L': GridCornerL,
    '7': GridCorner7,
    'J': GridCornerJ,
}

PIECE_BY_CONNECTIONS = {
    frozenset([NORTH, SOUTH]): GridVertical,
    frozenset([EAST, WEST]):   GridHorizontal,
    frozenset([SOUTH, EAST]):  GridCornerF,
    frozenset([NORTH, EAST]):  GridCornerL,
    frozenset([SOUTH, WEST]):  GridCorner7,
    frozenset([NORTH, WEST]):  GridCornerJ,
}

def infer_single_valid_piece(grid, row, col):
    options = get_valid_pieces(grid, row, col)
    if len(options) == 1:
        return options[0]
    return None

def get_valid_pieces(grid, row, col):
    rows, cols = len(grid), len(grid[0])
    required = set()
    possible = set()

    for dr, dc in (NORTH, SOUTH, EAST, WEST):
        nr, nc = row + dr, col + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            neighbor = grid[nr][nc]

            if (-dr, -dc) in neighbor.connections():
                # Neighbor actively connects to this cell -> must connect
                required.add((dr, dc))
                possible.add((dr, dc))
            elif type(neighbor) is GridTrace:
                # Neighbor is an unresolved '.' -> could potentially connect
                possible.add((dr, dc))
            # Otherwise: neighbor is '#' or a fixed pipe pointing elsewhere -> blocked

    # If more than 2 neighbors force a connection, no standard 2-way pipe is valid
    if len(required) > 2:
        return []

    valid_options = []
    for dirs, piece_cls in PIECE_BY_CONNECTIONS.items():
        # Must satisfy all required connections AND only use open/possible directions
        if required.issubset(dirs) and dirs.issubset(possible):
            valid_options.append(piece_cls())

    return valid_options

def propagate_forced_pieces(grid):
    """Repeatedly fills any '.' cell that has only 1 valid option until no more changes occur."""
    while True:
        changed = False

        for r, row in enumerate(grid):
            for c, cell in enumerate(row):
                if type(cell) is GridTrace:
                    options = get_valid_pieces(grid, r, c)

                    if len(options) == 0:
                        # Contradiction hit: a cell has no valid pipe options
                        return False

                    if len(options) == 1:
                        grid[r][c] = options[0]
                        changed = True

        if not changed:
            break

    return True

def create_item(char: str) -> GridItem:
    if char not in TILE_MAP:
        raise ValueError(f"Unknown grid item value: {char}")
    return TILE_MAP[char]()

PRINT_TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

def calculate_print_time(grid: list[list[GridItem]]) -> int:
    total_time = 0
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            char = str(cell)
            if char in PRINT_TIMES:
                total_time += PRINT_TIMES[char] * (1 + i + j * 1000)
    return total_time