#!/usr/bin/env python3
"""Solve Day 5, Part 1: Find correctly-ordered updates and sum middle pages."""


def main():
    # Read the input file
    with open("day-5/input.txt", "r") as f:
        data = [line.strip() for line in f if line.strip()]

    # Separate rules and updates
    rules = []
    updates = []

    # First section is rules (X|Y format), second section is updates (comma-separated)
    reading_rules = True
    for line in data:
        if reading_rules:
            if "|" in line:
                parts = line.split("|")
                rules.append((int(parts[0]), int(parts[1])))
            else:
                reading_rules = False

        if not reading_rules and line:
            pages = [int(x) for x in line.split(",")]
            updates.append(pages)

    def is_valid_update(update):
        """Check if update respects all rules."""
        page_positions = {page: i for i, page in enumerate(update)}

        for x, y in rules:
            if (
                x in page_positions
                and y in page_positions
                and page_positions[x] > page_positions[y]
            ):
                return False
        return True

    total = 0
    for update in updates:
        if is_valid_update(update):
            # Add middle page number
            mid_idx = len(update) // 2
            total += update[mid_idx]

    print(f"Result: {total}")


if __name__ == "__main__":
    main()
