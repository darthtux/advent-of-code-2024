#!/usr/bin/env python3
"""Solve Day 8, Part 1: Resonant Collinearity."""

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

    For each pair of same-frequency antennas, find two antinodes:
    - One antinode on one side of the pair
    - One antinode on the other side of the pair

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

                # Calculate vector from antenna 1 to antenna 2
                dr = r2 - r1
                dc = c2 - c1

                # Antinode 1: on one side (antenna 1 is twice as far from it as antenna 2)
                # If P1 is the position, then P1 - (P2 - P1) = 2*P1 - P2
                r_a1 = 2 * r1 - r2
                c_a1 = 2 * c1 - c2

                # Antinode 2: on the other side (antenna 2 is twice as far from it as antenna 1)
                # If P2 is the position, then P2 + (P2 - P1) = 2*P2 - P1
                r_a2 = 2 * r2 - r1
                c_a2 = 2 * c2 - c1

                # Add antinodes within bounds
                if 0 <= r_a1 < rows and 0 <= c_a1 < cols:
                    antinodes.add((r_a1, c_a1))
                if 0 <= r_a2 < rows and 0 <= c_a2 < cols:
                    antinodes.add((r_a2, c_a2))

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
    # Read the input file
    with open("day-8/input.txt", "r") as f:
        data = [line.strip() for line in f if line.strip()]

    result = solve(data)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
