# Direction offsets: (delta_row, delta_col)
NORTH = (-1, 0)
SOUTH = (1, 0)
EAST  = (0, 1)
WEST  = (0, -1)
DIRECTIONS = [NORTH, SOUTH, EAST, WEST]

OPPOSITE_DIRECTION = {
    NORTH: SOUTH,
    SOUTH: NORTH,
    EAST: WEST,
    WEST: EAST
}

DIRECTION_TO_TEXT = {
    NORTH: "U",
    SOUTH: "D",
    EAST: "R",
    WEST: "L"
}

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.parent = None
        self.parent_direction = None
        self.children = {
            NORTH: None,
            SOUTH: None,
            EAST: None,
            WEST: None
        }

    def add_direction(self, direction, child_node):
        if direction in self.children:
            self.children[direction] = child_node
            child_node.parent = self
            child_node.parent_direction = OPPOSITE_DIRECTION[direction]
        else:
            raise ValueError(f"Invalid direction: {direction}")

    @staticmethod
    def traverse_back(node):
        path = []
        while node.parent is not None:
            path.append(DIRECTION_TO_TEXT[node.parent_direction])
            node = node.parent
        return path