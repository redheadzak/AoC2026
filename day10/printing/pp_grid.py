def pretty_grid(
    grid: list[list[str]],
    highlight: tuple[int, int] | None = None,
    update: bool = False,
):
  if update:
    # Move cursor up by the number of rows in the grid
    print(f"\033[{len(grid)}A", end="")

  for r, row in enumerate(grid):
    row_str = ""
    for c, char in enumerate(row):
      if highlight is not None and (r, c) == highlight:
        row_str += f"O"
      else:
        row_str += f"{char}"
    print(row_str, flush=True)