# interpreter.py
from typing import Optional
from src.utils import BrainfuckUtils
from src.utils import clean

class BrainfuckInterpreter(BrainfuckUtils):
    def __init__(self, program: str, cell_size: int = 255, wrap_around: bool = True):
        super().__init__(cell_size, wrap_around)
        self.program = clean(program)
        self.brackets = self.match_brackets(self.program)

    def run(self, collect_output: bool = False) -> Optional[str]:
        if not self.program:
            return "" if collect_output else None

        cells = [0]
        cellptr = 0
        ptr = 0

        while ptr < len(self.program):
            cmd = self.program[ptr]
            old_ptr = ptr

            cells, cellptr, ptr = self.execute_command(
                cmd, cells, cellptr, ptr, self.brackets
            )


            if ptr == old_ptr:
                ptr += 1

        return None