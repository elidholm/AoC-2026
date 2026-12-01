#!/usr/bin/env python3
"""Scaffold a new day: ./new-day.py <day>"""

import argparse
import logging
import sys

from aoc_common import ROOT, SOLUTIONS, TESTS, AocError, configure_logging, parse_day

_log = logging.getLogger(__name__)

SOLUTION_TEMPLATE = """\
def solve(input_text: str) -> int | str:
    \"\"\"Solve {day} part {part}.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.
    \"\"\"
    raise NotImplementedError("{day} part {part} not implemented")
"""

TEST_TEMPLATE = """\
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from aoc_common import load_solution

# TODO: paste the example answer from the puzzle description.
EXPECTED = None


class TestExample(unittest.TestCase):
    def test_example(self) -> None:
        \"\"\"Test the example input for {day}, part {part}.\"\"\"
        if EXPECTED is None:
            self.fail("EXPECTED is not set in test/{day}/test_pt{part}.py")
        text = (Path(__file__).parent / "example_input.txt").read_text()
        if not text.strip():
            self.fail("test/{day}/example_input.txt is empty")
        solve = load_solution("{day}", {part})
        self.assertEqual(str(solve(text)), str(EXPECTED))


if __name__ == "__main__":
    unittest.main()
"""


def main(argv: list[str]) -> int:
    """Scaffold a new day.

    Args:
        argv: Command-line arguments (excluding the program name).

    Returns:
        Exit code (0 for success, nonzero for failure).
    """
    parser = argparse.ArgumentParser(description="Scaffold a new Advent of Code day.")
    parser.add_argument("day")
    parser.add_argument("-d", "--debug", action="store_true", help="enable debug logging")
    args = parser.parse_args(argv)
    configure_logging(args.debug)

    try:
        day = parse_day(args.day)
    except AocError:
        _log.exception("Error parsing day: %s", args.day)
        return 1

    _log.debug("Scaffolding %s", day)
    files = {
        SOLUTIONS / day / "input.txt": "",
        TESTS / day / "example_input.txt": "",
    }
    for part in (1, 2):
        files[SOLUTIONS / day / f"pt{part}.py"] = SOLUTION_TEMPLATE.format(day=day, part=part)
        files[TESTS / day / f"test_pt{part}.py"] = TEST_TEMPLATE.format(day=day, part=part)

    for path, content in sorted(files.items()):
        rel = path.relative_to(ROOT)
        if path.exists():
            _log.info("exists, skipped: %s", rel)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
        _log.info("created: %s", rel)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
