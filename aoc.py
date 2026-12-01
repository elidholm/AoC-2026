#!/usr/bin/env python3
"""Run a solution on its puzzle input: ./aoc.py <day> <part>"""

import argparse
import logging
import sys
import time

from aoc_common import SOLUTIONS, AocError, configure_logging, load_solution, parse_day, parse_part, read_input

_log = logging.getLogger(__name__)


def positive_int(value: str) -> int:
    """Parse a positive integer from a string, for argparse.

    Args:
        value: The string to parse.

    Returns:
        The parsed integer.

    Raises:
        argparse.ArgumentTypeError: If the input value is not a positive integer.

    Examples:
        >>> positive_int("5")
        5
        >>> positive_int("0")
        Traceback (most recent call last):
            ...
        argparse.ArgumentTypeError: run count must be at least 1
        >>> positive_int("-3")
        Traceback (most recent call last):
            ...
        argparse.ArgumentTypeError: run count must be at least 1
        >>> positive_int("abc")
        Traceback (most recent call last):
            ...
        argparse.ArgumentTypeError: invalid run count: 'abc'
    """
    try:
        count = int(value)
    except ValueError as e:
        raise argparse.ArgumentTypeError(f"invalid run count: {value!r}") from e
    if count < 1:
        raise argparse.ArgumentTypeError("run count must be at least 1")
    return count


def main(argv: list[str]) -> int:
    """Run a solution on its puzzle input.

    Args:
        argv: Command-line arguments (excluding the program name).

    Returns:
        Exit code (0 for success, nonzero for failure).
    """
    parser = argparse.ArgumentParser(description="Run an Advent of Code solution.")
    parser.add_argument("day")
    parser.add_argument("part")
    parser.add_argument("-b", "--benchmark", action="store_true", help="benchmark the solution")
    parser.add_argument("-n", type=positive_int, help="number of benchmark runs (default: 5)")
    parser.add_argument("-d", "--debug", action="store_true", help="enable debug logging")
    args = parser.parse_args(argv)
    configure_logging(args.debug)

    try:
        day, part = parse_day(args.day), parse_part(args.part)
        _log.debug("Running %s part %s", day, part)
        if not args.benchmark and args.n is None:
            solve = load_solution(day, part)
            text = read_input(SOLUTIONS / day / "input.txt")
            print(f"Solution: {solve(text)}")
            return 0

        runs = args.n or 5
        durations = []
        answer: int | str = ""
        for run in range(1, runs + 1):
            _log.debug("Benchmark run %s/%s", run, runs)
            start = time.perf_counter()
            solve = load_solution(day, part)
            text = read_input(SOLUTIONS / day / "input.txt")
            answer = solve(text)
            durations.append(time.perf_counter() - start)
    except AocError:
        _log.exception("Error running solution")
        return 1

    total = sum(durations)
    print("\n===============================")
    print(f"Solution: {answer}")
    print("-------------------------------")
    print(f"Benchmark results ({runs} runs):")
    print(f"  Total: {total:.6f} s")
    print(f"  Mean:  {total / runs:.6f} s")
    print(f"  Min:   {min(durations):.6f} s")
    print(f"  Max:   {max(durations):.6f} s")
    print("===============================")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
