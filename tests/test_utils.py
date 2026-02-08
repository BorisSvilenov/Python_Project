import sys
import unittest
from io import StringIO
from src.utils import BrainfuckUtils
from src.utils import clean
from src.exceptions import (
    MemoryOverflowError,
    MemoryUnderflowError,
    MemoryOutOfBoundsError,
    UnmatchedBracketError,
    InputError
)

class TestBrainfuckUtils(unittest.TestCase):
    """Unit tests for BrainfuckUtils class."""

    def setUp(self) -> None:
        """Create a BrainfuckUtils instance before each test."""

        self.utils = BrainfuckUtils()

    def test_clean_valid_chars(self) -> None:
        """Test that clean removes non-Brainfuck characters."""

        self.assertEqual(clean("++--.,<>[]ABC"), "++--.,<>[]")

    def test_clean_empty(self) -> None:
        """Test that clean returns empty string for empty input."""

        self.assertEqual(clean(""), "")

    def test_match_brackets_valid(self) -> None:
        """Test correct matching of opening and closing brackets."""

        self.assertEqual(self.utils.match_brackets("[]"), {0: 1, 1: 0})
        self.assertEqual(self.utils.match_brackets("[[[]]]"), {0: 5, 5: 0, 1: 4, 4: 1, 2: 3, 3: 2})
        self.assertEqual(self.utils.match_brackets("++[->+<]"), {2: 7, 7: 2})

    def test_match_brackets_unmatched_closing(self) -> None:
        """Test that unmatched closing bracket raises UnmatchedBracketError."""

        with self.assertRaises(UnmatchedBracketError):
            self.utils.match_brackets("][")

    def test_match_brackets_unmatched_opening(self) -> None:
        """Test that unmatched opening bracket raises UnmatchedBracketError."""

        with self.assertRaises(UnmatchedBracketError):
            self.utils.match_brackets("[[]")

    def test_state_memory_overflow(self) -> None:
        """Test MemoryOverflowError is raised when wrap_around=False."""

        utils = BrainfuckUtils(wrap_around=False)
        with self.assertRaises(MemoryOverflowError):
            utils.execute_command("+", [255], 0, 0, {})

    def test_state_memory_underflow(self) -> None:
        """Test MemoryUnderflowError is raised when wrap_around=False."""

        utils = BrainfuckUtils(wrap_around=False)
        with self.assertRaises(MemoryUnderflowError):
            utils.execute_command("-", [0], 0, 0, {})

    def test_state_out_of_bounds_left(self) -> None:
        """Test MemoryOutOfBoundsError is raised when pointer moves left at 0."""

        with self.assertRaises(MemoryOutOfBoundsError):
            self.utils.execute_command("<", [0], 0, 0, {})

    def test_move_pointer_right_extend_memory(self) -> None:
        """Test moving pointer right appends a new memory cell."""

        cells, cellptr, ptr = self.utils.execute_command(">", [0], 0, 0, {})
        self.assertEqual(len(cells), 2)
        self.assertEqual(cellptr, 1)
        self.assertEqual(cells[1], 0)

    def test_state_input_error(self) -> None:
        """Test InputError is raised when reading multiple characters."""

        self.utils = BrainfuckUtils()
        sys.stdin = StringIO('AB')
        with self.assertRaises(InputError):
            self.utils.execute_command(",", [0], 0, 0, {})

    def test_wrap_around_increment(self) -> None:
        """Test wrap-around behavior increments cell from max to 0."""

        utils = BrainfuckUtils(cell_size=255, wrap_around=True)
        cells, _, _ = utils.execute_command("+", [255], 0, 0, {})
        self.assertEqual(cells[0], 0)

    def test_wrap_around_decrement(self) -> None:
        """Test wrap-around behavior decrements cell from 0 to max."""

        utils = BrainfuckUtils(cell_size=255, wrap_around=True)
        cells, _, _ = utils.execute_command("-", [0], 0, 0, {})
        self.assertEqual(cells[0], 255)

    def test_loop_start_nonzero(self) -> None:
        """Test '[' does not skip loop if cell is nonzero."""

        utils = BrainfuckUtils()
        brackets = {0: 5, 5: 0}
        _, _, ptr = utils.execute_command("[", [1], 0, 0, brackets)
        self.assertEqual(ptr, 0)

    def test_loop_end_zero(self) -> None:
        """Test ']' does not jump back if cell is zero."""

        utils = BrainfuckUtils()
        brackets = {0: 5, 5: 0}
        _, _, ptr = utils.execute_command("]", [0], 0, 5, brackets)
        self.assertEqual(ptr, 5)

    def test_move_pointer_left_valid(self) -> None:
        """Test moving pointer left within bounds."""

        utils = BrainfuckUtils()
        cells, cellptr, _ = utils.execute_command("<", [0, 1], 1, 0, {})
        self.assertEqual(cellptr, 0)

    def test_output_dot(self) -> None:
        """Test that '.' outputs the correct ASCII character."""

        utils = BrainfuckUtils()
        old_stdout = sys.stdout
        sys.stdout = StringIO()

        utils.execute_command(".", [65], 0, 0, {})

        output = sys.stdout.getvalue()
        sys.stdout = old_stdout

        self.assertEqual(output, "A")

    def test_loop_start_nonzero_cell(self) -> None:
        """Test '[' jumps correctly when cell is nonzero."""

        utils = BrainfuckUtils()
        brackets = {0: 2, 2: 0}
        _, _, ptr = utils.execute_command("[", [1], 0, 0, brackets)
        self.assertEqual(ptr, 0)

    def test_loop_end_zero_cell(self) -> None:
        """Test ']' jumps correctly when cell is zero."""

        utils = BrainfuckUtils()
        brackets = {0: 2, 2: 0}
        _, _, ptr = utils.execute_command("]", [0], 0, 2, brackets)
        self.assertEqual(ptr, 2)

    def test_input_keyboard_interrupt(self) -> None:
        """Test that KeyboardInterrupt while reading input raises InputError."""

        utils = BrainfuckUtils()

        def interrupt(_: int = 1) -> str:
            raise KeyboardInterrupt

        original_read = sys.stdin.read
        sys.stdin.read = interrupt  # type: ignore

        try:
            with self.assertRaises(InputError):
                utils.execute_command(",", [0], 0, 0, {})
        finally:
            sys.stdin.read = original_read


    if __name__ == "__main__":
        unittest.main()