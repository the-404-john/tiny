# Installing from Source
This document describes the requirements and steps necessary to build
the [tiny] interpreter into a single executable file `dist/tiny` and to
install it.

> [!IMPORTANT]
> This document describes building [tiny] from source. If you just
> want to run [tiny] right away, see the [Quick Start](#quick-start)
> section below.

[tiny]: https://github.com/the-404-john/tiny
[Python]: https://www.python.org/

Table of Contents
- [Quick Start](#quick-start)
- [Requirements](#requirements)
- [Build](#build)
- [Make Targets](#make-targets)
- [Make Options](#make-options)

## Quick Start

[tiny] has **zero external Python dependencies**. The interpreter runs
directly from source with any compatible [Python] installation — no
build step, no virtual environment, no package manager.

### 1. Clone the repository

```bash
git clone https://github.com/the-404-john/tiny
cd tiny
```

### 2. Lazy Run

```bash
python3 src/tiny.py help
```

That's it. To interpret a C file:

```bash
python3 src/tiny.py hello.c
```

> [!NOTE]
> Python 3.11 or later is required. Check your version with
> `python3 --version`.

---

## Requirements

### Operating systems
[tiny] is developed on [Linux]. The build uses [GNU make], and
`make install` uses `install -D` from [GNU coreutils].

[Linux]: https://github.com/torvalds/linux
[GNU make]: https://www.gnu.org/software/make/
[GNU coreutils]: https://www.gnu.org/software/coreutils/

### Python
Need [Python 3] (version 3.11 or newer) to build the project. Optionally
[PyPy], to run tiny faster.

[Python 3]: https://docs.python.org/3/
[PyPy]: https://pypy.org/
[ruff]: https://docs.astral.sh/ruff/
[mypy]: https://mypy-lang.org/
[codespell]: https://github.com/codespell-project/codespell

The checks of `make check` use [ruff], [mypy] and [codespell], which
make installs into the virtual environment `.venv`. Installing them
needs internet access.

> [!NOTE]
> Ensure the pip and venv modules are also installed, as some package
> managers distribute them separately from the main [Python] package.

### Git
Need [git] to clone the repository and manage the [source code].

[git]: https://git-scm.com/
[source code]: https://github.com/the-404-john/tiny

## Build
### 1. Clone the [source code]
```bash
git clone https://github.com/the-404-john/tiny
cd tiny
```

### 2.1 Compile and run
```bash
make build
```

This packs the sources in `src/` into a compressed [zipapp], a single
executable file `dist/tiny`. It still needs [Python] to run.

To run a program:
```bash
dist/tiny prog.c
```

[zipapp]: https://docs.python.org/3/library/zipapp.html

### 2.2 Install to `PATH`
```bash
make install
```

This builds `dist/tiny` itself, so 2.1 is not needed beforehand.

The default installation directory `~/.local/bin` has to be in `PATH`
to run tiny as `tiny`. To install elsewhere, see
[Make Options](#make-options).

Verify the installation:
```bash
which tiny
tiny help
```

## Make Targets
| **Target**       | **Description**                                                                                          |
|------------------|----------------------------------------------------------------------------------------------------------|
| `make build`     | Packs `src/*.py` into the [zipapp] `dist/tiny`, with `tiny.py` as its entry point. Rebuilds every time.  |
| `make install`   | Builds `dist/tiny` and installs it as `$(PREFIX)/bin/tiny`.                                              |
| `make uninstall` | Removes `$(PREFIX)/bin/tiny`.                                                                            |
| `make venv`      | Creates `.venv` and installs the `dev` group of `pyproject.toml` into it. Redone when that file changes. |
| `make check`     | Runs `lint`, `types` and `spelling`.                                                                     |
| `make lint`      | Checks `src/` with [ruff].                                                                               |
| `make types`     | Checks `src/` with [mypy] in strict mode.                                                                |
| `make spelling`  | Checks the repository for typos with [codespell].                                                        |
| `make clean`     | Removes `.venv`, `build/` and `dist/`.                                                                   |

`make` without a target runs `make install`.

`make lint`, `make types` and `make spelling` create `.venv` first if
it is missing.

## Make Options
Options are given on the command line, after the target:
```bash
make install PYPY=1 PREFIX=/usr/local
```

| **Option**    | **Default**      | **Description**                                                        |
|---------------|------------------|------------------------------------------------------------------------|
| `PYPY`        | `0`              | `1` makes `dist/tiny` run with `pypy3` instead of `python3`.           |
| `PREFIX`      | `~/.local`       | Installation prefix, tiny is installed as `$(PREFIX)/bin/tiny`.        |
| `DESTDIR`     | empty            | Directory put in front of `PREFIX`, to stage an install for packaging. |
| `PYTHON`      | `python3`        | [Python] that creates `.venv`.                                         |
| `VENV`        | `.venv`          | Directory of the virtual environment.                                  |
| `PROJECT_DIR` | `src`            | Directory with the sources to build and check.                         |
| `CONFIG`      | `pyproject.toml` | Configuration of the `dev` group, [ruff], [mypy] and [codespell].      |

`make install PYPY=1` stops with an error when `pypy3` is not in
`PATH`. `make build PYPY=1` does not check this.

Since `make install` always rebuilds `dist/tiny`, give it the `PYPY`
value you want installed. Give `make uninstall` the same `PREFIX` and
`DESTDIR` as `make install`.

> [!NOTE]
> A `PREFIX` outside your home directory, such as `/usr/local`, needs
> `sudo make install`.
