"""Infrastructure self-tests using synthetic fixtures (not official puzzle data).

Run with: python3 -m unittest discover -s test/_infra
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = ("aoc_common.py", "new-day.py")

SYNTHETIC_SOLUTION = "def solve(input_text):\n    return sum(map(int, input_text.split()))\n"


class ScriptTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for name in SCRIPTS:
            shutil.copy(REPO / name, self.root / name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self, name, *args):
        # Run from an unrelated cwd to prove paths resolve relative to the scripts.
        return subprocess.run(
            [sys.executable, str(self.root / name), *args],
            cwd=tempfile.gettempdir(), capture_output=True, text=True,
        )

    def new_day(self, day="3"):
        result = self.run_script("new-day.py", day)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_new_day_creates_layout(self):
        self.new_day("day-3")
        for rel in ("solutions/day-03/pt1.py", "solutions/day-03/pt2.py",
                    "solutions/day-03/input.txt", "test/day-03/test_pt1.py",
                    "test/day-03/test_pt2.py", "test/day-03/example_input.txt"):
            self.assertTrue((self.root / rel).is_file(), rel)

    def test_new_day_preserves_existing_files(self):
        self.new_day()
        pt1 = self.root / "solutions/day-03/pt1.py"
        pt1.write_text(SYNTHETIC_SOLUTION)
        result = self.run_script("new-day.py", "03")
        self.assertIn("exists, skipped: solutions/day-03/pt1.py", result.stdout)
        self.assertEqual(pt1.read_text(), SYNTHETIC_SOLUTION)

    def test_new_day_rejects_invalid_day(self):
        for day in ("0", "13", "x"):
            result = self.run_script("new-day.py", day)
            self.assertEqual(result.returncode, 1, day)
            self.assertIn("invalid day", result.stderr)


if __name__ == "__main__":
    unittest.main()
