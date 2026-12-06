#!/usr/bin/env python3
"""Solve Day 3, Part 2: Handle do() and don't() conditional instructions."""

import re


def main():
    # Read the input file (it's all on one line)
    with open("day-3/input.txt", "r") as f:
        data = f.read().strip()

    # Find all instructions - mul(X,Y), do(), or don't()
    pattern = r"(mul)\((\d{1,3}),(\d{1,3})\)|(do)\(\)|(don't)\(\)"
    matches = re.findall(pattern, data)

    total = 0
    enabled = True  # mul instructions are enabled by default

    for match in matches:
        # match is a tuple where exactly one of the groups will be non-empty
        if match[0]:  # mul
            if enabled:
                x, y = int(match[1]), int(match[2])
                total += x * y
        elif match[3] == "do":  # do()
            enabled = True
        elif match[4] == "don't":  # don't()
            enabled = False

    print(f"Result: {total}")


if __name__ == "__main__":
    main()
