#!/usr/bin/env python3
"""Check a solution against the website example: ./verify.py <day> <part>"""

import argparse
import logging
import sys
import unittest

from aoc_common import TESTS, AocError, configure_logging, load_module, parse_day, parse_part

_log = logging.getLogger(__name__)


def main(argv: list[str]) -> int:
    """Check a solution against its example.

    Args:
        argv: Command-line arguments (excluding the program name).

    Returns:
        Exit code (0 for success, nonzero for failure).
    """
    parser = argparse.ArgumentParser(description="Check a solution against its example.")
    parser.add_argument("day")
    parser.add_argument("part")
    parser.add_argument("-d", "--debug", action="store_true", help="enable debug logging")
    args = parser.parse_args(argv)
    configure_logging(args.debug)

    try:
        day, part = parse_day(args.day), parse_part(args.part)
        _log.debug("Verifying %s part %s", day, part)
        module = load_module(TESTS / day / f"test_pt{part}.py")
    except AocError:
        _log.exception("Error loading test module for %s part %s", args.day, args.part)
        return 1
    suite = unittest.defaultTestLoader.loadTestsFromModule(module)
    if suite.countTestCases() == 0:
        _log.error("error: no tests found in test/%s/test_pt%s.py", day, part)
        return 1
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
