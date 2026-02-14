# Brainfuck Interpreter

This project is a **Brainfuck interpreter written in Python**. It allows you to execute Brainfuck programs from the command line, either by entering code directly in the console or by loading it from a file.
The interpreter also supports macros, configurable cell sizes, and optional wrap-around behavior.

## Installation

To install and set up the project locally:

### 1. Clone the repository

```bash
git clone https://github.com/BorisSvilenov/Python_Project.git
```

### 2. Navigate to the project directory

```bash
cd BrainfuckInterpreter
```

### 3. Install dependencies (if any)

No external dependencies are required.
Python **3.8+** is recommended.

---

## Usage

### Run the Interpreter

Run and enter Brainfuck code manually:

```bash
python main.py
```

Run a Brainfuck file:

```bash
python main.py <path_to_file>
```

---

## Options

### Cell Size

Change the cell size (default is 8-bit):

```bash
python main.py <file> --cell-size 16
```

Allowed values:

* 8
* 16
* 32
* 64

---

### Disable Wrap-Around

By default, cells wrap on overflow/underflow.
Disable wrapping:

```bash
python main.py <file> --no-wrap
```

---

## Macro Support

The interpreter supports simple macros using `#define`.

### Example

```
#define INC +
INC INC INC
```

Macros are expanded before execution.

---

## Examples

Run a program from file:

```bash
python main.py program.bf
```

Run with custom cell size:

```bash
python main.py program.bf --cell-size 32
```

Run without wrap-around:

```bash
python main.py program.bf --no-wrap
```

---

## Supported Brainfuck Commands

```
> < + - . , [ ]
```

---

