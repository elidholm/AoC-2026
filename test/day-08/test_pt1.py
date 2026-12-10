import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from aoc_common import load_solution

EXPECTED = "dceacbed"


class TestExample(unittest.TestCase):
    def test_example(self) -> None:
        """Test the example input for day-08, part 1."""
        if EXPECTED is None:
            self.fail("EXPECTED is not set in test/day-08/test_pt1.py")
        text = (Path(__file__).parent / "example_input.txt").read_text()
        if not text.strip():
            self.fail("test/day-08/example_input.txt is empty")
        solve = load_solution("day-08", 1)
        self.assertEqual(str(solve(text)), str(EXPECTED))


if __name__ == "__main__":
    unittest.main()
