## Usage
### Running Test Suites
To verify that test programs compile or execute correctly under the
[C23 standard], run the following command from the `test/` directory:
```bash
python3 test.py
```

> [!NOTE]
> Python 3.11 or later is required to run the tests. Check your version
> with `python3 --version`.
>
> The test suites also need [gcc] 14 or later and [clang] 21 or later,
> otherwise the `test.py` skips an older compiler with a
> warning and tests the others.

### Test Suite Configuration
Each test suite contains a `config.toml` file that defines:
- whether the test suite checks only compilation or also execution of
  the programs,
- whether test programs are expected to succeed or fail,
- which compilers or interpreters should verify test programs,
- the flags used for compilation or execution under specific compiler
  or interpreter ([gcc], [clang], [tinycc], [tiny]),
- which test programs are treated as exceptions for a given compiler
  or interpreter.

| Field               | Type             | Values                   |
|---------------------|------------------|--------------------------|
| `test`              | string           | `"compile"`, `"compute"` |
| `expect`            | string           | `"success"`, `"failure"` |
| `compilers`         | array of strings | compiler names           |
| `[compilers_flags]` | table of arrays  | flags for each compiler  |
| `[exceptions]`      | table of arrays  | files for each compiler  |

Example:
```toml
test = "compute"
expect = "success"

compilers = ["gcc", "clang", "tinycc", "tiny"]

[compilers_flags]
gcc = [
    "-std=c23",
    "-include", "assert.h",
    "-include", "stddef.h",
    "-pedantic-errors",
    "-Wformat=2",
    "-Wformat-overflow=2",
    "-Wformat-truncation=2",
    "-Wformat-signedness",
    "-Wstrict-aliasing=3",
    "-Wno-stringop-overflow",
    "-fanalyzer",
    """-fsanitize=\
        address,\
        undefined,\
        leak,\
        pointer-compare,\
        pointer-subtract,\
        bounds-strict""",
    "-fstack-protector-strong",
    "-fstack-clash-protection",
    "-fno-omit-frame-pointer",
    "-fno-sanitize-recover=all",
]

clang = [
    "-std=c23",
    "-include", "assert.h",
    "-include", "stddef.h",
    "-pedantic-errors",
    "-Wformat=2",
    "-Wformat-overflow",
    "-Wformat-truncation",
    "-Wformat-signedness",
    """-fsanitize=\
        address,\
        undefined,\
        leak,\
        pointer-compare,\
        pointer-subtract,\
        local-bounds""",
    "-fstack-protector-strong",
    "-fstack-clash-protection",
    "-fno-omit-frame-pointer",
    "-fno-sanitize-recover=all",
]

tinycc = [
    "--run",
    "--malloc"
]

tiny = [
]

[exceptions]
gcc = [
]

clang = [
]

tinycc = [
]

tiny = [
]
```

[C23 standard]: https://www.iso.org/standard/82075.html
[gcc]: https://gcc.gnu.org/
[clang]: https://clang.llvm.org/
[tinycc]: https://gitlab.fi.muni.cz/xmatous3/tiny/
[tiny]: https://github.com/the-404-john/tiny/

## Test Suites
```sh
test/
├── basic/                 # C23 test suite
│   ├── builtin_failure    # Programs using built-in functions,
│   │                      # that fail at compile-time or  run-time
│   │
│   ├── builtin_success    # Programs using built-in functions,
│   │                      # that pass at compile-time and run-time
│   │
│   ├── compile_failure    # Programs that do not compile
│   ├── compile_success    # Programs that compile
│   ├── compute_failure    # Programs that compile, fail at run-time
│   ├── compute_success    # Programs that compile, pass at run-time
│   └── ub_detection       # Programs that have UB
│
├── debug/                 # Programs for manually inspecting error
│                          # messages and debug traces
│
├── hidden/                # Private university course test suite
│   ├── internal           # Assignment reference solutions
│   └── student
│       ├── failure        # Student solutions that should fail
│       └── success        # Student solutions that should pass
│
├── limit/                 # Valid programs that should fail at
│                          # compile-time due interpreter limitations
│
├── regres/                # Regression test suite against tinycc
│   ├── bad                # Programs that do not compile
│   ├── faulty             # Programs that compile, fail at run-time
│   ├── good               # Programs that compile, pass at run-time
│   └── ugly               # Programs that are not supported by tinycc
│
├── simple/                # Small programs that pass at run-time
│
└── test.py                # Test runner
```
