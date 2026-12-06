#!/usr/bin/env python3
"""Solve Day 5, Part 2: Fix incorrectly-ordered updates and sum middle pages."""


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

    def fix_order(update):
        """Reorder update to respect all rules using bubble sort approach."""
        pages = list(update)
        n = len(pages)

        # Bubble sort based on rules
        swapped = True
        while swapped:
            swapped = False
            for i in range(n - 1):
                a, b = pages[i], pages[i + 1]
                # Check if a and b have a rule that's violated
                for x, y in rules:
                    if x == b and y == a:
                        # b should come before a, so swap
                        pages[i], pages[i + 1] = pages[i + 1], pages[i]
                        swapped = True
                        break

        return pages

    total = 0
    for update in updates:
        if not is_valid_update(update):
            fixed = fix_order(update)
            mid_idx = len(fixed) // 2
            total += fixed[mid_idx]

    print(f"Result: {total}")


if __name__ == "__main__":
    main()
