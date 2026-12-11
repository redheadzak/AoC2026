from structures.grid import GridObstruction, GridTrace, propagate_forced_pieces, get_valid_pieces

class Node:
    def __init__(self, data):
        self.data = data  # Stores (row, col, grid_item)
        self.next = None

def build_linked_list(grid, start_row, start_col):
    rows, cols = len(grid), len(grid[0])
    start_item = grid[start_row][start_col]

    if not start_item.connections():
        return None

    head = Node((start_row, start_col, start_item))
    visited = {(start_row, start_col): head}

    curr_r, curr_c = start_row, start_col
    curr_node = head
    prev_pos = None

    while True:
        item = grid[curr_r][curr_c]
        moved = False

        for dr, dc in item.connections():
            next_r, next_c = curr_r + dr, curr_c + dc

            # Don't immediately step backward to the node we just came from
            if (next_r, next_c) == prev_pos:
                continue

            # Check grid boundaries
            if 0 <= next_r < rows and 0 <= next_c < cols:
                neighbor = grid[next_r][next_c]
                # Verify the neighbor actually connects back to the current tile
                if (-dr, -dc) in neighbor.connections():
                    if (next_r, next_c) in visited:
                        # Link back to the existing node (closes the loop)
                        curr_node.next = visited[(next_r, next_c)]
                        return head

                    new_node = Node((next_r, next_c, neighbor))
                    visited[(next_r, next_c)] = new_node
                    curr_node.next = new_node

                    prev_pos = (curr_r, curr_c)
                    curr_r, curr_c = next_r, next_c
                    curr_node = new_node
                    moved = True
                    break

        if not moved:
            break  # Hit a dead end or disconnected tile

    return head

def is_valid_loop(head):
    if not head or not head.next:
        return False

    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            # Verify the loop closes specifically back on head
            # (In a grid of degree-2 pipes, any cycle automatically returns to head)
            checker = slow.next
            while checker != slow:
                if checker == head:
                    return True
                checker = checker.next
            return slow == head

    return False

def count_loop_nodes(head):
    """Returns the number of nodes in a closed loop, or 0 if not a valid loop."""
    if not is_valid_loop(head):
        return 0

    count = 1
    curr = head.next
    while curr != head:
        count += 1
        curr = curr.next
    return count

def has_premature_subloop(grid, total_track_cells):
    """Checks if any already-connected component forms a closed loop smaller than the whole board."""
    visited = set()

    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            # Only check placed pipe pieces (not '#' and not unresolved '.')
            if type(cell) not in (GridObstruction, GridTrace) and (r, c) not in visited:
                head = build_linked_list(grid, r, c)
                if head:
                    # Mark all nodes in this chain as visited
                    curr = head
                    seen_in_chain = set()
                    while curr and (curr.data[0], curr.data[1]) not in seen_in_chain:
                        pos = (curr.data[0], curr.data[1])
                        seen_in_chain.add(pos)
                        visited.add(pos)
                        curr = curr.next

                    # If this chain closed into a loop, it MUST contain every track cell
                    if is_valid_loop(head) and len(seen_in_chain) < total_track_cells:
                        return True
    return False

def solve_single_loop(grid):
    # Total cells that must be part of the single continuous loop (everything except '#')
    total_track_cells = sum(
        1 for row in grid for cell in row if type(cell) is not GridObstruction
    )

    def backtrack(current_grid):
        # 1. Fill all forced corners and straight pieces
        if not propagate_forced_pieces(current_grid):
            return None  # Hit a dead end / contradiction

        # 2. Reject early if a small isolated sub-loop already closed
        if has_premature_subloop(current_grid, total_track_cells):
            return None

        # 3. Find all remaining unresolved '.' cells and their valid options
        unresolved = []
        for r, row in enumerate(current_grid):
            for c, cell in enumerate(row):
                if type(cell) is GridTrace:
                    options = get_valid_pieces(current_grid, r, c)
                    if not options:
                        return None  # Contradiction
                    unresolved.append((len(options), r, c, options))

        # 4. Base case: All '.' cells are filled! Verify one continuous loop covers everything
        if not unresolved:
            for r, row in enumerate(current_grid):
                for c, cell in enumerate(row):
                    if type(cell) is not GridObstruction:
                        head = build_linked_list(current_grid, r, c)
                        if count_loop_nodes(head) == total_track_cells:
                            return current_grid
                        return None

        # 5. Pick the '.' cell with the fewest options (MRV heuristic) to branch fast
        unresolved.sort(key=lambda item: item[0])
        _, r, c, options = unresolved[0]

        for option in options:
            # Shallow-copy rows so failed guesses don't corrupt current_grid
            next_grid = [row[:] for row in current_grid]
            next_grid[r][c] = option

            result = backtrack(next_grid)
            if result is not None:
                return result

        return None

    return backtrack(grid)