"""Shared helpers for the AoC 2026 scripts."""

import importlib.util
import re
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


def parse_day(value: str) -> str:
    """Normalize '1', '01' or 'day-01' to 'day-01'."""
    match = re.fullmatch(r"(?:day-?)?0*(\d+)", value.strip().lower())
    if not match or int(match.group(1)) not in DAYS:
        raise AocError(f"invalid day {value!r}: expected {DAYS[0]}-{DAYS[-1]}")
    return f"day-{int(match.group(1)):02d}"


def parse_part(value: str) -> int:
    if value.strip() not in {str(p) for p in PARTS}:
        raise AocError(f"invalid part {value!r}: expected 1 or 2")
    return int(value)


def load_module(path: Path) -> ModuleType:
    if not path.is_file():
        raise AocError(f"missing file: {path.relative_to(ROOT)} (run ./new-day.py first?)")
    spec = importlib.util.spec_from_file_location(path.stem, path)
    if spec is None or spec.loader is None:
        raise AocError(f"cannot load module from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_solution(day: str, part: int) -> Callable[[str], int | str]:
    """Return the solve(input_text) function for the given day and part."""
    module = load_module(SOLUTIONS / day / f"pt{part}.py")
    if not callable(getattr(module, "solve", None)):
        raise AocError(f"solutions/{day}/pt{part}.py does not define solve(input_text)")
    return cast(Callable[[str], int | str], module.solve)


def read_input(path: Path) -> str:
    if not path.is_file():
        raise AocError(f"missing file: {path.relative_to(ROOT)}")
    text = path.read_text()
    if not text.strip():
        raise AocError(f"{path.relative_to(ROOT)} is empty; paste the puzzle input into it")
    return text
