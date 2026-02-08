"""Main entry point for the Brainfuck interpreter CLI."""

import argparse
import sys
from tkinter import BooleanVar

from src.interpreter import BrainfuckInterpreter
from src.macros_parser import preprocess_macros
from src.utils import clean
from src.exceptions import MacroExpansionError, BrainfuckError

def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the Brainfuck interpreter."""

    parser = argparse.ArgumentParser(description="Interpret a Brainfuck program")

    parser.add_argument(
        "file", default = None, nargs = "?",
        help="Path to Brainfuck file"
    )
    parser.add_argument(
        "--cell-size",
        type=int,
        choices=[8, 16, 32, 64],
        default=8,
        help="Cell size in bits (default = 8-bit)"
    )

    parser.add_argument(
        "--no-wrap", action="store_true",default = False,
        help = "Do not wrap cells around the program"
    )
    return parser.parse_args()

def main() -> None:
    """Run the Brainfuck interpreter with command-line or stdin input."""

    args: argparse.Namespace = parse_args()

    cell_size: int = (2 ** args.cell_size) - 1
    wrap_cells: bool = not args.no_wrap

    if args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                code = f.read()
        except FileNotFoundError:
            print(f"File not found: {args.file}", file=sys.stderr)
            sys.exit(1)
    else:
        print("Enter Brainfuck code:")
        code = sys.stdin.read()

    try:
        code = preprocess_macros(code)
    except (MacroExpansionError, ValueError) as e:
        print(f"Macro error: {e}", file=sys.stderr)
        sys.exit(1)

    code = clean(code)
    try:
        interp = BrainfuckInterpreter(code,cell_size,wrap_cells)
        interp.run()
    except BrainfuckError as e:
        print(f"Runtime error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
