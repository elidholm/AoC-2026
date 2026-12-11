import logging
import re

_log = logging.getLogger(__name__)

INSTRUCTION_PATTERN = re.compile(r"^acc\s+=\s+(acc\s+\+\s+(-?\d+)|(-?\d+)\s+-\s+acc)(\s+if\s+acc\s+(>|<)\s(-?\d+))?$")


def solve(input_text: str) -> int | str:
    """Solve day-11 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.
        valueError: If an instruction in the input text is invalid.

    Examples:
        >>> solve("acc = acc + 5")
        2031
        >>> solve("acc = 10 - acc")
        -2016
        >>> solve("acc = acc + 5 if acc > 2020")
        2031
        >>> solve("acc = acc + 5 if acc < 2020")
        2026
        >>> solve("acc = acc + 5 if acc > 2020\\nacc = 10 - acc")
        -2021
        >>> solve("acc = acc + -10")
        2016
        >>> solve("acc = -100 - acc")
        -2126
        >>> solve("acc = acc+5")
        Traceback (most recent call last):
            ...
        ValueError: Invalid instruction format: acc = acc+5
    """
    acc = 2026

    for line in input_text.strip().splitlines():
        _log.debug("Processing instruction: %s", line)
        if match := INSTRUCTION_PATTERN.match(line):
            _log.debug("Parsed instruction: %s", match.groups())
            if match.group(4):  # conditional
                condition = match.group(5)
                threshold = int(match.group(6))
                if condition == ">" and not (acc > threshold) or condition == "<" and not (acc < threshold):
                    _log.debug("Condition not met: acc=%d, condition=%s, threshold=%d", acc, condition, threshold)
                    continue

            if match.group(2):  # acc + N
                acc += int(match.group(2))
            elif match.group(3):  # N - acc
                acc = int(match.group(3)) - acc
            _log.debug("Updated accumulator: acc=%d", acc)
        else:
            raise ValueError(f"Invalid instruction format: {line}")

    return acc
