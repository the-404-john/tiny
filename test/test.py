import sys

if sys.version_info < (3, 11):
    sys.exit(
        "\033[91m\033[1m"
        "Python 3.11 or later is required to run the tests, found "
        f"{sys.version.split()[0]}"
        "\033[0m"
    )

import os
import time
import glob
import shutil
import subprocess
import tomllib

from typing import Callable, TypeVar
from functools import cache, partial


WIDTH = 80

TIMEOUT = 10

MIN_VERSIONS: dict[str, int] = {
    "gcc": 14,
    "clang": 21,
}

DIM    = "\033[2m"
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RESET  = "\033[0m"
BOLD   = "\033[1m"

NO_FILES: str = (
    f"{RED}{BOLD}"
    f"No .c files found in current directory"
    f"{RESET}"
)

NO_COMPILERS: str = (
    f"{RED}{BOLD}"
    f"No compilers available"
    f"{RESET}"
)

SUCCESS: str = (
    f"\n{GREEN}{BOLD}"
    f"✓ All files passed on all compilers"
    f"{RESET}"
)

NO_EXEC = ["tinycc", "tiny"]

# Numbers of passed, excepted and failed files of one compiler.
Counts = tuple[int, int, int]

# Whether a suite passed, its number of files, and the run time and counts
# of each compiler.
SuiteResult = tuple[bool, int, dict[str, float], dict[str, Counts]]

# A value in a table cell: a run time or a number of files.
Value = TypeVar("Value", int, float)


def validate_result(result: subprocess.CompletedProcess[str],
                    compiler: str = "") -> bool:
    if compiler == "tinycc":
        return result.returncode == 0

    return result.returncode  == 0 and \
           len(result.stdout) == 0 and \
           len(result.stderr) == 0



def validate_file_compilation(expected: bool, cmd: list[str]) -> bool:
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
    )

    return expected == validate_result(result, cmd[0])


def validate_file_interpretation(expected: bool,
                                 cmd: list[str]) -> bool:
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
        )

    except subprocess.TimeoutExpired:
        return False

    return expected == validate_result(result, cmd[0])


def validate_file_computation(expected: bool, cmd: list[str]) -> bool:
    if cmd[0] in NO_EXEC:
        return validate_file_interpretation(expected, cmd)

    exec_path = os.path.abspath(f"./.temp_exec_{os.getpid()}")

    result = subprocess.run(
        cmd + ["-o", exec_path],
        capture_output=True,
        text=True,
    )

    if not validate_result(result):
        return expected == False

    try:
        result = subprocess.run(
            [exec_path],
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
        )

    except subprocess.TimeoutExpired:
        return False

    finally:
        if os.path.exists(exec_path):
            os.remove(exec_path)

    return expected == validate_result(result)


def get_visible_len(text: str) -> int:
    for code in [DIM, RED, GREEN, YELLOW, RESET, BOLD]:
        text = text.replace(code, "")

    return len(text)


def print_test_suite(path: str) -> None:
    print((
        f"{BOLD}"
        f"╔{'═' * WIDTH}╗"
        f"{RESET}"
    ))

    print((
        f"{BOLD}║"
        f"{path.center(WIDTH)}"
        f"║{RESET}"
    ))

    print((
        f"{BOLD}"
        f"╚{'═' * WIDTH}╝"
        f"{RESET}"
    ))


def print_progress(current: int, total: int, msg: str | None) -> None:
    BAR_WIDTH: int = WIDTH - 9

    fraction = current / total if total else 1
    filled = int(BAR_WIDTH * fraction)

    percent = int(fraction * 100)
    bar = "█" * filled + "░" * (BAR_WIDTH - filled)

    sys.stdout.write("\033[2A")

    sys.stdout.write("\033[K" f"╭─[{bar}] {percent}%\n")
    sys.stdout.write("\033[K" f"╰──➤ {msg}\n")
    sys.stdout.flush()


