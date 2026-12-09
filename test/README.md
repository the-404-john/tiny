## Usage
### Running Test Suite
To exectute test suites with the `tiny` interpreter, run the following
command from the `test/` directory:
```bash
python3 test.py
```

### Validating Test Suites
To verify that test programs compile or execute correctly under the
[C23 standard], run the following command from the `test/` directory:
```bash
python3 validate_tests.py
```

Each test suite contains a `config.toml` file that defines:
- whether the test suite checks only compilation or also execution of
  the programs,
- the flags used for compilation or execution under specific compilers
  ([gcc], [clang]),
- whether test programs are expected to succeed or fail.

Example:
```toml
test = "compile"
expect = "success"

[compilers_flags]
gcc = [
    "-std=c23",
    "-include", "assert.h",
    "-include", "stddef.h",
    "-pedantic-errors",
    "-w",
    "-fsyntax-only"
]

clang = [
    "-std=c23",
    "-include", "assert.h",
    "-include", "stddef.h",
    "-pedantic-errors",
    "-Wno-everything",
    "-fsyntax-only"
]

[exceptions]
gcc = [
]

clang = [
    "limit/dec_expr_01.c", # Optional support (_Decimal*)
    "limit/dec_expr_02.c",
    "limit/dec_expr_03.c",
    "limit/var_decl_17.c",
    "limit/var_decl_18.c",
    "limit/var_decl_19.c"
]
```

[C23 standard]: https://www.iso.org/standard/82075.html
[gcc]: https://gcc.gnu.org/
[clang]: https://clang.llvm.org/

## Test Suites
```
test/
├── basic/
│   ├── builtin_failure    # Programs using built-in functions,
│   │                        that fail at compile-time or  run-time
│   │
│   ├── builtin_success    # Programs using built-in functions,
│   │                        that pass at compile-time and run-time
│   │
│   ├── compile_failure    # Programs that do     compile
│   ├── compile_success    # Programs that do not compile
│   ├── compute_failure    # Programs that compile, fail at run-time
│   ├── compute_success    # Programs that compile, pass at run-time
│   ├── ub_detection       # Programs that compile, but have UB
│   └── ub_heap_detection  # Programs that compile, but have heap UB
│
├── hidden/
│   ├── internal           # Assignment reference solutions
│   └── student
│       ├── failure        # Student solutions that should fail
│       └── success        # Student solutions that should pass
│
├── limit/                 # Valid programs that fail at compile-time
│                            due interpreter limitations
│
├── simple/                # Small programs that pass at run-time
├── test.py
└── validate_tests.py
```
