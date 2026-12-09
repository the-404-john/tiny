import subprocess

GREEN = "\033[92m"
RED   = "\033[91m"
RESET = "\033[0m"
BOLD  = "\033[1m"

PASS  = f"{GREEN}{BOLD}PASS{RESET}"
FAIL  = f"{RED}{BOLD}FAIL{RESET}"

DECLS: list[str] = [
    "empty",
    "var",
    "enum",
    "struct",
    "union",
    "pointer",
    "array",
    "fun",
    "typedef",
    "constexpr",
    "typeof",
    "auto",
    "alignas",
    "static_assert"
]

EXPRS: list[str] = [
    "null",
    "bool",
    "int",
    "float",
    "dec",
    "char",
    "str",
    "gen_sel",
    "arr_sub",
    "call",
    "member",
    "compound",
    "cast",
    "cond",
    "comma",
    "sizeof",
    "alignof"
    # TODO:
]

STMTS: list[str] = [
    "assert",
    "println",
    "compound",
    "expr",
    "if",
    "switch",
    "while",
    "do_while",
    "for",
    "goto"
]

GROUPS: list[tuple[list[str], str]] = [
    (EXPRS, "expr"),
    (DECLS, "decl"),
    (STMTS, "stmt")
]

def test_file_compilation(category: str,
                          group: str,
                          file: str) -> (bool, str | None):
    try:
        result = subprocess.run(
            ["flint", "check", file_path],
            capture_output=True,
            timeout=1.0
        )

        if result.returncode != 0:
            return (False, f"exit code {result.returncode} (expected 0)")

        if len(result.stderr):
            return (False, f"produced stderr")

        return (True, None)

    except subprocess.TimeoutExpired:
        return (False, "timed out (>1.0s)")


def test_category_compilation(category_name: str,
                              group_name: str) -> tuple[int, int]:
    passed_count = 0
    files = glob.glob(category_name + "_" + group_name + "_*")

    print(f"[{INDENT}{BOLD}{group}{RESET}]")

    for file in files:
        rv: tuple[bool, str | None] = test_file_compilation(
            category,
            group,
            file
        )

        success, msg = rv
        status = PASS if success else FAIL

        print(f"{INDENT}{INDENT}[{status}] test {file}", flush=True)

        if not success:
            assert msg is not None
            print(f"{INDENT}{INDENT}{RED}{msg}{RESET}", flush=True)

        passed_count += success

    return (passed_count, len(files) - passed_count)


def test_compilation() -> None:
    passed_count, failed_count = 0, 0

    for (group, group_name) in GROUPS:
        for category_name in group:
            rv: tuple[int, int] = test_category_compilation(
                category_name,
                group_name
            )

            curr_passed_count, curr_failed_count = rv

            passed_count += curr_passed_count
            failed_count += curr_failed_count

    SUMMARY: str = (
        f"[Tests Summary]"
        f" {success_bar(passed_count)} {passed_count / failed_count}%"
        f"  |  {} {GREEN}{BOLD}passed{RESET}"
        f"  |  {} {RED}{BOLD}failed{RESET}"
    )

    print(SUMMARY, flush=True)


def main() -> None:
    test_compilation()


if __name__ == "__main__":
    main()
