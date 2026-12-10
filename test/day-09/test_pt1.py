import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from aoc_common import load_solution

EXPECTED_SMALL = 290521
EXPECTED_LARGE = 1853455


class TestExample(unittest.TestCase):
    def test_example_small(self) -> None:
        """Test the small example input for day-09, part 1."""
        if EXPECTED_SMALL is None:
            self.fail("EXPECTED_SMALL is not set in test/day-09/test_pt1.py")
        text = (Path(__file__).parent / "example_input_small.txt").read_text()
        if not text.strip():
            self.fail("test/day-09/example_input_small.txt is empty")
        solve = load_solution("day-09", 1)
        self.assertEqual(str(solve(text)), str(EXPECTED_SMALL))

    def test_example_large(self) -> None:
        """Test the large example input for day-09, part 1."""
        if EXPECTED_LARGE is None:
            self.fail("EXPECTED_LARGE is not set in test/day-09/test_pt1.py")
        text = (Path(__file__).parent / "example_input_large.txt").read_text()
        if not text.strip():
            self.fail("test/day-09/example_input_small.txt is empty")
        solve = load_solution("day-09", 1)
        self.assertEqual(str(solve(text)), str(EXPECTED_LARGE))


if __name__ == "__main__":
    unittest.main()
