import unittest
from src.exceptions import MacroExpansionError
from src.macros_parser import preprocess_macros


def remove_new_lines(code: str) -> str:
    return "".join(code.split())


class TestMacroPreprocessor(unittest.TestCase):
    """Unit tests for Brainfuck macro preprocessor."""

    def test_single_line_macro(self) -> None:
        """Test expansion of a single-line macro."""

        code = """
               #define INC +
               INC INC INC
               """

        result = preprocess_macros(code)
        self.assertEqual(remove_new_lines(result), "+++")

    def test_incorrect_macro(self) -> None:
        """Test that extra non-macro code is not replaced."""

        code = """
               #define INC +
               INC INC INC inc inc inc
               """

        result = preprocess_macros(code)
        self.assertNotEqual(remove_new_lines(result), "+++")

    def test_multi_line_macro(self) -> None:
        """Test expansion of a multi-line macro."""

        code = """
               #define CLR
               
               [-]

               CLR
               """

        result = preprocess_macros(code)
        self.assertEqual(remove_new_lines(result), "[-]")

    def test_macro_used_multiple_times(self) -> None:
        """Test repeated macro usage across program."""

        code = """
               #define PLUS +++
                PLUS
                PLUS PLUS
                PLUS PLUS PLUS
                PLUS PLUS 
                PLUS
                """

        result = preprocess_macros(code)
        self.assertEqual(remove_new_lines(result), "+++" * 9)

    def test_recursive_macro_expansion(self) -> None:
        """Test nested macros expanding recursively."""

        code = """
               #define A +
               #define B A A
               #define C B B

               C
               """

        result = preprocess_macros(code)
        self.assertEqual(remove_new_lines(result), "++++")

    def test_macro_inside_macro_body(self) -> None:
        """Test macro body containing another macro."""

        code = """
               #define INC +
               #define DOUBLE INC INC

               DOUBLE
               """

        result = preprocess_macros(code)
        self.assertEqual(remove_new_lines(result), "++")

    def test_no_macro_changes_code(self) -> None:
        """Test that code without macros remains unchanged."""

        code = "++>++.<."
        result = preprocess_macros(code)
        self.assertEqual(remove_new_lines(result), code)

    def test_undefined_macro(self) -> None:
        """Test that undefined macro remains as-is in code."""

        code = "FOO"
        result = preprocess_macros(code)
        self.assertEqual(remove_new_lines(result), "FOO")

    def test_infinite_macro_expansion_direct(self) -> None:
        """Test that a macro referencing itself raises MacroExpansionError."""

        code = """
               #define A A
               A
               """

        with self.assertRaises(MacroExpansionError):
            preprocess_macros(code)

    def test_infinite_macro_expansion_indirect(self) -> None:
        """Test that indirect recursive macros raise MacroExpansionError."""

        code = """
               #define A B
               #define B C
               #define C A

               A
               """

        with self.assertRaises(MacroExpansionError):
            preprocess_macros(code)

    def test_macro_expansion(self) -> None:
        """Test complex macro expansion chain produces correct code."""

        code = """
               #define A +
               #define B A A A A A
               #define C B B B B B B

               C
               """
        result = preprocess_macros(code)
        self.assertEqual(remove_new_lines(result), "+" * 30)

    def test_inline_macro_with_code(self) -> None:
        """Test macro defined inline with code after it."""

        code = """
        #define INC +
        INC>INC
        """
        result = preprocess_macros(code)
        self.assertEqual("".join(result.split()), "+>+")

    def test_unused_macro(self) -> None:
        """Test macro defined but not used does not affect code."""

        code = """
         #define A +
         ><
         """
        result = preprocess_macros(code)
        self.assertEqual("".join(result.split()), "><")

    def test_invalid_macro_definition(self) -> None:
        """Test that invalid macro definition raises ValueError."""

        code = "#define\n+"
        with self.assertRaises(ValueError):
            preprocess_macros(code)


if __name__ == "__main__":
    unittest.main()
