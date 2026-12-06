#!/usr/bin/env python3
"""Solve Day 7, Part 1: Bridge Repair."""

from typing import List, Tuple


def parse_line(line: str) -> Tuple[int, List[int]]:
    """Parse a line into test value and list of numbers.

    Input format: "123: 1 2 3"
    Returns: (123, [1, 2, 3])
    """
    parts = line.split(":")
    test_value = int(parts[0].strip())
    numbers = [int(n) for n in parts[1].strip().split()]
    return test_value, numbers


def evaluate_left_to_right(numbers: List[int], operators: List[str]) -> int:
    """Evaluate numbers with operators from left to right.

    Args:
        numbers: List of numbers to evaluate
        operators: List of operators ('+' or '*') between numbers

    Returns:
        Result of evaluation
    """
    result = numbers[0]
    for i, op in enumerate(operators):
        if op == "+":
            result = result + numbers[i + 1]
        elif op == "*":
            result = result * numbers[i + 1]
    return result


def can_solve(test_value: int, numbers: List[int]) -> bool:
    """Check if we can insert operators to make the equation true.

    Args:
        test_value: The target value
        numbers: List of numbers to combine

    Returns:
        True if some combination of operators produces the test value
    """
    if len(numbers) == 1:
        return numbers[0] == test_value

    # Try all combinations of operators (2^(n-1) combinations)
    num_gaps = len(numbers) - 1
    for i in range(2**num_gaps):
        operators = []
        for j in range(num_gaps):
            # Check bit j - if 0 use '+', if 1 use '*'
            if (i >> j) & 1:
                operators.append("*")
            else:
                operators.append("+")

        result = evaluate_left_to_right(numbers, operators)
        if result == test_value:
            return True

    return False


def solve(data: List[str]) -> int:
    """Solve the bridge repair problem.

    Args:
        data: List of input lines

    Returns:
        Sum of test values for equations that can be made true
    """
    total = 0
    for line in data:
        test_value, numbers = parse_line(line)
        if can_solve(test_value, numbers):
            total += test_value
    return total


def main():
    # Read the input file
    with open("day-7/input.txt", "r") as f:
        data = [line.strip() for line in f if line.strip()]

    result = solve(data)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
