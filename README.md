# AoC-2026

Advent of Code 2026 solutions in Python.

## Layout

```text
solutions/day-xx/pt1.py, pt2.py, input.txt     # input.txt is gitignored
test/day-xx/test_pt1.py, test_pt2.py, example_input.txt
```

Days are `1`–`12`; parts are `1` or `2`. Day arguments may be written `1`, `01` or `day-01`.

## Workflow

1. `./new-day.py <day>` creates the six files above. Existing files are never overwritten.
2. Paste the puzzle's example input into `test/day-xx/example_input.txt`.
3. In `test/day-xx/test_ptN.py`, replace `EXPECTED = None` with the example answer from the puzzle text.
4. Implement `solve` in `solutions/day-xx/ptN.py`.
5. `./verify.py <day> <part>` runs the example test (nonzero exit on failure).
6. Paste your personal input into `solutions/day-xx/input.txt` and run `./aoc.py <day> <part>`. Add `--benchmark` to time five runs; `-n <count>` sets the number of runs and also enables benchmarking.

Until steps 2–4 are done, `verify.py` fails on purpose.

## Solution interface

Each `ptN.py` defines:

```python
def solve(input_text: str) -> int | str: ...
```

It receives the raw file contents. `aoc.py` logs the return value; tests compare `str(solve(...))` with `str(EXPECTED)`.

The local scripts log to stderr, including answers, benchmark results, and errors. Each log record includes a timestamp, level, message, filename, and line number. The filename and line number align to the terminal's right edge (80 columns when unavailable); long messages place the location on a separate right-aligned line. Add `-d` or `--debug` to `aoc.py`, `new-day.py`, or `verify.py` to enable DEBUG logging; the default level is INFO.

## Infrastructure tests

The scripts themselves are tested with synthetic fixtures (not puzzle data):

```bash
python3 -m unittest discover -s test/_infra
```
