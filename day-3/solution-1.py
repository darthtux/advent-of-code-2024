#!/usr/bin/env python3
"""Solve Day 3, Part 1: Find and sum all valid mul(X,Y) instructions."""

import re


def main():
    # Read the input file (it's all on one line)
    with open("day-3/input.txt", "r") as f:
        data = f.read().strip()

    # Find all valid mul(X,Y) instructions where X and Y are 1-3 digit numbers
    # Pattern matches: mul( followed by 1-3 digits, comma, 1-3 digits, followed by )
    pattern = r"mul\((\d{1,3}),(\d{1,3})\)"
    matches = re.findall(pattern, data)

    total = 0
    for x, y in matches:
        total += int(x) * int(y)

    print(f"Result: {total}")


if __name__ == "__main__":
    main()
