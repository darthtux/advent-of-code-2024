#!/usr/bin/env python3
"""Solve Day 10, Part 2: Hoof It - Trail Rating."""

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


def count_distinct_paths(grid: list[list[int]], start_r: int, start_c: int) -> int:
    """Count the number of distinct hiking trails from a trailhead."""
    rows = len(grid)
    cols = len(grid[0])

    # Memoization: (r, c, height) -> number of paths to height 9
    memo: dict[tuple[int, int, int], int] = {}

    def dfs(r: int, c: int, height: int) -> int:
        """DFS with memoization to count paths."""
        if (r, c, height) in memo:
            return memo[(r, c, height)]

        # If we reached height 9, count this as one path
        if height == 9:
            memo[(r, c, height)] = 1
            return 1

        # Count paths through neighbors
        path_count = 0
        for nr, nc in get_neighbors(grid, r, c):
            next_height = grid[nr][nc]
            # Only proceed if next height is exactly one more
            if next_height == height + 1:
                path_count += dfs(nr, nc, next_height)

        memo[(r, c, height)] = path_count
        return path_count

    return dfs(start_r, start_c, 0)


def solve(data: list[str]) -> int:
    """Solve the trail rating problem (sum of all trail ratings)."""
    grid = parse_grid(data)
    trailheads = find_trailheads(grid)

    total_rating = 0
    for r, c in trailheads:
        rating = count_distinct_paths(grid, r, c)
        total_rating += rating

    return total_rating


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
