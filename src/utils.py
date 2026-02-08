"""Utility functions and core execution logic for Brainfuck interpreter."""

import sys
from typing import Dict, List, Tuple

from src.exceptions import (
    MemoryOverflowError,
    MemoryUnderflowError,
    MemoryOutOfBoundsError,
    UnmatchedBracketError,
    InputError,
)


def clean(code: str) -> str:
    """Remove all non-Brainfuck characters from source code."""

    return "".join(filter(lambda x: x in {",", ".", "+", "-", "[", "]", ">", "<"}, code))


class BrainfuckUtils:
    """Provides helper methods to execute Brainfuck commands safely."""

    def __init__(self, cell_size: int = 255, wrap_around: bool = True) -> None:
        """Initialize memory cell size and wrap-around behavior."""

        self.cell_size = cell_size
        self.wrap_around = wrap_around

    def match_brackets(self, program: str) -> Dict[int, int]:
        """Match opening and closing brackets and return their positions."""

        stack: List[int] = []
        brackets: Dict[int, int] = {}

        for i, cmd in enumerate(program):
            if cmd == '[':
                stack.append(i)
            elif cmd == ']':
                if not stack:
                    raise UnmatchedBracketError(i, ']')
                open_pos = stack.pop()
                brackets[open_pos] = i
                brackets[i] = open_pos

        if stack:
            raise UnmatchedBracketError(stack[-1], '[')

        return brackets

    def execute_command(
        self,
        cmd: str,
        cells: List[int],
        cellptr: int,
        ptr: int,
        brackets: Dict[int, int]
    ) -> Tuple[List[int], int, int]:

        """Execute a single Brainfuck command and return updated state."""

        if cmd == '+':
            if self.wrap_around:
                cells[cellptr] = (cells[cellptr] + 1) % (self.cell_size + 1)
            elif cells[cellptr] >= self.cell_size:
                raise MemoryOverflowError(cellptr, cells[cellptr] + 1)
            else:
                cells[cellptr] += 1

        elif cmd == '-':
            if self.wrap_around:
                cells[cellptr] = (cells[cellptr] - 1) % (self.cell_size + 1)
            elif cells[cellptr] <= 0:
                raise MemoryUnderflowError(cellptr, cells[cellptr] - 1)
            else:
                cells[cellptr] -= 1

        elif cmd == '>':
            cellptr += 1
            if cellptr == len(cells):
                cells.append(0)

        elif cmd == '<':
            if cellptr == 0:
                raise MemoryOutOfBoundsError(-1, len(cells))
            cellptr -= 1

        elif cmd == '.':
            sys.stdout.write(chr(cells[cellptr]))
            sys.stdout.flush()

        elif cmd == ',':
            try:
                char = sys.stdin.read(1)
                rest = sys.stdin.read()

                if not char or rest:
                    raise InputError(char + rest)
                cells[cellptr] = ord(char)
            except KeyboardInterrupt:
                raise InputError("KeyboardInterrupt")

        elif cmd == '[':
            if cells[cellptr] == 0:
                ptr = brackets[ptr]

        elif cmd == ']':
            if cells[cellptr] != 0:
                ptr = brackets[ptr]

        return cells, cellptr, ptr
