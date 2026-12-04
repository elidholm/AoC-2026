import logging

_log = logging.getLogger(__name__)

ALLOWED_COLORS = list("roygbv")


def validate_barcode(barcode: str) -> None:
    """Validate the barcode string.

    Args:
        barcode: The barcode string to validate.

    Raises:
        ValueError: If the barcode contains invalid characters.

    Examples:
        >>> validate_barcode("rgbrgbrgbr")
        >>> validate_barcode("o??v???y")
        >>> validate_barcode("???")
        >>> validate_barcode("invalid")
        Traceback (most recent call last):
            ...
        ValueError: Barcode contains invalid character(s): a, d, i, l, n
    """
    invalid_chars = set(barcode) - set(ALLOWED_COLORS) - {"?"}
    if invalid_chars:
        raise ValueError(f"Barcode contains invalid character(s): {', '.join(sorted(invalid_chars))}")


def locate_instructions(barcode: str) -> dict[int, str]:
    """Locate the instructions in the barcode.

    Positions of wildcards ("?") are ignored.

    Args:
        barcode: The barcode string to process.

    Returns:
        A dictionary mapping instruction index to the corresponding instruction color.

    Examples:
        >>> locate_instructions("rgbrgbrgbr")
        {0: 'r', 1: 'g', 2: 'b', 3: 'r', 4: 'g', 5: 'b', 6: 'r', 7: 'g', 8: 'b', 9: 'r'}
        >>> locate_instructions("?rv")
        {1: 'r', 2: 'v'}
        >>> locate_instructions("o??v???y")
        {0: 'o', 3: 'v', 7: 'y'}
    """
    return {i: color for i, color in enumerate(barcode) if color != "?"}


def validate_pattern_length(pattern_length: int, instruction_locations: dict[int, str]) -> bool:
    """Validate if the given pattern length can accommodate the instructions.

    Args:
        pattern_length: The length of the pattern to validate.
        instruction_locations: A dictionary mapping instruction index to the corresponding instruction color.

    Returns:
        True if the pattern length is valid, False otherwise.

    Examples:
        >>> validate_pattern_length(3, {0: 'r', 1: 'g', 2: 'b', 3: 'r', 4: 'g', 5: 'b'})
        True
        >>> validate_pattern_length(2, {0: 'r', 1: 'g', 2: 'b', 3: 'r', 4: 'g', 5: 'b'})
        False
    """
    deez: dict[int, str] = {}
    for i, color in instruction_locations.items():
        if i % pattern_length in deez and deez[i % pattern_length] != color:
            return False
        deez[i % pattern_length] = color

    return True


def process_barcode(barcode: str) -> int:
    """Process a single barcode and return the number of instructions.

    Args:
        barcode: The barcode string to process.

    Returns:
        The number of instructions as an integer.

    Raises:
        ValueError: If no valid pattern can be found.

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
    """
    validate_barcode(barcode)

    instruction_locations = locate_instructions(barcode)
    for pattern_length in range(1, len(barcode) + 1):
        if validate_pattern_length(pattern_length, instruction_locations):
            return pattern_length

    raise ValueError("No valid pattern found for the barcode.")


def solve(input_text: str) -> int | str:
    """Solve day-04 part 2.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("rro??\\n?g\\n?g???\\n??r?????\\n??g?\\n??\\nyy?v?o\\n???v\\nb?g??\\n?y??v?or\\n????r?o\\n??\\n?????\\n?r??v?r")
        16
    """
    concatenated_barcodes = input_text.replace("\n", "")
    result = process_barcode(concatenated_barcodes)
    _log.info("Total instructions: %d", result)
    return result
