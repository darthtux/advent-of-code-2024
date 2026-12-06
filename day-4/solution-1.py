#!/usr/bin/env python3
"""Solve Day 4, Part 1: Count XMAS occurrences in all directions."""


def main():
    # Read the input file
    with open("day-4/input.txt", "r") as f:
        data = [line.strip() for line in f if line.strip()]

    rows = len(data)
    cols = len(data[0]) if rows > 0 else 0

    # 8 directions: (row_delta, col_delta)
    # Horizontal, vertical, diagonal - forwards and backwards
    directions = [
        (-1, -1),
        (-1, 0),
        (-1, 1),  # up-left, up, up-right
        (0, -1),
        (0, 1),  # left, right
        (1, -1),
        (1, 0),
        (1, 1),  # down-left, down, down-right
    ]

    target = "XMAS"
    count = 0

    for r in range(rows):
        for c in range(cols):
            # Check if current position starts with 'X'
            if data[r][c] == "X":
                # Try each direction
                for dr, dc in directions:
                    # Check if word fits in this direction
                    if 0 <= r + dr * 3 < rows and 0 <= c + dc * 3 < cols:
                        # Check if the word matches
                        match = True
                        for i in range(4):
                            if data[r + dr * i][c + dc * i] != target[i]:
                                match = False
                                break
                        if match:
                            count += 1

    print(f"Result: {count}")


if __name__ == "__main__":
    main()
