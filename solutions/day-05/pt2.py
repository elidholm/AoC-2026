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

    @abstractmethod
    def max_allowed_value(self) -> int:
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

    def max_allowed_value(self) -> int:
        """Return the maximum allowed value for the append instruction.

        Returns:
            The maximum allowed value as an integer.

        Examples:
            >>> AppendInstruction(3).max_allowed_value()
            999
        """
        return 999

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

    def max_allowed_value(self) -> int:
        """Return the maximum allowed value for the multiply instruction.

        Returns:
            The maximum allowed value as an integer.

        Examples:
            >>> MultiplyInstruction(2).max_allowed_value()
            4999
            >>> MultiplyInstruction(11).max_allowed_value()
            909
            >>> MultiplyInstruction(0).max_allowed_value()
            9999
        """
        if self.value == 0:
            return 9999
        return 9999 // self.value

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

    def max_allowed_value(self) -> int:
        """Return the maximum allowed value for the divide instruction.

        Returns:
            The maximum allowed value as an integer.

        Examples:
            >>> DivideInstruction(2).max_allowed_value()
            9999
            >>> DivideInstruction(7).max_allowed_value()
            9999
        """
        return 9999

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

    def max_allowed_value(self) -> int:
        """Return the maximum allowed value for the replace instruction.

        Returns:
            The maximum allowed value as an integer.

        Examples:
            >>> ReplaceInstruction(1, 8).max_allowed_value()
            9999
            >>> ReplaceInstruction(0, 8).max_allowed_value()
            9999
        """
        return 9999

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

    def max_allowed_value(self) -> int:
        """Return the maximum allowed value for the octal instruction.

        Returns:
            The maximum allowed value as an integer.

        Examples:
            >>> OctalInstruction().max_allowed_value()
            4095
        """
        return int("7777", 8)  # Maximum octal value that fits in 4 digits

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

    def max_allowed_value(self) -> int:
        """Return the maximum allowed value for the backspace instruction.

        Returns:
            The maximum allowed value as an integer.

        Examples:
            >>> BackspaceInstruction().max_allowed_value()
            9999
        """
        return 9999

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


def combine_instructions(instructions: list[Instruction], n_min: int = 1, n_max: int = 30) -> Iterator[InstructionSet]:
    """Combine a list of instructions into a list of InstructionSet objects.

    Args:
        instructions: A list of available Instruction objects.

    Yields:
        InstructionSet objects representing all possible combinations of the input instructions.
    """
    for r in range(n_min, n_max + 1):
        yield from (InstructionSet(list(combo)) for combo in product(instructions, repeat=r))


def solve(input_text: str) -> int | str:
    """Solve day-05 part 2.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("[9] [*9] [/2] [1->9] [oct] [bksp]")
        35332647
    """
    instructions = parse_input(input_text.strip())
    _log.debug("Parsed instructions: %s", instructions)

    possible_values = {0}
    while True:
        seen_values = possible_values.copy()
        for value in seen_values:
            for instruction_set in combine_instructions(instructions, n_min=1, n_max=1):
                if value > instruction_set.instructions[0].max_allowed_value():
                    continue
                final_value = instruction_set.apply(value)
                possible_values.add(final_value)

        if len(possible_values) == len(seen_values):
            _log.debug("No new values generated, search is done.")
            break

    return sum(possible_values)
