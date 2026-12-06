#!/usr/bin/env python3
"""Solve Day 8, Part 2: Resonant Collinearity."""

from typing import Dict, List, Set, Tuple


def parse_grid(data: List[str]) -> Tuple[int, int, Dict[str, List[Tuple[int, int]]]]:
    """Parse the grid and return dimensions and antenna positions.

    Args:
        data: List of grid rows

    Returns:
        Tuple of (rows, cols, dict mapping frequency to list of antenna positions)
    """
    rows = len(data)
    cols = len(data[0]) if rows > 0 else 0

    antennas: Dict[str, List[Tuple[int, int]]] = {}
    for r, row in enumerate(data):
        for c, cell in enumerate(row):
            if cell != ".":
                if cell not in antennas:
                    antennas[cell] = []
                antennas[cell].append((r, c))

    return rows, cols, antennas


def find_antinodes(
    rows: int,
    cols: int,
    antennas: Dict[str, List[Tuple[int, int]]],
) -> Set[Tuple[int, int]]:
    """Find all antinode positions within the grid.

    For each pair of same-frequency antennas, find all antinodes that are
    exactly in line with them (collinear), regardless of distance.

    Args:
        rows: Number of rows in the grid
        cols: Number of columns in the grid
        antennas: Dict mapping frequency to list of antenna positions

    Returns:
        Set of unique antinode positions
    """
    antinodes: Set[Tuple[int, int]] = set()

    for frequency, positions in antennas.items():
        if len(positions) < 2:
            continue

        # Check all pairs of antennas
        for i in range(len(positions)):
            for j in range(i + 1, len(positions)):
                r1, c1 = positions[i]
                r2, c2 = positions[j]

                # Calculate the direction vector (reduced to simplest form)
                dr = r2 - r1
                dc = c2 - c1

                # Reduce the direction vector to its simplest form
                # Find GCD of dr and dc
                from math import gcd

                g = gcd(dr, dc)
                if g != 0:
                    dr_reduced = dr // g
                    dc_reduced = dc // g
                else:
                    # This shouldn't happen since i != j, but handle it
                    dr_reduced, dc_reduced = dr, dc

                # Find all points on the line through both antennas
                # Start from antenna 1 and go in both directions
                # Forward direction (from r1, c1 through r2, c2)
                r, c = r1, c1
                while 0 <= r < rows and 0 <= c < cols:
                    antinodes.add((r, c))
                    r += dr_reduced
                    c += dc_reduced

                # Backward direction (from r1, c1 in the opposite direction)
                r, c = r1 - dr_reduced, c1 - dc_reduced
                while 0 <= r < rows and 0 <= c < cols:
                    antinodes.add((r, c))
                    r -= dr_reduced
                    c -= dc_reduced

    return antinodes


def solve(data: List[str]) -> int:
    """Solve the resonant collinearity problem.

    Args:
        data: List of input grid rows

    Returns:
        Number of unique antinode positions within the grid
    """
    rows, cols, antennas = parse_grid(data)
    antinodes = find_antinodes(rows, cols, antennas)
    return len(antinodes)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Solve Day 8, Part 2")
    parser.add_argument("-t", "--test", action="store_true", help="Use test data")
    parser.add_argument("-p", "--prod", action="store_true", help="Use production data")
    args = parser.parse_args()

    # Read the input file
    if args.test:
        with open("day-8/example-input.txt", "r") as f:
            data = [line.strip() for line in f if line.strip()]
    else:
        with open("day-8/input.txt", "r") as f:
            data = [line.strip() for line in f if line.strip()]

    result = solve(data)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
