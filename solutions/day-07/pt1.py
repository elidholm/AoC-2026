import re

PINPOINT_PATTERN = re.compile(r"^at\s+(-?\d+),(-?\d+)$")
RELATIVE_PATTERN = re.compile(r"^([+-]?\d+),([+-]?\d+)\s+from\s+(\w+)$")
BETWEEN_PATTERN = re.compile(r"^between\s+(\w+)\s+and\s+(\w+)$")


def parse_input(input_text: str) -> dict[str, str]:
    """Parse the input text into a dictionary of instructions.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        A dictionary where the keys are instruction identifiers and the values are
        instruction strings.

    Examples:
        >>> parse_input("A is at 10606,13707\\nB is +17,-161 from A\\nC is -91,+60 from D\\nD is between E and B\\nE is at 10379,13888")
        {'A': 'at 10606,13707', 'B': '+17,-161 from A', 'C': '-91,+60 from D', 'D': 'between E and B', 'E': 'at 10379,13888'}
    """
    instructions: dict[str, str] = {}
    for line in input_text.strip().splitlines():
        if not line.strip():
            continue
        parts = line.split(" is ")
        if len(parts) != 2:
            raise ValueError(f"Invalid instruction format: {line}")
        identifier = parts[0].strip()
        instruction_str = parts[1].strip()
        instructions[identifier] = instruction_str

    return instructions


def resolve_instruction(instr: str, instructions: dict[str, str]) -> str:
    """Resolve an instruction to its coordinates.

    Args:
        instr: The instruction identifier to resolve.
        instructions: A dictionary of instructions.

    Returns:
        A string representing the coordinates in the format "x,y".

    Raises:
        ValueError: If the instruction cannot be resolved to coordinates.

    Examples:
        >>> instructions = {
        ...     "A": "at 10606,13707",
        ...     "B": "+17,-161 from A",
        ...     "C": "-91,+60 from D",
        ...     "D": "between E and B",
        ...     "E": "at 10379,13888",
        ...     "F": "invalid instruction"
        ... }
        >>> resolve_instruction("A", instructions)
        '10606,13707'
        >>> resolve_instruction("B", instructions)
        '10623,13546'
        >>> resolve_instruction("D", instructions)
        '10501,13717'
        >>> resolve_instruction("E", instructions)
        '10379,13888'
        >>> resolve_instruction("F", instructions)
        Traceback (most recent call last):
            ...
        ValueError: Instruction for F does not resolve to coordinates: invalid instruction
    """
    directions = instructions.get(instr)
    if directions is None:
        raise ValueError(f"No instruction found for {instr}")

    resolved_coords = None
    if match := PINPOINT_PATTERN.match(directions):
        x, y = match.groups()
        resolved_coords = f"{x},{y}"

    if match := RELATIVE_PATTERN.match(directions):
        dx, dy, ref_instr = match.groups()
        ref_coords = resolve_instruction(ref_instr, instructions)
        ref_x, ref_y = map(int, ref_coords.split(","))
        new_x = ref_x + int(dx)
        new_y = ref_y + int(dy)
        resolved_coords = f"{new_x},{new_y}"

    if match := BETWEEN_PATTERN.match(directions):
        instr1, instr2 = match.groups()
        coords1 = resolve_instruction(instr1, instructions)
        coords2 = resolve_instruction(instr2, instructions)
        x1, y1 = map(int, coords1.split(","))
        x2, y2 = map(int, coords2.split(","))
        mid_x = (x1 + x2) // 2
        mid_y = (y1 + y2) // 2
        resolved_coords = f"{mid_x},{mid_y}"

    if not resolved_coords:
        raise ValueError(f"Instruction for {instr} does not resolve to coordinates: {directions}")

    instructions[instr] = f"at {resolved_coords}"  # Cache the resolved coordinates for future reference
    return resolved_coords


def solve(input_text: str) -> int | str:
    """Solve day-07 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.
        ValueError: If the input does not contain a valid instruction for SHOVEL.

    Examples:
        >>> solve("A is at 10606,13707\\nB is +17,-161 from A\\nC is -91,+60 from D\\nE is at 10379,13888\\nG is +0,-0 from H\\nSHOVEL is between F and C\\nF is at 9960,13817\\nD is between E and B")
        '10185,13797'
    """
    instructions = parse_input(input_text)

    target = instructions.get("SHOVEL")
    if target is None:
        raise ValueError("No instruction for SHOVEL found in the input.")
    return resolve_instruction("SHOVEL", instructions)
