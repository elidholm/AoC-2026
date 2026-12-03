"""Shared helpers for the AoC 2026 scripts."""

import importlib.util
import logging
import re
import shutil
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import cast

ROOT = Path(__file__).resolve().parent
SOLUTIONS = ROOT / "solutions"
TESTS = ROOT / "test"
DAYS = range(1, 13)
PARTS = (1, 2)


class AocError(Exception):
    """User-facing error with a helpful message."""


class TerminalFormatter(logging.Formatter):
    """Format log records for terminal output with right-aligned filename and line number."""

    def format(self, record: logging.LogRecord) -> str:
        """Format a log record with the filename and line number right-aligned.

        Args:
            record: The log record to format.

        Returns:
            The formatted log record.
        """
        message = super().format(record)
        location = f"[{record.filename}:{record.lineno}]"
        width = shutil.get_terminal_size().columns
        last_line = message.rsplit("\n", 1)[-1]
        padding = width - len(last_line) - len(location)
        if padding < 1:
            return f"{message}\n{location:>{width}}"
        return f"{message}{' ' * padding}{location}"


def configure_logging(debug: bool) -> None:
    """Configure logging for the AoC scripts.

    Args:
        debug: Whether to enable debug logging.
    """
    handler = logging.StreamHandler()
    handler.setFormatter(TerminalFormatter("[%(levelname)s] - %(message)s"))
    logging.basicConfig(
        level=logging.DEBUG if debug else logging.INFO,
        handlers=[handler],
    )


def parse_day(value: str) -> str:
    """Normalize '1', '01' or 'day-01' to 'day-01'.

    Args:
        value: The day string to normalize.

    Returns:
        The normalized day string in the format 'day-XX'.

    Raises:
        AocError: If the input value is not a valid day.

    Examples:
        >>> parse_day("1")
        'day-01'
        >>> parse_day("01")
        'day-01'
        >>> parse_day("day-1")
        'day-01'
        >>> parse_day("day-01")
        'day-01'
        >>> parse_day("day-13")
        Traceback (most recent call last):
            ...
        aoc_common.AocError: invalid day 'day-13': expected 1-12
    """
    match = re.fullmatch(r"(?:day-?)?0*(\d+)", value.strip().lower())
    if not match or int(match.group(1)) not in DAYS:
        raise AocError(f"invalid day {value!r}: expected {DAYS[0]}-{DAYS[-1]}")
    return f"day-{int(match.group(1)):02d}"


def parse_part(value: str) -> int:
    """Parse a part number from a string.

    Args:
        value: The part string to parse.

    Returns:
        The parsed part number as an integer.

    Raises:
        AocError: If the input value is not a valid part number.

    Examples:
        >>> parse_part("1")
        1
        >>> parse_part("2")
        2
        >>> parse_part("3")
        Traceback (most recent call last):
            ...
        aoc_common.AocError: invalid part '3': expected 1 or 2
    """
    if value.strip() not in {str(p) for p in PARTS}:
        raise AocError(f"invalid part {value!r}: expected 1 or 2")
    return int(value)


def load_module(path: Path) -> ModuleType:
    """Load a Python module from a file path.

    Args:
        path: The path to the Python file to load.

    Returns:
        The loaded module.

    Raises:
        AocError: If the module cannot be loaded.
    """
    if not path.is_file():
        raise AocError(f"missing file: {path.relative_to(ROOT)} (run ./new-day.py first?)")
    spec = importlib.util.spec_from_file_location(path.stem, path)
    if spec is None or spec.loader is None:
        raise AocError(f"cannot load module from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_solution(day: str, part: int) -> Callable[[str], int | str]:
    """Return the solve(input_text) function for the given day and part.

    Args:
        day: The day string in the format 'day-XX'.
        part: The part number (1 or 2).

    Returns:
        A callable that takes the input text and returns the solution.

    Raises:
        AocError: If the solution module or solve function cannot be loaded.
    """
    module = load_module(SOLUTIONS / day / f"pt{part}.py")
    if not callable(getattr(module, "solve", None)):
        raise AocError(f"solutions/{day}/pt{part}.py does not define solve(input_text)")
    return cast(Callable[[str], int | str], module.solve)


def read_input(path: Path) -> str:
    """Read the puzzle input from a file.

    Args:
        path: The path to the input file.

    Returns:
        The contents of the input file as a string.

    Raises:
        AocError: If the input file is missing or empty.
    """
    if not path.is_file():
        raise AocError(f"missing file: {path.relative_to(ROOT)}")
    text = path.read_text()
    if not text.strip():
        raise AocError(f"{path.relative_to(ROOT)} is empty; paste the puzzle input into it")
    return text
