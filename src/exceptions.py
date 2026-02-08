"""Custom exceptions for the Brainfuck interpreter."""
class BrainfuckError(Exception):
    """Base class for all Brainfuck interpreter errors."""
    pass

class MemoryOverflowError(BrainfuckError):
    """Raised when a memory cell exceeds its maximum value."""
    def __init__(self, pointer: int, value: int) -> None:
        super().__init__(f"Error: Memory overflow at cell {pointer}: attempted to set value {value}")

class MemoryUnderflowError(BrainfuckError):
    """Raised when a memory cell goes below zero."""
    def __init__(self, pointer: int, value: int) -> None:
        super().__init__(f"Error: Memory underflow at cell {pointer}: attempted to set value {value}")

class MemoryOutOfBoundsError(BrainfuckError):
    """Raised when the memory pointer moves outside allowed bounds."""
    def __init__(self, pointer: int, memory_size: int) -> None:
        super().__init__(f"Error: Memory pointer out of bounds: {pointer}. Allowed range: 0 to {memory_size - 1}.")

class UnmatchedBracketError(BrainfuckError):
    """Raised when a bracket is unmatched in the Brainfuck program."""
    def __init__(self, position: int, bracket_type: str) -> None:
        super().__init__(f"Error: Unmatched '{bracket_type}' bracket at position {position}.")

class InputError(BrainfuckError):
    """Raised when the input to the ',' command is invalid."""
    def __init__(self, input_data: str) -> None:
        super().__init__(f"Error: Invalid input data '{input_data}': Command ',' expects exactly one character.")

class MacroExpansionError(BrainfuckError):
    """Raised when macro expansion exceeds allowed iterations."""
    def __init__(self) -> None:
        super().__init__("Error: Possible infinite macro expansion detected.")
