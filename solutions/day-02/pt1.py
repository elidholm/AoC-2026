import logging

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
    """Solve day-02 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Example:
        >>> solve("obbvb")
        16
        >>> solve("roygbv")
        11
        >>> solve("vbgyor")
        30
        >>> solve("vvvvvv")
        35
    """
    current_color = REPEATING_PATTERN[0]

    total_steps = 0
    for instruction in input_text.strip():
        _log.debug(f"Taking step: {current_color} -> {instruction}")
        steps = get_steps(current_color, instruction)
        total_steps += steps
        current_color = instruction

    return total_steps
