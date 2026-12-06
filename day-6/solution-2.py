#!/usr/bin/env python3
"""Solve Day 6, Part 2: Guard Gallivant - Loop Detection."""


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


def simulate_patrol(
    guard_pos: tuple[int, int],
    direction: str,
    grid: list[list[str]],
    obstacle_pos: tuple[int, int] | None,
) -> tuple[bool, set[tuple[int, int]]]:
    """Simulate guard patrol with optional additional obstacle.

    Returns:
        tuple of (is_loop, visited_positions)
    """
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    # Track (position, direction) pairs to detect loops
    seen: set[tuple[int, int, str]] = set()
    visited: set[tuple[int, int]] = {guard_pos}

    current_pos = guard_pos
    current_dir = direction

    while True:
        r, c = current_pos

        # Check if outside grid (no loop, patrol ended)
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return (False, visited)

        # Check for loop: same position + direction seen before
        state = (r, c, current_dir)
        if state in seen:
            return (True, visited)

        seen.add(state)

        # Try to move forward
        next_pos = move_forward(current_pos, current_dir)
        next_r, next_c = next_pos

        # Check if next position is within bounds
        if next_r < 0 or next_r >= rows or next_c < 0 or next_c >= cols:
            # Guard is leaving the map
            return (False, visited)

        # Check if there's an obstacle (original or added)
        is_obstacle = grid[next_r][next_c] == "#"
        if obstacle_pos and (next_r, next_c) == obstacle_pos:
            is_obstacle = True

        if is_obstacle:
            # Turn right and continue
            current_dir = turn_right(current_dir)
        else:
            # Move forward
            current_pos = next_pos
            visited.add(current_pos)


def count_loop_positions(data: list[str]) -> int:
    """Count positions where adding an obstacle creates a loop."""
    guard_pos, direction, grid = parse_grid(data)
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    loop_count = 0

    # Try adding obstacle at each empty position (except guard's start)
    for r in range(rows):
        for c in range(cols):
            # Skip if it's the guard's starting position
            if (r, c) == guard_pos:
                continue

            # Skip if there's already an obstacle
            if grid[r][c] == "#":
                continue

            # Simulate with this obstacle
            is_loop, _ = simulate_patrol(guard_pos, direction, grid, (r, c))

            if is_loop:
                loop_count += 1

    return loop_count


def main():
    # Read the input file
    with open("day-6/input.txt", "r") as f:
        data = [line.strip() for line in f if line.strip()]

    result = count_loop_positions(data)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
