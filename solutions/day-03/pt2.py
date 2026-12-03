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


def is_square(map: list[list[str]], start: tuple[int, int], over: int, down: int) -> bool:
    """Check if a square of a given size exists in the map starting from the top-left corner.

    Args:
        map: The 2D map as a list of lists of strings.
        start: A tuple (row, column) representing the top-left corner of the square.
        over: The number of columns to the right to check for the square.
        down: The number of rows down to check for the square.

    Returns:
        True if the square exists, False otherwise.

    Raises:
        ValueError: If any of the values of `over` or `down` is less than 0.

    Examples:
        >>> is_square([['.', '#', '.'], ['#', '#', '#'], ['.', '#', '.']], (0, 1), 1, 1)
        True
        >>> is_square([['#', '.', '#'], ['.', '#', '.'], ['#', '.', '#']], (0, 0), 2, 0)
        True
        >>> is_square([['#', '#', '#'], ['.', '#', '.'], ['#', '.', '#']], (0, 1), 1, 1)
        False
        >>> is_square([['#', '.', '#'], ['.', '#', '.'], ['#', '.', '#']], (0, 0), 3, 3)
        False
        >>> is_square([['#', '.', '#'], ['.', '#', '.'], ['#', '.', '#']], (0, 0), 0, -1)
        Traceback (most recent call last):
            ...
        ValueError: The values of over and down must be non-negative, got over=0, down=-1.
    """
    if over < 0 or down < 0:
        raise ValueError(f"The values of over and down must be non-negative, got over={over}, down={down}.")

    if start[0] + down + over >= len(map) or start[1] + over >= len(map[0]) or start[1] - down < 0:
        return False

    return (
        map[start[0]][start[1]] == "#"
        and map[start[0] + down][start[1] + over] == "#"
        and map[start[0] + down + over][start[1] + over - down] == "#"
        and map[start[0] + over][start[1] - down] == "#"
    )


def solve(input_text: str) -> int | str:
    """Solve day-03 part 2.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("#...#\\n.....\\n.....\\n.....\\n#...#")
        1
        >>> solve("....#..\\n.......\\n#......\\n.......\\n......#\\n.......\\n..#....")
        1
        >>> solve("#.###\\n.##.#\\n##.##\\n.#.#.\\n.##.#")
        5
        >>> solve("#######\\n#######\\n#######\\n#######\\n#######\\n#######\\n#######")
        196
    """
    squares = 0
    map = parse_input(input_text)
    for i, row in enumerate(map):
        for j, column in enumerate(row):
            _log.debug(f"Checking position ({i}, {j})")
            if column != "#":
                continue

            _log.debug(f"Found tree at position ({i}, {j})")
            for over in range(1, len(row) - j):
                for down in range(len(map) - i):
                    if not is_square(map, (i, j), over, down):
                        continue

                    _log.info(
                        f"Found square with corners at ({i}, {j}), ({i + down}, {j + over}), "
                        f"({i + down + over}, {j + over - down}), ({i + over}, {j - down})"
                    )
                    squares += 1

    return squares
