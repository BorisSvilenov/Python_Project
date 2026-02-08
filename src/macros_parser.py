"""Preprocessor for handling Brainfuck macros."""
from typing import Dict, List
from src.exceptions import MacroExpansionError
from src.utils import clean

def preprocess_macros(code: str, max_expansions: int = 100) -> str:
    """Expand macros in the Brainfuck source code and return processed code."""

    macros: Dict[str, str] = {}
    lines = code.splitlines(keepends=True)
    output: List[str] = []

    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("#define"):
            parts = stripped.split(maxsplit=2)

            if len(parts) < 2:
                raise ValueError(f"Invalid macro definition: {line}")

            name = parts[1]
            body_lines = []

            if len(parts) == 3:
                body_lines.append(parts[2])
                macros[name] = "".join(body_lines)
                i += 1
                continue

            i += 1
            while i < len(lines):
                next_line = lines[i]
                next_stripped = next_line.strip()

                if not next_stripped or next_stripped.startswith("#define"):
                    break

                body_lines.append(clean(next_line))
                i += 1

            macros[name] = "".join(body_lines)
            continue

        output.append(line)
        i += 1

    text = "".join(output)

    for _ in range(max_expansions):
        changed = False
        for name, body in macros.items():
            if name in text:
                text = text.replace(name, body)
                changed = True
        if not changed:
            break
    else:
        raise MacroExpansionError()


    return text
