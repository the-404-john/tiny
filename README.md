<div align="center">
  <h1>tiny</h1>

  <p>This is the main source code repository for project
    <a href="https://github.com/the-404-john/tiny">tiny</a>.
  </p>
</div>

## What is tiny?
Programming in low level languages like C is quite challenging for
beginners because many errors are difficult to detect, trace, or
debug and even experienced programmers can spend hours diagnosing them.

[tiny] is an interpreter that explicitly models a subset of [C23] and
provides defined semantics for undefined behaviors. It is developed
as a bachelor thesis -- designed primarily for educational purposes.
[tiny] is written in [Python] in a straightforward manner so that
students can also learn by reading the source code.

> [!WARNING]
> [tiny] is still a work in progress!

[C23]: https://www.iso.org/standard/82075.html
[Python]: https://docs.python.org/3/
[tiny]: https://github.com/the-404-john/tiny

## Why tiny?
- **Reliability:** Detecting undefined behaviour, alongside
identifying memory leaks and invalid memory usage.

- **Simplicity:** Easy to use, with no dependencies or configuration, and
easy to change, thanks to a small and straightforward implementation.

## Quick Start
No installation is required. Run the interpreter directly with
[Python] 3.11 or later:

```bash
python3 src/tiny.py prog.c
```
```
Usage:
    tiny       <file.c> Execute program
    tiny check <file.c> Perform static analysis
    tiny debug <file.c> Execute program and trace steps
    tiny help           Print this message
```
If an error occurs, tiny prints it to stderr and exits with the number
of its error code; for example, error `E043` exits with status 43.
Otherwise it exits with the value returned from `main`.

To build tiny into a single executable file and install it instead,
see [INSTALL.md].

[INSTALL.md]: INSTALL.md

## License
This project is licensed under the MIT License — see the [LICENSE.md]
file for details.

[LICENSE.md]: LICENSE.md

## Design Philosophy
The interpreter was built for teachers and students, by a teacher
and a student. Every line of code in this project is intentional. If
you encounter a section that seems unoptimized or unconventional
by modern [Python] standards, know that it was written that way
for a specific reason.

One of the primary goals of this project isn't just to execute [C23]
code — it's also to ensure that a student can open the interpreter's
source code and actually understand how it works.

To maintain this level of transparency, the project follows a strict
set of constraints:
- Zero to minimal dependencies.
- Restricted [Python] subset.
    - No complex control flow.
    - Manual error handling.

We adhere strictly to these principles, departing from them only when
necessary for system interaction. In such cases, we maintain
the smallest possible footprint to preserve educational clarity.

## Project Layout
```sh
tiny/
├── src/
│   │
│   # ─── Entry Points & Interface ───────────────────────────────────
│   ├── tiny.py             # Entry point
│   ├── cli.py              # Command line interface (CLI)
│   ├── build.py            # Program builder
│   ├── error.py            # Errors and error codes
│   ├── limits.py           # Application binary interface (ABI)
│   │
│   # ─── Lexing & Parsing ────────────────────────────────────────────
│   ├── tokenizer.py        # Lexical analysis
│   ├── parser.py           # Syntactic analysis
│   ├── tree.py             # Abstract syntax tree (AST)
│   ├── nodes.py            # Nodes of AST
│   │
│   # ─── Static Analysis ─────────────────────────────────────────────
│   ├── analysis.py         # Static analysis
│   ├── norm.py             # Constexpr evaluation
│   ├── cursor.py           # Initializer list traversal
│   │
│   # ─── Execution ───────────────────────────────────────────────────
│   ├── eval.py             # Tree-walking interpreter
│   │
│   ├── arith.py            # Integer arithmetic
│   ├── scope.py            # Program scope
│   ├── memory.py           # L-value representation
│   ├── value.py            # R-value representation
│   ├── value_type.py       # Run-time type representation
│   ├── convert.py          # Conversion between l-value and
│   │                       # r-value representations
│   │
│   ├── type_text.py        # Types to text
│   └── trace.py            # Step-by-step trace
│
├── test/
│   ├── basic/              # C23 test suite
│   ├── debug/              # Programs for manual inspecting error
│   │                       # messages and debug traces
│   │
│   ├── limit/              # Valid programs beyond tiny's limits
│   ├── regres/             # Regression test suite
│   ├── simple/             # Small programs that pass at run-time
│   ├── hidden/             # University course test suite
│   │
│   ├── test.py             # Test runner
│   └── README.md           # Test suites descriptions
│
│
# ─── Build ───────────────────────────────────────────────────────────
├── makefile
├── pyproject.toml
│
# ─── Identity ────────────────────────────────────────────────────────
├── INSTALL.md
├── LICENSE.md
└── README.md
```
