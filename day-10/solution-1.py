#!/usr/bin/env python3
"""Solve Day 10, Part 1: Hoof It - Trailhead Score."""

import argparse


def parse_grid(data: list[str]) -> list[list[int]]:
    """Parse the input grid into a 2D list of integers."""
    return [[int(c) for c in line] for line in data]


def find_trailheads(grid: list[list[int]]) -> list[tuple[int, int]]:
    """Find all positions with height 0."""
    trailheads = []
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == 0:
                trailheads.append((r, c))
    return trailheads


def get_neighbors(grid: list[list[int]], r: int, c: int) -> list[tuple[int, int]]:
    """Get valid neighboring positions (up, down, left, right)."""
    rows = len(grid)
    cols = len(grid[0])
    neighbors = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            neighbors.append((nr, nc))
    return neighbors


def count_nines_reachable(grid: list[list[int]], start_r: int, start_c: int) -> int:
    def count_nines_reachable(
    grid: list[list[int]], start_r: int, start_c: int
) -> int:
    """Count the number of distinct 9s reachable from a trailhead."""
    visited: set[tuple[int, int, int]] = set()  # (r, c, height)
    end_nines: set[tuple[int, int]] = set()

    # Stack for DFS: (row, col, current_height)
    stack = [(start_r, start_c, 0)]
    visited.add((start_r, start_c, 0))

    while stack:
        r, c, height = stack.pop()

        # If we reached height 9, record this position
        if height == 9:
            end_nines.add((r, c))
            continue

        # Try all neighbors
        for nr, nc in get_neighbors(grid, r, c):
            next_height = grid[nr][nc]
            # Only proceed if next height is exactly one more
            if next_height == height + 1:
                state = (nr, nc, next_height)
                if state not in visited:
                    visited.add(state)
                    stack.append((nr, nc, next_height))

    return len(end_nines)


def solve(data: list[str]) -> int:
    """Solve the trailhead score problem."""
    grid = parse_grid(data)
    trailheads = find_trailheads(grid)

    total_score = 0
    for r, c in trailheads:
        score = count_nines_reachable(grid, r, c)
        total_score += score

    return total_score


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-t",
        "--test",
        action="store_true",
        help="Use example-input.txt instead of input.txt",
    )
    args = parser.parse_args()

    input_file = "example-input.txt" if args.test else "input.txt"

    # Read the input file
    with open(f"day-10/{input_file}", "r") as f:
        data = [line.strip() for line in f if line.strip()]

    result = solve(data)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
