#!/usr/bin/env python3
"""Solve Day 4, Part 2: Count X-MAS occurrences."""


def main():
    # Read the input file
    with open("day-4/input.txt", "r") as f:
        data = [line.strip() for line in f if line.strip()]

    rows = len(data)
    cols = len(data[0]) if rows > 0 else 0

    # An X-MAS has 'A' in the center, with 'M' and 'S' on diagonals
    # The pattern looks like:
    #   M . S    or    S . M    etc.
    #   . A .          . A .
    #   M . S          S . M
    #
    # There are 4 possible corner combinations for each diagonal pair:
    # Top-left, Top-right, Bottom-left, Bottom-right
    # Each corner must be either 'M' or 'S'

    count = 0

    # The 'A' must be at least 1 cell away from the edges
    for r in range(1, rows - 1):
        for c in range(1, cols - 1):
            if data[r][c] == "A":
                # Check all 4 diagonal directions for MAS patterns
                # Top-left to bottom-right diagonal
                tl = data[r - 1][c - 1]
                br = data[r + 1][c + 1]
                # Top-right to bottom-left diagonal
                tr = data[r - 1][c + 1]
                bl = data[r + 1][c - 1]

                # Valid MAS patterns: M.A.S or S.A.M (forwards or backwards)
                valid_tl_br = (tl == "M" and br == "S") or (tl == "S" and br == "M")
                valid_tr_bl = (tr == "M" and bl == "S") or (tr == "S" and bl == "M")

                if valid_tl_br and valid_tr_bl:
                    count += 1

    print(f"Result: {count}")


if __name__ == "__main__":
    main()
