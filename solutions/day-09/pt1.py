import logging

_log = logging.getLogger(__name__)

VALID_CHARS = {".", "#", "F", "J", "7", "L", "-", "|"}
COST_TO_CHAR = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def parse_input(input_text: str) -> list[list[str]]:
    """Parse the input text into a 2D list representing the board.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        A 2D list where each sublist represents a row of the board, and each element
        is a character from the board.

    Raises:
        ValueError: If any character in the input is not a valid character.

    Examples:
        >>> parse_input("F-7#F7\\nL.....\\nF..JF.\\nL..7..\\nF.....\\nL-J#LJ")
        [['F', '-', '7', '#', 'F', '7'], ['L', '.', '.', '.', '.', '.'], ['F', '.', '.', 'J', 'F', '.'], ['L', '.', '.', '7', '.', '.'], ['F', '.', '.', '.', '.', '.'], ['L', '-', 'J', '#', 'L', 'J']]
        >>> parse_input("F-7\\n|#|\\nL-J")
        [['F', '-', '7'], ['|', '#', '|'], ['L', '-', 'J']]
        >>> parse_input("F-7\\n|X|\\nL-J")
        Traceback (most recent call last):
            ...
        ValueError: Invalid character(s) {'X'} in input
    """
    if invalid_chars := {char for char in input_text if char not in VALID_CHARS and char not in {"\n", " "}}:
        raise ValueError(f"Invalid character(s) {invalid_chars} in input")

    return [list(line) for line in input_text.strip().splitlines()]


def calculate_printing_time(board: list[list[str]]) -> int:
    """Calculate the total time required to print the board.

    Args:
        board: A 2D list representing the board, where each element is a character.

    Returns:
        The total time required to print the board, in microseconds.

    Examples:
        >>> calculate_printing_time([["F", "-", "7", "#", "F", "7"], ["L", ".", ".", ".", ".", "."], ["F", ".", ".", "J", "F", "."], ["L", ".", ".", "7", ".", "."], ["F", ".", ".", ".", ".", "."], ["L", "-", "J", "#", "L", "J"]])
        290521
        >>> calculate_printing_time([["F", "-", "7"], ["|", "#", "|"], ["L", "-", "J"]])
        50104
        >>> calculate_printing_time([[".", ".", "."], [".", ".", "."], [".", ".", "."]])
        0
    """
    return sum(
        COST_TO_CHAR[char] * (1 + i + 1000 * j)
        for i, row in enumerate(board)
        for j, char in enumerate(row)
        if char in COST_TO_CHAR
    )


def update_board(board: list[list[str]]) -> int:
    """Update the board by deducing traces and return the number of traces deduced.

    Args:
        board: A 2D list representing the board, where each element is a character.

    Returns:
        The number of traces deduced and updated on the board.

    Examples:
        >>> update_board([[".", ".", ".", "#", ".", "."], [".", ".", ".", ".", ".", "."], ["F", ".", ".", ".", "F", "."], ["L", ".", ".", "7", ".", "."], ["F", ".", ".", ".", ".", "."], [".", ".", ".", "#", ".", "."]])
        10
        >>> update_board([[".", ".", "."], [".", "#", "."], [".", ".", "."]])
        8
    """
    deduced_count = 0
    for i, row in enumerate(board):
        for j, char in enumerate(row):
            if char == ".":
                blocked_up = i == 0 or board[i - 1][j] in {"#", "J", "L", "-"}
                blocked_down = i == len(board) - 1 or board[i + 1][j] in {"#", "F", "7", "-"}
                blocked_left = j == 0 or row[j - 1] in {"#", "7", "J", "|"}
                blocked_right = j == len(row) - 1 or row[j + 1] in {"#", "F", "L", "|"}

                if blocked_up:
                    if blocked_down:
                        board[i][j] = "-"
                        deduced_count += 1
                        continue
                    if blocked_left:
                        board[i][j] = "F"
                        deduced_count += 1
                        continue
                    if blocked_right:
                        board[i][j] = "7"
                        deduced_count += 1
                        continue
                if blocked_down:
                    if blocked_left:
                        board[i][j] = "L"
                        deduced_count += 1
                        continue
                    if blocked_right:
                        board[i][j] = "J"
                        deduced_count += 1
                        continue
                if blocked_left and blocked_right:
                    board[i][j] = "|"
                    deduced_count += 1
                    continue

                connected_up = i > 0 and board[i - 1][j] in {"F", "7", "|"}
                connected_down = i < len(board) - 1 and board[i + 1][j] in {"L", "J", "|"}
                connected_left = j > 0 and row[j - 1] in {"L", "F", "-"}
                connected_right = j < len(row) - 1 and row[j + 1] in {"7", "J", "-"}

                if connected_up:
                    if connected_down:
                        board[i][j] = "|"
                        deduced_count += 1
                        continue
                    if connected_left:
                        board[i][j] = "J"
                        deduced_count += 1
                        continue
                    if connected_right:
                        board[i][j] = "L"
                        deduced_count += 1
                        continue
                if connected_down:
                    if connected_left:
                        board[i][j] = "7"
                        deduced_count += 1
                        continue
                    if connected_right:
                        board[i][j] = "F"
                        deduced_count += 1
                        continue
                if connected_left and connected_right:
                    board[i][j] = "-"
                    deduced_count += 1
                    continue

    return deduced_count


def solve(input_text: str) -> int | str:
    """Solve day-09 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("...#..\\n......\\nF...F.\\nL..7..\\n......\\n...#..")
        290521
        >>> solve("...\\n.#.\\n...")
        50104
        >>> solve("..........\\n.|.F..|...\\n..|....-..\\n...L.F-..J\\nL...#...-.\\n.....-...|\\n..7#L..|..\\n|.........\\n..||..-.-.\\n..........")
        1853455
    """
    board = parse_input(input_text)
    _log.debug("Deducing traces on the board...")
    while update_board(board) > 0:
        pass
    _log.debug("Final board after deducing traces:\n%s", "\n".join("".join(row) for row in board))

    return calculate_printing_time(board)
