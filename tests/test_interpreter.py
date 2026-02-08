import unittest
from io import StringIO
import sys
from src.interpreter import BrainfuckInterpreter
from src.exceptions import InputError

class TestBrainfuckInterpreter(unittest.TestCase):

    def setUp(self):
        self.interpreter = None

    def test_increment_cell(self):
        self.interpreter = BrainfuckInterpreter("+")
        self.interpreter.run()
        self.assertEqual(self.interpreter.execute_command("+", [0], 0, 0, {})[0][0], 1)

    def test_decrement_cell(self):
        self.interpreter = BrainfuckInterpreter("-")
        self.interpreter.run()
        self.assertEqual(self.interpreter.execute_command("-", [1], 0, 0, {})[0][0], 0)

    def test_move_pointer_right(self):
        self.interpreter = BrainfuckInterpreter(">")
        self.interpreter.run()
        self.assertEqual(self.interpreter.execute_command(">", [0], 0, 0, {})[1], 1)

    def test_move_pointer_left(self):
        self.interpreter = BrainfuckInterpreter("<")
        with self.assertRaises(Exception):
            self.interpreter.run()

    def test_loop_execution(self):
        self.interpreter = BrainfuckInterpreter("+++[->+<]>.")
        output = self.capture_output(self.interpreter.run)
        self.assertEqual(output, "\x03")

    def test_output_character(self):
        self.interpreter = BrainfuckInterpreter("++++++++++[>++++++++<-]>.")
        output = self.capture_output(self.interpreter.run)
        self.assertEqual(output, "P")

    def test_input_character(self):
        self.interpreter = BrainfuckInterpreter(",.")
        sys.stdin = StringIO('A')
        output = self.capture_output(self.interpreter.run)
        output = output.replace("Enter one character: ", "").strip()
        self.assertEqual(output, 'A')


    def capture_output(self, func):
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        func()
        output = sys.stdout.getvalue().strip()
        sys.stdout = old_stdout
        return output

    def test_empty_code(self):
        self.interpreter = BrainfuckInterpreter("")
        result = self.interpreter.run()
        self.assertIsNone(result)


    def test_input_error_empty(self):
        self.interpreter = BrainfuckInterpreter(",")
        sys.stdin = StringIO('')  # EOF
        with self.assertRaises(InputError):
            self.interpreter.execute_command(",", [0], 0, 0, {})

    def test_multiple_input(self):
        self.interpreter = BrainfuckInterpreter(",,")
        sys.stdin = StringIO('A')
        cells, cellptr, ptr = self.interpreter.execute_command(",", [0, 0], 0, 0, {})

        sys.stdin = StringIO('B')
        cells, cellptr, ptr = self.interpreter.execute_command(",", cells, 1, 0, {})

if __name__ == '__main__':
    unittest.main()