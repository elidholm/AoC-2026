import logging
import re
from abc import ABC, abstractmethod
from collections.abc import Iterator, Sequence
from itertools import product

_log = logging.getLogger(__name__)


class Instruction(ABC):
    @abstractmethod
    def apply(self, current: int) -> int:
        pass


class AppendInstruction(Instruction):
    """Represents an append instruction.

    Attributes:
        value: The value of the instruction as an integer
    """

    def __init__(self, value: int):
        self.value = value

    def apply(self, current: int) -> int:
        """Append the instruction's value to the current value.

        Args:
            current: The current value as an integer.

        Returns:
            The new value after appending the instruction's value.

        Examples:
            >>> AppendInstruction(3).apply(0)
            3
            >>> AppendInstruction(3).apply(3)
            33
        """
        return current * 10 + self.value

    def __repr__(self) -> str:
        return f"AppendInstruction({self.value})"


class MultiplyInstruction(Instruction):
    """Represents a multiply instruction.

    Attributes:
        value: The value of the instruction as an integer
    """

    def __init__(self, value: int):
        self.value = value

    def apply(self, current: int) -> int:
        """Multiply the current value by the instruction's value.

        Args:
            current: The current value as an integer.

        Returns:
            The new value after multiplying by the instruction's value.

        Examples:
            >>> MultiplyInstruction(11).apply(0)
            0
            >>> MultiplyInstruction(11).apply(123)
            1353
        """
        return current * self.value

    def __repr__(self) -> str:
        return f"MultiplyInstruction({self.value})"


class DivideInstruction(Instruction):
    """Represents a divide instruction.

    Attributes:
        value: The value of the instruction as an integer
    """

    def __init__(self, value: int):
        if value == 0:
            raise ValueError("Divide instruction cannot have a value of 0.")
        self.value = value

    def apply(self, current: int) -> int:
        """Divide the current value by the instruction's value.

        Args:
            current: The current value as an integer.

        Returns:
            The new value after dividing by the instruction's value.

        Examples:
            >>> DivideInstruction(7).apply(118)
            16
            >>> DivideInstruction(7).apply(16)
            2
        """
        return current // self.value

    def __repr__(self) -> str:
        return f"DivideInstruction({self.value})"


class ReplaceInstruction(Instruction):
    """Represents a replace instruction.

    Attributes:
        from_value: The value to be replaced as an integer
        to_value: The value to replace with as an integer
    """

    def __init__(self, from_value: int, to_value: int):
        self.from_value = from_value
        self.to_value = to_value

    def apply(self, current: int) -> int:
        """Replace occurrences of from_value in the current value with to_value.

        Args:
            current: The current value as an integer.

        Returns:
            The new value after replacing from_value with to_value.

        Examples:
            >>> ReplaceInstruction(1, 8).apply(101)
            808
            >>> ReplaceInstruction(0, 8).apply(0)
            8
        """
        return int(str(current).replace(str(self.from_value), str(self.to_value)))

    def __repr__(self) -> str:
        return f"ReplaceInstruction({self.from_value} -> {self.to_value})"


class OctalInstruction(Instruction):
    """Represents an octal instruction."""

    def apply(self, current: int) -> int:
        """Convert the current value to its octal representation.

        Args:
            current: The current value as an integer.

        Returns:
            The octal representation of the current value as an integer.

        Examples:
            >>> OctalInstruction().apply(123)
            173
            >>> OctalInstruction().apply(173)
            255
        """
        return int(format(current, "o"))

    def __repr__(self) -> str:
        return "OctalInstruction()"


class BackspaceInstruction(Instruction):
    """Represents a backspace instruction."""

    def apply(self, current: int) -> int:
        """Remove the last digit from the current value.

        Args:
            current: The current value as an integer.

        Returns:
            The new value after removing the last digit.

        Examples:
            >>> BackspaceInstruction().apply(26)
            2
            >>> BackspaceInstruction().apply(2)
            0
            >>> BackspaceInstruction().apply(0)
            0
        """
        return current // 10

    def __repr__(self) -> str:
        return "BackspaceInstruction()"


class InstructionSet:
    """Represents a set of instructions to be applied in sequence."""

    def __init__(self, instructions: Sequence[Instruction]):
        self.instructions = instructions

    def apply(self, initial_value: int = 0) -> int:
        """Apply the set of instructions to an initial value.

        Args:
            initial_value: The initial value to start with (default is 0).

        Returns:
            The final value after applying all instructions.

        Examples:
            >>> instr_set = InstructionSet([AppendInstruction(1), MultiplyInstruction(2)])
            >>> instr_set.apply(0)
            2
            >>> instr_set.apply(3)
            62
        """
        current_value = initial_value
        for instruction in self.instructions:
            current_value = instruction.apply(current_value)
        return current_value

    def __repr__(self) -> str:
        return f"InstructionSet({self.instructions})"


def str_to_instruction(instr_str: str) -> Instruction:
    """Convert a string representation of an instruction to an Instruction object.

    Args:
        instr_str: The string representation of the instruction.

    Returns:
        An instance of a subclass of Instruction corresponding to the input string.

    Raises:
        ValueError: If the instruction string is invalid or unrecognized.

    Examples:
        >>> str_to_instruction("*9")
        MultiplyInstruction(9)
        >>> str_to_instruction("/2")
        DivideInstruction(2)
        >>> str_to_instruction("1->9")
        ReplaceInstruction(1 -> 9)
        >>> str_to_instruction("oct")
        OctalInstruction()
        >>> str_to_instruction("bksp")
        BackspaceInstruction()
        >>> str_to_instruction("3")
        AppendInstruction(3)
        >>> str_to_instruction("invalid")
        Traceback (most recent call last):
            ...
        ValueError: Invalid instruction string: invalid
    """
    if match := re.match(r"^\*(\d+)$", instr_str):
        return MultiplyInstruction(int(match.group(1)))

    elif match := re.match(r"^/(\d+)$", instr_str):
        return DivideInstruction(int(match.group(1)))

    elif match := re.match(r"^(\d+)->(\d+)$", instr_str):
        return ReplaceInstruction(int(match.group(1)), int(match.group(2)))

    elif instr_str == "oct":
        return OctalInstruction()

    elif instr_str == "bksp":
        return BackspaceInstruction()

    elif match := re.match(r"^\d+$", instr_str):
        return AppendInstruction(int(instr_str))

    else:
        raise ValueError(f"Invalid instruction string: {instr_str}")


def parse_input(input_text: str) -> list[Instruction]:
    """Parse the input text into a list of instructions.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        A list of instructions as strings.
    """
    return [str_to_instruction(instr.lstrip("[").rstrip("]")) for instr in input_text.split() if instr.strip()]


def combine_instructions(instructions: list[Instruction], n_min: int = 1, n_max: int = 3) -> Iterator[InstructionSet]:
    """Combine a list of instructions into a list of InstructionSet objects.

    Args:
        instructions: A list of available Instruction objects.

    Yields:
        InstructionSet objects representing all possible combinations of the input instructions.
    """
    for r in range(n_min, n_max + 1):
        yield from (InstructionSet(list(combo)) for combo in product(instructions, repeat=r))


def solve(input_text: str) -> int | str:
    """Solve day-05 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("[9] [*9] [/2] [1->9] [oct] [bksp]")
        4268
    """
    instructions = parse_input(input_text.strip())
    _log.debug("Parsed instructions: %s", instructions)

    possible_values = set()
    for instruction_set in combine_instructions(instructions):
        final_value = instruction_set.apply()
        possible_values.add(final_value)

    return sum(possible_values)
