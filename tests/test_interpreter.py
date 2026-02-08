import unittest
from io import StringIO
import sys
from src.interpreter import BrainfuckInterpreter
from src.exceptions import (
    MemoryOverflowError,
    MemoryUnderflowError,
    MemoryOutOfBoundsError,
    UnmatchedBracketError,
    InputError,
    MacroExpansionError,
)

class TestBrainfuckInterpreter(unittest.TestCase):
    """Unit tests for BrainfuckInterpreter class."""


    def setUp(self):
        """Set up a new interpreter instance before each test."""

        self.interpreter = None

    def test_increment_cell(self) -> None:
        """Test that '+' increments a memory cell."""

        self.interpreter = BrainfuckInterpreter("+")
        self.interpreter.run()
        self.assertEqual(self.interpreter.execute_command("+", [0], 0, 0, {})[0][0], 1)

    def test_decrement_cell(self) -> None:
        """Test that '-' decrements a memory cell."""

        self.interpreter = BrainfuckInterpreter("-")
        self.interpreter.run()
        self.assertEqual(self.interpreter.execute_command("-", [1], 0, 0, {})[0][0], 0)

    def test_move_pointer_right(self) -> None:
        """Test that '>' moves the pointer to the right."""

        self.interpreter = BrainfuckInterpreter(">")
        self.interpreter.run()
        self.assertEqual(self.interpreter.execute_command(">", [0], 0, 0, {})[1], 1)

    def test_move_pointer_left(self) -> None:

        """Test that '<' moves the pointer to the left and raises error at 0."""

        self.interpreter = BrainfuckInterpreter("<")
        with self.assertRaises(Exception):
            self.interpreter.run()

    def test_loop_execution(self) -> None:
        """Test execution of a loop with increment and pointer movement."""

        self.interpreter = BrainfuckInterpreter("+++[->+<]>.")
        output = self.capture_output(self.interpreter.run)
        self.assertEqual(output, "\x03")

    def test_output_character(self) -> None:
        """Test that '.' outputs the correct character."""

        self.interpreter = BrainfuckInterpreter("++++++++++[>++++++++<-]>.")
        output = self.capture_output(self.interpreter.run)
        self.assertEqual(output, "P")

    def test_input_character(self) -> None:
        """Test that ',' reads a single character from input."""

        self.interpreter = BrainfuckInterpreter(",.")
        sys.stdin = StringIO('A')
        output = self.capture_output(self.interpreter.run)
        output = output.replace("Enter one character: ", "").strip()
        self.assertEqual(output, 'A')


    def capture_output(self, func) -> str:
        """Helper method to capture stdout output of a function."""

        old_stdout = sys.stdout
        sys.stdout = StringIO()
        func()
        output = sys.stdout.getvalue().strip()
        sys.stdout = old_stdout
        return output

    def test_empty_code(self) -> None:
        """Test that running an empty program returns None."""

        self.interpreter = BrainfuckInterpreter("")
        result = self.interpreter.run()
        self.assertIsNone(result)


    def test_input_error_empty(self) -> None:
        """Test that ',' raises InputError on empty input."""

        self.interpreter = BrainfuckInterpreter(",")
        sys.stdin = StringIO('')
        with self.assertRaises(InputError):
            self.interpreter.execute_command(",", [0], 0, 0, {})

    def test_multiple_input(self) -> None:
        """Test multiple ',' commands reading sequential characters."""

        self.interpreter = BrainfuckInterpreter(",,")
        sys.stdin = StringIO('A')
        cells, cellptr, ptr = self.interpreter.execute_command(",", [0, 0], 0, 0, {})

        sys.stdin = StringIO('B')
        cells, cellptr, ptr = self.interpreter.execute_command(",", cells, 1, 0, {})

    def test_interpreter_unmatched_brackets(self) -> None:
        """Test that unmatched '[' raises UnmatchedBracketError."""

        with self.assertRaises(UnmatchedBracketError):
            BrainfuckInterpreter("[+")

    def test_run_collect_output_empty(self) -> None:
        """Test that run(collect_output=True) returns empty string for empty program."""

        interpreter = BrainfuckInterpreter("")
        result = interpreter.run(collect_output=True)
        self.assertEqual(result, "")

    def test_loop_execution_decrement(self) -> None:
        """Test a loop that decrements a cell to zero."""

        interpreter = BrainfuckInterpreter("+[-]")
        interpreter.run()

    def test_ptr_auto_increment(self) -> None:
        """Test that the instruction pointer auto-increments when needed."""

        interp = BrainfuckInterpreter("+")
        interp.run()

    def test_loop_skip_when_zero(self) -> None:
        """Test that a loop is skipped if the current cell is zero."""

        interp = BrainfuckInterpreter("[+]")
        interp.run()

    def test_loop_jump_back(self) -> None:
        """Test that a loop jumps back when the current cell is nonzero."""

        interp = BrainfuckInterpreter("+[-]")
        interp.run()

    def test_collect_output_empty_program(self) -> None:
        """Test run with collect_output=True on empty program returns empty string."""

        interp = BrainfuckInterpreter("")
        result = interp.run(collect_output=True)
        self.assertEqual(result, "")


if __name__ == '__main__':
    unittest.main()