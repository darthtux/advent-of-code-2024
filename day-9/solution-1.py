#!/usr/bin/env python3
"""Solve Day 9, Part 1: Disk Fragmenter."""

import argparse
from collections import Counter


def parse_disk_map(disk_map: str) -> list:
    """Parse disk map into a list of blocks.

    Digits alternate between file length and free space length.
    Files get sequential IDs starting from 0.
    """
    digits = [int(d) for d in disk_map.strip()]
    disk = []
    file_id = 0

    for i, length in enumerate(digits):
        if i % 2 == 0:
            # File block
            disk.extend([file_id] * length)
            file_id += 1
        else:
            # Free space
            disk.extend(["."] * length)

    return disk


def compact_disk(disk: list) -> list:
    """Compact the disk by moving blocks from end to fill free space from left."""
    disk = disk.copy()
    left = 0
    right = len(disk) - 1

    while left < right:
        # Find the leftmost free space
        while left < right and disk[left] != ".":
            left += 1

        # Find the rightmost non-free block
        while left < right and disk[right] == ".":
            right -= 1

        if left < right:
            # Move the block from right to left
            disk[left] = disk[right]
            disk[right] = "."

    return disk


def calculate_checksum(disk: list) -> int:
    """Calculate the filesystem checksum."""
    checksum = 0
    for position, block in enumerate(disk):
        if block != ".":
            checksum += position * block
    return checksum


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
    with open(f"day-9/{input_file}", "r") as f:
        data = [line.strip() for line in f if line.strip()]

    disk_map = data[0]

    # Parse the disk map into blocks
    disk = parse_disk_map(disk_map)

    # Compact the disk
    compacted = compact_disk(disk)

    # Calculate checksum
    result = calculate_checksum(compacted)

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
