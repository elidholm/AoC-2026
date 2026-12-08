import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from aoc_common import load_solution

EXPECTED = "12,22"


class TestExample(unittest.TestCase):
    def test_example(self) -> None:
        """Test the example input for day-06, part 2."""
        if EXPECTED is None:
            self.fail("EXPECTED is not set in test/day-06/test_pt2.py")
        text = (Path(__file__).parent / "example_input.txt").read_text()
        if not text.strip():
            self.fail("test/day-06/example_input.txt is empty")
        solve = load_solution("day-06", 2)
        self.assertEqual(str(solve(text, 7, (11, 20), (10, 22), (12, 20))), str(EXPECTED))  # type: ignore


if __name__ == "__main__":
    unittest.main()
