import os
import sys
import time
import glob
import shutil
import subprocess
import tomllib

from typing import Callable
from functools import partial


COMPILERS: list[str] = ["gcc", "clang"]

WIDTH = 54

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
    f"No compilers available in environment"
    f"{RESET}"
)

SUCCESS: str = (
    f"\n{GREEN}{BOLD}"
    f"✓ All files passed on all compilers"
    f"{RESET}"
)


def validate_result(result: subprocess.CompletedProcess[str]) -> bool:
    return result.returncode  == 0 and \
           len(result.stdout) == 0 and \
           len(result.stderr) == 0



def validate_file_compilation(expected: bool, cmd: list[str]) -> bool:
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
    )

    return expected == validate_result(result)


def validate_file_computation(expected: bool, cmd: list[str]) -> bool:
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
            timeout=1,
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
        f"{RESET}"
    ))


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

        visible_len = get_visible_len(line)

        padding = " " * max(0, WIDTH - visible_len)
        print((
            f"{BOLD}║{RESET}"
            f"{line}{padding}"
            f"{BOLD}║{RESET}"
        ))

    print((
        f"{BOLD}"
        f"╚{'═' * WIDTH}╝"
        f"{RESET}"
    ))

    print_exceptions(exception_files)

    return print_failed_files(failed_files)


def get_avail_compilers() -> tuple[list[str], list[str]]:
    avail: list[str] = []
    skipped: list[str] = []

    for compiler in COMPILERS:
        if shutil.which(compiler) is not None:
            avail.append(compiler)
        else:
            skipped.append(compiler)

    return (avail, skipped)


def validate_tests(files: list[str],
                   compilers_flags: dict[str, list[str]],
                   exceptions: dict[str, set[str]],
                   validate_file: Callable[[list[str]], bool]) -> None:
    if not files:
        return print(NO_FILES)

    compilers, skipped = get_avail_compilers()
    if skipped:
        print((
            f"{YELLOW}"
            f"Skipping compiler(s) not found in environment: "
            f"{', '.join(skipped)}"
            f"{RESET}"
        ))

    if not compilers:
        return print()

    done_tasks = 0
    total_tasks = len(files) * len(compilers)

    failed_files: dict[str, list[str]] = dict()
    passed_counts: dict[str, int] = {c: 0 for c in compilers}

    exception_files: dict[str, list[str]] = dict()
    exception_counts: dict[str, int] = {c: 0 for c in compilers}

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

    print_progress(done_tasks, total_tasks, "nothing...")
    elapsed_time = time.time() - start_time

    return print_summary(
        len(files),
        failed_files,
        passed_counts,
        exception_files,
        exception_counts,
        elapsed_time
    )



def validate_test_suite(path: str) -> None:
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

    validate_tests(
        sorted(glob.glob(path + "**/*.c", recursive=True)),
        config["compilers_flags"],
        config["exceptions"],
        partial(validate_file, expected)
    )

    print("\n")


def main() -> None:
    test_suites = [
        "basic/builtin_failure/",
        "basic/builtin_success/",
        "basic/compile_failure/",
        "basic/compile_success/",
        # "basic/compute_failure/",
        # "basic/compute_success/",
        # "basic/ub_detection"/,
        # "basic/ub_heap_detection/",
        "hidden/internal/",
        # "hidden/student/failure/",
        # "hidden/student/success/",
        "limit/",
        "simple/"
    ]

    for test_suite in test_suites:
        validate_test_suite(test_suite)


if __name__ == "__main__":
    main()