def print_exceptions(exception_files: dict[str, list[str]]) -> None:
    if not exception_files:
        return

    count = len(exception_files)
    header = f" EXCEPTIONS SKIPPED ({count}) "

    print((
        f"\n"
        f"{YELLOW}{BOLD}"
        f"┌{'─' * WIDTH}┐"
        f"{RESET}"
    ))

    print((
        f"{YELLOW}{BOLD}"
        f"│{header.center(WIDTH)}│"
        f"{RESET}"
    ))

    print((
        f"{YELLOW}{BOLD}"
        f"├{'─' * WIDTH}┤"
        f"{RESET}"
    ))

    for file in sorted(exception_files.keys()):
        compilers_skipped = ", ".join(exception_files[file])

        mark = f"{YELLOW}~{RESET}"
        name_part = f" {mark} {file}"

        tag_part = f"{DIM}{compilers_skipped}{RESET}"
        visible_len = len(f" ~ {file}") + len(compilers_skipped)

        padding = " " * max(1, WIDTH - visible_len)

        print((
            f"{YELLOW}{BOLD}│{RESET}"
            f"{name_part}{padding}{tag_part}"
            f"{YELLOW}{BOLD}│{RESET}"
        ))

    print((
        f"{YELLOW}{BOLD}"
        f"└{'─' * WIDTH}┘"
        f"{RESET}"))

def print_failed_files(failed_files: dict[str, list[str]]) -> None:
    if not failed_files:
        return print(SUCCESS)

    count = len(failed_files)
    header = f" FAILED FILES ({count}) "

    print((
        f"{RED}{BOLD}"
        f"┌{'─' * WIDTH}┐"
        f"{RESET}"
    ))

    print((
        f"{RED}{BOLD}"
        f"│{header.center(WIDTH)}│"
        f"{RESET}"
    ))

    print((
        f"{RED}{BOLD}"
        f"├{'─' * WIDTH}┤"
        f"{RESET}"
    ))

    for filename in sorted(failed_files.keys()):
        compilers_failed = ", ".join(failed_files[filename])

        mark = f"{RED}✗{RESET}"
        name_part = f" {mark} {filename}"
        tag_part = f"{YELLOW}{compilers_failed}{RESET}"

        visible_len = len(f" ✗ {filename}") + len(compilers_failed)
        padding = " " * max(1, WIDTH - visible_len)

        print((
            f"{RED}{BOLD}│{RESET}"
            f"{name_part}{padding}{tag_part}"
            f"{RED}{BOLD}│{RESET}"
        ))

    print((
        f"{RED}{BOLD}"
        f"└{'─' * WIDTH}┘"
        f"{RESET}"
    ))


def print_summary(file_count: int,
                  failed_files: dict[str, list[str]],
                  passed_counts: dict[str, int],
                  exception_files: dict[str, list[str]],
                  exception_counts: dict[str, int],
                  compiler_times: dict[str, float],
                  elapsed_time: float) -> None:
    print("\n")
    print((
        f"{BOLD}"
        f"╔{'═' * WIDTH}╗"
        f"{RESET}"
    ))

    print((
        f"{BOLD}║"
        f"{'VALIDATION SUMMARY'.center(WIDTH)}"
        f"║{RESET}"
    ))

    print((
        f"{BOLD}"
        f"╠{'═' * WIDTH}╣"
        f"{RESET}"
    ))

    total_line = f"  Files tested  {file_count}"
    time_line  = f"  Time taken    {elapsed_time:.2f}s"

    print((
        f"{BOLD}║{RESET}"
        f"{total_line.ljust(WIDTH)}"
        f"{BOLD}║{RESET}"
    ))

    print((
        f"{BOLD}║{RESET}"
        f"{time_line.ljust(WIDTH)}"
        f"{BOLD}║{RESET}"
    ))

    print((
        f"{BOLD}"
        f"╠{'═' * WIDTH}╣"
        f"{RESET}"
    ))

    for (compiler, passed_count) in passed_counts.items():
        failed = file_count - passed_count
        exception = exception_counts.get(compiler, 0)

        status_color = GREEN if failed == 0 else RED

        warning = f" ({exception} exceptions)" if exception != 0 else ""
        line = (
            f"  {compiler:<13}"
            f" {status_color}{passed_count}/{file_count}{RESET} "
            f" passed"
            f"{DIM}{warning}{RESET}"
        )

        time_part = f"{compiler_times[compiler]:.2f}s  "
        visible_len = get_visible_len(line) + len(time_part)

        padding = " " * max(1, WIDTH - visible_len)
        print((
            f"{BOLD}║{RESET}"
            f"{line}{padding}{time_part}"
            f"{BOLD}║{RESET}"
        ))

    print((
        f"{BOLD}"
        f"╚{'═' * WIDTH}╝"
        f"{RESET}"
    ))

    print_exceptions(exception_files)

    return print_failed_files(failed_files)


