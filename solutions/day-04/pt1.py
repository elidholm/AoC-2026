import itertools
import logging

_log = logging.getLogger(__name__)

ALLOWED_COLORS = list("roygbv")


def check_valid_pattern(pattern: str, barcode: str) -> bool:
    """Check if a given pattern is valid for the barcode.

    A pattern is valid if it can be used to generate the barcode by replacing '?' with the corresponding color in the pattern.

    Args:
        pattern: The pattern string to check.
        barcode: The barcode string to validate against.

    Returns:
        True if the pattern is valid for the barcode, False otherwise.

    Examples:
        >>> check_valid_pattern("rgb", "rgbrgbrgbr")
        True
        >>> check_valid_pattern("ovyvo", "o??v???y")
        True
        >>> check_valid_pattern("bgy", "??bg?v??")
        False
        >>> check_valid_pattern("b", "??b?????")
        True
        >>> check_valid_pattern("r", "???")
        True
    """
    _log.debug(f"Checking pattern: {pattern}")
    repeating_pattern = itertools.cycle(pattern)
    for char in barcode:
        expected_char = next(repeating_pattern)
        if char == "?":
            continue
        if char != expected_char:
            return False
    return True


def expand_pattern(pattern: str) -> list[str]:
    """Expand a pattern by replacing '?' with all possible colors.

    Args:
        pattern: The pattern string to expand.

    Returns:
        A list of all possible expanded patterns.

    Examples:
        >>> expand_pattern("r?g")
        ['rrg', 'rog', 'ryg', 'rgg', 'rbg', 'rvg']
        >>> expand_pattern("??")
        ['rr', 'ro', 'ry', 'rg', 'rb', 'rv', 'or', 'oo', 'oy', 'og', 'ob', 'ov', 'yr', 'yo', 'yy', 'yg', 'yb', 'yv', 'gr', 'go', 'gy', 'gg', 'gb', 'gv', 'br', 'bo', 'by', 'bg', 'bb', 'bv', 'vr', 'vo', 'vy', 'vg', 'vb', 'vv']
        >>> expand_pattern("rgb")
        ['rgb']
    """
    if "?" not in pattern:
        return [pattern]

    expanded_patterns = []
    for replacement in ALLOWED_COLORS:
        new_pattern = pattern.replace("?", replacement, 1)
        expanded_patterns += expand_pattern(new_pattern)

    return expanded_patterns


def process_barcode(barcode: str) -> int:
    """Process a single barcode and return the number of instructions.

    Args:
        barcode: The barcode string to process.

    Returns:
        The number of instructions as an integer.

    Raises:
        ValueError: If the barcode contains invalid characters or if no valid pattern can be found.

    Examples:
        >>> process_barcode("rgbrgbrgbr")
        3
        >>> process_barcode("?rv")
        2
        >>> process_barcode("o??v???y")
        5
        >>> process_barcode("??bg?v??")
        4
        >>> process_barcode("??b?????")
        1
        >>> process_barcode("???")
        1
        >>> process_barcode("invalid")
        Traceback (most recent call last):
            ...
        ValueError: Barcode contains invalid character(s): a, d, i, l, n
    """
    invalid_chars = set(barcode) - set(ALLOWED_COLORS) - {"?"}
    if invalid_chars:
        raise ValueError(f"Barcode contains invalid character(s): {', '.join(sorted(invalid_chars))}")

    for pattern in (barcode[: i + 1] for i in range(len(barcode))):
        for expanded_pattern in expand_pattern(pattern):
            if check_valid_pattern(expanded_pattern, barcode):
                _log.info(f"Found valid pattern: {expanded_pattern}, returning {len(expanded_pattern)} instructions.")
                return len(expanded_pattern)

    raise ValueError("No valid pattern found for the barcode.")


def solve(input_text: str) -> int | str:
    """Solve day-04 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("rgbrgbrgbr\\n?rv\\no??v???y")
        10
        >>> solve("??bg?v??\\n??b?????\\n???")
        6
    """
    instructions = 0

    for barcode in input_text.strip().splitlines():
        _log.info(f"Processing barcode: {barcode}, total instructions: {instructions}")
        instructions += process_barcode(barcode)

    _log.info(f"Total instructions: {instructions}")
    return instructions
