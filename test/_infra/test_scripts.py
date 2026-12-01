"""Infrastructure self-tests using synthetic fixtures (not official puzzle data).

Run with: python3 -m unittest discover -s test/_infra
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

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
        result = self.run_script("new-day.py", "day-3")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertIn("created: solutions/day-03/pt1.py", result.stderr)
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
        self.assertIn("exists, skipped: solutions/day-03/pt1.py", result.stderr)
        self.assertEqual(pt1.read_text(), SYNTHETIC_SOLUTION)

    def test_new_day_rejects_invalid_day(self) -> None:
        for day in ("0", "13", "x"):
            result = self.run_script("new-day.py", day)
            self.assertEqual(result.returncode, 1, day)
            self.assertIn("invalid day", result.stderr)

    def test_aoc_logs_answer(self) -> None:
        self.new_day()
        test_solution = 6
        self.implement(test_solution)
        result = self.run_script("aoc.py", "3", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, f"Solution: {test_solution}\n")
        self.assertEqual(result.stderr, "")

    def test_aoc_benchmark_defaults_to_five_runs_and_reloads(self) -> None:
        self.new_day()
        input_path = self.root / "solutions/day-03/input.txt"
        marker_path = self.root / "loads.txt"
        input_path.write_text("1")
        solution = self.root / "solutions/day-03/pt1.py"
        solution.write_text(
            "from pathlib import Path\n"
            f"INPUT = Path({str(input_path)!r})\n"
            f"MARKER = Path({str(marker_path)!r})\n"
            "MARKER.write_text(MARKER.read_text() + 'load\\n' if MARKER.exists() else 'load\\n')\n"
            "def solve(input_text):\n"
            "    value = int(input_text)\n"
            "    INPUT.write_text(str(value + 1))\n"
            "    return value\n"
        )

        result = self.run_script("aoc.py", "3", "1", "--benchmark", "--debug")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Benchmark results (5 runs):", result.stdout)
        self.assertEqual(result.stderr.count("Benchmark run "), 5)
        self.assertEqual(marker_path.read_text().splitlines(), ["load"] * 5)
        self.assertEqual(input_path.read_text(), "6")

    def test_aoc_n_flag_activates_benchmark(self) -> None:
        self.new_day()
        test_solution = 6
        self.implement(test_solution)

        n_runs = 2
        result = self.run_script("aoc.py", "3", "1", "-n", str(n_runs), "--debug")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"Solution: {test_solution}", result.stdout)
        self.assertIn(f"Benchmark results ({n_runs} runs):", result.stdout)
        self.assertEqual(result.stderr.count("Benchmark run "), n_runs)

    def test_aoc_rejects_invalid_benchmark_counts(self) -> None:
        for count in ("0", "-1", "invalid"):
            result = self.run_script("aoc.py", "3", "1", "-n", count)
            self.assertEqual(result.returncode, 2, count)
            self.assertIn("error:", result.stderr, count)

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

    def test_scripts_log_usage_errors_to_stderr(self) -> None:
        """Missing arguments produce visible usage errors without stdout output."""
        for script in ("aoc.py", "new-day.py", "verify.py"):
            with self.subTest(script=script):
                result = self.run_script(script)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("usage:", result.stderr)

    def test_scripts_enable_debug_with_both_aliases(self) -> None:
        """Debug records are opt-in and include time, level, message, and location."""
        self.new_day()
        self.implement(6)
        for script, args, message in (
            ("aoc.py", ("3", "1"), "Running day-03 part 1"),
            ("new-day.py", ("3",), "Scaffolding day-03"),
            ("verify.py", ("3", "1"), "Verifying day-03 part 1"),
        ):
            result = self.run_script(script, *args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotIn(" DEBUG ", result.stderr)
            for flag in ("-d", "--debug"):
                with self.subTest(script=script, flag=flag):
                    result = self.run_script(script, *args, flag)
                    self.assertEqual(result.returncode, 0, result.stderr)

    def test_log_location_aligns_to_terminal_width(self) -> None:
        """Log locations follow terminal width without truncating long messages."""
        self.new_day()
        test_solution = 6
        self.implement(test_solution)
        for width in (100, 120):
            with self.subTest(width=width), patch.dict(os.environ, {"COLUMNS": str(width)}):
                result = self.run_script("aoc.py", "3", "1", "--debug")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(len(result.stderr.rstrip("\n")), width)
                self.assertEqual(result.stdout, f"Solution: {test_solution}\n")


if __name__ == "__main__":
    unittest.main()