def print_table(title: str,
                suite_values: dict[str, dict[str, Value]],
                totals_name: str,
                suite_totals: dict[str, Value],
                format_value: Callable[[Value], str],
                color: str = "") -> None:
    compilers: list[str] = []
    for values in suite_values.values():
        compilers += [c for c in values if c not in compilers]

    total_values: dict[str, Value] = {
        c: sum(values[c] for values in suite_values.values() if c in values)
        for c in compilers
    }

    def get_row(name: str,
                values: dict[str, Value],
                total: Value) -> list[str]:
        cells = [
            format_value(values[c]) if c in values else "-"
            for c in compilers
        ]

        return [name] + cells + [format_value(total)]

    header = ["Suite"] + compilers + [totals_name]
    rows = [
        get_row(suite, values, suite_totals[suite])
        for (suite, values) in suite_values.items()
    ]
    footer = get_row("Total", total_values, sum(suite_totals.values()))

    widths = [
        max(len(cell) for cell in column) + 2
        for column in zip(header, *rows, footer)
    ]

    # The table is as wide as the other boxes, unless it does not fit.
    widths[0] = max(widths[0], WIDTH - sum(widths[1:]) - 2)
    table_width = sum(widths) + 2

    def get_line(row: list[str]) -> str:
        name_part = f"  {row[0]}".ljust(widths[0])
        value_part = "".join(
            cell.rjust(width) for (cell, width) in zip(row[1:], widths[1:])
        )

        return f"{name_part}{value_part}  "

    # The frame and title are in color, the header and footer are only bold.
    style = f"{color}{BOLD}"
    separator = f"{style}╠{'═' * table_width}╣{RESET}"

    def print_line(line: str) -> None:
        print(f"{style}║{RESET}{line}{style}║{RESET}")

    print(f"{style}╔{'═' * table_width}╗{RESET}")
    print(f"{style}║{title.center(table_width)}║{RESET}")
    print(separator)
    print_line(f"{BOLD}{get_line(header)}{RESET}")
    print(separator)

    for row in rows:
        print_line(get_line(row))

    print(separator)
    print_line(f"{BOLD}{get_line(footer)}{RESET}")
    print(f"{style}╚{'═' * table_width}╝{RESET}")


def print_run_times(suite_times: dict[str, dict[str, float]]) -> None:
    suite_totals: dict[str, float] = {
        suite: sum(times.values())
        for (suite, times) in suite_times.items()
    }

    print_table(
        "RUN TIMES",
        suite_times,
        "Total",
        suite_totals,
        lambda time: f"{time:.2f}s"
    )


def print_file_counts(suite_files: dict[str, int],
                      suite_counts: dict[str, dict[str, Counts]]) -> None:
    tables = [("PASSED", GREEN), ("EXCEPTIONS", YELLOW), ("FAILED", RED)]

    for (index, (title, color)) in enumerate(tables):
        suite_values: dict[str, dict[str, int]] = {
            suite: {c: counts[index] for (c, counts) in values.items()}
            for (suite, values) in suite_counts.items()
        }

        print()
        print_table(title, suite_values, "Files", suite_files, str, color)


def get_avail_compilers(compilers: list[str]) -> tuple[list[str], list[str]]:
    avail: list[str] = []
    skipped: list[str] = []

    for compiler in compilers:
        if shutil.which(compiler) is not None:
            avail.append(compiler)
        else:
            skipped.append(compiler)

    return (avail, skipped)


@cache
def get_version(compiler: str) -> str | None:
    try:
        result = subprocess.run(
            [compiler, "-dumpversion"],
            capture_output=True,
            text=True,
        )

    except OSError:
        return None

    version = result.stdout.strip()

    if result.returncode != 0 or not version.split(".")[0].isdecimal():
        return None

    return version


def check_versions(compilers: list[str]
                   ) -> tuple[list[str], list[str], list[str]]:
    recent: list[str] = []
    outdated: list[str] = []
    unknown: list[str] = []

    for compiler in compilers:
        if compiler not in MIN_VERSIONS:
            recent.append(compiler)
            continue

        version = get_version(compiler)
        minimum = MIN_VERSIONS[compiler]

        if version is None:
            recent.append(compiler)
            unknown.append(compiler)

        elif int(version.split(".")[0]) < minimum:
            outdated.append(f"{compiler} {version} (needs {minimum})")

        else:
            recent.append(compiler)

    return (recent, outdated, unknown)


