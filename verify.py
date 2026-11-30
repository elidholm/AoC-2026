#!/usr/bin/env python3
"""Check a solution against the website example: ./verify.py <day> <part>"""

import sys
import unittest

from aoc_common import TESTS, AocError, load_module, parse_day, parse_part


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: ./verify.py <day> <part>", file=sys.stderr)
        return 2
    try:
        day, part = parse_day(argv[0]), parse_part(argv[1])
        module = load_module(TESTS / day / f"test_pt{part}.py")
    except AocError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    suite = unittest.defaultTestLoader.loadTestsFromModule(module)
    if suite.countTestCases() == 0:
        print(f"error: no tests found in test/{day}/test_pt{part}.py", file=sys.stderr)
        return 1
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
