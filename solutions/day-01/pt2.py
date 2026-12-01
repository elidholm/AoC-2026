from collections import Counter
from functools import reduce


def solve(input_text: str) -> int | str:
    """Solve day-01 part 2.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("1\\n2\\n3\\n4\\n5\\n4\\n3\\n2\\n2\\n2\\n3\\n")
        20
    """
    c = Counter([int(line) for line in input_text.strip().splitlines()])
    return reduce(lambda x, y: x * y, [count[0] for count in c.most_common()[-1:-4:-1]])