def validate_tests(files: list[str],
                   suite_compilers: list[str],
                   compilers_flags: dict[str, list[str]],
                   exceptions: dict[str, set[str]],
                   validate_file: Callable[[list[str]], bool]
                   ) -> SuiteResult:
    if not files:
        print(NO_FILES)
        return (False, 0, dict(), dict())

    compilers, skipped = get_avail_compilers(suite_compilers)
    if skipped:
        print((
            f"{YELLOW}"
            f"Skipping compiler(s) not found in environment: "
            f"{', '.join(skipped)}"
            f"{RESET}"
        ))

    compilers, outdated, unknown = check_versions(compilers)
    if outdated:
        print(
            f"{YELLOW}"
            f"Skipping compiler(s) older than required: "
            f"{', '.join(outdated)}"
            f"{RESET}"
        )

    if unknown:
        print(
            f"{YELLOW}"
            f"Testing compiler(s) of unknown version: "
            f"{', '.join(unknown)}"
            f"{RESET}"
        )

    if not compilers:
        print(NO_COMPILERS)
        return (False, len(files), dict(), dict())

    done_tasks = 0
    total_tasks = len(files) * len(compilers)

    failed_files: dict[str, list[str]] = dict()
    passed_counts: dict[str, int] = {c: 0 for c in compilers}

    exception_files: dict[str, list[str]] = dict()
    exception_counts: dict[str, int] = {c: 0 for c in compilers}

    compiler_times: dict[str, float] = {c: 0.0 for c in compilers}

    wellcome_msg: str = (
        f"{DIM}"
        f"Validating {len(files)} file(s) with "
        f"{', '.join(compilers)}..."
        f"{RESET}\n"
    )

    print(wellcome_msg)
    print("\n\n", end="")

    start_time = time.time()

    for compiler in compilers:
        compiler_start_time = time.time()
        cmd: list[str] = [compiler] + compilers_flags.get(compiler, [])

        for file in files:
            cmd.append(file)

            msg: str = (
                f"{compiler:<6}"
                f"● {file}"
            )

            print_progress(done_tasks, total_tasks, msg)

            if file in exceptions.get(compiler, set()):
                exception_counts[compiler] += 1
                exception_files.setdefault(file, []).append(compiler)

                passed_counts[compiler] += 1

            elif validate_file(cmd):
                passed_counts[compiler] += 1

            else:
                failed_files.setdefault(file, []).append(compiler)

            done_tasks += 1

            cmd.pop()

        compiler_times[compiler] = time.time() - compiler_start_time

    print_progress(done_tasks, total_tasks, "nothing...")
    elapsed_time = time.time() - start_time

    print_summary(
        len(files),
        failed_files,
        passed_counts,
        exception_files,
        exception_counts,
        compiler_times,
        elapsed_time
    )

    compiler_counts: dict[str, Counts] = {
        c: (
            passed_counts[c] - exception_counts[c],
            exception_counts[c],
            len(files) - passed_counts[c]
        )
        for c in compilers
    }

    return (not failed_files, len(files), compiler_times, compiler_counts)



def validate_test_suite(path: str) -> SuiteResult:
    print_test_suite(path)

    config_path = path + "config.toml"

    with open(config_path, "rb") as file:
        config = tomllib.load(file)

    assert config["test"] in {"compute", "compile"}

    if config["test"] == "compile":
        validate_file = validate_file_compilation
    else:
        validate_file = validate_file_computation

    assert config["expect"] in {"success", "failure"}
    expected = config["expect"] == "success"

    result = validate_tests(
        sorted(glob.glob(path + "**/*.c", recursive=True)),
        config["compilers"],
        config["compilers_flags"],
        config["exceptions"],
        partial(validate_file, expected)
    )

    print("\n")

    return result


def main() -> int:
    test_suites = [
        "basic/builtin_failure/",
        "basic/builtin_success/",
        "basic/compile_failure/",
        "basic/compile_success/",
        "basic/compute_failure/",
        "basic/compute_success/",
        "basic/ub_detection/",
        # "hidden/internal/",
        # "hidden/student/failure/",
        # "hidden/student/success/",
        "limit/",
        "regres/bad/",
        "regres/faulty/",
        "regres/good/",
        "regres/ugly/",
        "simple/"
    ]

    results: list[bool] = []
    suite_times: dict[str, dict[str, float]] = dict()
    suite_files: dict[str, int] = dict()
    suite_counts: dict[str, dict[str, Counts]] = dict()

    for suite in test_suites:
        (passed, file_count, times, counts) = validate_test_suite(suite)

        results.append(passed)
        suite_files[suite] = file_count
        suite_times[suite] = times
        suite_counts[suite] = counts

    print_run_times(suite_times)
    print_file_counts(suite_files, suite_counts)

    if all(results):
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
