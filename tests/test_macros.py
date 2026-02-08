import unittest
from src.exceptions import MacroExpansionError
from src.macros_parser import preprocess_macros


class TestMacroPreprocessor(unittest.TestCase):
    def remove_new_lines(self, code: str) -> str:
        return "".join(code.split())

    def test_single_line_macro(self):
        code = """
               #define INC +
               INC INC INC
               """

        result = preprocess_macros(code)
        self.assertEqual(self.remove_new_lines(result), "+++")

    def test_incorrect_macro(self):
        code = """
               #define INC +
               INC INC INC inc inc inc
               """

        result = preprocess_macros(code)
        self.assertNotEqual(self.remove_new_lines(result), "+++")

    def test_multi_line_macro(self):
        code = """
               #define CLR
               
               [-]

               CLR
               """

        result = preprocess_macros(code)
        self.assertEqual(self.remove_new_lines(result), "[-]")

    def test_macro_used_multiple_times(self):
        code = """
               #define PLUS +++
                PLUS
                PLUS PLUS
                PLUS PLUS PLUS
                PLUS PLUS 
                PLUS
                """

        result = preprocess_macros(code)
        self.assertEqual(self.remove_new_lines(result), "+++" * 9)

    def test_recursive_macro_expansion(self):
        code = """
               #define A +
               #define B A A
               #define C B B

               C
               """

        result = preprocess_macros(code)
        self.assertEqual(self.remove_new_lines(result), "++++")

    def test_macro_inside_macro_body(self):
        code = """
               #define INC +
               #define DOUBLE INC INC

               DOUBLE
               """

        result = preprocess_macros(code)
        self.assertEqual(self.remove_new_lines(result), "++")

    def test_no_macro_changes_code(self):
        code = "++>++.<."
        result = preprocess_macros(code)
        self.assertEqual(self.remove_new_lines(result), code)

    def test_undefined_macro(self):
        code = "FOO"
        result = preprocess_macros(code)
        self.assertEqual(self.remove_new_lines(result), "FOO")

    def test_infinite_macro_expansion_direct(self):
        code = """
               #define A A
               A
               """

        with self.assertRaises(MacroExpansionError):
            preprocess_macros(code)

    def test_infinite_macro_expansion_indirect(self):
        code = """
               #define A B
               #define B C
               #define C A

               A
               """

        with self.assertRaises(MacroExpansionError):
            preprocess_macros(code)

    def test_macro_expansion(self):
        code = """
               #define A +
               #define B A A A A A
               #define C B B B B B B

               C
               """
        result = preprocess_macros(code)
        self.assertEqual(self.remove_new_lines(result), "+" * 30)


if __name__ == "__main__":
    unittest.main()
