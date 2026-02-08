import argparse
import sys
from src.interpreter import BrainfuckInterpreter
from src.macros_parser import preprocess_macros
from src.utils import clean

def parse_args() :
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

def main():
    args = parse_args()

    CELL_SIZE = (2 ** args.cell_size) - 1
    WRAP_CELLS = not args.no_wrap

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
    except Exception as e:
        print(f"Macro error: {e}", file=sys.stderr)
        sys.exit(1)

    code = clean(code)
    try:
        interp = BrainfuckInterpreter(code,CELL_SIZE,WRAP_CELLS)
        interp.run()
    except Exception as e:
        print(f"Runtime error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
