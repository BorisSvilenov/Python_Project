"""Interpreter class for executing Brainfuck programs."""
from typing import Optional
from src.utils import BrainfuckUtils
from src.utils import clean
from typing import List
class BrainfuckInterpreter(BrainfuckUtils):
    """Interpreter that runs a Brainfuck program with optional cell wrapping."""

    def __init__(self, program: str, cell_size: int = 255, wrap_around: bool = True) -> None:
        """Initialize the interpreter with a program and memory settings."""

        super().__init__(cell_size, wrap_around)
        self.program = clean(program)
        self.brackets = self.match_brackets(self.program)

    def run(self, collect_output: bool = False) -> None:
        """Execute the Brainfuck program and optionally collect output."""

        if not self.program:
            return "" if collect_output else None

        cells: List[int] = [0]
        cellptr: int = 0
        ptr: int = 0

        while ptr < len(self.program):
            cmd = self.program[ptr]
            old_ptr = ptr

            cells, cellptr, ptr = self.execute_command(
                cmd, cells, cellptr, ptr, self.brackets
            )


            if ptr == old_ptr:
                ptr += 1

        return None
