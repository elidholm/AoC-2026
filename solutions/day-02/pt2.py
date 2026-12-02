import logging
from collections import Counter

REPEATING_PATTERN = "roygbv"

_log = logging.getLogger(__name__)


def get_steps(current_color: str, target_color: str) -> int:
    """Get the number of steps to reach the target color from the current color.

    A step from a color to the same color counts as 6 steps, since the pattern repeats every 6 colors.

    Args:
        current_color: The current color as a single character string.
        target_color: The target color as a single character string.

    Returns:
        The number of steps as an integer.

    Raises:
        ValueError: If the current color or target color is not in the repeating pattern.

    Examples:
        >>> get_steps("r", "g")
        3
        >>> get_steps("b", "r")
        2
        >>> get_steps("g", "o")
        4
        >>> get_steps("v", "v")
        6
        >>> get_steps("x", "r")
        Traceback (most recent call last):
            ...
        ValueError: Current color and target color must be in the repeating pattern.
        >>> get_steps("r", "x")
        Traceback (most recent call last):
            ...
        ValueError: Current color and target color must be in the repeating pattern.
    """

    if current_color not in REPEATING_PATTERN or target_color not in REPEATING_PATTERN:
        raise ValueError("Current color and target color must be in the repeating pattern.")

    if current_color == target_color:
        return len(REPEATING_PATTERN)

    current_index = REPEATING_PATTERN.index(current_color)
    target_index = REPEATING_PATTERN.index(target_color)

    steps = (target_index - current_index) % len(REPEATING_PATTERN)
    return steps


def solve(input_text: str) -> int | str:
    """Solve day-02 part 2.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("rybryb")
        32
        >>> solve("vrvbvg")
        33
        >>> solve("groovyyoyo")
        55
        >>> solve("roygbvroygbvroygbv")
        103
    """
    distance = 0

    c = Counter([instruction for instruction in input_text.strip()])
    reversed_pattern = REPEATING_PATTERN[0] + REPEATING_PATTERN[-1:0:-1]
    current_color = REPEATING_PATTERN[0]
    for color in reversed_pattern:
        if c[color] == 0:
            _log.debug(f"Skipping color '{color}' as it is not in the input: +0")
            continue

        if color == "red":
            _log.debug(f"Taking {c[color]} steps on starting color '{color}': +{len(REPEATING_PATTERN) * c[color]}")
            distance += len(REPEATING_PATTERN) * c[color]
            continue

        _log.debug(f"Taking a step from '{current_color}' to '{color}': +{get_steps(current_color, color)}")
        distance += get_steps(current_color, color)

        _log.debug(f"Taking {c[color] - 1} steps on color '{color}'")
        distance += len(REPEATING_PATTERN) * (c[color] - 1)

        current_color = color
    return distance
