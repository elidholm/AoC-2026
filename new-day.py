#!/usr/bin/env python3
"""Scaffold a new day: ./new-day.py <day>"""

import sys

from aoc_common import ROOT, SOLUTIONS, TESTS, AocError, parse_day

SOLUTION_TEMPLATE = '''\
def solve(input_text: str) -> int | str:
    raise NotImplementedError("{day} part {part} not implemented")
'''

TEST_TEMPLATE = '''\
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from aoc_common import load_solution  # noqa: E402

# TODO: paste the example answer from the puzzle description.
EXPECTED = None


class TestExample(unittest.TestCase):
    def test_example(self):
        if EXPECTED is None:
            self.fail("EXPECTED is not set in test/{day}/test_pt{part}.py")
        text = (Path(__file__).parent / "example_input.txt").read_text()
        if not text.strip():
            self.fail("test/{day}/example_input.txt is empty")
        solve = load_solution("{day}", {part})
        self.assertEqual(str(solve(text)), str(EXPECTED))


if __name__ == "__main__":
    unittest.main()
'''


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: ./new-day.py <day>", file=sys.stderr)
        return 2
    try:
        day = parse_day(argv[0])
    except AocError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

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
            print(f"exists, skipped: {rel}")
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
        print(f"created: {rel}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
