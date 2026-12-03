import logging

_log = logging.getLogger(__name__)


def parse_input(input_text: str) -> list[list[str]]:
    """Parse and validate the input text for day-03.

    Args:
        input_text: The puzzle input as a string.

    Raises:
        ValueError: If the input contains invalid characters.

    Examples:
        >>> parse_input("#.###\\n.##.#\\n##.##\\n.#.#.\\n.##.#")
        [['#', '.', '#', '#', '#'], ['.', '#', '#', '.', '#'], ['#', '#', '.', '#', '#'], ['.', '#', '.', '#', '.'], ['.', '#', '#', '.', '#']]
        >>> parse_input("invalid\\ninput")
        Traceback (most recent call last):
            ...
        ValueError: Input contains invalid character(s): a, d, i, l, n, p, t, u, v
        >>> parse_input("#.###\\n.##.#\\n##.##\\n\\n.#.#.\\n.##.#")
        Traceback (most recent call last):
            ...
        ValueError: Input contains empty lines.
        >>> parse_input("#.###\\n.##.#\\n##.##\\n.#.#\\n.##.#\\n#")
        Traceback (most recent call last):
            ...
        ValueError: All lines must have the same length.
    """
    valid_chars = {".", "#"}
    invalid_chars = set(input_text) - valid_chars - {"\n"}
    if invalid_chars:
        raise ValueError(f"Input contains invalid character(s): {', '.join(sorted(invalid_chars))}")

    for line in input_text.strip().splitlines():
        if not line:
            raise ValueError("Input contains empty lines.")
        if len(line) != len(input_text.strip().splitlines()[0]):
            raise ValueError("All lines must have the same length.")

    return [list(line) for line in input_text.strip().splitlines()]


def is_square(map: list[list[str]], top_left: tuple[int, int], size: int) -> bool:
    """Check if a square of a given size exists in the map starting from the top-left corner.

    Args:
        map: The 2D map as a list of lists of strings.
        top_left: A tuple (row, column) representing the top-left corner of the square.
        size: The size of the square to check.

    Returns:
        True if the square exists, False otherwise.

    Examples:
        >>> is_square([['#', '.', '#'], ['.', '#', '.'], ['#', '.', '#']], (0, 0), 2)
        True
        >>> is_square([['#', '#', '#'], ['#', '#', '#'], ['#', '#', '#']], (1, 1), 1)
        True
        >>> is_square([['#', '.', '#'], ['.', '#', '.'], ['#', '.', '#']], (0, 0), 1)
        False
        >>> is_square([['#', '.', '#'], ['.', '#', '.'], ['#', '.', '#']], (0, 1), 2)
        False
    """
    if top_left[0] + size >= len(map) or top_left[1] + size >= len(map[0]):
        return False

    return (
        map[top_left[0]][top_left[1]] == "#"
        and map[top_left[0] + size][top_left[1]] == "#"
        and map[top_left[0]][top_left[1] + size] == "#"
        and map[top_left[0] + size][top_left[1] + size] == "#"
    )


def solve(input_text: str) -> int | str:
    """Solve day-03 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("#.###\\n.##.#\\n##.##\\n.#.#.\\n.##.#")
        1
        >>> solve("#...#..\\n.......\\n..#...#\\n.......\\n#...#..\\n.......\\n..#...#")
        2
        >>> solve("#.#.#\\n.....\\n#.#.#\\n.....\\n#.#.#")
        5
        >>> solve("#####\\n#####\\n#####\\n#####\\n#####")
        30
        >>> solve(".....\\n..#..\\n.....\\n.....\\n.....")
        0
    """
    squares = 0
    map = parse_input(input_text)
    for i, row in enumerate(map):
        for j, column in enumerate(row):
            _log.debug(f"Checking position ({i}, {j})")
            if column != "#":
                continue

            _log.debug(f"Found tree at position ({i}, {j})")
            for k in range(1, len(map) - j):
                if not is_square(map, (i, j), k):
                    continue

                _log.info(f"Found square with top-left corner at ({i}, {j}) and size {k + 1}x{k + 1}")
                squares += 1

    return squares
