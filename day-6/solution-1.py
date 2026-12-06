#!/usr/bin/env python3
"""Solve Day 6, Part 1: Guard Gallivant."""


def parse_grid(data: list[str]) -> tuple[tuple[int, int], str, list[list[str]]]:
    """Parse the input grid and return guard position, direction, and grid.

    Returns:
        tuple of (row, col), direction, and 2D grid
    """
    grid = [list(line) for line in data]
    guard_pos: tuple[int, int] | None = None
    direction: str | None = None

    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell in "^>v<":
                guard_pos = (r, c)
                direction = cell
                break
        if guard_pos:
            break

    assert guard_pos is not None and direction is not None, (
        "Guard position not found in grid"
    )
    return guard_pos, direction, grid


def turn_right(direction: str) -> str:
    """Turn direction 90 degrees clockwise."""
    order = "^>v<"
    idx = order.index(direction)
    return order[(idx + 1) % 4]


def move_forward(pos: tuple[int, int], direction: str) -> tuple[int, int]:
    """Move one step forward based on direction."""
    row, col = pos
    if direction == "^":
        return (row - 1, col)
    elif direction == ">":
        return (row, col + 1)
    elif direction == "v":
        return (row + 1, col)
    elif direction == "<":
        return (row, col - 1)
    return pos


def solve(data: list[str]) -> int:
    """Solve the guard patrol problem.

    Returns the number of distinct positions visited before leaving the mapped area.
    """
    guard_pos, direction, grid = parse_grid(data)
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    visited: set[tuple[int, int]] = {guard_pos}

    while True:
        # Check if guard is outside the grid
        r, c = guard_pos
        if r < 0 or r >= rows or c < 0 or c >= cols:
            break

        # Try to move forward
        next_pos = move_forward(guard_pos, direction)
        next_r, next_c = next_pos

        # Check if next position is within bounds
        if next_r < 0 or next_r >= rows or next_c < 0 or next_c >= cols:
            # Guard is leaving the map
            break

        # Check if there's an obstacle
        if grid[next_r][next_c] == "#":
            # Turn right and continue
            direction = turn_right(direction)
        else:
            # Move forward
            guard_pos = next_pos
            visited.add(guard_pos)

    return len(visited)


def main():
    # Read the input file
    with open("day-6/input.txt", "r") as f:
        data = [line.strip() for line in f if line.strip()]

    result = solve(data)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
