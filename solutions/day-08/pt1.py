import logging
import re

_log = logging.getLogger(__name__)


def parse_input(input_text: str) -> tuple[str, int, int]:
    """Parse the input text into a seed, start index, and password length.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        A tuple containing the seed (str), start index (int), and password length (int).

    Raises:
        ValueError: If the input text does not match the expected format.

    Examples:
        >>> parse_input("Seed: abcde\\nPassword start: 608\\nPassword length: 8")
        ('abcde', 607, 8)
        >>> parse_input("Seed: xyz\\nPassword start: 100\\nPassword length: 5")
        ('xyz', 99, 5)
        >>> parse_input("Seed: 12345\\nPassword start: 1\\nPassword length: 10")
        ('12345', 0, 10)
        >>> parse_input("Invalid input")
        Traceback (most recent call last):
            ...
        ValueError: Input text does not match expected format: Invalid input
    """
    pattern = r"Seed: (.+)\nPassword start: (\d+)\nPassword length: (\d+)"
    match = re.match(pattern, input_text.strip())
    if not match:
        raise ValueError(f"Input text does not match expected format: {input_text}")

    seed = match.group(1)
    start_index = int(match.group(2)) - 1
    password_length = int(match.group(3))

    return seed, start_index, password_length


def solve(input_text: str) -> int | str:
    """Solve day-08 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("Seed: abcde\\nPassword start: 60\\nPassword length: 8")
        'dceacbed'
    """
    seed, start_index, password_length = parse_input(input_text)
    _log.debug("Parsed input: seed=%s, start_index=%d, password_length=%d", seed, start_index, password_length)

    i = 1
    while len(seed) < start_index + password_length:
        substring = seed[i - 1 : 2 * i - 1]
        _log.debug("i=%d, substring='%s'", i, substring)
        seed += substring[::-1]
        i += 1

    return seed[start_index : start_index + password_length]
