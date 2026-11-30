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
SCRIPTS = ("aoc_common.py", "aoc.py", "verify.py", "new-day.py")

SYNTHETIC_SOLUTION = "def solve(input_text):\n    return sum(map(int, input_text.split()))\n"
SYNTHETIC_INPUT = "1 2 3\n"


class ScriptTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for name in SCRIPTS:
            shutil.copy(REPO / name, self.root / name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_script(self, name: str, *args: str) -> subprocess.CompletedProcess[str]:
        # Run from an unrelated cwd to prove paths resolve relative to the scripts.
        return subprocess.run(
            [sys.executable, str(self.root / name), *args],
            check=False,
            cwd=tempfile.gettempdir(),
            capture_output=True,
            text=True,
        )

    def new_day(self, day: str = "3") -> None:
        result = self.run_script("new-day.py", day)
        self.assertEqual(result.returncode, 0, result.stderr)

    def implement(self, expected: int) -> None:
        sol, tst = self.root / "solutions/day-03", self.root / "test/day-03"
        (sol / "pt1.py").write_text(SYNTHETIC_SOLUTION)
        (sol / "input.txt").write_text(SYNTHETIC_INPUT)
        (tst / "example_input.txt").write_text(SYNTHETIC_INPUT)
        test = tst / "test_pt1.py"
        test.write_text(test.read_text().replace("EXPECTED = None", f"EXPECTED = {expected}"))

    def test_new_day_creates_layout(self) -> None:
        self.new_day("day-3")
        for rel in (
            "solutions/day-03/pt1.py",
            "solutions/day-03/pt2.py",
            "solutions/day-03/input.txt",
            "test/day-03/test_pt1.py",
            "test/day-03/test_pt2.py",
            "test/day-03/example_input.txt",
        ):
            self.assertTrue((self.root / rel).is_file(), rel)

    def test_new_day_preserves_existing_files(self) -> None:
        self.new_day()
        pt1 = self.root / "solutions/day-03/pt1.py"
        pt1.write_text(SYNTHETIC_SOLUTION)
        result = self.run_script("new-day.py", "03")
        self.assertIn("exists, skipped: solutions/day-03/pt1.py", result.stdout)
        self.assertEqual(pt1.read_text(), SYNTHETIC_SOLUTION)

    def test_new_day_rejects_invalid_day(self) -> None:
        for day in ("0", "13", "x"):
            result = self.run_script("new-day.py", day)
            self.assertEqual(result.returncode, 1, day)
            self.assertIn("invalid day", result.stderr)

    def test_aoc_prints_answer(self) -> None:
        self.new_day()
        self.implement(6)
        result = self.run_script("aoc.py", "3", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "6")

    def test_aoc_errors_on_empty_or_missing_input(self) -> None:
        self.new_day()
        self.implement(6)
        (self.root / "solutions/day-03/input.txt").write_text("")
        result = self.run_script("aoc.py", "3", "1")
        self.assertEqual(result.returncode, 1)
        self.assertIn("is empty", result.stderr)
        result = self.run_script("aoc.py", "4", "1")
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing file", result.stderr)

    def test_aoc_rejects_invalid_arguments(self) -> None:
        for args in (("0", "1"), ("13", "1"), ("x", "1"), ("1", "3")):
            result = self.run_script("aoc.py", *args)
            self.assertEqual(result.returncode, 1, args)
            self.assertIn("invalid", result.stderr)
        self.assertEqual(self.run_script("aoc.py", "1").returncode, 2)

    def test_verify_passes_with_correct_expected(self) -> None:
        self.new_day()
        self.implement(6)
        result = self.run_script("verify.py", "3", "1")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_verify_fails_with_wrong_expected(self) -> None:
        self.new_day()
        self.implement(7)
        result = self.run_script("verify.py", "3", "1")
        self.assertEqual(result.returncode, 1)
        self.assertIn("AssertionError", result.stderr)

    def test_verify_fails_on_untouched_template(self) -> None:
        self.new_day()
        result = self.run_script("verify.py", "3", "2")
        self.assertEqual(result.returncode, 1)
        self.assertIn("EXPECTED is not set", result.stderr)

    def test_verify_rejects_invalid_arguments(self) -> None:
        for args in (("0", "1"), ("1", "3")):
            result = self.run_script("verify.py", *args)
            self.assertEqual(result.returncode, 1, args)
            self.assertIn("invalid", result.stderr)
        self.assertEqual(self.run_script("verify.py", "1").returncode, 2)


if __name__ == "__main__":
    unittest.main()
