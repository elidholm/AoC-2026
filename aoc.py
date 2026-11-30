#!/usr/bin/env python3
"""Run a solution on its puzzle input: ./aoc.py <day> <part>"""

import sys

from aoc_common import SOLUTIONS, AocError, load_solution, parse_day, parse_part, read_input


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: ./aoc.py <day> <part>", file=sys.stderr)
        return 2
    try:
        day, part = parse_day(argv[0]), parse_part(argv[1])
        solve = load_solution(day, part)
        text = read_input(SOLUTIONS / day / "input.txt")
    except AocError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(solve(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
