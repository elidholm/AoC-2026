import logging
from collections import deque

_log = logging.getLogger(__name__)


VALID_CHARS = {".", "#", "@", "S"}


def parse_region(region: str) -> list[list[str]]:
    """Parse a region string into a 2D list representing the grid.

    Args:
        region: A string representation of the region, where each line represents a row in the grid.

    Returns:
        A 2D list where each sublist represents a row of the grid, and each element is a character from the grid.

    Raises:
        ValueError: If any character in the input is not a valid character.

    Examples:
        >>> parse_region("#####\\n#@..#\\n#..S#\\n#####")
        [['#', '#', '#', '#', '#'], ['#', '@', '.', '.', '#'], ['#', '.', '.', 'S', '#'], ['#', '#', '#', '#', '#']]
        >>> parse_region("###\\n#X#\\n###")
        Traceback (most recent call last):
            ...
        ValueError: Invalid character(s) {'X'} in input
    """
    if invalid_chars := {char for char in region if char not in VALID_CHARS and char not in {"\n", " "}}:
        raise ValueError(f"Invalid character(s) {invalid_chars} in input")

    return [list(line) for line in region.strip().splitlines()]


def find_robots(board: list[list[str]]) -> set[tuple[int, int]]:
    """Find the positions of robots on the board.

    Args:
        board: A 2D list representing the grid, where each element is a character.

    Returns:
        A set of tuples representing the positions of robots (marked with '@').

    Examples:
        >>> find_robots([['#', '#', '#'], ['#', '@', 'S'], ['#', '#', '#']])
        {(1, 1)}
        >>> find_robots([['#', '@', '#'], ['#', '@', 'S'], ['#', 'S', '#']])
        {(0, 1), (1, 1)}
    """
    robots = set()

    for i, row in enumerate(board):
        for j, char in enumerate(row):
            if char == "@":
                robots.add((i, j))

    return robots


def find_shelter(robot: tuple[int, int], board: list[list[str]]) -> int:
    """Find the minimum number of steps for a robot to reach any shelter.

    When a shelter is found, it is removed from the board to avoid counting it again for another robot.

    Args:
        robot: A tuple representing the position of the robot (row, column).
        board: A 2D list representing the grid, where each element is a character.

    Returns:
        The minimum number of steps required for the robot to reach any shelter.

    Raises:
        ValueError: If no shelter can be reached from the robot's position.

    Examples:
        >>> find_shelter((1, 1), [['#', '#', '#'], ['#', '@', 'S'], ['#', '#', '#']])
        1
        >>> find_shelter((1, 1), [['#', '#', '#'], ['#', '@', '.'], ['#', 'S', '#']])
        1
        >>> find_shelter((1, 1), [['#', '#', '#'], ['#', '@', '.'], ['#', '.', 'S']])
        2
        >>> find_shelter((1, 1), [['#', '#', '#'], ['#', '@', '#'], ['#', '#', 'S']])
        Traceback (most recent call last):
            ...
        ValueError: No shelter can be reached from robot at (1, 1)
    """
    rows, cols = len(board), len(board[0])
    visited = set()
    queue = deque([(robot[0], robot[1], 0)])  # (row, col, steps)
    while queue:
        r, c, steps = queue.popleft()
        if (r, c) in visited:
            continue
        visited.add((r, c))

        if board[r][c] == "S":
            board[r][c] = "#"  # Remove the shelter from the board
            return steps

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                queue.append((nr, nc, steps + 1))

    raise ValueError(f"No shelter can be reached from robot at {robot}")


def solve_region(region: str) -> int:
    """Determine the number of steps needed to get all robots to a shelter in the given region.

    Args:
        region: A string representation of the region, where each line represents a row in the grid.

    Returns:
        The number of steps needed to get all robots to a shelter.

    Examples:
        >>> solve_region("###################\\n#@#...#@....#@....#\\n#.#.#.#.###.#.#####\\n#...#.#.#.#.#.#...#\\n#.#####.#.#.#.#.#.#\\n#....S#...#S#...#S#\\n###################")
        28
        >>> solve_region("#########################\\n#@..#.#@....#@..#.#@....#\\n#.###.#.#####.#.#.#####.#\\n#.....#.#...#.#.#.#.#...#\\n#####.#.#.###.###.#.#.###\\n#....S#....S#....S#....S#\\n#########################")
        36
    """
    map = parse_region(region)
    robots = find_robots(map)
    _log.debug("Parsed region with %d robots", len(robots))

    total = 0
    for robot in robots:
        steps = find_shelter(robot, map)
        _log.debug("Robot at %s can reach a shelter in %d steps", robot, steps)
        total += steps
    return total


def solve(input_text: str) -> int | str:
    """Solve day-10 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.
    """
    result = 1
    for region in input_text.strip().split("\n\n"):
        _log.debug("Solving region:\n%s", region)
        steps = solve_region(region)
        result *= steps
        _log.debug("Steps for this region: %d, cumulative product: %d", steps, result)

    return result
